"""Rechnung zu den Varianten der Diagrammelemente: Verlauf der Trendlinie, Spanne der Fehlerindikatoren, Feld einer Datenbeschriftung.

Reine Rechnung für ``kartesisch``; gezeichnet wird dort. Die Arten und Lagen stehen in ``core.diagramme.daten.element_varianten``."""
from __future__ import annotations

import math

from core.geometrie import Rect

FEHLER_ANTEIL = 0.1                 # ohne gewählte Art: Spanne als Anteil des größten Werts der Reihe (bisheriges Verhalten)
FEHLER_PROZENT = 0.05               # Art „Prozent“: Spanne als Anteil des einzelnen Werts
GLEITEND_PERIODEN = 2               # gleitender Durchschnitt über so viele Rubriken
EXPONENT_SCHRITTE = 4               # Stützpunkte der Exponentialkurve je Rubrik
PROGNOSE_VOR = 0.5                  # die lineare Prognose reicht so viele Rubriken über die letzte hinaus (bis zum Rand der Zeichnungsfläche)
BESCHRIFTUNG_BREITE, BESCHRIFTUNG_HOEHE, BESCHRIFTUNG_LUFT = 50.0, 14.0, 2.0


def gerade(werte: list) -> tuple[float, float]:
    """Lineare Regression y = a + b·x über x = 0 … n-1 → (a, b)."""
    n = len(werte)
    if n < 2:
        return (werte[0] if werte else 0.0), 0.0
    mx, my = (n - 1) / 2, sum(werte) / n
    s = sum((x - mx) ** 2 for x in range(n))
    b = sum((x - mx) * (v - my) for x, v in enumerate(werte)) / s
    return my - b * mx, b


def trend_punkte(art: str, werte: list) -> list[tuple[float, float]]:
    """Der Verlauf der Trendlinie als (Rubrikstelle, Wert); die Stelle 0 ist die erste Rubrik. Leer, wenn die Art nicht zu den Werten passt
    (Exponential verlangt nur positive Werte, der gleitende Durchschnitt mindestens zwei Rubriken)."""
    n = len(werte)
    if n < 2:
        return []
    if art == "gleitend":
        return [(float(j), sum(werte[j - GLEITEND_PERIODEN + 1:j + 1]) / GLEITEND_PERIODEN) for j in range(GLEITEND_PERIODEN - 1, n)]
    if art == "exponentiell":
        if min(werte) <= 0:
            return []
        a, b = gerade([math.log(w) for w in werte])
        return [(s / EXPONENT_SCHRITTE, math.exp(a + b * s / EXPONENT_SCHRITTE)) for s in range((n - 1) * EXPONENT_SCHRITTE + 1)]
    a, b = gerade(werte)
    ende = n - 1 + (PROGNOSE_VOR if art == "prognose" else 0.0)
    return [(0.0, a), (ende, a + b * ende)]


def fehler_spanne(art: str, werte: list, wert: float) -> float:
    """Die halbe Länge des Fehlerindikators am Wert ``wert`` der Reihe ``werte``."""
    n = len(werte)
    if art == "prozent":
        return abs(wert) * FEHLER_PROZENT
    if art in ("standardfehler", "abweichung") and n > 1:
        mittel = sum(werte) / n
        abweichung = math.sqrt(sum((w - mittel) ** 2 for w in werte) / (n - 1))
        return abweichung / math.sqrt(n) if art == "standardfehler" else abweichung
    return max((abs(w) for w in werte), default=1.0) * FEHLER_ANTEIL


def beschriftungsfeld(lage: str, x: float, y: float, balken: Rect | None, waagrecht: bool) -> tuple[Rect, str, str]:
    """Feld und Ausrichtung (waagerecht, senkrecht) der Datenbeschriftung am Punkt (x, y); ``balken`` ist die Säule oder der Balken des Werts.

    ``ende_aussen`` steht hinter dem Ende, ``ende_innen`` davor, ``zentriert`` in der Mitte, ``basis_innen`` am Fuß. Ohne Balken (Linie, Fläche,
    Punkt) gibt es nur außen und – bei jeder anderen Lage – mittig auf dem Punkt."""
    b, h, luft = BESCHRIFTUNG_BREITE, BESCHRIFTUNG_HOEHE, BESCHRIFTUNG_LUFT
    if waagrecht:
        if lage == "ende_aussen":
            return Rect(x + luft, y - h / 2, b - 10, h), "left", "center"
        if balken is None or lage == "zentriert":
            mitte = x if balken is None else balken.x + balken.width / 2
            return Rect(mitte - b / 2, y - h / 2, b, h), "center", "center"
        if lage == "ende_innen":
            return Rect(balken.right - luft - b, y - h / 2, b, h), "right", "center"
        return Rect(balken.x + luft, y - h / 2, b, h), "left", "center"
    if lage == "ende_aussen":
        return Rect(x - b / 2, y - h - 3, b, h), "center", "top"
    if balken is None or lage == "zentriert":
        mitte = y if balken is None else balken.y + balken.height / 2
        return Rect(x - b / 2, mitte - h / 2, b, h), "center", "center"
    if lage == "ende_innen":
        return Rect(x - b / 2, balken.y + luft, b, h), "center", "top"
    return Rect(x - b / 2, balken.bottom - luft - h, b, h), "center", "bottom"
