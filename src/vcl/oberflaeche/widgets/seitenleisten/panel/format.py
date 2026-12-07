"""Seitenleiste, Teil Formatierung: die Formatflächen für Text, Texteffekte, Objekt, Bild, Diagramm und SmartArt zeigen und auffrischen."""
from __future__ import annotations

from vcl.oberflaeche.widgets.objektwerkzeuge.bild import BildAlternativtextPanel
from vcl.oberflaeche.widgets.objektwerkzeuge.diagramme import DiagrammFormatPanel, SmartArtFormatPanel
from vcl.oberflaeche.widgets.dialoge.formatierung import ObjektFormatPanel, TexteffektPanel
from PySide6.QtWidgets import QSizePolicy, QWidget
from vcl.oberflaeche.widgets.seitenleisten.bereiche import bereichstitel
from writer.funktionen.seitenbereiche import bereichskatalog
from vcl.oberflaeche.widgets.bausteine.zustaende import spalte as _spalte
from vcl.oberflaeche.widgets.bausteine.felder import alle_flach
from vcl.oberflaeche.widgets.bausteine.farben import eigenschaft
from vcl.oberflaeche.widgets.bausteine.zustaende import felder_angleichen
from vcl.oberflaeche.widgets.bausteine.zustaende import panel_kopf
from vcl.oberflaeche.widgets.seitenleisten.panel.zusatz_panel import zusatz_knopf


