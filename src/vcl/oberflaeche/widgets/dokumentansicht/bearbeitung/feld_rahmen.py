"""Rahmen und ▼ am Formularfeld der Schreibmarke, wie beim Inhaltssteuerelement der Vorlage: Steht die Schreibmarke in einem Feld mit Klappe
(``KLAPPEN_ARTEN``, etwa dem Datumsfeld), umrahmt die Ansicht das Feld und zeigt rechts daran ▼; ein Klick darauf öffnet die Klappe des Feldes
(beim Datumsfeld den Kalender).

    FeldRahmen(editor)       # hängt sich an den Editor (``KernEditor``), wie ``AbsatzSymbol``

Rahmen und Knopf sind Kinder der Ansicht; der Rahmen lässt Klicks zum Text durch. Das Aussehen geben die Rollen ``feldrahmen`` und ``feldpfeil``."""
from __future__ import annotations

from PySide6.QtCore import QObject, QTimer, Qt
from PySide6.QtGui import QIcon

from vcl.oberflaeche.rendering import textfelder as formular
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_ENG
from vcl.oberflaeche.widgets.bausteine.farben import Farbe, rolle
from vcl.oberflaeche.widgets.bausteine.interaktion import werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.rahmen import rahmen_rahmen as rahmen
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from writer.funktionen import bearbeiten as _bearbeiten


class FeldRahmen(QObject):
    """Rahmen und ▼ am Feld der Schreibmarke."""

    def __init__(self, ed):
        """Baut Rahmen und Knopf in der Ansicht des Editors ``ed`` auf; sie folgen der Schreibmarke."""
        super().__init__(ed)
        self.ed = ed
        self.rahmen = rolle(rahmen("flach", sichtbar=False, eltern=ed.ansicht), "feldrahmen")
        self.rahmen.setAttribute(Qt.WA_TransparentForMouseEvents)
        self.pfeil = werkzeugknopf("symbol", tooltip=_t("datum.kalender_oeffnen"), name=_t("datum.kalender_oeffnen"), aktion=self._oeffnen,
                                   flach=False, rolle="feldpfeil", eltern=ed.ansicht)
        self.pfeil.setFocusPolicy(Qt.NoFocus)
        self.pfeil.hide()
        self._timer = QTimer(self); self._timer.setSingleShot(True); self._timer.setInterval(0); self._timer.timeout.connect(self.aktualisieren)
        for sig in (ed.markeBewegt, ed.auswahlGeaendert, ed.textGeaendert, ed.zoomChanged):
            sig.connect(self._timer.start)

    def _feld(self):
        """Das Feld mit Klappe, in dem Schreibmarke und Auswahl stehen, oder ``None`` (auch beim Schreiben in Objekten und in gesperrten Formularen)."""
        ed = self.ed
        if ed.ansicht.nur_lesen_formular or ed.ansicht.im_objekttext():
            return None
        treffer = formular.feld_bei_marke(ed)
        if treffer is None or treffer.feld.art not in formular.KLAPPEN_ARTEN:
            return None
        anker = _bearbeiten.stelle_im_text(ed.kennung, _bearbeiten.auswahl(ed.kennung).anker)
        return treffer if treffer.von <= anker <= treffer.bis else None

    def aktualisieren(self) -> None:
        """Rahmen und Knopf um das Feld legen oder ausblenden."""
        treffer = self._feld()
        flaeche = None if treffer is None else formular.feld_flaeche(self.ed, treffer.von, treffer.bis)
        if flaeche is None:
            self.rahmen.hide(); self.pfeil.hide()
            return
        flaeche = flaeche.adjusted(-ABSTAND_ENG, -ABSTAND_ENG, ABSTAND_ENG, ABSTAND_ENG)
        seite = flaeche.height()
        self.rahmen.setGeometry(flaeche)
        self.pfeil.setFixedSize(seite, seite)
        self.pfeil.move(flaeche.right(), flaeche.top())
        self.pfeil.setIcon(QIcon(symbole.symbol_pixmap("chevron-down", Farbe.TINTE, int(seite / 2))))   # auf dem Papier immer dunkel
        self.pfeil.setIconSize(self.pfeil.size() / 2)
        for teil in (self.rahmen, self.pfeil):
            teil.show(); teil.raise_()

    def _oeffnen(self) -> None:
        """▼: die Klappe des Feldes öffnen."""
        formular.klappe_oeffnen(self.ed)
