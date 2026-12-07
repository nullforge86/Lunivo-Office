"""Die Daten eines Diagramms als Tabelle für ein Tabellenprogramm: Zeilen bilden, Zeilen zurücklesen, Arbeitsdatei anlegen und aufräumen.

Aufbau der Tabelle wie in der Vorlage: die erste Zeile nennt die Datenreihen (erste Zelle leer), jede weitere Zeile eine Rubrik mit ihren Werten.
Geschrieben und gelesen wird über den Filter ``filter.docx.xlsx_tabellenblatt``; die Arbeitsdatei liegt im Zwischenspeicher des Programms."""
from __future__ import annotations

import os
import shutil
import tempfile
from collections.abc import Mapping

from filter.xlsx import XlsxFehler, tabelle_lesen, tabelle_schreiben
from framework.schnittstellen.datentypen import fest
from system.pfade import cache_dir

ORDNER = "diagrammdaten"                              # Unterordner im Zwischenspeicher
DATEINAME = "Diagramm in Lunivo Writer.xlsx"          # so heißt die Tabelle im Titel des Tabellenprogramms
REIHE_OHNE_NAME = "Datenreihe {nr}"
RUBRIK_OHNE_NAME = "Rubrik {nr}"
KEINE_DATEN = "Die Tabelle enthält keine Datenreihe mit Werten."


class TabellenFehler(Exception):
    """Die Tabelle lässt sich nicht schreiben, nicht lesen oder nicht als Diagrammdaten deuten – der Text ist für Anwender gedacht."""


def _zeilen_aus_daten(daten: Mapping) -> list[list[str | float | None]]:
    """Rubriken und Datenreihen des Diagramms als Tabellenzeilen."""
    rubriken = [str(r) for r in (daten.get("kategorien") or ())]
    reihen = dict(daten.get("reihen") or {})
    zeilen: list[list[str | float | None]] = [[None, *(str(name) for name in reihen)]]
    for j, rubrik in enumerate(rubriken):
        zeilen.append([rubrik, *((float(werte[j]) if j < len(werte) else None) for werte in reihen.values())])
    return zeilen


def _zahl(wert: str | float | None) -> float:
    """Der Wert einer Zelle als Zahl; leere Zellen und Texte zählen als 0 (Texte mit Dezimalkomma werden gelesen)."""
    if isinstance(wert, (int, float)):
        return float(wert)
    try:
        return float(str(wert or "").strip().replace(".", "").replace(",", ".")) if "," in str(wert or "") else float(str(wert or "").strip())
    except ValueError:
        return 0.0


def _text(wert: str | float | None) -> str:
    """Zellwert als Text; ganze Zahlen ohne Nachkommastellen."""
    if isinstance(wert, float) and wert.is_integer():
        return str(int(wert))
    return "" if wert is None else str(wert).strip()


def _daten_aus_zeilen(zeilen: list[list[str | float | None]]) -> dict[str, list[str] | dict[str, list[float]]]:
    """Die Tabellenzeilen als ``{"kategorien": […], "reihen": {Name: [Werte]}}``. Leere Zeilen und Spalten ohne Namen und Werte entfallen;
    fehlt ein Name, bekommt die Reihe oder Rubrik einen Platzhalter; gleiche Reihennamen werden durchgezählt."""
    if not zeilen:
        raise TabellenFehler(KEINE_DATEN)
    kopf, rumpf = zeilen[0], [z for z in zeilen[1:] if any(w not in (None, "") for w in z)]
    breite = max((len(z) for z in [kopf, *rumpf]), default=0)
    spalten = [s for s in range(1, breite)
               if (s < len(kopf) and kopf[s] not in (None, "")) or any(s < len(z) and z[s] not in (None, "") for z in rumpf)]
    if not spalten or not rumpf:
        raise TabellenFehler(KEINE_DATEN)
    reihen: dict[str, list[float]] = {}
    for nr, s in enumerate(spalten, start=1):
        name = _text(kopf[s] if s < len(kopf) else None) or REIHE_OHNE_NAME.format(nr=nr)
        frei, zaehler = name, 2
        while frei in reihen:                                         # zwei Reihen mit demselben Namen: die zweite heißt „Name (2)“
            frei, zaehler = f"{name} ({zaehler})", zaehler + 1
        reihen[frei] = [_zahl(z[s] if s < len(z) else None) for z in rumpf]
    rubriken = [_text(z[0] if z else None) or RUBRIK_OHNE_NAME.format(nr=nr) for nr, z in enumerate(rumpf, start=1)]
    return {"kategorien": rubriken, "reihen": reihen}


def arbeitsdatei() -> str:
    """Ein neuer, leerer Platz für die Tabelle eines Diagramms: eigener Ordner im Zwischenspeicher, darin der feste Dateiname. → Pfad der Datei."""
    basis = os.path.join(cache_dir(), ORDNER)
    os.makedirs(basis, exist_ok=True)
    return os.path.join(tempfile.mkdtemp(prefix="tabelle-", dir=basis), DATEINAME)


def schreiben(pfad: str, daten: Mapping) -> None:
    """Rubriken und Datenreihen des Diagramms als Tabelle nach ``pfad`` schreiben."""
    try:
        tabelle_schreiben(pfad, _zeilen_aus_daten(daten))
    except XlsxFehler as fehler:
        raise TabellenFehler(str(fehler)) from fehler


def lesen(pfad: str) -> Mapping:
    """Die Tabelle ``pfad`` als Diagrammdaten: ``{"kategorien": (…), "reihen": {Name: (Werte)}}``, unveränderlich."""
    try:
        return fest(_daten_aus_zeilen(tabelle_lesen(pfad)))
    except XlsxFehler as fehler:
        raise TabellenFehler(str(fehler)) from fehler


def aufraeumen(pfad: str) -> None:
    """Die Arbeitsdatei samt ihrem Ordner entfernen (nur Ordner, die ``arbeitsdatei`` angelegt hat)."""
    ordner = os.path.dirname(pfad)
    if os.path.dirname(ordner) == os.path.join(cache_dir(), ORDNER):
        shutil.rmtree(ordner, ignore_errors=True)
