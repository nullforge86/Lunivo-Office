"""Seitenvorschau: das Bild einer Seite, das die verfügbare Breite füllt (höchstens ``mass.BREITE_SEITENVORSCHAU``) und sein Seitenverhältnis behält.

Ohne Bild zeigt sie ein leeres Blatt im Verhältnis ``mass.SEITENVERHAELTNIS_BLATT``, auf Wunsch mit einem Hinweistext. Das Aussehen (Papier, Ecken)
kommt aus der Rolle ``seitenvorschau`` im Designsystem; die Höhe folgt aus der Breite (``heightForWidth``), das Layout bestimmt die Breite."""
from __future__ import annotations

from PySide6.QtCore import QRect, QSize, Qt
from PySide6.QtGui import QImage, QPainter, QPixmap
from PySide6.QtWidgets import QLabel, QSizePolicy, QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import BREITE_SEITENVORSCHAU, SEITENVERHAELTNIS_BLATT
from vcl.oberflaeche.widgets.bausteine.farben import rolle


class Seitenvorschau(QLabel):
    """Bild einer Seite oder leeres Blatt; ``bild_setzen`` / ``hinweis_setzen`` wechseln den Inhalt."""

    def __init__(self, parent: QWidget | None = None):
        """Baut Seitenvorschau auf."""
        super().__init__(parent)
        self._bild = QPixmap()
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setAlignment(Qt.AlignCenter)
        self.setWordWrap(True)
        rolle(self, "seitenvorschau")
        politik = QSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)
        politik.setHeightForWidth(True)
        self.setSizePolicy(politik)
        self.setMaximumWidth(BREITE_SEITENVORSCHAU)

    def bild_setzen(self, bild: QImage) -> None:
        """Das Bild der Seite zeigen."""
        self._bild = QPixmap.fromImage(bild)
        self.setText("")
        self._hoehe_anpassen()

    def hinweis_setzen(self, text: str) -> None:
        """Leeres Blatt mit ``text`` zeigen."""
        self._bild = QPixmap()
        self.setText(text)
        self._hoehe_anpassen()

    def _verhaeltnis(self) -> tuple[int, int]:
        """(Höhe, Breite) des Bildes, ohne Bild die eines Blattes."""
        if self._bild.isNull():
            return SEITENVERHAELTNIS_BLATT
        return self._bild.height(), self._bild.width()

    def hasHeightForWidth(self) -> bool:
        """Die Höhe folgt aus der Breite."""
        return True

    def heightForWidth(self, breite: int) -> int:
        """Höhe bei ``breite`` im Seitenverhältnis. Das Raster fragt mit der Breite seiner Zelle; die Vorschau ist aber höchstens
        ``BREITE_SEITENVORSCHAU`` breit — gerechnet wird mit der Breite, die sie wirklich bekommt, sonst wäre das Blatt zu hoch."""
        hoehe, bild_breite = self._verhaeltnis()
        return round(min(breite, self.maximumWidth()) * hoehe / max(1, bild_breite))

    def sizeHint(self) -> QSize:
        """Größte Breite der Vorschau."""
        return QSize(BREITE_SEITENVORSCHAU, self.heightForWidth(BREITE_SEITENVORSCHAU))

    def minimumSizeHint(self) -> QSize:
        """Darf schmaler werden; die Höhe folgt."""
        return QSize(0, 0)

    def _hoehe_anpassen(self) -> None:
        """Höhe zur aktuellen Breite setzen (auch in Layouts ohne ``heightForWidth``)."""
        hoehe = self.heightForWidth(self.width() if self.width() > 0 else BREITE_SEITENVORSCHAU)
        if self.minimumHeight() != hoehe:
            self.setMinimumHeight(hoehe)
        self.updateGeometry()
        self.update()

    def resizeEvent(self, ereignis) -> None:
        """Höhe der neuen Breite anpassen."""
        super().resizeEvent(ereignis)
        self._hoehe_anpassen()

    def paintEvent(self, ereignis) -> None:
        """Papier und Text zeichnet das Thema, das Bild wird auf die Fläche eingepasst."""
        super().paintEvent(ereignis)
        if self._bild.isNull():
            return
        ziel = QSize(self._bild.size()).scaled(self.size(), Qt.KeepAspectRatio)
        maler = QPainter(self)
        maler.setRenderHint(QPainter.SmoothPixmapTransform)
        maler.drawPixmap(QRect((self.width() - ziel.width()) // 2, (self.height() - ziel.height()) // 2, ziel.width(), ziel.height()), self._bild)
        maler.end()
