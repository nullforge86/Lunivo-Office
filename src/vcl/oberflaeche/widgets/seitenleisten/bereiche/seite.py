"""Der Rahmen einer eigenen Bereichsseite: Kopfzeile mit Titelmenü und Schließen, darunter der Inhalt."""
from __future__ import annotations

from PySide6.QtWidgets import QSizePolicy, QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_PANELKNOPF
from vcl.oberflaeche.widgets.bausteine.interaktion import werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.zustaende import panel_kopf, spalte

from .titelmenue import bereichstitel


class BereichSeite(QWidget):
    """Basisklasse einer Bereichsseite."""
    def __init__(self, leiste, schluessel: str):
        """Baut BereichSeite auf."""
        super().__init__()
        v = spalte("kein", self)
        stretch = QWidget(); stretch.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        zu = werkzeugknopf("fest", symbol="x", tooltip="Schließen", name="Schließen", groesse=GROESSE_PANELKNOPF,
                           aktion=lambda: leiste.zeige_bereich(0))
        zu.setAutoRaise(True)
        v.addWidget(panel_kopf(bereichstitel(leiste, schluessel), stretch, zu, dehnen=stretch))
        rumpf = QWidget(); self.inhalt = spalte("panel_inhalt", rumpf)
        v.addWidget(rumpf, 1)

    def aktualisieren(self) -> None:
        """Beim Öffnen des Bereichs: Inhalt zum offenen Dokument zeigen."""

    def nachziehen(self) -> None:
        """Während der Bereich vorn steht und sich Dokument oder Schreibmarke ändern."""
