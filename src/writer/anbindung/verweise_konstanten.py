"""Anbindung der Oberfläche an ``framework.befehle.verweise.konstanten``: Funktionen mit derselben Signatur, Werte als unveränderliche Kopie."""
from __future__ import annotations

import framework.befehle.verweise as _fw
from writer.werte import unveraenderlich


def beschriftungs_bezeichnungen():
    """Liefert beschriftungs bezeichnungen als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(_fw.BESCHRIFTUNGS_BEZEICHNUNGEN)


def fuellzeichen():
    """Liefert fuellzeichen als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(_fw.FUELLZEICHEN)


def inhaltsverzeichnis_fuell():
    """Liefert inhaltsverzeichnis fuell als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(_fw.INHALTSVERZEICHNIS_FUELL)


def inhaltsverzeichnis_ebenen():
    """Liefert kleinste und größte Gliederungsebene des Inhaltsverzeichnisses als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(_fw.INHALTSVERZEICHNIS_EBENEN)


def inhaltsverzeichnis_vorgabe():
    """Liefert inhaltsverzeichnis vorgabe als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(_fw.INHALTSVERZEICHNIS_VORGABE)


def stichwortverzeichnis_vorgabe():
    """Liefert die Vorgabe der Einstellungen des Stichwortverzeichnisses als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(_fw.STICHWORTVERZEICHNIS_VORGABE)


def stichwortverzeichnis_typen():
    """Liefert die Typen des Stichwortverzeichnisses (eingezogen, fortlaufend) als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(_fw.STICHWORTVERZEICHNIS_TYPEN)


def stichwortverzeichnis_sprachen():
    """Liefert die Sprachen des Stichwortverzeichnisses als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(_fw.STICHWORTVERZEICHNIS_SPRACHEN)


def stichwortverzeichnis_spalten():
    """Liefert kleinste und größte Spaltenzahl des Stichwortverzeichnisses als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(_fw.STICHWORTVERZEICHNIS_SPALTEN)


def nummerierungsformate():
    """Liefert nummerierungsformate als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(_fw.NUMMERIERUNGSFORMATE)


def quellentypen():
    """Liefert quellentypen als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(_fw.QUELLENTYPEN)


def verweistypen():
    """Liefert verweistypen als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(_fw.VERWEISTYPEN)


def zitierweisen_namen():
    """Liefert zitierweisen namen als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(_fw.ZITIERWEISEN_NAMEN)


def verweisen_auf(art: str) -> list[tuple[str, str]]:
    """Die Möglichkeiten „Verweisen auf“ zu einem Verweistyp als (Schlüssel, Text)."""
    return _fw.verweisen_auf(art)
