"""Dateien als ``core.dokument.Dokument`` laden — ausschließlich über die Qt-freien Leser (DOCX, ODT, RTF, TXT).

Es gibt keinen Rückfallweg: Enthält eine Datei etwas, das der Leser noch nicht abbildet, wird das mit einer klaren Meldung gesagt und die Datei nicht
geöffnet (``DocumentIOError``). Fehlende Fähigkeiten gehören in den jeweiligen Qt-freien Leser, nicht in einen zweiten Weg."""
from __future__ import annotations

import os
from dataclasses import dataclass

from core.dokument import Dokument
import framework.dokumentverwaltung.dateizugriff.dateiformate as D
from core.dokument.austausch import DocumentIOError, IOReport
from filter.txt import dokument_laden
from filter.odt import lese_odt_dokument
from filter.rtf import lese_rtf_dokument
from filter.docx import lese_docx_dokument


@dataclass
class ModellGeladen:
    """Geladenes Dokument mit den Seiteneinstellungen des ersten Abschnitts."""
    document: Dokument
    page: object            # ``PageSettings`` des ersten Abschnitts
    meta: dict
    report: object          # ``IOReport``: was nicht übernommen wurde


def lade_modell(path: str, kennwort: str | None = None) -> ModellGeladen:
    """Datei laden und als Dokument liefern. Wirft ``DocumentIOError``."""
    if not os.path.isfile(path):
        raise DocumentIOError(f"Die Datei „{path}“ existiert nicht.")
    endung = D.ext(path)
    if endung in (".txt", ".text", ""):
        dok, seite = dokument_laden(path)
        return ModellGeladen(dok, seite, {}, IOReport())
    if endung in (".docx", ".dotx", ".docm"):
        return _docx(path, endung, kennwort)
    if endung in (".odt", ".fodt"):
        D._kopf_pruefen(path, endung)
        dok, page, meta, rep = lese_odt_dokument(path, flach=endung == ".fodt")
        return ModellGeladen(dok, page, meta, rep)
    if endung == ".rtf":
        D._kopf_pruefen(path, ".rtf")
        gelesen = lese_rtf_dokument(path)
        if gelesen is None:
            raise DocumentIOError("Die RTF-Datei enthält Inhalt, den Lunivo noch nicht abbilden kann (zum Beispiel Bilder in Kopf- oder Fußzeilen).")
        dok, page, meta, rep = gelesen
        return ModellGeladen(dok, page, meta, rep)
    if endung in D.NICHT_UNTERSTUETZT:
        raise DocumentIOError(f"Das alte Format {D.NICHT_UNTERSTUETZT[endung]} wird nicht mehr unterstützt. Bitte die Datei im "
                              "ursprünglichen Programm als DOCX speichern und dann in Lunivo öffnen.")
    raise DocumentIOError(f"Das Format „{endung or 'ohne Endung'}“ kann nicht geöffnet werden. Unterstützt: DOCX, ODT, RTF, TXT.")


def _docx(path: str, endung: str, kennwort: str | None) -> ModellGeladen:
    """DOCX (auch DOTX, DOCM und kennwortgeschützt) mit dem Qt-freien Leser; ohne Rückfall."""
    import tempfile
    with tempfile.TemporaryDirectory(prefix="lunivo-") as tmp:
        quelle = path
        if endung in (".dotx", ".docm"):
            D._kopf_pruefen(path, endung)
            quelle = D._als_docx(path, os.path.join(tmp, "dokument.docx"))
        verschluesselt = D._verschluesselt(quelle)
        if verschluesselt:
            klar = os.path.join(tmp, "klar.docx")
            D._entschluesseln(quelle, kennwort, klar)
            quelle = klar
        dok, page, meta, rep = lese_docx_dokument(quelle)
    if verschluesselt:
        meta["kennwort"] = kennwort
    if endung == ".docm":
        rep.warn("Makros aus der DOCM-Datei werden nicht ausgeführt und beim Speichern nicht übernommen.")
    return ModellGeladen(dok, page, meta, rep)
