"""Befehle: Überprüfen, Schreibhilfe, Vergleichen."""
from __future__ import annotations

from vcl.qt.fenster.befehle.hauptreiter.ueberpruefen import PruefenAktionen, PruefenZustaende, PruefenVergleich, PruefenSendungen, PruefenFormular


class PruefenBefehle(PruefenAktionen, PruefenZustaende, PruefenVergleich, PruefenSendungen, PruefenFormular):
    """Befehle des Bandes: Überprüfen, Schreibhilfe, Vergleichen. Ein Baustein von ``Befehle`` (siehe ``kern/befehlsliste.py``)."""
