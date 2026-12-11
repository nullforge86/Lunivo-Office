"""Auswahlfeld hilfen: aus ``vcl.oberflaeche.widgets.menues.dropdown.auswahlfeld`` herausgelöst."""
from __future__ import annotations
from PySide6.QtCore import QElapsedTimer, QEvent, QObject, QPoint, QRect
from PySide6.QtWidgets import QApplication, QComboBox, QWidget
from vcl.oberflaeche.widgets.bausteine.abstaende import DROPDOWN_MAX_ZEILEN, POPUP_RAND
from vcl.oberflaeche.widgets.menues.dropdown.popup_lage import ecken_runden, popup_bereich, popup_klemmen


MAX_ZEILEN = DROPDOWN_MAX_ZEILEN


def popup_begrenzen(combo: QComboBox, popup_min: int = 0) -> None:
    """Verbreitert das Popup-Fenster und hält es danach nach den gemeinsamen Öffnungsregeln (``popup_klemmen``) ganz im Bildschirm."""
    view = combo.view()
    pop = view.window() if view is not None else None

    if pop is None or pop is combo.window() or not pop.isVisible():
        return

    bs = (
        combo.screen().availableGeometry()
        if combo.screen()
        else QRect(0, 0, 10000, 10000)
    )
    bereich = popup_bereich(combo, bs)

    breite_inhalt = max(
        (
            view.fontMetrics().horizontalAdvance(combo.itemText(i))
            for i in range(combo.count())
        ),
        default=0,
    ) + 48

    gewuenschte_breite = max(
        pop.width(),
        combo.width(),
        popup_min,
        breite_inhalt,
    )
    breite = min(gewuenschte_breite, bereich.width())

    # Mindestbreite der Ansicht und des Fensters setzen, damit Qt die Liste
    # tatsächlich verbreitert. Keine Höhen- oder Positionsänderung.
    view.setMinimumWidth(breite)
    pop.setMinimumWidth(breite)
    pop.resize(breite, pop.height())
    _am_feld(combo, pop, bs.adjusted(POPUP_RAND, POPUP_RAND, -POPUP_RAND, -POPUP_RAND))
    popup_klemmen(pop, combo)                                                        # Qt legt lange Listen sonst über den Bildschirmrand


class _OhneFlaeche(QObject):
    """Das Fenster um die Klappliste zeichnet nichts: Qt legt sonst eine eckige Menüfläche um die runde Liste (Stil „Fusion“, nicht editierbare Felder)."""

    def eventFilter(self, o, e) -> bool:
        """Eigenes Zeichnen des Fensters schlucken; die Liste darin zeichnet sich selbst."""
        return e.type() == QEvent.Type.Paint


def klappliste_runden(combo: QComboBox) -> None:
    """Klappliste von ``combo`` mit runden, geglätteten Ecken wie die Menüs: Das Fenster um die Liste ist durchsichtig und zeichnet nichts, die
    Liste zeichnet ihre runde Fläche selbst (``QComboBox QAbstractItemView`` in ``thema.py``). Vor dem ersten Aufklappen aufrufen."""
    pop = combo.view().window()
    if pop is None or pop is combo.window():
        return
    ecken_runden(pop)
    pop.installEventFilter(_OhneFlaeche(pop))


def _am_feld(combo: QComboBox, pop: QWidget, bs: QRect) -> None:
    """Die Liste klappt unter dem Feld auf, nie darüber hinweg (manche Stile legen die gewählte Zeile auf das Feld). Ist unten weniger Platz
    als oben und reicht er nicht, klappt sie nach oben auf; passt sie nirgends ganz, wird sie gekürzt und rollt."""
    oben = combo.mapToGlobal(QPoint(0, 0))
    unten = oben.y() + combo.height()
    platz_unten, platz_oben = bs.bottom() - unten, oben.y() - bs.top()
    nach_unten = pop.height() <= platz_unten or platz_unten >= platz_oben
    hoehe = min(pop.height(), platz_unten if nach_unten else platz_oben)
    pop.resize(pop.width(), hoehe)
    pop.move(oben.x(), unten if nach_unten else oben.y() - hoehe)


class _OeffnendesLoslassen(QObject):
    """Das Loslassen der Maustaste, die die Liste eben geöffnet hat, schließt sie nicht: Unter X11 kommt es bei der Liste an, und Qt schlösse sie
    sofort wieder (Loslassen und das Schließen, das ihm folgt, werden geschluckt)."""

    def __init__(self, combo: QComboBox):
        """Filter für die Liste von ``combo``."""
        super().__init__(combo)
        self.combo, self.uhr, self.offen_halten = combo, QElapsedTimer(), False

    def eventFilter(self, o, e) -> bool:
        """Ein Loslassen außerhalb der Einträge kurz nach dem Öffnen schlucken, ebenso das Schließen danach."""
        if e.type() == QEvent.Close and self.offen_halten:
            self.offen_halten = False
            e.ignore()
            return True
        if e.type() != QEvent.MouseButtonRelease or not self.uhr.isValid():
            return False
        frisch = self.uhr.elapsed() < QApplication.doubleClickInterval()
        self.uhr.invalidate()
        innen = self.combo.view().viewport()
        self.offen_halten = frisch and not innen.rect().contains(innen.mapFromGlobal(e.globalPosition().toPoint()))
        return self.offen_halten


def oeffnendes_loslassen_sperren(combo: QComboBox) -> None:
    """Nach ``showPopup``: das Loslassen der öffnenden Maustaste lässt die Liste offen."""
    pop = combo.view().window() if combo.view() is not None else None
    if pop is None or pop is combo.window():
        return
    f = getattr(combo, "_oeffnendes_loslassen", None)
    if f is None:
        f = combo._oeffnendes_loslassen = _OeffnendesLoslassen(combo)
        pop.installEventFilter(f)
    f.uhr.start()
