"""Popup-Lage: das eine Öffnungsverhalten für alle aufklappenden Fenster (Menüs, Klapplisten, Popup-Fenster).

Die Basisklasse ``PopupVerhalten`` (geerbt von ``MenueListe`` und damit von allen Menüs, Galerien und Paletten, sowie von den Popup-Widgets) rückt jedes aufklappende Fenster nach den Regeln in ``popup_klemmen`` in den Bereich seines Ankers (Seitenleiste oder Programmfenster) und in den Bildschirm, jeweils mit Randabstand.
Einzelne Stellen müssen nichts tun. Passt ein Popup nicht ins Programmfenster (kleiner Dialog), gilt der Bildschirm als Grenze.
Unter Wayland kann die Plattform das Verschieben von Popups ignorieren.
"""
from __future__ import annotations

from PySide6.QtCore import QPoint, QRect, QSize, QTimer, Qt
from PySide6.QtGui import QGuiApplication
from PySide6.QtWidgets import QApplication, QMenu, QWidget, QWidgetAction

from vcl.oberflaeche.widgets.bausteine.abstaende import DROPDOWN_BREITE_MIN, GROESSE_OBJEKTKLAPPE, POPUP_RAND


GRENZE = "popupGrenze"      # Eigenschaft eines Widgets: „Popups, die von hier aus aufklappen, bleiben innerhalb von mir“ (z. B. die Seitenleiste)


def popup_bereich(anker: QWidget | None, schirm_geometrie: QRect) -> QRect:
    """Der Bereich, in dem ein von ``anker`` aufklappendes Fenster liegen darf: nächste Grenze oberhalb des Ankers (Eigenschaft
    ``popupGrenze``, sonst das Programmfenster) ∩ Bildschirm, innen verkleinert um ``POPUP_RAND``."""
    grenze = anker
    while grenze is not None and not grenze.property(GRENZE):
        grenze = grenze.parentWidget()
    if grenze is None and anker is not None:
        grenze = anker.window()
    bereich = schirm_geometrie
    if grenze is not None and grenze.isVisible():
        fr = QRect(grenze.mapToGlobal(QPoint(0, 0)), grenze.size())
        if fr.intersects(schirm_geometrie):
            bereich = fr.intersected(schirm_geometrie)
    return bereich.adjusted(POPUP_RAND, POPUP_RAND, -POPUP_RAND, -POPUP_RAND)


def menue_lage(p: QPoint, groesse: QSize) -> QRect:
    """Wo ein Kontextmenü der Größe ``groesse`` am Punkt ``p`` aufklappt (Bildschirm mit ``POPUP_RAND`` Abstand): rechts unter dem Punkt; passt
    es dort nicht, links davon bzw. darüber; passt es weder unter noch über den Punkt, endet es am unteren Bildschirmrand. Qt legt es sonst an
    den oberen Rand, über Band und Klickstelle. Die Minileiste richtet sich nach derselben Lage."""
    schirm = QGuiApplication.screenAt(p) or QGuiApplication.primaryScreen()
    bs = (schirm.availableGeometry() if schirm else QRect(p, groesse)).adjusted(POPUP_RAND, POPUP_RAND, -POPUP_RAND, -POPUP_RAND)
    w, h = groesse.width(), groesse.height()
    x = p.x() if p.x() + w - 1 <= bs.right() else p.x() - w
    if p.y() + h - 1 <= bs.bottom():
        y = p.y()
    elif p.y() - h >= bs.top():
        y = p.y() - h
    else:
        y = bs.bottom() - h + 1
    return QRect(max(bs.left(), min(x, bs.right() - w + 1)), max(bs.top(), y), w, h)


def ecken_runden(pop: QWidget) -> None:
    """Runde, geglättete Ecken für ein aufklappendes Fenster: Es ist außerhalb der Fläche durchsichtig, die das Stylesheet mit dem Radius der
    Menüs zeichnet (``QMenu``/``QFrame[dropdownFenster]``/``QComboBox QAbstractItemView`` in ``thema.py``). Muss vor dem ersten Zeigen laufen;
    eine Maske gäbe treppige Ecken."""
    pop.setWindowFlags(pop.windowFlags() | Qt.WindowType.FramelessWindowHint | Qt.WindowType.NoDropShadowWindowHint)
    pop.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)


def popup_klemmen(pop: QWidget, anker: QWidget | None = None) -> bool:
    """Die Öffnungsregeln für jedes aufklappende Fenster. True, wenn es verschoben wurde.
    1. Es liegt ganz im Bereich des Ankers (Seitenleiste oder Fenster) und hat ``POPUP_RAND`` Abstand zu dessen Rand.
    2. Es ist nie breiter als dieser Bereich; passt es dort nicht hinein, gilt der Bildschirm (mit Abstand) als Bereich.
    3. Senkrecht gilt immer der Bildschirm (mit Abstand)."""
    mitte = pop.frameGeometry().center()
    schirm = QGuiApplication.screenAt(mitte) or pop.screen() or QGuiApplication.primaryScreen()
    bs = (schirm.availableGeometry() if schirm else QRect(0, 0, 100000, 100000)).adjusted(POPUP_RAND, POPUP_RAND, -POPUP_RAND, -POPUP_RAND)
    if anker is None:
        anker = pop.parentWidget() or QApplication.activeWindow()
    bereich = popup_bereich(anker, bs.adjusted(-POPUP_RAND, -POPUP_RAND, POPUP_RAND, POPUP_RAND))
    eltern = pop.parentWidget()
    if isinstance(pop, QMenu) and isinstance(eltern, QMenu) and eltern.isVisible():
        return _neben_menue(pop, eltern, bs)
    g = pop.frameGeometry()
    if g.width() > bs.width():
        pop.setMaximumWidth(bs.width()); g = pop.frameGeometry()
    if g.height() > bs.height():                                                     # höher als der Bildschirm: kürzen (die Liste rollt dann)
        pop.resize(pop.width(), pop.height() - (g.height() - bs.height())); g = pop.frameGeometry()
    region = bereich if g.width() <= bereich.width() else bs
    x = max(region.left(), min(g.left(), region.right() - g.width() + 1))
    y = max(bs.top(), min(g.top(), bs.bottom() - g.height() + 1))
    if (x, y) == (g.left(), g.top()):
        return False
    pop.move(pop.x() + x - g.left(), pop.y() + y - g.top())
    return True