class SchreibhilfeFormat:
    # ---- Bereich „Formatierung“: ein Register für Texteffekte, Objekt (Bild, Form …) und Diagrammteil ---------------------------------
    # schluessel -> (Modul, Panel-Klasse, Menütext, Signale des Panels). Ein neues Panel = ein Eintrag hier.
    """Formatpanels in der Seitenleiste."""
    FORMATE = {
        "texteffekte": (TexteffektPanel, "Texteffekte formatieren", ("geaendert",)),
        "objekt": (ObjektFormatPanel, "Objekt formatieren", ("geaendert", "bild_gewuenscht")),
        "diagramm": (DiagrammFormatPanel, "Diagramm formatieren", ("geaendert", "alt_geaendert", "dekorativ_geaendert", "bild_gewuenscht", "teil_gewaehlt")),
        "smartart": (SmartArtFormatPanel, "SmartArt formatieren", ("geaendert", "bild_gewuenscht")),
        "bildalt": (BildAlternativtextPanel, "Alternativtext", ("geaendert",)),
    }

    def _format_zustand(self) -> dict:
        """Gebaute Formatpanels."""
        return self.__dict__.setdefault("_format_zustand_", {})

    def format_panel(self, schluessel: str):
        """Panel zum Schlüssel."""
        z = self._format_zustand().get(schluessel)
        return z[0] if z else None

    effekt_panel = property(lambda self: self.format_panel("texteffekte"))

    objekt_panel = property(lambda self: self.format_panel("objekt"))

    diagramm_panel = property(lambda self: self.format_panel("diagramm"))

    def _formatierung_host(self, panel_klasse, menue_text: str, werte: dict):
        """Der gemeinsame Rahmen der Bereiche „Formatierung“: Kopf mit „Formatierung ▾“, Anheften und Schließen, darunter das Panel."""
        host = QWidget(); eigenschaft(host, reiterart="flach")        # dieselben flachen Reiter wie in den anderen Seitenleistenfenstern
        v = _spalte("kein", host)
        titel = bereichstitel(self, bereichskatalog.FORMATIERUNG)
        anheften = zusatz_knopf("pin", "Anheften: der Bereich folgt der Markierung und bleibt offen", None, "Anheften"); anheften.setCheckable(True)
        zu = zusatz_knopf("x", "Schließen", self._format_schliessen)
        stretch = QWidget(); stretch.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        v.addWidget(panel_kopf(titel, stretch, anheften, zu, dehnen=stretch))
        rumpf = QWidget(); rv = _spalte("panel_inhalt", rumpf); v.addWidget(rumpf, 1)      # Innenrand wie in allen Seitenleistenfenstern
        panel = panel_klasse(rumpf, werte)
        felder_angleichen(panel)                                                     # Felder und beschriftete Knöpfe gleich hoch (FELDHOEHE)
        rv.addWidget(panel, 1)
        alle_flach(host)                                                             # alle Reiter: dieselbe flache Leiste wie in allen Seitenleisten-Fenstern
        return host, panel, anheften

    def zeige_format(self, schluessel: str, werte: dict, **verbindungen) -> None:
        """Den Bereich „Formatierung“ für ``schluessel`` zeigen. ``verbindungen``: Signalname des Panels -> Empfänger (``None`` wird übergangen)."""
        panel_klasse, menue_text, signale = self.FORMATE[schluessel]
        zustand = self._format_zustand()
        if schluessel not in zustand:
            host, panel, anheften = self._formatierung_host(panel_klasse, menue_text, werte)
            host.setAccessibleName(menue_text)
            zustand[schluessel] = (panel, anheften, self.stapel.addWidget(host))
        else:
            panel = zustand[schluessel][0]
            for name in signale:
                try:
                    getattr(panel, name).disconnect()
                except (RuntimeError, TypeError):
                    pass
            panel.setze({**werte})
            felder_angleichen(panel)                                                 # nachgebaute Felder (Typ-/Abschnittswechsel) ebenfalls
        for name, empfaenger in verbindungen.items():
            if empfaenger is not None:
                getattr(panel, name).connect(empfaenger)
        self._format_offen = self.stapel.widget(zustand[schluessel][2])     # gilt als offen, bis man ihn schließt (auch über einen Abstecher in einen anderen Bereich hinweg)
        self.zeige_bereich(zustand[schluessel][2])

    def format_sichtbar(self, schluessel: str) -> bool:
        """Wahr, wenn das Panel sichtbar ist."""
        z = self._format_zustand().get(schluessel)
        return z is not None and self.stapel.currentIndex() == z[2] and not self.isHidden()

    def aktualisiere_format(self, schluessel: str, werte: dict) -> None:
        """Die Werte des Panels an die Markierung anpassen (wenn der Benutzer gerade nicht darin bedient)."""
        from PySide6.QtWidgets import QApplication
        panel = self.format_panel(schluessel)
        f = QApplication.focusWidget()
        if panel is not None and not (f is not None and panel.isAncestorOf(f)):
            panel.setze(werte)
            felder_angleichen(panel)

    # Die bisherigen Namen bleiben als dünne Aufrufer.
    def zeige_texteffekte(self, werte: dict, anwenden) -> None:
        """Texteffektpanel zeigen."""
        self.zeige_format("texteffekte", werte, geaendert=anwenden)

    def texteffekte_sichtbar(self) -> bool:
        """Wahr, wenn die Texteffekte sichtbar sind."""
        return self.format_sichtbar("texteffekte")

    def aktualisiere_texteffekte(self, werte: dict) -> None:
        """Texteffekte nachführen."""
        self.aktualisiere_format("texteffekte", werte)

    def zeige_objektformat(self, werte: dict, anwenden, reiter: int = 0, bild_wunsch=None) -> None:
        """``reiter``: 0 = Füllung und Linie, 1 = Effekte."""
        self.zeige_format("objekt", werte, geaendert=anwenden, bild_gewuenscht=bild_wunsch)
        self.objekt_panel.reiter.setCurrentIndex(reiter)

    def zeige_bildalternativtext(self, werte: dict, anwenden) -> None:
        """Alternativtext und „Als dekorativ markieren“ des gewählten Bildes (``werte``: {"alt", "dekor"}); Änderungen gelten sofort."""
        self.zeige_format("bildalt", werte, geaendert=anwenden)

    def objektformat_sichtbar(self) -> bool:
        """Wahr, wenn das Objektformat sichtbar ist."""
        return self.format_sichtbar("objekt")

    def aktualisiere_objektformat(self, werte: dict) -> None:
        """Objektformat nachführen."""
        self.aktualisiere_format("objekt", werte)

    def zeige_diagrammformat(self, werte: dict, anwenden, alt_anwenden, bild_wunsch=None, teil_wunsch=None, dekor_anwenden=None) -> None:
        """Diagrammpanel zeigen."""
        self.zeige_format("diagramm", werte, geaendert=anwenden, alt_geaendert=alt_anwenden, dekorativ_geaendert=dekor_anwenden,
                          bild_gewuenscht=bild_wunsch, teil_gewaehlt=teil_wunsch)

    def diagrammformat_sichtbar(self) -> bool:
        """Wahr, wenn das Diagrammformat sichtbar ist."""
        return self.format_sichtbar("diagramm")

    def aktualisiere_diagrammformat(self, werte: dict) -> None:
        """Diagrammformat nachführen."""
        self.aktualisiere_format("diagramm", werte)

    def zeige_smartartformat(self, werte: dict, anwenden, bild_wunsch=None) -> None:
        """SmartArt-Panel zeigen."""
        self.zeige_format("smartart", werte, geaendert=anwenden, bild_gewuenscht=bild_wunsch)

    def _format_schliessen(self) -> None:
        """Den Bereich „Formatierung“ schließen: zurück zur Schreibhilfe, der Knopf der Unterfunktion verschwindet."""
        self._format_offen = None
        self.zeige_bereich(0)
