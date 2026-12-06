"""Befehle: Überprüfen, Schreibhilfe, Vergleichen."""
from __future__ import annotations

from vcl.oberflaeche.fenster.befehle.ueberpruefen_aktionen import PruefenAktionen
from vcl.oberflaeche.fenster.befehle.ueberpruefen_zustaende import PruefenZustaende
from vcl.oberflaeche.fenster.befehle.vergleich import PruefenVergleich
from vcl.oberflaeche.fenster.befehle.sendungen import PruefenSendungen
from vcl.oberflaeche.fenster.befehle.formular import PruefenFormular


class PruefenBefehle(PruefenAktionen, PruefenZustaende, PruefenVergleich, PruefenSendungen, PruefenFormular):
    """Befehle des Bandes: Überprüfen, Schreibhilfe, Vergleichen. Ein Baustein von ``Befehle`` (siehe ``kern/befehlsliste.py``)."""