def _neben_menue(pop: QWidget, eltern: QWidget, bs: QRect) -> bool:
    """Ein Untermenü steht neben seinem Menü, nie darauf: rechts davon, ist dort kein Platz, links. Es darf dafür über die Seitenleiste
    hinausragen; Grenze ist der Bildschirm."""
    g, e = pop.frameGeometry(), eltern.frameGeometry()
    x = e.right() + 1 if e.right() + g.width() <= bs.right() else max(bs.left(), e.left() - g.width())
    y = max(bs.top(), min(g.top(), bs.bottom() - g.height() + 1))
    if (x, y) == (g.left(), g.top()):
        return False
    pop.move(pop.x() + x - g.left(), pop.y() + y - g.top())
    return True


class PopupVerhalten:
    """Basis aller aufklappenden Fenster (Menüs, Galerien, Popup-Widgets): Wer von ihr erbt, öffnet sich nach denselben Regeln.
    Reihenfolge der Basisklassen: ``class MeinMenue(PopupVerhalten, QMenu)``. Die Regeln selbst stehen in ``popup_klemmen``,
    die Maße in ``mass.py`` (``POPUP_RAND``, ``DROPDOWN_BREITE_MIN``)."""

    _popup_anker: QWidget | None = None
    _einheit: QSize | None = None
    _wunsch: QPoint | None = None

    def popup(self, pos: QPoint, *rest) -> None:
        """Wie ``QMenu.popup``. Eine Klappe mit Einheitsmaß öffnet aber immer an ``pos`` und rückt nur so weit hoch, wie der Bildschirm
        verlangt: Qt klappt ein Menü, das unten nicht passt, sonst ganz über den Punkt (bis an den oberen Bildschirmrand)."""
        self._wunsch = QPoint(pos) if self._einheit is not None else None
        super().popup(pos, *rest)

    def einheitsmass(self) -> QSize:
        """Klappe der Schnellleiste neben einem Objekt im Dokument: das Fenster hat immer das Einheitsmaß ``GROESSE_OBJEKTKLAPPE``, gleich welcher
        Inhalt. Bei einem Menü füllt seine eingebaute Tafel (die erste Widget-Zeile) den Platz neben den übrigen Zeilen genau aus.
        Klappen mit eigenem Inhalt richten ihn vorher danach (``einheit_innen``). → Innenmaß der Tafel"""
        soll = QSize(*GROESSE_OBJEKTKLAPPE)
        innen = self.einheit_innen()
        tafel = next((a for a in self.actions() if isinstance(a, QWidgetAction) and a.defaultWidget() is not None), None) \
            if isinstance(self, QMenu) else None
        if tafel is not None:
            tafel.defaultWidget().setFixedSize(innen)
        self.setFixedSize(soll)
        self._einheit = innen
        return innen

    def einheit_innen(self) -> QSize:
        """Platz der Tafel im Einheitsmaß: ``GROESSE_OBJEKTKLAPPE`` ohne Rahmen und Ränder des Fensters und ohne seine übrigen Zeilen."""
        if self._einheit is not None:
            return self._einheit
        soll = QSize(*GROESSE_OBJEKTKLAPPE)
        if not isinstance(self, QMenu):
            return soll
        tafel = next((a for a in self.actions() if isinstance(a, QWidgetAction) and a.defaultWidget() is not None), None)
        if tafel is None:
            return soll
        tafel.setVisible(False); tafel.setVisible(True)                              # das Menü misst seine Zeilen neu
        return soll - (self.sizeHint() - tafel.defaultWidget().sizeHint())

    def popup_anker(self, anker: QWidget | None) -> None:
        """Das Fenster klappt unter ``anker`` auf, links bündig mit ihm – statt am Knopf, der es öffnet. Für Galerien: der Pfeil sitzt am
        rechten Ende, die ganze Auswahl gehört aber unter die Galerie. ``None`` stellt das gewöhnliche Verhalten wieder her."""
        self._popup_anker = anker

    def _an_anker(self) -> None:
        """Popup an seinem Anker ausrichten."""
        anker = self._popup_anker
        if anker is not None and anker.isVisible():
            self.move(anker.mapToGlobal(QPoint(0, anker.height())))
        elif self._wunsch is not None:
            self.move(self._wunsch)

    def __init__(self, *args, **kwargs) -> None:
        """Wie das Qt-Fenster, dazu runde Ecken (alle Menüs, Galerien und Paletten)."""
        super().__init__(*args, **kwargs)
        ecken_runden(self)

    def showEvent(self, ev) -> None:
        """Bereitet den Inhalt beim Anzeigen vor."""
        self.setMinimumWidth(max(self.minimumWidth(), DROPDOWN_BREITE_MIN))        # alle gleich breit, nie schmaler als die Mindestbreite
        super().showEvent(ev)
        self._an_anker()
        popup_klemmen(self)
        QTimer.singleShot(0, lambda o=self: (o._an_anker(), popup_klemmen(o)) if o.isVisible() else None)     # nach dem endgültigen Platzieren durch Qt noch einmal
