"""Wasserzeichen je Abschnitt (Qt-frei): welches Wasserzeichen ein Abschnitt nach „Übernehmen für“ bekommt."""
from __future__ import annotations

UNVERAENDERT = object()          # der Abschnitt behält sein Wasserzeichen


def abschnitt_wasserzeichen(ps, i: int, nr: int, bereich: str, w: dict | None, alt: dict | None):
    """Das Wasserzeichen, das der Abschnitt Nummer ``i`` nach „Übernehmen für“ bekommt; ``UNVERAENDERT``, wenn er es behält."""
    eigen = (ps.watermark or {}).get("abschnitt")
    if bereich == "abschnitt" and i == nr:
        return dict(w or {}, abschnitt=True)
    if bereich == "abschnitt" and nr == 0 and not eigen:
        return dict(alt or {}, abschnitt=True)                  # die anderen Abschnitte behalten, was sie bisher zeigten
    if bereich == "dokument":
        return None
    return UNVERAENDERT
