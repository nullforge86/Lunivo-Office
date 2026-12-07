"""Das Fenster „Tabstopps“ als Baustein: Position, Ausrichtung und Füllzeichen festlegen, löschen, alle löschen.

    d = TabstoppDialog(parent, [(25.0, "links", ""), (80.0, "rechts", "punkt")], standard_mm=12.5)     # Millimeter, Ausrichtung, Füllzeichen
    if d.exec(): d.stopps(), d.standard_abstand()                                    # dieselbe Liste, sortiert; der Standardabstand der Tabstopps

Das Fenster setzt keine Tabstopps; der Aufrufer (Absatz-Fenster, Editor, Formatvorlage) übernimmt die Liste (``zu_block`` / ``aus_block``).
Die Füllzeichen zeichnet Lunivo selbst (``core/formatierung/absatz/tabfuell.py``).
"""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.interaktion import option_option as option

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QAbstractItemView, QButtonGroup, QDialog, QLabel, QListWidget

from vcl.oberflaeche.widgets.bausteine.farben import als_karte
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.felder import EinheitFeld, einheit
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_KLEIN, GROESSE_FENSTER_TABSTOPP, HOEHE_TABSTOPP_LISTE, PANEL_HOEHE_ABZUG, RAND_KEIN
from writer.anbindung import tabfuellung, tabstopps
from writer.werte import px_zu_mm as px_to_mm
from writer.anbindung import fuell as _fuell

ARTEN = (("links", "Links"), ("mitte", "Zentriert"), ("rechts", "Rechts"), ("dezimal", "Dezimal"))


TAB_ART_NAMEN = {0: "links", 1: "rechts", 2: "mitte", 3: "dezimal"}


def aus_absatz(af: dict, dokument) -> list[tuple[float, str, str]]:
    """Die Tabstopps eines wirksamen Absatzformats (Wörterbuch des Dokumentenmodells) als Liste aus Millimetern, Ausrichtung und Füllzeichen."""
    fuell = tabfuellung(af)
    return [(round(px_to_mm(pos), 1), TAB_ART_NAMEN.get(art, "links"), next((f for p, f in fuell.items() if abs(p - pos) < 0.05), ""))
            for pos, art, _z in tabstopps(af)]


def _text(mm: float, art: str, fuell: str = "") -> str:
    """Anzeigetext eines Tabstopps."""
    f, kurz = einheit()
    return f"{mm * f:.2f} {kurz}".replace(".", ",") + "  ·  " + dict(ARTEN)[art] + (f"  ·  {_fuell()[fuell][1]}{_fuell()[fuell][1]}{_fuell()[fuell][1]}" if fuell else "")


