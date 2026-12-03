"""Konturarten der Texteffekte: Strichmuster je Art."""
from __future__ import annotations

from PySide6.QtCore import Qt


KONTUR_ARTEN = {"einfach": ("Durchgezogen", Qt.SolidLine, "solid"), "gepunktet": ("Gepunktet", Qt.DotLine, "sysDot"),
                "fein": ("Fein gestrichelt", [3.0, 1.0], "sysDash"), "gestrichelt": ("Gestrichelt", Qt.DashLine, "dash"),
                "lang": ("Lang gestrichelt", [8.0, 3.0], "lgDash"), "strichpunkt": ("Strich-Punkt", Qt.DashDotLine, "dashDot"),
                "lang_strichpunkt": ("Lang Strich-Punkt", [8.0, 3.0, 1.0, 3.0], "lgDashDot"),
                "strichpunktpunkt": ("Strich-Punkt-Punkt", Qt.DashDotDotLine, "lgDashDotDot")}


# Zusätzliche Strichtypen des Diagramms (nicht in der Voreinstellungsliste ``KONTUR_ARTEN``): Schlüssel → (Strichmuster in Linienbreiten, runde Enden)
KONTUR_ARTEN_PLUS = {"rundpunkt": ([0.01, 2.0], True), "quadratpunkt": ([1.0, 1.0], False), "lang_strichpunktpunkt": ([8.0, 3.0, 1.0, 3.0, 1.0, 3.0], False)}
