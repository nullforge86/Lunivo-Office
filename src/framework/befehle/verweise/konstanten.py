"""Auswahlwerte der Verweise-Fenster (Quellentypen, Zitierweisen, Inhaltsverzeichnis, Füllzeichen, Beschriftungen, Verweistypen), aus dem Programmkern
als einfache Werte."""
from __future__ import annotations

from core.verzeichnisse import abbildungsverzeichnis as beschriftung
from core.referenzen import querverweise as querverweis
from core.referenzen.literaturverzeichnis import TYPEN, ZITIERWEISEN
from core.verzeichnisse.inhaltsverzeichnis import INDEX_SPALTEN, INDEX_SPRACHEN, INDEX_TYPEN, INDEX_VORGABE, TOC_EBENEN, TOC_FUELL, TOC_VORGABE
from core.dokument.modell import BESCHRIFTUNGEN
from core import text as zahlformat
from core.formatierung.absatz import FUELL

QUELLENTYPEN: tuple[str, ...] = tuple(TYPEN)
ZITIERWEISEN_NAMEN: tuple[str, ...] = tuple(ZITIERWEISEN)
INHALTSVERZEICHNIS_FUELL: tuple[str, ...] = tuple(TOC_FUELL)
INHALTSVERZEICHNIS_EBENEN: tuple[int, int] = (int(TOC_EBENEN[0]), int(TOC_EBENEN[1]))
INHALTSVERZEICHNIS_VORGABE: dict = dict(TOC_VORGABE)
STICHWORTVERZEICHNIS_VORGABE: dict = dict(INDEX_VORGABE)
STICHWORTVERZEICHNIS_TYPEN: tuple[str, ...] = tuple(INDEX_TYPEN)
STICHWORTVERZEICHNIS_SPRACHEN: tuple[str, ...] = tuple(INDEX_SPRACHEN)
STICHWORTVERZEICHNIS_SPALTEN: tuple[int, int] = (int(INDEX_SPALTEN[0]), int(INDEX_SPALTEN[1]))
FUELLZEICHEN: dict = dict(FUELL)
BESCHRIFTUNGS_BEZEICHNUNGEN: tuple[str, ...] = tuple(BESCHRIFTUNGEN)
VERWEISTYPEN: tuple[str, ...] = tuple(querverweis.VERWEISTYPEN)
NUMMERIERUNGSFORMATE: tuple[tuple[str, str], ...] = tuple((k, t) for k, t in zahlformat.TYPEN if k in beschriftung.SEQ_FORMAT)


def verweisen_auf(art: str) -> tuple[tuple[str, str], ...]:
    """Die Möglichkeiten „Verweisen auf“ zu einem Verweistyp als (Schlüssel, Text)."""
    return tuple(querverweis.verweisen_auf(art))
