"""Das Fenster „Vergrößern“ (Lupe in der Schnellleiste am Bild): das Bild in seiner Auflösung ansehen, mit Regler und Mausrad zoomen.

    BildZoomFenster(parent, bild).exec()     # nur ansehen, ändert nichts; Zoom 100 % = ein Bildpunkt je Bildschirmpunkt

Gebaut wie die anderen Seitenleistenfenster (``PanelFaehig``, ``FormularGitter``): bei 300 px Breite ragt nichts heraus; die Ansicht rollt in beide
Richtungen. Der Regler ist der Baustein ``SchiebeFeld``."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtWidgets import QDialog, QFrame, QLabel, QScrollArea, QSizePolicy

from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.zustaende import abschnittstitel
from vcl.oberflaeche.widgets.bausteine.felder import SchiebeFeld
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_NORMAL, HOEHE_LISTE_REITER, RAND_KEIN

ZOOM_MIN, ZOOM_MAX = 10, 400


class _Ansicht(QScrollArea):
    """Rollbereich, dessen Mausrad (mit oder ohne Strg) den Zoom ändert."""

    def __init__(self, bei_zoom):
        """Baut _Ansicht auf."""
        super().__init__()
        self._bei_zoom = bei_zoom
        self.setWidgetResizable(False); self.setAlignment(Qt.AlignCenter); self.setFrameShape(QFrame.StyledPanel)
        self.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Expanding); self.setMinimumWidth(0)
        self.bild = QLabel(); self.bild.setAlignment(Qt.AlignCenter); self.setWidget(self.bild)

    def wheelEvent(self, e) -> None:
        """Reagiert auf das Mausrad."""
        if e.angleDelta().y():
            self._bei_zoom(10 if e.angleDelta().y() > 0 else -10)
            e.accept()
            return
        super().wheelEvent(e)


class BildZoomFenster(PanelFaehig, QDialog):
    """Fenster zur vergrößerten Bildansicht."""
    def __init__(self, parent=None, bild: QImage | None = None, titel: str = "Vergrößern"):
        """Baut BildZoomFenster auf."""
        super().__init__(parent)
        self.setWindowTitle(titel)
        self._bild = bild if bild is not None and not bild.isNull() else QImage(1, 1, QImage.Format_ARGB32)
        v = _spalte("standard", self)
        v.addWidget(abschnittstitel("Vergrößerung"))
        self.zoom = SchiebeFeld(ZOOM_MIN, ZOOM_MAX, " %", 10, 0, 100)
        self.zoom.setAccessibleName("Vergrößerung")
        v.addWidget(self.zoom)
        self.ansicht = _Ansicht(lambda s: self.zoom.setValue(self.zoom.value() + s, melden=True))
        self.ansicht.setMinimumHeight(HOEHE_LISTE_REITER)
        v.addWidget(self.ansicht, 1)
        self.info = QLabel(f"Originalauflösung: {self._bild.width()} × {self._bild.height()} Bildpunkte"); self.info.setWordWrap(True)
        v.addWidget(self.info)
        fussleiste(self, v, nur_ok=True, ok_text="Schließen")
        self.zoom.valueChanged.connect(self.aktualisieren)
        self.aktualisieren()

    def aktualisieren(self, _w=None) -> None:
        """Das Bild im gewählten Maßstab zeigen."""
        f = self.zoom.value() / 100.0
        pm = QPixmap.fromImage(self._bild)
        if abs(f - 1.0) > 1e-6:
            pm = pm.scaled(QSize(max(1, round(pm.width() * f)), max(1, round(pm.height() * f))), Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.ansicht.bild.setPixmap(pm); self.ansicht.bild.resize(pm.size())
