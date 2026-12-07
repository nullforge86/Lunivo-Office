"""Die Seite „Bearbeitung einschränken“ der rechten Seitenleiste: je nach Zustand des Dokuments Einstellen oder geschützte Ansicht."""
from __future__ import annotations

from PySide6.QtWidgets import QWidget

from vcl.oberflaeche.widgets.bausteine.zustaende import rollflaeche, spalte
from vcl.oberflaeche.widgets.seitenleisten.bereiche import BereichSeite
from writer.funktionen.schutz import schutzsteuerung as zustand
from writer.funktionen.seitenbereiche import bereichskatalog

from .einstellen import EinstellenAnsicht
from .geschuetzt import GeschuetztAnsicht


class SchutzPanel(BereichSeite):
    """Bereich „Bearbeitung einschränken“."""
    def __init__(self, fenster, leiste):
        """Baut SchutzPanel auf."""
        super().__init__(leiste, bereichskatalog.SCHUTZ)
        self.fenster = fenster
        halter = QWidget(); h = spalte("kein", halter)
        self.einstellen = EinstellenAnsicht(self)
        self.geschuetzt = GeschuetztAnsicht(self)
        h.addWidget(self.einstellen); h.addWidget(self.geschuetzt)
        self.inhalt.addWidget(rollflaeche(halter), 1)

    def kennung(self) -> int:
        """Kennung des aktuellen Dokuments."""
        ed = self.fenster.current_editor()
        return 0 if ed is None else ed.kennung

    def aktualisieren(self) -> None:
        """Ansicht nachführen."""
        ed = self.fenster.current_editor()
        self.setEnabled(ed is not None)
        z = zustand.zustand(self.kennung())
        self.einstellen.setVisible(not z.art)
        self.geschuetzt.setVisible(bool(z.art))
        (self.geschuetzt if z.art else self.einstellen).zeigen(z)
        if ed is not None:
            ed.freie_bereiche_hervorheben(bool(z.art) and self.geschuetzt.hervorheben.isChecked())

    nachziehen = aktualisieren

    def hervorheben_setzen(self, an: bool) -> None:
        """Freie Bereiche hervorheben."""
        ed = self.fenster.current_editor()
        if ed is not None:
            ed.freie_bereiche_hervorheben(an)

    def alle_hervorheben(self) -> None:
        """Hervorhebung einschalten."""
        self.geschuetzt.hervorheben.setChecked(True)
        self.hervorheben_setzen(True)
