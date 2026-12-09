"""Angaben zu einer Datei, ohne sie im Editor zu öffnen: Seitenzahl, Erstellungsdatum und ein Bild der ersten Seite."""
from __future__ import annotations

import os
import re
import zipfile
from dataclasses import dataclass

from core.geometrie import mm_to_px
from framework.befehle.ansicht.ausgabe import ausgabe_anzahl, ausgabe_aus_datei, ausgabe_schliessen, ausgabe_seite_mm, ausgabe_seitenbild
from framework.zeichnen import Rasterbild

# Bis zu dieser Größe wird die Datei zum Ansehen gesetzt; darüber würde die Auswahl in der Liste spürbar stocken
GRENZE_VORSCHAU_BYTES = 4 * 1024 * 1024
_SEITENFORMATE = (".docx", ".dotx", ".docm", ".odt", ".fodt", ".rtf", ".txt")
# Endung → (Teil des Archivs, Element mit dem Erstellungsdatum)
_ERSTELLT_IM_ARCHIV = {".docx": ("docProps/core.xml", "dcterms:created"), ".docm": ("docProps/core.xml", "dcterms:created"),
                       ".dotx": ("docProps/core.xml", "dcterms:created"), ".odt": ("meta.xml", "meta:creation-date")}


@dataclass(frozen=True)
class Dokumentangaben:
    """``seiten`` und ``vorschau`` sind ``None``, wenn sie sich nicht ermitteln lassen; ``erstellt`` ist ``JJJJ-MM-TT`` oder leer."""

    seiten: int | None = None
    erstellt: str = ""
    vorschau: Rasterbild | None = None


def dokumentangaben(pfad: str, vorschau_breite_px: int) -> Dokumentangaben:
    """Angaben zur Datei ``pfad``; das Vorschaubild ist etwa ``vorschau_breite_px`` breit. Eine unlesbare Datei liefert leere Angaben."""
    endung = os.path.splitext(pfad)[1].lower()
    try:
        if os.path.getsize(pfad) > GRENZE_VORSCHAU_BYTES:
            return Dokumentangaben(erstellt=_erstellt(pfad, endung))
        if endung == ".pdf":
            return _pdf(pfad)
        if endung not in _SEITENFORMATE:
            return Dokumentangaben()
        nummer = ausgabe_aus_datei(pfad)
        try:
            breite_mm, _hoehe_mm = ausgabe_seite_mm(nummer, 0)
            bild = ausgabe_seitenbild(nummer, 0, vorschau_breite_px / mm_to_px(breite_mm))
            return Dokumentangaben(ausgabe_anzahl(nummer), _erstellt(pfad, endung), bild)
        finally:
            ausgabe_schliessen(nummer)
    except Exception:  # noqa: BLE001 — die Angaben sind Beiwerk; eine kaputte oder verschlüsselte Datei darf die Startseite nicht stören
        return Dokumentangaben()


def _erstellt(pfad: str, endung: str) -> str:
    """Erstellungsdatum aus den Angaben im Dokument."""
    if endung not in _ERSTELLT_IM_ARCHIV:
        return ""
    teil, element = _ERSTELLT_IM_ARCHIV[endung]
    try:
        with zipfile.ZipFile(pfad) as archiv:
            text = archiv.read(teil).decode("utf-8", "replace")
    except (OSError, KeyError, zipfile.BadZipFile):
        return ""
    fund = re.search(rf"<{element}[^>]*>(\d{{4}}-\d{{2}}-\d{{2}})", text)
    return fund.group(1) if fund else ""


def _pdf(pfad: str) -> Dokumentangaben:
    """Seitenzahl und Erstellungsdatum eines PDF."""
    from pypdf import PdfReader

    leser = PdfReader(pfad)
    angaben = leser.metadata
    datum = angaben.creation_date if angaben is not None else None
    return Dokumentangaben(len(leser.pages), datum.strftime("%Y-%m-%d") if datum else "")
