"""WordArt und Texteffekte: die Steuerung der Oberfläche. Reicht Abfragen an das Framework weiter; die Oberfläche kennt den Kern nicht."""
from __future__ import annotations

from framework.befehle import objekte as befehle
from framework.schnittstellen.datentypen import EffektDaten, EffektVorgabe
from writer.werte import unveraenderlich


def wordart_px() -> float:
    """Umrechnung von Pixel in Punkt für WordArt."""
    return float(befehle.PX)


def wordart_materialien() -> tuple[tuple[str, str], ...]:
    """Liefert wordart materialien als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(befehle.MATERIAL)


def wordart_beleuchtungen() -> tuple[tuple[str, str], ...]:
    """Liefert wordart beleuchtungen als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(befehle.BELEUCHTUNG)


def wordart_warp_formen() -> tuple[tuple[str, str], ...]:
    """Liefert wordart warp formen als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(befehle.WARP_FORMEN)

def schatten_vorgaben() -> tuple[EffektVorgabe, ...]:
    """Reicht ``schatten_vorgaben`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.schatten_vorgaben()


def reflektion_vorgaben() -> tuple[EffektVorgabe, ...]:
    """Reicht ``reflektion_vorgaben`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.reflektion_vorgaben()


def leuchten_vorgaben() -> tuple[EffektVorgabe, ...]:
    """Reicht ``leuchten_vorgaben`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.leuchten_vorgaben()


def wordart_vorgaben() -> tuple[EffektVorgabe, ...]:
    """Reicht ``wordart_vorgaben`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.wordart_vorgaben()


def hat_effekt(fx: EffektDaten | None) -> bool:
    """Reicht ``hat_effekt`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.hat_effekt(fx)


def als_text(fx: EffektDaten | None) -> str:
    """Reicht ``als_text`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.als_text(fx)


def aus_text(text: str | None) -> EffektDaten:
    """Reicht ``aus_text`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return befehle.aus_text(text)
