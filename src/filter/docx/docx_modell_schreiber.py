"""DOCX direkt aus dem Dokumentmodell (``core.dokument.Dokument``) schreiben — ohne ``QTextDocument`` und ohne Umwandlung ins bisherige Modell.

Umfang: Absätze mit Formatvorlage (Überschriften, Titel, Untertitel, Zitat), Ausrichtung, Einzügen, Abständen, Zeilenabstand, Seitenumbruch und Hintergrund; Textläufe
mit Schrift, Größe, fett, kursiv, unterstrichen, durchgestrichen, hoch/tief, Farbe, Marker, Kapitälchen, Großbuchstaben und Verweisen; Listen mit allen Ebenen (Zahlenart,
Aufzählungszeichen, Einzug, Neubeginn); Tabellen mit verbundenen Zellen, Spaltenbreiten, Zeilenhöhen, Kopfzeilen, Rahmen, Füllung und senkrechter Ausrichtung samt
verschachtelten Tabellen; Bilder im Text (Alternativtext, JPEG/PNG/GIF/BMP/TIFF im Original, sonst PNG); Seitengröße, Ränder, Kopf- und Fußzeile mit Seitenzahlfeldern;
Titel und Autor.

Dazu: Formen und Textfelder (im Text und frei verankert), Seitenrahmen, Wasserzeichen (Text), Absatzrahmen, Inhaltssteuerelemente (``w:sdt``), Zeichen- und Tabellenvorlagen
und alle Eigenschaften, die der Leser nicht selbst abbildet und als ``docx_roh`` im Modell erhalten hat (``docx_erhalt``).

Alles, was dieser Schreiber nicht abbildet (zum Beispiel Quellen, Bild-Wasserzeichen, Gruppen und verknüpfte Textfelder), meldet ``docx_dokument_daten`` mit ``None``: Der Aufrufer
nimmt dann den bisherigen Weg, damit nichts still verloren geht.

Der Schreiber ist nach Dokumentteilen zerlegt, je Teil eine Datei ``docx_schreiber_*.py``: Zeichen, Absatz, Listen, Objekte, Noten und Kommentare, Tabellen und
Blöcke, Seite, Stile; die gemeinsamen Werte und Hilfen stehen in ``docx_schreiber_hilfen.py``. Hier stehen der Zustand eines Schreiblaufs und der Ablauf."""
from __future__ import annotations

import io

from core.dokument import Dokument
from core.dokument.austausch import IOReport, DocumentIOError
from core.dokument.abschnitte import PageSettings
from filter.docx.docx_schreiber_absatz import SchreiberAbsatz
from filter.docx.docx_schreiber_hilfen import _Nicht, _pruefen
from filter.docx.docx_schreiber_listen import SchreiberListen
from filter.docx.docx_schreiber_noten import SchreiberNoten
from filter.docx.docx_schreiber_objekte import SchreiberObjekte
from filter.docx.docx_schreiber_seite import SchreiberSeite
from filter.docx.docx_schreiber_stile import SchreiberStile
from filter.docx.docx_schreiber_tabelle import SchreiberTabelle
from filter.docx.docx_schreiber_zeichen import SchreiberZeichen
from filter.docx.docx_schutz import schreiben as schutz_schreiben
from filter.docx.docx_abschnittsnamen import schreiben as abschnittsnamen_schreiben
from filter.docx.docx_schemas import schreiben as schemas_schreiben


class _Schreiber(SchreiberZeichen, SchreiberAbsatz, SchreiberListen, SchreiberObjekte, SchreiberNoten, SchreiberTabelle, SchreiberSeite, SchreiberStile):
    """Schreibt das Dokumentmodell als DOCX; die Teile stecken in den Basisklassen."""
    def __init__(self, dok: Dokument, page: PageSettings, meta: dict):
        """Legt das Objekt mit den übergebenen Angaben an."""
        import docx
        self.dok, self.page, self.meta = dok, page, meta
        self.d = docx.Document()
        self.report = IOReport()
        self.listen_num: dict[int, int] = {}              # Listen-Id → numId
        self.abstrakt: dict[int, int] = {}
        self.bilder = 0
        self._numbering = None
        self._eigene_stile: set[str] = set()
        self.kommentar_laeufe: dict[int, list] = {}       # Kommentar-Id → Läufe, über die er reicht
        self.noten_ids: dict[str, dict[int, int]] = {"f": {}, "e": {}}      # Art → (Noten-Id im Modell → Nummer in der Datei)
        self.marken_offen: dict[str, int] = {}             # Textmarke → Nummer, solange sie im Absatz offen ist
        self.marken_fertig: set[str] = set()               # jede Textmarke gibt es in einer Datei nur einmal
        self.marken_zaehler = 0
        self.aend_zaehler = 0
        self.wz_zaehler = 0
        self.nicht_gespeichert: set[str] = set()
        self.frei_nach_anker: dict[int, list] = {}
        for o in dok.objekte.values():
            self.frei_nach_anker.setdefault(o.anker, []).append(o)

    def schreiben(self) -> bytes:
        """Dokument aufbauen und als Bytes liefern."""
        d = self.d
        body = d.element.body
        for kind in list(body):
            if kind.tag.endswith("}p") or kind.tag.endswith("}tbl"):
                body.remove(kind)
        self.stile()
        abschnitte = self.dok.abschnitte
        for k, ab in enumerate(abschnitte):
            self.page = ab.seite                                        # Tabellenbreiten richten sich nach der Seite des Abschnitts
            self.bloecke(d, ab.bloecke)
            vorher = abschnitte[k - 1].seite if k else None
            if k < len(abschnitte) - 1:
                self._abschnittsende(ab, k, vorher)
            else:
                self.seite_einrichten(d.sections[-1], ab.seite, ab.beginn, k, vorher)
        self._noten_teile()
        self._kommentare()
        if not d.paragraphs or body.xpath("./*[not(self::w:sectPr)][last()]")[-1].tag.endswith("}tbl"):
            d.add_paragraph()
        schutz_schreiben(self.dok, d.settings.element)
        abschnittsnamen_schreiben(self.dok, d.settings.element)
        schemas_schreiben(self.dok, d.settings.element)
        d.core_properties.title = self.meta.get("title", "") or ""
        d.core_properties.author = self.meta.get("author", "") or "Lunivo Writer"
        sprache = self.meta.get("sprache") or str(getattr(self.page, "silben_sprache", "") or "").replace("_", "-")
        if sprache:
            from docx.oxml.ns import qn
            rpr = d.styles.element.find(qn("w:docDefaults") + "/" + qn("w:rPrDefault") + "/" + qn("w:rPr"))
            if rpr is not None:
                lang = rpr.find(qn("w:lang"))
                if lang is None:
                    from docx.oxml import OxmlElement
                    lang = OxmlElement("w:lang")
                    rpr.append(lang)
                lang.set(qn("w:val"), sprache)
        aus = io.BytesIO()
        d.save(aus)
        return aus.getvalue()


def docx_dokument_daten(dok: Dokument, page, meta: dict | None = None) -> tuple[bytes, IOReport]:
    """Baut die DOCX-Datei im Speicher. Wirft ``DocumentIOError``, wenn das Dokument etwas enthält, das dieser Schreiber nicht abbildet (kein Rückfallweg)."""
    meta = meta or {}
    try:
        _pruefen(dok, page, meta)
        s = _Schreiber(dok, page, meta)
        daten = s.schreiben()
    except _Nicht as e:
        raise DocumentIOError(f"Das Dokument enthält etwas, das Lunivo noch nicht als DOCX schreiben kann: {e}.") from e
    return daten, s.report
