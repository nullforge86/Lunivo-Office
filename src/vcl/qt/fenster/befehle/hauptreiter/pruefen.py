"""Befehle: Überprüfen, Schreibhilfe, Vergleichen."""
from __future__ import annotations

from vcl.qt.fenster.befehle.hauptreiter.pruefen_aktionen import PruefenAktionen
from vcl.qt.fenster.befehle.hauptreiter.pruefen_zustaende import PruefenZustaende
from vcl.qt.fenster.befehle.hauptreiter.pruefen_vergleich import PruefenVergleich
from vcl.qt.fenster.befehle.hauptreiter.pruefen_sendungen import PruefenSendungen
from vcl.qt.fenster.befehle.hauptreiter.pruefen_formular import PruefenFormular


class PruefenBefehle(PruefenAktionen, PruefenZustaende, PruefenVergleich, PruefenSendungen, PruefenFormular):
    """Befehle des Bandes: Überprüfen, Schreibhilfe, Vergleichen. Ein Baustein von ``Befehle`` (siehe ``kern/befehlsliste.py``)."""
