"""Anbindung der Oberfläche an ``framework.dokumentverwaltung.dateizugriff.dateiformate``: Funktionen mit derselben Signatur, Werte als unveränderliche Kopie."""
from __future__ import annotations

import framework.dokumentverwaltung.dateizugriff as _fw
from writer.werte import unveraenderlich


def open_filter():
    """Liefert open filter als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(_fw.OPEN_FILTER)


def pdf_filter():
    """Liefert pdf filter als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(_fw.PDF_FILTER)


def save_filters():
    """Liefert save filters als unveränderlichen Wert der darunterliegenden Schicht."""
    return unveraenderlich(_fw.SAVE_FILTERS)


def ext(path: str) -> str:
    """Reicht ``ext`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.ext(path)
