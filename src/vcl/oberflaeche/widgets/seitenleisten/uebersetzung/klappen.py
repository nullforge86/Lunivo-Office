"""Das Menü ⋯ der Übersetzungsansicht: seine Gliederung steht in den Daten, Zustände und Verlaufszeilen meldet diese Datei."""
from __future__ import annotations

from vcl.oberflaeche.widgets.menues.dropdown import MenueAnschluss, MenueListe, menue_aus_daten
from writer.funktionen.ki import uebersetzungssteuerung as s


def klappe(a) -> MenueListe:
    """Menü der Optionen."""
    menue = MenueListe(a)
    menue.aboutToShow.connect(lambda: _fuellen(menue, a))
    return menue


def _fuellen(menue: MenueListe, a) -> None:
    """Menü füllen."""
    menue.clear()
    zustaende = {"beim_markieren": lambda: a.beim_markieren, "schrift": lambda: a.schrift, "hat_verlauf": lambda: bool(a.verlauf)}
    listen = {"verlauf": lambda: tuple((s.kurz(e, a.daten["grenzen"]["zeile"]), e) for e in a.verlauf)}
    menue_aus_daten(menue, a.daten["menue"], MenueAnschluss(a.aktionen, zustaende, listen))
