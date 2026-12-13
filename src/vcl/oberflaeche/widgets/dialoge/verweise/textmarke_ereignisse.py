"""Die Ereignisse des Fensters „Textmarke“."""
from __future__ import annotations

from vcl.oberflaeche.widgets.dialoge.verweise.textmarke_aktionen import gehe


def verbinden(d) -> None:
    """Doppelklick auf eine Textmarke springt hin."""
    d.teile["liste"].itemDoubleClicked.connect(lambda _it: gehe(d))
