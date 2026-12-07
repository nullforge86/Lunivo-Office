"""Der Bereich „Formatvorlagen und Formatierung“ (Start ▸ Einstellungen) als Baustein — wie der Bereich der Vorlage in der rechten Seitenleiste:
oben die Vorlage des Absatzes an der Schreibmarke, „Neue Formatvorlage …“ und „Formatierung löschen“, darunter alle Vorlagen als Liste
(in ihrer eigenen Schrift), unten „Anzeigen“ und „Vorschau anzeigen“.

    d = FormatvorlagenBereich(parent, get_editor, anwenden, neu)     # anwenden(name), neu() öffnet „Neue Formatvorlage“
    ausfuehren(d)                                                    # bleibt offen, bis man „Schließen“ drückt

Ein Klick auf eine Vorlage wirkt sofort; der Bereich selbst formatiert nichts, er ruft ``anwenden``.
"""
from __future__ import annotations
from writer.funktionen import bearbeiten as _bearbeiten

from vcl.oberflaeche.widgets.bausteine.interaktion import haken_haken as haken
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte
from vcl.oberflaeche.widgets.bausteine.interaktion import DropdownTaste
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe

from typing import Callable

from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QColor, QFont, QPalette
from PySide6.QtWidgets import QCheckBox, QComboBox, QDialog, QLabel, QListWidget, QListWidgetItem, QPushButton, QStyledItemDelegate

from vcl.oberflaeche.widgets.bausteine.rahmen import knopfzeile
from vcl.oberflaeche.widgets.bausteine.zustaende import FlussLayout
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
from vcl.oberflaeche.widgets.bausteine.abstaende import (FAKTOR_SCHRIFT_VORLAGENKACHEL, SCHRIFT_VORLAGENKACHEL_MAX_PT, SCHRIFT_VORLAGENKACHEL_MIN_PT,
                                                SCHRIFT_VORLAGENKACHEL_VORGABE_PT)
from vcl.oberflaeche.widgets.bausteine.abstaende import HOEHE_LISTE_REITER
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
from writer.formatierungswerkzeuge.formatvorlagen import definition, namen as stile_namen, vorlage_formate_entfernen, vorlage_stellen
from writer.werkzeugleisten.reiter import STILE_KATALOG
from writer.funktionen.xml_struktur import schemadokument

ANZEIGEN = (("gueltig", "Gültige Formatvorlagen"), ("verwendet", "Verwendete Formatvorlagen"), ("alle", "Alle Formatvorlagen"))


def vorlagen_namen(art: str = "gueltig", ed=None) -> list[str]:
    """Die Namen für die Liste: gültige (Katalog und eigene), verwendete (im Dokument) oder alle."""
    alle = STILE_KATALOG + [n for n in stile_namen() if n not in STILE_KATALOG]
    if ed is not None:                      # Vorlagen, die nur das Dokument führt (angefügte Dokumentvorlage, geöffnete Datei)
        alle += sorted(n for n in schemadokument.absatzvorlagen_im_dokument(ed.kennung) if n not in alle and n != "Fließtext")
    if art != "verwendet" or ed is None:
        return alle
    da = set(_bearbeiten.dok_verwendete_vorlagen(ed.kennung))
    return [n for n in alle if n in da or (n == "Standard" and "Fließtext" in da)]


def vorlagen_schrift(name: str, vorschau: bool = True) -> QFont:
    """Die Schrift, in der eine Vorlage in Listen erscheint (Größe gedämpft, damit die Liste ruhig bleibt)."""
    f = QFont()
    if not vorschau:
        return f
    d = definition(name)
    if d.get("schrift"):
        f.setFamily(d["schrift"])
    f.setPointSizeF(min(SCHRIFT_VORLAGENKACHEL_MAX_PT, max(SCHRIFT_VORLAGENKACHEL_MIN_PT, float(d.get("groesse") or SCHRIFT_VORLAGENKACHEL_VORGABE_PT) * FAKTOR_SCHRIFT_VORLAGENKACHEL)))
    f.setBold(name.startswith("Überschrift") or name == "Titel" or bool(d.get("fett")))
    f.setItalic(name in ("Untertitel", "Zitat") or bool(d.get("kursiv")))
    return f


class _Absatzmarke(QStyledItemDelegate):
    """Zeile der Liste mit dem Zeichen ↵ rechts (Absatzvorlage), wie in der Vorlage; etwas Luft über und unter dem Namen."""

    def sizeHint(self, option, index):
        """Bevorzugte Größe."""
        s = super().sizeHint(option, index)
        return s.expandedTo(QSize(0, s.height() + 12))

    def paint(self, p, option, index):
        """Eintrag mit Absatzzeichen zeichnen."""
        super().paint(p, option, index)
        p.save(); p.setPen(option.palette.color(QPalette.Mid))
        p.drawText(option.rect.adjusted(0, 0, -8, 0), Qt.AlignRight | Qt.AlignVCenter, "↵")
        p.restore()


