"""Zweispalter: links Navigation/Blatt/Liste, rechts Inhalt — der eine Baustein für alle zweispaltigen Seiten.

Breit (ab ``breit_ab`` Pixel) stehen beide Widgets nebeneinander, schmal (Seitenleiste) untereinander. Welches Widget schmal oben steht,
bestimmt ``oben``. Optionen, Datei öffnen/speichern, Hilfe, Druck und Datei-Ansicht bauen darauf auf, statt je ein eigenes
Layout mit eigener Breitenlogik zu führen. Das Layout ist eine ``RasterLinie`` (``QGridLayout``): breit belegen die beiden Widgets
Zellen ``(0, 0)``/``(0, 1)``, gestapelt ``(0, 0)``/``(1, 0)``.

Die ``Arbeitsflaeche`` setzt zwei Zweispalter zu „Navigation | Inhalt | Inspektor“ zusammen; ihre Breiten nennt ein Profil in ``rollen.FLAECHEN``."""
from __future__ import annotations

from PySide6.QtCore import QSize, Qt, Signal
from PySide6.QtWidgets import QSizePolicy, QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import RasterSpalte
from vcl.oberflaeche.widgets.bausteine.farben import rolle

from vcl.oberflaeche.widgets.bausteine.abstaende import BREITE_AB_ZWEISPALTER, RAND_KEIN
from .panel_rahmen import rollflaeche
from .rollen import FLAECHEN, reihe, spalte

_MAX = 16777215   # QWIDGETSIZE_MAX


class ZweiSpalter(QWidget):
    """``links``/``rechts``: beliebige Widgets. ``breit_ab``: Breite, ab der sie nebeneinander stehen (``0`` = immer nebeneinander,
    ohne Umbruch). ``links_breite``: feste Breite von ``links`` im breiten Zustand (schmal wieder frei), sonst gilt ``breit_stretch``.
    ``oben``: ``"links"`` oder ``"rechts"`` — das Widget, das gestapelt oben steht. ``gestapelt_stretch``: (oben, unten).
    ``angeordnet(breit)`` kommt bei jedem Wechsel des Zustands."""
    angeordnet = Signal(bool)

    def __init__(self, links: QWidget, rechts: QWidget, *, breit_ab: int = BREITE_AB_ZWEISPALTER, links_breite: int | None = None,
                 oben: str = "links", breit_stretch: tuple[int, int] | None = None, gestapelt_stretch: tuple[int, int] = (0, 1),
                 raender_breit: tuple = RAND_KEIN, raender_gestapelt: tuple = RAND_KEIN, abstand: int = 0, parent: QWidget | None = None):
        """Baut ZweiSpalter auf."""
        super().__init__(parent)
        if oben not in ("links", "rechts"):
            raise ValueError("oben: 'links' oder 'rechts'")
        self.links, self.rechts = links, rechts
        self.breit_ab, self.links_breite, self.oben = breit_ab, links_breite, oben
        self._breit_stretch = breit_stretch or ((0, 1) if links_breite else (1, 1))
        self._gestapelt_stretch = gestapelt_stretch
        self._raender = (raender_breit, raender_gestapelt)
        self._lay = RasterSpalte(self)
        self._lay.setSpacing(abstand)
        self.breit: bool | None = None
        self.anordnen(breit_ab <= 0)

    def anordnen(self, breit: bool) -> None:
        """Setzt Richtung, Reihenfolge, Ränder und Breite neu; bei gleichem Zustand geschieht nichts."""
        if breit == self.breit:
            return
        self.breit = breit
        h = self._lay
        h.removeWidget(self.links); h.removeWidget(self.rechts)
        if breit:
            h.waagerecht_stellen(); h.setContentsMargins(*self._raender[0])
            if self.links_breite:
                self.links.setFixedWidth(self.links_breite)
            h.addWidget(self.links, self._breit_stretch[0]); h.addWidget(self.rechts, self._breit_stretch[1])
        else:
            h.senkrecht_stellen(); h.setContentsMargins(*self._raender[1])
            if self.links_breite:
                self.links.setMinimumWidth(0); self.links.setMaximumWidth(_MAX)
            erst, dann = (self.links, self.rechts) if self.oben == "links" else (self.rechts, self.links)
            h.addWidget(erst, self._gestapelt_stretch[0]); h.addWidget(dann, self._gestapelt_stretch[1])
        self.angeordnet.emit(breit)

    def resizeEvent(self, e):
        """Passt den Inhalt an die neue Größe an."""
        super().resizeEvent(e)
        if self.breit_ab > 0:
            self.anordnen(self.width() >= self.breit_ab)


