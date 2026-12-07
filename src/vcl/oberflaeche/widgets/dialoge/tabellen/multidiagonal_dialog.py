"""Fenster „Multidiagonale Zellenformatvorlage“: ein Muster wählen, markierte Zellen auf Wunsch zusammenführen."""
from __future__ import annotations

from PySide6.QtCore import QRectF, QSize
from PySide6.QtGui import QColor, QIcon, QPainter, QPen, QPixmap
from PySide6.QtWidgets import QButtonGroup, QDialog

from vcl.oberflaeche.widgets.bausteine.abstaende import (BANDGRUPPE_KNOPF_ZUGABE, GROESSE_DIAGONALE_KACHEL, RAND_DIAGONALE_BILD, SPALTEN_DIAGONALEN,
    STIFT_BILDCHEN)
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.bausteine.interaktion import haken_haken as haken, werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.rahmen import knopfzeile
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig, kachel_gitter, spalte


def _bild(linien) -> QIcon:
    """Vorschaubild eines Diagonalmusters."""
    pm = QPixmap(QSize(*GROESSE_DIAGONALE_KACHEL))
    pm.fill(QColor(Farbe.WEISS))
    p = QPainter(pm)
    p.setRenderHint(QPainter.Antialiasing)
    p.setPen(QPen(QColor(Farbe.SCHWARZ), STIFT_BILDCHEN))
    rand = RAND_DIAGONALE_BILD
    r = QRectF(rand, rand, GROESSE_DIAGONALE_KACHEL[0] - 2 * rand, GROESSE_DIAGONALE_KACHEL[1] - 2 * rand)
    p.drawRect(r)
    for (ax, ay), (ex, ey) in linien:
        p.drawLine(int(r.x() + ax * r.width()), int(r.y() + ay * r.height()), int(r.x() + ex * r.width()), int(r.y() + ey * r.height()))
    p.end()
    return QIcon(pm)


class MultidiagonaleDialog(PanelFaehig, QDialog):
    """``muster_liste``: Beschreibungen mit ``schluessel`` und ``linien``; ``mehrere``: ob mehrere Zellen markiert sind."""

    def __init__(self, parent, muster_liste, mehrere: bool):
        """Baut MultidiagonaleDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Multidiagonale Zellenformatvorlage")
        lay = spalte("fenster", self)
        self._gruppe = QButtonGroup(self)
        self._schluessel = [m.schluessel for m in muster_liste]
        w, h = GROESSE_DIAGONALE_KACHEL
        kacheln = []
        for nr, m in enumerate(muster_liste):
            k = werkzeugknopf("fest", symbolbild=_bild(m.linien), bildgroesse=QSize(w, h), groesse=(w + BANDGRUPPE_KNOPF_ZUGABE, h + BANDGRUPPE_KNOPF_ZUGABE),
                              name=f"Muster {nr + 1}", umschaltbar=True, an=nr == 0, hand=True, flach=False)
            self._gruppe.addButton(k, nr)
            kacheln.append(k)
        lay.addLayout(kachel_gitter(kacheln, SPALTEN_DIAGONALEN, oben_links=True))
        self._zusammen = haken("standard", "&Markierte Zellen zusammenführen", an=True, aktiv=mehrere)
        lay.addWidget(self._zusammen)
        lay.addWidget(knopfzeile(self, ok_text="Bestätigen"))

    def muster(self) -> str:
        """Gewähltes Muster."""
        return self._schluessel[max(0, self._gruppe.checkedId())]

    def zusammenfuehren(self) -> bool:
        """Wahr, wenn die Zellen verbunden werden sollen."""
        return self._zusammen.isEnabled() and self._zusammen.isChecked()
