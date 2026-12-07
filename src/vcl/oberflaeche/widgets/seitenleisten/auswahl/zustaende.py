"""Der Zustand des Auswahlbereichs: Liste füllen, Häkchen setzen, Knöpfe freigeben."""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QListWidgetItem

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t

from .anschluss import objekte, versteckte


def fuellen(a) -> None:
    """Objektliste aufbauen."""
    liste = a.teile["liste"]
    liste.blockSignals(True)                    # das Setzen der Häkchen ist keine Änderung
    liste.clear()
    verborgen = versteckte(a.ed)
    for name, ziel in objekte(a.ed, a.daten):
        eintrag = QListWidgetItem(name)
        eintrag.setData(Qt.UserRole, ziel)
        if ziel[0] == "frei":
            eintrag.setFlags(eintrag.flags() | Qt.ItemIsUserCheckable)
            eintrag.setCheckState(Qt.Unchecked if ziel[1] in verborgen else Qt.Checked)
            eintrag.setToolTip(_t(a.daten["haken_hinweis"]))
        liste.addItem(eintrag)
    liste.blockSignals(False)
    a.teile["leer"].setVisible(liste.count() == 0)
    moeglich = bool(freie(a)) and not a.ed.nur_lesen()
    for name in ("alle_ein", "alle_aus"):
        a.teile[name].setEnabled(moeglich)
    knoepfe_nachziehen(a)


def freie(a) -> tuple[int, ...]:
    """Die Ids der frei positionierten Objekte der Liste: nur sie lassen sich ausblenden."""
    liste = a.teile["liste"]
    ziele = (liste.item(i).data(Qt.UserRole) for i in range(liste.count()))
    return tuple(z[1] for z in ziele if z[0] == "frei")


def knoepfe_nachziehen(a) -> None:
    """Knöpfe freigeben."""
    eintrag = a.teile["liste"].currentItem()
    frei = eintrag is not None and eintrag.data(Qt.UserRole)[0] == "frei"          # nur frei positionierte Objekte haben eine Stapelreihenfolge
    for name in ("vor", "zurueck"):
        a.teile[name].setEnabled(frei)
