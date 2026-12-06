"""Klappen (Pfeilmenüs) des Kontext-Reiters „Kopf- und Fußzeile“ als Datenbeschreibung, nach der Vorlage. Die Oberfläche baut daraus die Menüs."""
from __future__ import annotations

from framework.befehle.kopffuss.typen import MenueEintrag

AUSRICHTUNGEN = (("Links", "left"), ("Zentriert", "center"), ("Rechts", "right"), ("Außen", "aussen"), ("Innen", "innen"))
ALLE_FELDER = "header,footer,first_header,first_footer,even_header,even_footer"
ZONENFELDER = {"kopf": "header,first_header,even_header", "fuss": "footer,first_footer,even_footer"}


def zone(zone_name: str) -> tuple[MenueEintrag, ...]:
    """Kopfzeile ▾ bzw. Fußzeile ▾: bearbeiten; löschen ▸ im Abschnitt an der Schreibmarke oder im ganzen Dokument."""
    kopf = zone_name == "kopf"
    name, symbol = ("Kopfzeile", "kopfz") if kopf else ("Fußzeile", "fussz")
    mehrzahl, dokument = ("Kopfzeilen", "Gesamte Dokumentkopfzeile") if kopf else ("Fußzeilen", "Gesamte Dokumentfußzeile")
    felder = ZONENFELDER[zone_name]
    return (MenueEintrag(name + " bearbeiten", f"bearbeiten:{zone_name}", symbol=symbol),
            MenueEintrag(mehrzahl + " löschen", symbol="trash",
                         unter=(MenueEintrag(mehrzahl + " löschen", f"leeren:{felder}", symbol="trash"),
                                MenueEintrag(dokument + " löschen", f"leeren_dokument:{felder}", symbol="trash"))))


def bild() -> tuple[MenueEintrag, ...]:
    """Bild ▾: nach der Vorlage nur das Bild aus einer Datei."""
    return (MenueEintrag("Aus Datei …", "bild_aus_datei", symbol="bild"),)