from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, abschnittstitel
class TabstoppDialog(PanelFaehig, QDialog):
    """Dialog für Tabstopps."""
    def __init__(self, parent=None, stopps=(), standard_mm: float | None = None):
        """``standard_mm``: Standardabstand der Tabstopps des Dokuments (``None``: das Feld bleibt weg)."""
        super().__init__(parent)
        self.setWindowTitle("Tabstopps")
        self.resize(*GROESSE_FENSTER_TABSTOPP)
        self._stopps: list[tuple[float, str, str]] = sorted(((round(m, 1), a, f) for m, a, f in stopps), key=lambda x: x[0])
        self._geloescht: list[float] = []
        v = _spalte("standard", self)
        kopf = FormularGitter(); kopf.setContentsMargins(*RAND_KEIN)
        self.pos = EinheitFeld(0.0, 0.0, 1000.0, ("Zeichen", "mm", "cm", "in", "pt"), leer_bei_null=True)
        self.standard = None
        felder = [("Tabstoppposition:", self.pos)]
        if standard_mm is not None:
            self.standard = EinheitFeld(standard_mm, 0.5, 200.0, ("Zeichen", "mm", "cm", "in", "pt"), "Zeichen")
            felder.append(("Standardtabstopps:", self.standard))
        kopf.reihe(*felder, gewichte=(3, 2))
        self.b_fest = knopf("standard", "Festlegen", aktion=self.festlegen)                 # ohne Symbol: mit Symbol passen die drei nicht in eine Zeile der Seitenleiste
        self.b_loesch = knopf("standard", "Löschen", aktion=self.loeschen)
        self.b_alle = knopf("standard", "Alle löschen", aktion=self.alle)
        kopf.nebeneinander(self.b_fest, self.b_loesch, self.b_alle, abstand=ABSTAND_KLEIN)
        self.liste, self.geloescht_liste = self._liste(), self._liste()
        self.liste.setAccessibleName("Tabstopps")
        self.geloescht_liste.setSelectionMode(QAbstractItemView.NoSelection); self.geloescht_liste.setFocusPolicy(Qt.NoFocus)
        listen = _reihe("inhalt")                                                           # eigene Rasterzeile: die Listen wachsen mit der Höhe des Fensters
        for titel, liste in (("Tabstopps:", self.liste), ("Zu löschende Tabstopps:", self.geloescht_liste)):
            beschriftung = QLabel(titel); beschriftung.setBuddy(liste)
            block = _spalte("eng"); block.addWidget(beschriftung); block.addWidget(liste, 1)
            listen.addLayout(block, 1)
        optionen = FormularGitter(); optionen.setContentsMargins(*RAND_KEIN)
        self.art = QButtonGroup(self)
        ausrichtung, fuellzeichen = _spalte("eng"), _spalte("eng")
        for gruppe in (ausrichtung, fuellzeichen):
            gruppe.setProperty("raster_nein", True)                                         # die Optionen bleiben dicht untereinander, die Seitenleiste verteilt sie nicht ins Raster
        for k in ("dezimal", "links", "mitte", "rechts"):
            ausrichtung.addWidget(option("standard", dict(ARTEN)[k], gruppe=self.art, nummer=[a for a, _n in ARTEN].index(k)))
        self.art.button(0).setChecked(True)
        self.fuell = QButtonGroup(self)
        self._fuell_schluessel = list(_fuell())
        for i, k in enumerate(self._fuell_schluessel):
            fuellzeichen.addWidget(option("standard", _fuell()[k][0], gruppe=self.fuell, nummer=i))
        self.fuell.button(0).setChecked(True)
        optionen.reihe((abschnittstitel("Ausrichtung"), ausrichtung), (abschnittstitel("Füllzeichen"), fuellzeichen))
        v.addLayout(kopf)
        v.addLayout(listen, 1)
        v.addLayout(optionen)
        fussleiste(self, v)
        self.liste.currentRowChanged.connect(self._zeile)
        self.pos.valueChanged.connect(self._knoepfe)
        self._fuellen()

    def passe_an(self, _breite: int, hoehe: int) -> None:
        """Die Seite nimmt die ganze Höhe der Seitenleiste; die beiden Listen füllen, was Felder, Knöpfe und Optionen übrig lassen."""
        self.setMinimumHeight(hoehe - PANEL_HOEHE_ABZUG)

    @staticmethod
    def _liste() -> QListWidget:
        """Eine der beiden Listen (Tabstopps, zu löschende Tabstopps): gleicher Rahmen, gleiche Höhe."""
        liste = als_karte(QListWidget(), "liste_eng")
        liste.setSizeAdjustPolicy(QAbstractItemView.AdjustToContents)                       # nur so breit wie ihr Inhalt: beide Listen passen nebeneinander in die Seitenleiste
        liste.setMinimumHeight(HOEHE_TABSTOPP_LISTE)                                        # Grundmaß; mehr Höhe bekommt die Liste, wenn das Fenster sie hat
        return liste

    def _fuellen(self) -> None:
        """Liste der Tabstopps füllen."""
        self.liste.clear()
        self.liste.addItems([_text(m, a, f) for m, a, f in self._stopps])
        f, kurz = einheit()
        self.geloescht_liste.clear()
        self.geloescht_liste.addItems([f"{m * f:.2f} {kurz}".replace(".", ",") for m in self._geloescht])
        self._knoepfe()

    def _knoepfe(self, *_) -> None:
        """Knöpfe freigeben."""
        self.b_fest.setEnabled(self.pos.value() > 0)
        self.b_loesch.setEnabled(self.liste.currentRow() >= 0)
        self.b_alle.setEnabled(bool(self._stopps))

    def _zeile(self, i: int) -> None:
        """Gewählten Tabstopp in die Felder laden."""
        if 0 <= i < len(self._stopps):
            m, a, f = self._stopps[i]
            self.pos.setValue(m)
            self.art.button([k for k, _n in ARTEN].index(a)).setChecked(True)
            self.fuell.button(self._fuell_schluessel.index(f)).setChecked(True)
        self._knoepfe()

    def festlegen(self) -> None:
        """Tabstopp setzen."""
        m = round(self.pos.value(), 1)
        if m <= 0:
            return
        self._geloescht = [g for g in self._geloescht if g != m]
        neu = (m, ARTEN[self.art.checkedId()][0], self._fuell_schluessel[self.fuell.checkedId()])
        self._stopps = sorted([s for s in self._stopps if s[0] != m] + [neu], key=lambda x: x[0])
        self._fuellen()

    def loeschen(self) -> None:
        """Gewählten Tabstopp löschen."""
        i = self.liste.currentRow()
        if 0 <= i < len(self._stopps):
            self._geloescht.append(self._stopps[i][0])
            del self._stopps[i]
            self._fuellen()

    def alle(self) -> None:
        """Alle Tabstopps löschen."""
        self._geloescht += [m for m, _a, _f in self._stopps]
        self._stopps = []
        self._fuellen()

    def stopps(self) -> list[tuple[float, str, str]]:
        """Aktuelle Tabstopps."""
        return list(self._stopps)

    def standard_abstand(self) -> float | None:
        """Der Standardabstand in Millimetern (``None``, wenn das Fenster ohne dieses Feld aufgerufen wurde)."""
        return self.standard.value() if self.standard is not None else None
