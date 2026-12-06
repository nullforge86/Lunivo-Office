"""Auswahlfeld hilfen: aus ``vcl.oberflaeche.widgets.menues.dropdown.auswahlfeld`` herausgelöst."""
from __future__ import annotations
from PySide6.QtCore import QPoint, QRect
from PySide6.QtWidgets import QComboBox, QWidget
from vcl.oberflaeche.widgets.bausteine.abstaende import DROPDOWN_MAX_ZEILEN, POPUP_RAND
from vcl.oberflaeche.widgets.menues.dropdown.popup_lage import popup_bereich, popup_klemmen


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
