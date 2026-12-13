"""Die Ereignisse des Fensters „Indexeintrag festlegen“: Optionen und Haupteintrag ziehen die Freigaben nach (``indexeintrag_zustaende``)."""
from __future__ import annotations

from vcl.oberflaeche.widgets.dialoge.verweise.indexeintrag_zustaende import auffrischen


def index_verbinden(d) -> None:
    """Optionen und Haupteintrag erneuern den Zustand."""
    t = d.teile
    t["art"].idToggled.connect(lambda _i, _an: auffrischen(d))
    t["haupt"].textChanged.connect(lambda _x: auffrischen(d))
