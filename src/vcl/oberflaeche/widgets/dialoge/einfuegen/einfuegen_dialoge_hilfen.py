"""Einfuegen dialoge hilfen: aus ``vcl.oberflaeche.widgets.dialoge.einfuegen.einfuegen_dialoge`` herausgelöst."""
from __future__ import annotations
from vcl.oberflaeche.widgets.bausteine.farben import eigenschaft
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QLabel, QSizePolicy
from vcl.oberflaeche.widgets.menues.auswahl import FarbFeld
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter
from vcl.oberflaeche.widgets.bausteine.abstaende import HOEHE_VORSCHAU_KLEIN
from vcl.oberflaeche.widgets.bausteine.rahmen import knopfzeile
from vcl.oberflaeche.widgets.menues.objektmenues import zeichne_miniatur


def _ok(dlg):
    """Knopfzeile eines Dialogs."""
    return knopfzeile(dlg)


_Farbknopf = FarbFeld


class _Vorschau(QLabel):
    """Vorschaubild, das sich der Breite anpasst (in der Seitenleiste kleiner, nie breiter als 460 px)."""

    def __init__(self):
        """Baut _Vorschau auf."""
        super().__init__()
        self._bild = None
        self.setMinimumHeight(HOEHE_VORSCHAU_KLEIN); self.setAlignment(Qt.AlignCenter)
        self.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
        eigenschaft(self, rolle="vorschaublatt")

    def setze(self, img) -> None:
        """Vorschaubild setzen."""
        self._bild = img
        self._neu()

    def _neu(self) -> None:
        """Bild passend skalieren."""
        if self._bild is None:
            return
        pm = QPixmap.fromImage(self._bild)
        b = min(460, max(40, self.width() - 8))
        if pm.width() > b:
            pm = pm.scaledToWidth(b, Qt.SmoothTransformation)
        self.setPixmap(pm)

    def resizeEvent(self, ev) -> None:
        """Passt den Inhalt an die neue Größe an."""
        super().resizeEvent(ev)
        self._neu()


class VorschauMixin:
    """Ergänzt einen Dialog um eine Bildvorschau."""
    def _vorschau_bauen(self, layout):
        """Vorschaufläche anlegen."""
        self.vorschau = _Vorschau()
        layout.addWidget(self.vorschau) if not isinstance(layout, FormularGitter) else layout.breit(self.vorschau)

    def _zeige(self, img):
        """Bild in der Vorschau zeigen."""
        self.vorschau.setze(img)


def _layout_bildchen(p, r, name: str) -> None:
    """Graue Miniatur eines SmartArt-Layouts (selbst gezeichnet, ``vcl/oberflaeche/widgets/menues/dropdown/objektmenues/smartart_menues.py``)."""
    zeichne_miniatur(p, r.adjusted(3, 3, -3, -3), name, True)


class VorschauMixin:
    """Ergänzt einen Dialog um eine Bildvorschau."""
    def _vorschau_bauen(self, layout):
        """Vorschaufläche anlegen."""
        self.vorschau = _Vorschau()
        layout.addWidget(self.vorschau) if not isinstance(layout, FormularGitter) else layout.breit(self.vorschau)

    def _zeige(self, img):
        """Bild in der Vorschau zeigen."""
        self.vorschau.setze(img)
