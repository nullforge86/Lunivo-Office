"""SmartArt: die Steuerung der Oberfläche. Reicht Abfragen und Befehle an das Framework weiter und gibt der Oberfläche eigene, veränderbare Kopien der
eingefrorenen Ergebnisse; die Oberfläche kennt den Kern nicht."""
from __future__ import annotations

from collections.abc import Mapping, Sequence

from framework.befehle import objekte as befehle
from framework.schnittstellen.datentypen import SmartArtKatalog, SmartArtLayout
from framework.schnittstellen.datentypen import auftauen


def format_schluessel() -> tuple[str, ...]:
    """Schlüssel der SmartArt-Formatwerte."""
    return befehle.FORMAT_SCHLUESSEL


def katalog() -> SmartArtKatalog:
    """Reicht ``katalog`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.katalog()


def einfuegen_daten(daten: Mapping | str | SmartArtLayout | None) -> dict:
    """Daten zum Einfügen aus Layout, Schlüssel oder Angaben."""
    if isinstance(daten, SmartArtLayout):
        daten = daten.schluessel
    return auftauen(befehle.einfuegen_daten(daten))


def knoten_von(daten: Mapping) -> list[dict]:
    """Knoten der SmartArt-Daten."""
    return auftauen(befehle.knoten_von(daten))


def text_aus_knoten(knoten: Sequence[Mapping]) -> str:
    """Reicht ``text_aus_knoten`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.text_aus_knoten(knoten)


def knotentext(knoten: Mapping) -> str:
    """Reicht ``knotentext`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.knotentext(knoten)


def knoten_index(knoten: Sequence[Mapping], ident: str | None) -> int | None:
    """Reicht ``knoten_index`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.knoten_index(knoten, ident)


def knoten_gewaehlt(daten: Mapping | None) -> str | None:
    """Reicht ``knoten_gewaehlt`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.knoten_gewaehlt(daten)


def knoten_waehlbar(daten: Mapping | None, ident: str | None) -> bool:
    """Reicht ``knoten_waehlbar`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.knoten_waehlbar(daten, ident)


def knoten_text(daten: Mapping | None, ident: str | None) -> str | None:
    """Reicht ``knoten_text`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.knoten_text(daten, ident)


def text_gegen_knoten(daten: Mapping | None, neu: Mapping) -> dict:
    """Texte der Knoten durch die neuen Texte ersetzen."""
    return auftauen(befehle.text_gegen_knoten(daten, neu))


def format_mischen(fmt: Mapping, angaben: Mapping) -> dict:
    """Formatangaben in das Format mischen."""
    return auftauen(befehle.format_mischen(fmt, angaben))


def format_lesen(daten: Mapping | None) -> dict | None:
    """Format aus den Daten lesen; ``None`` ohne Format."""
    erg = befehle.format_lesen(daten)
    return auftauen(erg) if erg is not None else None


def kann(daten: Mapping | None, was: str, richtung: str = "") -> bool:
    """Reicht ``kann`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.kann(daten, was, richtung)


def form_einfuegen(knoten: Sequence[Mapping], ident: str | None, wie: str) -> tuple[list[dict], str] | None:
    """Form relativ zum Knoten einfügen; liefert Knoten und Kennung."""
    erg = befehle.form_einfuegen(knoten, ident, wie)
    return None if erg is None else (auftauen(erg[0]), erg[1])


def level(knoten: Sequence[Mapping], ident: str | None, richtung: str) -> list[dict] | None:
    """Knoten eine Ebene hoch oder tiefer stufen."""
    erg = befehle.level(knoten, ident, richtung)
    return None if erg is None else auftauen(erg)


def verschieben(knoten: Sequence[Mapping], ident: str | None, richtung: str) -> list[dict] | None:
    """Knoten in der Reihenfolge verschieben."""
    erg = befehle.verschieben(knoten, ident, richtung)
    return None if erg is None else auftauen(erg)


def aufzaehlung(knoten: Sequence[Mapping], ident: str | None) -> list[dict] | None:
    """Aufzählung am Knoten umschalten."""
    erg = befehle.aufzaehlung(knoten, ident)
    return None if erg is None else auftauen(erg)
