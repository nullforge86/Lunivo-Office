"""Befehle: Seriendruck (Reiter „Mailings“ nach der Vorlage)."""
from __future__ import annotations

import os

from writer.funktionen import bearbeiten as _bearbeiten, ansicht as AN
from writer.anbindung import quelle_lesen, zugeordnet
import writer.serienbriefwerkzeuge.band as sendungen
import vcl.oberflaeche.widgets.dokumentansicht.ansicht as vorschau_ansicht
from vcl.oberflaeche.widgets.dialoge.dokument import datei_waehlen, ordner_waehlen
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from vcl.oberflaeche.widgets.dialoge.sendungen import EmpfaengerDialog, FeldDialog, ZuordnenDialog
from vcl.oberflaeche.widgets.bausteine.interaktion import zeilenfeld


class SerienBefehle:
    """Befehle des Kontext-Reiters „Mailings“. Ein Baustein von ``Befehle`` (siehe ``kern/befehlsliste.py``).

    Die Datenquelle gehört zum Dokumentfenster (``tab.serie``, nicht gespeichert): pfad, spalten, saetze, aktiv (je Satz ein Haken),
    zuordnung {Feld im Text: Spalte}, nr (Datensatz der Vorschau, ab 0), hervorheben."""

    # ---- Zustand -----------------------------------------------------------------------------------------------
    def _serie(self) -> dict | None:
        """Seriendruckdaten des aktuellen Dokuments."""
        t = self.w.current_tab()
        if t is None:
            return None
        if not hasattr(t, "serie"):
            t.serie = {"pfad": "", "spalten": [], "saetze": [], "aktiv": [], "zuordnung": {}, "nr": 0, "hervorheben": True}
        return t.serie

    def _hat_quelle(self) -> bool:
        """Wahr, wenn eine Datenquelle mit Datensätzen verbunden ist."""
        s = self._serie()
        return bool(s and s["saetze"])

    def _gewaehlte(self) -> list[dict]:
        """Die angehakten Sätze, mit den Namen der Felder im Text."""
        s = self._serie()
        return [zugeordnet(x, s["zuordnung"]) for x, an in zip(s["saetze"], s["aktiv"]) if an] if s else []

    kann_serienEmpfaenger = kann_serienZuordnen = kann_serienVorschau = kann_serienHervorheben = _hat_quelle
    kann_serienErster = kann_serienVorheriger = kann_serienNaechsterSatz = kann_serienLetzter = _hat_quelle
    kann_serienNeuesDokument = kann_serienEinzeln = kann_serienDrucker = _hat_quelle

    def an_serienVorschau(self) -> bool:
        """Schaltzustand von »serien Vorschau«: Wahr, wenn eingeschaltet."""
        t = self.w.current_tab()
        return bool(t) and vorschau_ansicht.aktiv(t, "serien")

    def an_serienHervorheben(self) -> bool:
        """Schaltzustand von »serien Hervorheben«: Wahr, wenn eingeschaltet."""
        s = self._serie()
        return bool(s and s["hervorheben"])

    # ---- Reiter ------------------------------------------------------------------------------------------------
    def serienReiter(self, k=None):
        """Verweise ▸ Seriendruck: den Reiter „Mailings“ zeigen und dorthin wechseln."""
        band = self.w.band
        band.kontext("serien", True)
        i = band.kontext_index.get("serien")
        if i is not None:
            band.reiter.setCurrentIndex(i)
        self._datensatz_anzeigen()

    def serienSchliessen(self, k=None):
        """Bedienaktion »serien Schliessen«."""
        t = self.w.current_tab()
        if t is not None:
            vorschau_ansicht.beenden(t)
        self.w.band.kontext("serien", False)

    # ---- Datenquelle -------------------------------------------------------------------------------------------
    def serienQuelle(self, k=None):
        """Datenquelle öffnen: eine Empfängerliste als Text (CSV mit ; , oder Tabulator; erste Zeile = Spaltennamen)."""
        s = self._serie()
        if s is None:
            return
        pfade = datei_waehlen(self.w, "Datenquelle öffnen", os.path.dirname(s["pfad"]) or "",
                              "Empfängerlisten (*.csv *.tsv *.txt);;Alle Dateien (*)")
        if not pfade:
            return
        tab = quelle_lesen(pfade[0])
        if not tab:
            self.w.statusBar().showMessage("Die Datei braucht eine Kopfzeile und mindestens einen Empfänger.", 6000)
            return
        self._quelle_setzen(pfade[0], *tab)

    def _quelle_setzen(self, pfad: str, spalten: list[str], saetze: list[dict]) -> None:
        """Datenquelle für den Seriendruck übernehmen."""
        s = self._serie()
        s.update(pfad=pfad, spalten=spalten, saetze=saetze, aktiv=[True] * len(saetze), nr=0)
        self.w.statusBar().showMessage(f"Datenquelle „{os.path.basename(pfad)}“: {len(saetze)} Empfänger.", 5000)
        self._vorschau_auffrischen()

    def serienQuelleSchliessen(self, k=None):
        """Bedienaktion »serien Quelle Schliessen«."""
        s = self._serie()
        if s is None:
            return
        s.update(pfad="", spalten=[], saetze=[], aktiv=[], zuordnung={}, nr=0)
        t = self.w.current_tab()
        vorschau_ansicht.beenden(t)
        self._datensatz_anzeigen()

    def menue_serienQuelleKlappe(self):
        """Menü zur Datenquelle."""
        from PySide6.QtWidgets import QMenu
        m = MenueListe(self.w)
        m.eintrag("Datenquelle &öffnen…", lambda: (self.serienQuelle(), self.w.band.aktualisieren()))
        zu = m.eintrag("Datenquelle &schließen", lambda: (self.serienQuelleSchliessen(), self.w.band.aktualisieren()))
        m.aboutToShow.connect(lambda: zu.setEnabled(self._hat_quelle()))
        return m

    def serienEmpfaenger(self, k=None):
        """Bedienaktion »serien Empfaenger«."""
        s = self._serie()
        if not self._hat_quelle():
            return
        d = EmpfaengerDialog(self.w, s["spalten"], s["saetze"], s["aktiv"])
        if d.exec():
            s["aktiv"] = d.ergebnis()
            s["nr"] = 0
            self._vorschau_auffrischen()

    # ---- Felder -------------------------------------------------------------------------------------------------
    def serienFeld(self, k=None):
        """Bedienaktion »serien Feld«."""
        e = self.ed
        if not e:
            return
        s = self._serie()
        d = FeldDialog(self.w, s["spalten"] if s else [])
        d.einfuegen.connect(lambda name: sendungen.seriendruckfeld_einfuegen(e.kennung, name))
        d.exec()
        self._vorschau_auffrischen()

    def serienNaechster(self, k=None):
        """Bedienaktion »serien Naechster«."""
        if self.ed:
            sendungen.naechster_datensatz_einfuegen(self.ed.kennung)
            self._vorschau_auffrischen()

    def serienHervorheben(self, k=None):
        """Seriendruckfelder hervorheben: der farbige Hintergrund der Felder an oder aus (nur Anzeige, ändert den Text nicht)."""
        s = self._serie()
        if not s or not self.ed:
            return
        s["hervorheben"] = not s["hervorheben"]
        sendungen.seriendruckfelder_hervorheben(self.ed.kennung, s["hervorheben"])

    def serienZuordnen(self, k=None):
        """Bedienaktion »serien Zuordnen«."""
        s = self._serie()
        if not self._hat_quelle() or not self.ed:
            return
        felder = list(sendungen.zuordenbare_seriendruckfelder(self.ed.kennung))
        d = ZuordnenDialog(self.w, felder, s["spalten"], s["zuordnung"])
        if d.exec():
            s["zuordnung"] = d.ergebnis()
            self._vorschau_auffrischen()

    # ---- Vorschau ------------------------------------------------------------------------------------------------
    def _briefe(self) -> list[list[dict]]:
        """Gruppen der Serienbriefe für die gewählten Datensätze."""
        return _bearbeiten.serienbrief_gruppen(self.ed.kennung, self._gewaehlte()) if self.ed else []

    def _vorschau_auffrischen(self) -> None:
        """Seriendruckvorschau neu aufbauen."""
        t = self.w.current_tab()
        if t is not None and vorschau_ansicht.aktiv(t, "serien"):
            briefe = self._briefe()
            s = self._serie()
            if not briefe:
                vorschau_ansicht.beenden(t)
            else:
                s["nr"] = max(0, min(s["nr"], len(briefe) - 1))
                vorschau_ansicht.zeigen(t, AN.vorschau_brief(t.editor.kennung, briefe[s["nr"]]))
        self._datensatz_anzeigen()

    def serienVorschau(self, k=None):
        """Seriendruck-Vorschau an/aus: zeigt den Brief des gewählten Datensatzes; die Vorlage bleibt unverändert."""
        t = self.w.current_tab()
        if t is None:
            return
        if vorschau_ansicht.aktiv(t, "serien"):
            vorschau_ansicht.beenden(t)
            self._datensatz_anzeigen()
            return
        if not self._briefe():
            self.w.statusBar().showMessage("Keine Empfänger: Datenquelle öffnen und Empfänger anhaken.", 5000)
            return
        vorschau_ansicht.zeigen(t, AN.vorschau_kopie(t.editor.kennung))
        self._vorschau_auffrischen()

    def _gehe_satz(self, wohin) -> None:
        """Zu einem anderen Datensatz wechseln."""
        s = self._serie()
        n = len(self._briefe())
        if not s or not n:
            return
        s["nr"] = max(0, min(n - 1, wohin(s["nr"], n)))
        t = self.w.current_tab()
        if not vorschau_ansicht.aktiv(t, "serien"):
            self.serienVorschau()
        else:
            self._vorschau_auffrischen()

    def serienErster(self, k=None):
        """Bedienaktion »serien Erster«."""
        self._gehe_satz(lambda _i, _n: 0)
    def serienVorheriger(self, k=None):
        """Bedienaktion »serien Vorheriger«."""
        self._gehe_satz(lambda i, _n: i - 1)
    def serienNaechsterSatz(self, k=None):
        """Bedienaktion »serien Naechster Satz«."""
        self._gehe_satz(lambda i, _n: i + 1)
    def serienLetzter(self, k=None):
        """Bedienaktion »serien Letzter«."""
        self._gehe_satz(lambda _i, n: n - 1)

    def feld_datensatz(self):
        """Das Feld zwischen „Vorheriger“ und „Nächster Datensatz“: Nummer des gezeigten Datensatzes (Eingabe springt dorthin)."""
        from PySide6.QtCore import Qt
        from PySide6.QtGui import QIntValidator
        f = zeilenfeld("zahl"); f.setAlignment(Qt.AlignCenter)
        f.setAccessibleName("Datensatz"); f.setToolTip("Datensatz"); f.setValidator(QIntValidator(1, 999999, f))
        f.returnPressed.connect(lambda: f.text() and self._gehe_satz(lambda _i, _n: int(f.text()) - 1))
        return f

    def _datensatz_anzeigen(self) -> None:
        """Nummer des Datensatzes im Feld anzeigen."""
        f = getattr(self.w.band, "felder", {}).get("datensatz")
        if f is None:
            return
        s = self._serie()
        t = self.w.current_tab()
        an = bool(s and s["saetze"]) and t is not None and vorschau_ansicht.aktiv(t, "serien")
        f.setEnabled(an)
        f.setText(str(s["nr"] + 1) if an else "")

    # ---- Fertigstellen -------------------------------------------------------------------------------------------
    def serienNeuesDokument(self, k=None):
        """In neuem Dokument zusammenführen: alle Briefe hintereinander, je Brief eine neue Seite."""
        e = self.ed
        if not e or not self._hat_quelle():
            return None
        saetze = self._gewaehlte()
        titel = self.w.current_tab().title
        ziel, n = _bearbeiten.serienbrief_erzeugen(e.kennung, saetze)
        t = self._ergebnis_blatt(titel + " — Seriendruck", ziel)
        self.w.statusBar().showMessage(f"{n} Briefe in einem neuen Dokument (die Vorlage bleibt unverändert).", 6000)
        return t

    def serienEinzeln(self, k=None):
        """In anderem neuen Dokument zusammenführen: jeder Brief als eigene DOCX-Datei in einem Ordner."""
        e = self.ed
        if not e or not self._hat_quelle():
            return
        ordner = ordner_waehlen(self.w, "Ordner für die einzelnen Briefe", os.path.dirname(self._serie()["pfad"]) or os.path.expanduser("~"))
        if not ordner:
            return
        name = os.path.splitext(self.w.current_tab().title)[0] or "Brief"
        anzahl = _bearbeiten.serienbriefe_speichern(e.kennung, ordner, name, self._gewaehlte(), dict(self.w.current_tab().meta))
        self.w.statusBar().showMessage(f"{anzahl} Briefe gespeichert in „{ordner}“.", 6000)

    def serienDrucker(self, k=None):
        """An Drucker zusammenführen: die Briefe in ein neues Dokument und gleich das Druckfenster."""
        if self.serienNeuesDokument() is not None:
            self.drucken()
