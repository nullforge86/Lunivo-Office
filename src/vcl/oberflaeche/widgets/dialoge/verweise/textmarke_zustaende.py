"""Der Zustand des Fensters „Textmarke“: die Liste der Textmarken des Dokuments."""
from __future__ import annotations


def fuellen(d) -> None:
    """Textmarken auflisten."""
    liste = d.teile["liste"]
    liste.clear()
    for name in d.verweise.lesezeichen_namen():
        liste.addItem(name)
