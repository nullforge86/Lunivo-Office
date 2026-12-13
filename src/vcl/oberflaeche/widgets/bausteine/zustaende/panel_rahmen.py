"""Rahmen eines Feldes in einer Seitenleiste: Titel, davor/dahinter Knöpfe, ein Menü (⋯ oder ⚙) und ✕ zum Schließen; darunter der Inhalt.

Dieselbe Hülle für alle Felder links (Suchen und ersetzen, Kommentare, Überschriften …): gleiche Kopfzeile, gleiche Abstände, gleiche Bedienung."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.farben import eigenschaft, schriftfarbe, Farbe

from vcl.oberflaeche.widgets.bausteine.zustaende.rollen import reihe as _reihe, spalte as _spalte

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QFrame, QLabel, QMenu, QToolButton, QWidget
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.bausteine.schrift import trennlinie
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_ENG, ABSTAND_MITTEL, ICON_NORMAL, RAND_KEIN, RAND_PANEL_INHALT, RAND_PANEL_KOPF
from vcl.oberflaeche.widgets.bausteine.interaktion import DropdownKnopf
from vcl.oberflaeche.widgets.bausteine.zustaende.karten_raster import kurze_gruppen_ins_raster
from vcl.oberflaeche.widgets.bausteine.zustaende.anheft_nadel import anheft_nadel
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t


PANEL_KOPF_RAND = RAND_PANEL_KOPF         # Rand der Kopfzeile eines Seitenleistenfensters (links, oben, rechts, unten), aus mass
PANEL_INHALT_RAND = RAND_PANEL_INHALT     # Rand des Inhalts darunter, aus mass
PANEL_KOPF_ABSTAND = ABSTAND_ENG          # Abstand zwischen Titel und Knöpfen der Kopfzeile, aus mass


def panel_kopf(*teile: QWidget, dehnen: QWidget | None = None) -> QWidget:
    """Die Kopfzeile aller Seitenleistenfenster samt Trennlinie darunter: ``teile`` von links nach rechts.
    ``dehnen`` nimmt den freien Platz; ohne Angabe jedes QLabel. Benutzt von ``PanelRahmen``, ``zusatz_kopf`` (Zusatzfenster, Formatierung)."""
    ganz = QWidget(); gv = _spalte("kein", ganz)
    kopf = QWidget(); h = _reihe("panel_kopf", kopf)
    nadel = anheft_nadel(_knopf)
    teile = (*teile[:-1], nadel, teile[-1]) if len(teile) > 1 else (*teile, nadel)        # die Nadel steht vor dem letzten Knopf (✕)
    for t in teile:
        h.addWidget(t, 1 if (t is dehnen if dehnen is not None else isinstance(t, QLabel)) else 0)
    gv.addWidget(kopf)
    gv.addWidget(trennlinie())
    return ganz


def _knopf(symbol: str, tipp: str) -> DropdownKnopf:
    """Knopf der Kopfzeile."""
    b = DropdownKnopf()
    if symbole.hat(symbol): b.setIcon(symbole.symbolbild(symbol, ICON_NORMAL))
    else: b.setText(symbol); eigenschaft(b, rolle="textknopf")          # kein Symbol dieses Namens: der Text selbst (z. B. „?“)
    b.setToolTip(tipp); b.setAccessibleName(tipp); b.setAutoRaise(True); b.setCursor(Qt.PointingHandCursor)
    b.groesse_rolle("panel", "kopf")
    return b


class PanelRahmen(QWidget):
    """Rahmen eines Panels mit Kopfzeile."""
    schliessen = Signal()

    def __init__(self, titel: str, menue_zeichen: str = "", menue: QMenu | None = None, knoepfe: tuple = (),
                 schliessbar: bool = True, titel_teile: tuple = (), kopf: QWidget | None = None):
        """``knoepfe``: Folge von (Lucide-Name oder Text, Tooltip, Funktion) — stehen vor dem Menü.
        ``schliessbar=False`` blendet ✕ aus. ``titel_teile``: ((Text, Farbtoken oder Farbe oder None), …) für einen mehrfarbigen Titel.
        ``kopf``: steht statt des Titels in der Kopfzeile (zum Beispiel eine Reiterzeile)."""
        super().__init__()
        v = _spalte("kein", self)
        self.titel = QLabel(titel); f = self.titel.font(); f.setBold(True); f.setPointSizeF(f.pointSizeF() + 1); self.titel.setFont(f)
        if titel_teile:
            self.titel = QWidget(); t = _reihe("kein", self.titel)
            for teil, farbe in titel_teile:
                lb = QLabel(teil); lb.setFont(f)
                if farbe == "AKZENT": lb.setProperty("akzentSchrift", True)                       # Akzentfarbe nur aus dem Thema (vcl/oberflaeche/widgets/bausteine/rahmen/thema.py)
                elif farbe: schriftfarbe(lb, getattr(Farbe, farbe, farbe))          # Farbe erst jetzt lesen (Thema gilt)
                t.addWidget(lb)
            t.addStretch(1)
        if kopf is not None:
            self.titel = kopf
        teile = [self.titel]
        self.knoepfe = []
        for zeichen, tipp, fn in knoepfe:
            b = _knopf(zeichen, tipp); b.clicked.connect(lambda _=False, fn=fn: fn()); teile.append(b); self.knoepfe.append(b)
        kopf = lade("seitenleiste")["kopf"]
        self.menue_knopf = None
        if menue is not None:
            self.menue_knopf = _knopf(menue_zeichen or kopf["menue"]["symbol"], _t(kopf["menue"]["text"]))
            self.menue_knopf.menue_setzen(menue, geteilt=False)
            teile.append(self.menue_knopf)
        zu = _knopf(kopf["schliessen"]["symbol"], _t(kopf["schliessen"]["text"])); zu.clicked.connect(self.schliessen.emit)
        teile.append(zu); zu.setVisible(schliessbar)
        v.addWidget(panel_kopf(*teile, dehnen=self.titel))
        self.inhalt = _spalte("panel_inhalt")
        v.addLayout(self.inhalt, 1)

    def showEvent(self, e) -> None:
        """Beim ersten Anzeigen: aufeinanderfolgende kurze Ankreuzfelder, Optionen und Knöpfe einer Gitterspalte kommen ins ``KartenRaster``."""
        if not getattr(self, "_raster_geordnet", False):
            self._raster_geordnet = True
            kurze_gruppen_ins_raster(self)
        super().showEvent(e)


def rollflaeche(inhalt: QWidget | None = None, *, immer: bool = False):
    """Der Rollbereich in Seitenleisten-Panels: ohne Rahmen, nie seitlich rollend, Rollbalken nach Bedarf — mit ``immer=True`` steht er immer
    (die Werkbank: alle Seiten haben dann gleich breite Karten). EINE Stelle für alle Rollbereiche der Panels."""
    from PySide6.QtWidgets import QScrollArea
    sa = QScrollArea()
    sa.setWidgetResizable(True)
    sa.setFrameShape(QFrame.NoFrame)
    sa.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
    if immer:
        sa.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
    if inhalt is not None:
        sa.setWidget(inhalt)
    return sa
