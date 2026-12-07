"""Suchen und Ersetzen: Namen der Formatmerkmale, Knopfhöhe und die Helfer zum Vergleichen und Beschreiben von Formaten."""
from __future__ import annotations

from writer.werte import mm_zu_px as mm_to_px


ZEICHEN_NAMEN = {"schrift": "Schriftart", "groesse": "Größe", "fett": "Fett", "kursiv": "Kursiv", "farbe": "Schriftfarbe", "unter": "Unterstreichung",
                 "unterfarbe": "Unterstreichungsfarbe", "durch": "Durchgestrichen", "doppelt": "Doppelt durchgestrichen", "hoch": "Hochgestellt",
                 "tief": "Tiefgestellt", "kapital": "Kapitälchen", "gross": "Großbuchstaben", "abstand": "Zeichenabstand", "betonung": "Betonungszeichen",
                 "skala": "Skalieren", "position": "Position"}


ABSATZ_NAMEN = {"ausr": "Ausrichtung", "einzug": "Einzug links", "rechts": "Einzug rechts", "erste": "Erste Zeile", "vor": "Abstand vor",
                "nach": "Abstand nach", "zeilen": "Zeilenabstand", "ebene": "Gliederungsebene"}


KNOPF_H = 34


def _gleich(a, b) -> bool:
    """Werte vergleichen, Kommazahlen mit Toleranz."""
    if isinstance(a, float) or isinstance(b, float):
        try:
            return abs(float(a or 0) - float(b or 0)) < 0.06
        except (TypeError, ValueError):
            return False
    return a == b


def _format_text(f: dict) -> str:
    """„Format: Fett, Schriftart: Arial, Hervorgehoben“ — was als Bedingung an einem Feld hängt."""
    teile = []
    for k, v in f.get("zeichen", {}).items():
        n = ZEICHEN_NAMEN.get(k, k)
        teile.append(n if v is True else f"Nicht {n.lower()}" if v is False else f"{n}: {v}")
    for k, v in f.get("absatz", {}).items():
        teile.append(f"{ABSATZ_NAMEN.get(k, k)}: {v}")
    if f.get("tabs"):
        teile.append("Tabstopps: " + "; ".join(f"{m:g} mm" for m in f["tabs"]))
    if f.get("stil"):
        teile.append(f"Formatvorlage: {f['stil']}")
    if f.get("hervor") is not None:
        teile.append("Hervorgehoben" if f["hervor"] else "Nicht hervorgehoben")
    return ", ".join(teile)


def _absatz_format(w: dict) -> dict:
    """Die geänderten Absatzwerte als Absatzformat des Dokumentenmodells (für „Ersetzen durch“): nur, was im Fenster geändert wurde."""
    af: dict = {}
    if "ausr" in w:
        af["ausrichtung"] = w["ausr"]
    if "einzug" in w:
        af["einzug_links"] = mm_to_px(w["einzug"])
    if "rechts" in w:
        af["einzug_rechts"] = mm_to_px(w["rechts"])
    if "erste" in w:
        af["einzug_erste"] = mm_to_px(w["erste"])
    if "vor" in w:
        af["abstand_vor"] = w["vor"] / 0.75
    if "nach" in w:
        af["abstand_nach"] = w["nach"] / 0.75
    if "zeilen" in w:
        af["zeilenabstand_art"], af["zeilenabstand"] = "vielfach", w["zeilen"] * 100
    if "ebene" in w:
        af["gliederungsebene"] = int(w["ebene"])
    return af