class _Leiste(QWidget):
    """Seitenfläche einer Arbeitsfläche: neben dem Inhalt in der bevorzugten Breite, bei wenig Platz bis zur Mindestbreite schmaler;
    unter dem Inhalt so breit wie der Platz. Reicht die Höhe nicht, rollt der Inhalt."""

    def __init__(self, breite: int, mindestens: int):
        """Baut _Leiste auf."""
        super().__init__()
        self._breite, self._mindestens = breite, mindestens
        self.setAttribute(Qt.WA_StyledBackground, True)
        rolle(self, "seitenflaeche")
        self._rolle = rollflaeche()
        spalte("kein", self).addWidget(self._rolle)
        self.daneben(True)

    def daneben(self, an: bool) -> None:
        """Neben dem Inhalt höchstens die bevorzugte Breite, darunter die volle Breite."""
        self.setSizePolicy(QSizePolicy.Maximum if an else QSizePolicy.Preferred, QSizePolicy.Preferred)

    def inhalt_setzen(self, inhalt: QWidget | None) -> None:
        """Bisherigen Inhalt entfernen und ``inhalt`` zeigen."""
        alt = self._rolle.takeWidget()
        if alt is not None:
            alt.hide()
            alt.deleteLater()
        if inhalt is not None:
            self._rolle.setWidget(inhalt)

    def sizeHint(self) -> QSize:
        """Bevorzugte Breite aus dem Profil."""
        return QSize(self._breite, super().sizeHint().height())

    def minimumSizeHint(self) -> QSize:
        """Mindestbreite aus dem Profil."""
        return QSize(self._mindestens, super().minimumSizeHint().height())


class Arbeitsflaeche(QWidget):
    """Navigation | Inhalt | Inspektor — der Baustein für Seiten, die links navigieren, in der Mitte zeigen und rechts Angaben zur Auswahl führen.

    Die Breiten nennt das Profil (``rollen.FLAECHEN``): Navigation und Inspektor stehen in ihrer bevorzugten Breite und geben bei wenig Platz
    bis zur Mindestbreite nach, den Rest bekommt der Inhalt. Ist für Inhalt und Inspektor weniger Platz als im Profil genannt, steht der
    Inspektor unter dem Inhalt (``ZweiSpalter``); dann teilen sich beide die Höhe. ``inspektor_setzen(widget)`` zeigt den Inspektor mit neuem
    Inhalt, ``inspektor_setzen(None)`` blendet ihn aus; die Anordnung übernimmt das Layout."""

    def __init__(self, navigation: QWidget, inhalt: QWidget, profil: str = "arbeitsflaeche", parent: QWidget | None = None):
        """Baut Arbeitsflaeche auf."""
        super().__init__(parent)
        (nav_breite, nav_min), (insp_breite, insp_min), daneben_ab = FLAECHEN[profil]
        self.navigation = _Leiste(nav_breite, nav_min)
        self.navigation.inhalt_setzen(navigation)
        mitte = QWidget()
        mitte.setAttribute(Qt.WA_StyledBackground, True)
        rolle(mitte, "inhaltsflaeche")
        spalte("kein", mitte).addWidget(inhalt)
        self.inspektor = _Leiste(insp_breite, insp_min)
        self.inspektor.hide()
        rechts = ZweiSpalter(mitte, self.inspektor, breit_ab=daneben_ab, breit_stretch=(1, 0), gestapelt_stretch=(1, 1))
        rechts.angeordnet.connect(self.inspektor.daneben)
        self.inspektor.daneben(bool(rechts.breit))
        aussen = reihe("kein", self)
        aussen.addWidget(self.navigation)
        aussen.addWidget(rechts, 1)

    def inspektor_setzen(self, inhalt: QWidget | None) -> None:
        """Inspektor mit ``inhalt`` zeigen; ``None`` blendet ihn aus."""
        self.inspektor.inhalt_setzen(inhalt)
        self.inspektor.setVisible(inhalt is not None)

    def inspektor_offen(self) -> bool:
        """Wahr, solange der Inspektor gezeigt wird."""
        return not self.inspektor.isHidden()
