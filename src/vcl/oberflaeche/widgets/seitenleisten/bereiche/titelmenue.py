"""Das Titelmenü „▾“ der Bereiche in der rechten Seitenleiste: alle Bereiche aus dem Katalog, der offene trägt den Haken."""
from __future__ import annotations

from PySide6.QtCore import Qt

import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.bausteine.abstaende import ICON_NORMAL, ICON_PFEIL_TITEL
from vcl.oberflaeche.widgets.bausteine.interaktion import DropdownKnopf
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from writer.funktionen.seitenbereiche import bereichskatalog, bereichszuordnung


def bereiche_menue(leiste, eltern, aktiv: str) -> MenueListe:
    """Menü zum Wechseln des Bereichs."""
    m = MenueListe(eltern)
    for b in bereichskatalog.BEREICHE:
        waehlen = None if b.schluessel == aktiv else (lambda k=b.schluessel: leiste.bereich_oeffnen(k))
        m.eintrag(b.titel, waehlen, symbol=symbole.symbolbild(b.symbol, ICON_NORMAL), haken=b.schluessel == aktiv)
    return m


def bereichstitel(leiste, schluessel: str) -> DropdownKnopf:
    """Der Titel eines Bereichs als Knopf mit sichtbarem Pfeil „▾“."""
    titel = DropdownKnopf(); titel.setText(bereichszuordnung.bereich(schluessel).titel); titel.setAutoRaise(True)
    titel.setToolButtonStyle(Qt.ToolButtonTextBesideIcon); titel.setIcon(symbole.symbolbild("chevron-down", ICON_PFEIL_TITEL))
    titel.setLayoutDirection(Qt.RightToLeft)   # Symbol hinter dem Text
    f = titel.font(); f.setBold(True); f.setPointSizeF(f.pointSizeF() + 1); titel.setFont(f)       # Titel wie in der Titelzeile der anderen Seitenleistenfenster
    titel.menue_setzen(bereiche_menue(leiste, titel, schluessel), geteilt=False)
    return titel