class FormatvorlagenBereich(PanelFaehig, QDialog):
    """Bereich der Formatvorlagen."""
    def __init__(self, parent=None, get_editor: Callable | None = None, anwenden: Callable[[str], None] | None = None,
                 neu: Callable[[], None] | None = None, aktualisieren: Callable[[str], None] | None = None,
                 aendern: Callable[[str], None] | None = None):
        """Baut FormatvorlagenBereich auf."""
        super().__init__(parent)
        self._aktualisieren, self._aendern = aktualisieren, aendern
        self.setWindowTitle("Formatvorlagen und Formatierung")
        self.get_editor = get_editor or (lambda: None)
        self._anwenden, self._neu = anwenden, neu
        v = _spalte("panel", self)
        self.aktuell = Auswahlfeld()
        kopf = _reihe("eng")
        kopf.addWidget(self.aktuell, 1)
        self.stil_taste = DropdownTaste("")
        self.stil_taste.setAccessibleName("Zur aktuellen Formatvorlage")
        self.stil_menue = MenueListe(self.stil_taste)
        self.stil_menue.aboutToShow.connect(self._stil_menue_fuellen)
        self.stil_taste.menue_setzen(self.stil_menue)
        kopf.addWidget(self.stil_taste)
        v.addLayout(kopf)
        z = FlussLayout(6)
        self.neu_knopf = knopf("standard", "Neue Formatvorlage …"); self.loeschen = knopf("standard", "Formatierung löschen")
        for k in (self.neu_knopf, self.loeschen):
            z.addWidget(k)
        v.addLayout(z)
        titel = QLabel("Formatierung auswählen"); titel.setProperty("akzentSchrift", True)
        v.addWidget(titel)
        self.liste = QListWidget(); self.liste.setMinimumHeight(HOEHE_LISTE_REITER); self.liste.setItemDelegate(_Absatzmarke(self.liste))
        v.addWidget(self.liste, 1)
        az = FormularGitter()
        self.anzeigen = Auswahlfeld()
        for k, t in ANZEIGEN:
            self.anzeigen.addItem(t, k)
        az.zeile("Anzeigen:", self.anzeigen); v.addLayout(az)
        self.vorschau = haken("standard", "Vorschau anzeigen", an=True); v.addWidget(self.vorschau)
        v.addWidget(knopfzeile(self, schliessen=True))
        self.liste.itemClicked.connect(lambda it: self.waehle(it.data(Qt.UserRole)))
        self.aktuell.activated.connect(lambda _i: self.waehle(self.aktuell.currentText()))
        self.anzeigen.currentIndexChanged.connect(lambda _i: self.fuellen())
        self.vorschau.toggled.connect(lambda _a: self.fuellen())
        self.neu_knopf.clicked.connect(self._neu_vorlage)
        self.loeschen.clicked.connect(self._formatierung_loeschen)
        self.fuellen()

    def _stil_jetzt(self) -> str:
        """Vorlage an der Schreibmarke."""
        ed = self.get_editor()
        n = ed.aktuelle_formatvorlage() if ed is not None else "Standard"
        return "Standard" if n in ("Fließtext", "") else n

    def fuellen(self) -> None:
        """Vorlagenliste füllen."""
        jetzt = self._stil_jetzt()
        namen = vorlagen_namen(self.anzeigen.currentData(), self.get_editor())
        self.liste.clear(); self.aktuell.clear()
        for n in namen:
            it = QListWidgetItem(n); it.setData(Qt.UserRole, n); it.setFont(vorlagen_schrift(n, self.vorschau.isChecked()))
            it.setToolTip(n)
            farbe = definition(n).get("farbe")
            if farbe and self.vorschau.isChecked():
                it.setForeground(QColor(farbe))
            self.liste.addItem(it)
            self.aktuell.addItem(n)
            if n == jetzt:
                self.liste.setCurrentItem(it)
        self.aktuell.setCurrentText(jetzt)

    def waehle(self, name: str) -> None:
        """Vorlage anwenden."""
        if name and self._anwenden is not None:
            self._anwenden(name)
        self.aktuell.setCurrentText(name)

    def _stil_menue_fuellen(self) -> None:
        """Menü der Vorlage füllen."""
        name = self._stil_jetzt()
        m = self.stil_menue
        m.clear()
        m.eintrag(f"„{name}“ entsprechend der Auswahl aktualisieren", lambda: self._mit_stil(self._aktualisieren, name),
                  aktiv=self._aktualisieren is not None)
        m.eintrag("Formatierung löschen", self._formatierung_loeschen)
        m.trenner()
        m.eintrag("Neue Formatvorlage …", self._neu_vorlage, aktiv=self._neu is not None)
        m.eintrag("Ändern …", lambda: self._mit_stil(self._aendern, name), aktiv=self._aendern is not None)
        m.trenner()
        ed = self.get_editor()
        stellen = vorlage_stellen(ed.kennung, name) if ed is not None else ()
        m.eintrag(f"Alles auswählen: {len(stellen)} Instanz(en)", lambda: self._instanzen_waehlen(stellen), aktiv=bool(stellen))
        m.eintrag(f"Formate von {len(stellen)} Instanz(en) entfernen", lambda: self._instanzen_entfernen(name), aktiv=bool(stellen))

    def _instanzen_waehlen(self, stellen: tuple) -> None:
        """Alle Absätze mit der Vorlage farbig hinterlegen; der erste wird markiert (wie „Text mit ähnlicher Formatierung auswählen“)."""
        ed = self.get_editor()
        ed.suchtreffer_setzen(list(stellen))
        ed.bereich_waehlen(*stellen[0])

    def _instanzen_entfernen(self, name: str) -> None:
        """Direkte Formate der Vorlage entfernen."""
        ed = self.get_editor()
        ed.ansicht._befehl(lambda: vorlage_formate_entfernen(ed.kennung, name) > 0)
        self.fuellen()

    def _mit_stil(self, tat: Callable[[str], None], name: str) -> None:
        """Aktion ausführen und Liste erneuern."""
        tat(name)
        self.fuellen()

    def _neu_vorlage(self) -> None:
        """Neue Vorlage anlegen."""
        if self._neu is not None:
            self._neu()
        self.fuellen()

    def _formatierung_loeschen(self) -> None:
        """Formatierung löschen."""
        ed = self.get_editor()
        if ed is not None:
            ed.formatierung_loeschen()
            if self._anwenden is not None:
                self._anwenden("Standard")
        self.fuellen()
