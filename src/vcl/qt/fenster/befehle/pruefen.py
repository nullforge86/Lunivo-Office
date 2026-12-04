"""Befehle: Überprüfen, Schreibhilfe, Vergleichen."""
from __future__ import annotations

from vcl.qt.fenster.befehle.ueberpruefen_aktionen import PruefenAktionen
from vcl.qt.fenster.befehle.ueberpruefen_zustaende import PruefenZustaende
from vcl.qt.fenster.befehle.vergleich import PruefenVergleich
from vcl.qt.fenster.befehle.sendungen import PruefenSendungen
from vcl.qt.fenster.befehle.formular import PruefenFormular


class PruefenBefehle(PruefenAktionen, PruefenZustaende, PruefenVergleich, PruefenSendungen, PruefenFormular):
    """Befehle des Bandes: Überprüfen, Schreibhilfe, Vergleichen. Ein Baustein von ``Befehle`` (siehe ``kern/befehlsliste.py``)."""
