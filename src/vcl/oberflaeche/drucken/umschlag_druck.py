"""Druck eines Umschlags: Der Umschlag liegt hochkant im Papiereinzug – links, mittig oder rechts – und wird je nach Druckseite in die eine oder
andere Richtung gedreht. Mit gewähltem Einzugsschacht geht der Druck als PDF an CUPS (``lp``)."""
from __future__ import annotations

import os
import shutil
import subprocess
import tempfile

from PySide6.QtCore import QMarginsF, QSizeF
from PySide6.QtGui import QPageLayout, QPageSize, QPainter
from PySide6.QtPrintSupport import QPrintDialog, QPrinter, QPrinterInfo

from writer.werte import mm_zu_px

from .drucken import Ausgabe

WARTEZEIT_S = 120


def drucker_namen() -> list[str]:
    """Namen der verfügbaren Drucker."""
    return list(QPrinterInfo.availablePrinterNames())


def einzugsschaechte(drucker: str) -> list[str]:
    """Die Einzugsschächte (CUPS ``InputSlot``) des Druckers; leer, wenn CUPS keine nennt."""
    if not drucker or not shutil.which("lpoptions"):
        return []
    try:
        aus = subprocess.run(["lpoptions", "-p", drucker, "-l"], capture_output=True, text=True, timeout=WARTEZEIT_S).stdout
    except (OSError, subprocess.SubprocessError):
        return []
    for zeile in aus.splitlines():
        if zeile.startswith("InputSlot"):
            return [x.lstrip("*") for x in zeile.partition(":")[2].split()]
    return []


def _blatt(printer: QPrinter, ausgabe: Ausgabe, anteil: float, einzug_mm: float, oben: bool) -> bool:
    """Umschlag passend zum Einzug auf das Druckerblatt zeichnen."""
    lang, kurz = ausgabe.seite_mm(1)
    breite = max(einzug_mm, kurz)
    printer.setFullPage(True)
    printer.setPageLayout(QPageLayout(QPageSize(QSizeF(breite, lang), QPageSize.Millimeter), QPageLayout.Portrait, QMarginsF(0, 0, 0, 0),
                                      QPageLayout.Millimeter))
    p = QPainter()
    if not p.begin(printer):
        return False
    p.setRenderHint(QPainter.Antialiasing)
    p.setRenderHint(QPainter.TextAntialiasing)
    faktor = printer.resolution() / 96.0
    p.scale(faktor, faktor)
    links = mm_zu_px((breite - kurz) * anteil)
    if oben:
        p.translate(links + mm_zu_px(kurz), 0)
        p.rotate(90)
    else:
        p.translate(links, mm_zu_px(lang))
        p.rotate(-90)
    ausgabe.malen(p, 1)
    return p.end()


def umschlag_drucken(eltern, nummer: int, anteil: float, einzug_mm: float, oben: bool, drucker: str, schacht: str) -> bool | None:
    """Zeigt das Druckfenster und druckt die Ausgabe ``nummer``. → ``None`` bei „Abbrechen“, sonst ob der Druck gelang."""
    ausgabe = Ausgabe(None, nummer=nummer)
    printer = QPrinter(QPrinter.HighResolution)
    if drucker:
        printer.setPrinterName(drucker)
    if QPrintDialog(printer, eltern).exec() != QPrintDialog.Accepted:
        return None
    if not schacht or printer.outputFileName() or not shutil.which("lp"):
        return _blatt(printer, ausgabe, anteil, einzug_mm, oben)
    fd, ziel = tempfile.mkstemp(suffix=".pdf")
    os.close(fd)
    try:
        pdf = QPrinter(QPrinter.HighResolution)
        pdf.setOutputFormat(QPrinter.PdfFormat)
        pdf.setOutputFileName(ziel)
        if not _blatt(pdf, ausgabe, anteil, einzug_mm, oben):
            return False
        args = ["lp", "-d", printer.printerName(), "-n", str(max(1, printer.copyCount())), "-o", f"InputSlot={schacht}", ziel]
        return subprocess.run(args, capture_output=True, timeout=WARTEZEIT_S).returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False
    finally:
        if os.path.exists(ziel):
            os.unlink(ziel)
