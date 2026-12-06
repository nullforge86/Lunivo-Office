"""Das ``core.dokument.Dokument`` in die Bytes einer Datei umwandeln (DOCX, ODT, RTF, TXT) über die Qt-freien Schreiber. Es gibt keinen Rückfallweg.

Hier entsteht nur der Inhalt der Datei. Geschrieben (sicherer Austausch, Sicherungskopie, Kennwort) wird im Framework
(``framework.dokumentverwaltung.dateizugriff``). PDF entsteht nicht hier, sondern über ``filter/pdf/pdf_ausgabe.py``."""
from __future__ import annotations

from core.dokument import Dokument
from core.dokument.austausch import DocumentIOError, IOReport
from core.dokument.schutz import von_dokument as schutz_von_dokument
from filter.txt.txt_modell import dokument_als_text
from filter.odt import odt_modell_daten
from filter.rtf import rtf_modell_daten
from filter.docx import docx_dokument_daten


def meta_aus_dokument(neu: Dokument, meta: dict | None = None) -> dict:
    """Das Meta-Wörterbuch der Schreiber aus den Zusatzdaten des Dokuments; Einträge, die das Dokument nicht kennt, bleiben aus ``meta`` erhalten."""
    aus = dict(meta or {})
    aus["kommentare"] = {k.id: {"autor": k.autor, "initialen": k.initialen, "datum": k.datum, "text": k.text, "geloest": k.geloest,
                                **({"antwort_auf": k.antwort_auf} if k.antwort_auf is not None else {})} for k in neu.kommentare.values()}
    aus["noten"] = {art: {n.id: n.text for n in noten.values()} for art, noten in neu.noten.items()}
    aus["quellen"] = [dict(q) for q in neu.quellen]
    aus.update(neu.eigenschaften)
    return aus


def dokument_daten(path: str, modell: Dokument, page, meta: dict | None = None) -> tuple[bytes, IOReport, str | None]:
    """Der Inhalt der Datei ``path`` (das Format folgt der Endung): → (Bytes, Bericht des Schreibers, Kennwort zum Verschlüsseln oder ``None``).
    Wirft ``DocumentIOError`` für PDF und unbekannte Formate. Das Kennwort gilt nur für DOCX."""
    angaben = meta_aus_dokument(modell, meta)
    endung = path.lower().rsplit(".", 1)[-1] if "." in path else ""
    if endung == "pdf":
        raise DocumentIOError("PDF wird über die PDF-Ausgabe der Oberfläche geschrieben, nicht über das Speichern des Dokuments.")
    if endung == "txt":
        daten, hinweise = dokument_als_text(modell, page)
        bericht = IOReport()
        for h in hinweise:
            bericht.warn(h)
        if schutz_von_dokument(modell).aktiv:
            bericht.warn("Der Dokumentschutz wird in reinem Text nicht gespeichert.")
        return daten, bericht, None
    if endung == "odt":
        daten, bericht = odt_modell_daten(modell, page, angaben)
        return daten, bericht, None
    if endung == "rtf":
        daten, bericht = rtf_modell_daten(modell, page, angaben)
        return daten, bericht, None
    if endung == "docx":
        daten, bericht = docx_dokument_daten(modell, page, angaben)
        return daten, bericht, angaben.get("kennwort")
    raise DocumentIOError(f"Das Format „{endung}“ kann nicht gespeichert werden.")
