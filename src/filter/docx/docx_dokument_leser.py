"""DOCX direkt in das Dokumentmodell (``core.dokument.Dokument``) lesen — ohne ``QTextDocument`` und ohne das bisherige Modell als Zwischenschritt.

Gelesen werden: Absätze mit ihrem wirksamen Format (Docdefaults, Formatvorlagenkette, direkte Angaben: Ausrichtung, Einzüge, Abstände, Zeilenabstand, Seitenumbruch,
Hintergrund) und der Überschriftenvorlage; Textläufe mit wirksamem Zeichenformat (Schrift, Größe, fett, kursiv, unterstrichen, durchgestrichen, hoch/tief, Farbe,
Marker, Kapitälchen, Großbuchstaben) und Verweisen; Listen aus ``numbering.xml`` mit allen Ebenen; Tabellen mit verbundenen Zellen (Spalten und Zeilen), Spaltenbreiten,
Zeilenhöhen, Kopfzeilen, Rahmen, Füllung und senkrechter Ausrichtung samt verschachtelten Tabellen; Bilder im Text mit Alternativtext; Seitengröße, Ränder, Kopf- und
Fußzeile mit Seitenzahlfeldern; Titel und Autor.

Dazu: Formen und Textfelder (im Text und frei verankert), Seitenrahmen, Wasserzeichen (Text), Absatzrahmen, Inhaltssteuerelemente (``w:sdt``), Zeichen- und Tabellenvorlagen;
alles, was der Leser nicht selbst abbildet (unbekannte Eigenschaften an Läufen, Absätzen, Tabellen, Zellen, Zeilen und Abschnitten), bleibt als ``docx_roh`` im Modell erhalten
(``docx_erhalt``); die Regeln dafür stehen in ``core/dokument/austausch/kompatibilitaet.py``.

Trifft der Leser auf etwas, das er weder abbildet noch erhalten kann (Gruppen und verknüpfte Textfelder, Bild-Wasserzeichen und andere VML-Objekte, Elemente mit Verweisen auf
andere Teile der Datei, Tabellen in Steuerelementen, Textmarken ohne Inhalt, Abschnitte in Absätzen …), gibt ``lese_docx_dokument`` ``None`` zurück und der Aufrufer liest mit
dem bisherigen Weg: Es wird nie ein Dokument unvollständig gelesen.

Der Leser ist nach Dokumentteilen zerlegt, je Teil eine Datei ``docx_leser_*.py``: Noten und Kommentare, Formate, Listen, Objekte, Absatz, Tabellen und Blöcke,
Seite; die gemeinsamen Werte und Hilfen stehen in ``docx_leser_hilfen.py``. Hier stehen der Zustand eines Leselaufs und der Ablauf."""
from __future__ import annotations

from core.dokument import Abschnitt, Absatz, Tabelle, neues_dokument
from core.dokument.austausch import IOReport, hinweis_erhalten, DocumentIOError
from core.dokument.abschnitte import PageSettings
from core.formatvorlagen import eingebaute_vorlagen
from filter.docx.docx_leser_absatz import LeserAbsatz
from filter.docx.docx_leser_formate import LeserFormate
from filter.docx.docx_leser_hilfen import _W, _Nicht, _Stile, _name
from filter.docx.docx_leser_listen import LeserListen
from filter.docx.docx_leser_noten import LeserNoten
from filter.docx.docx_leser_objekte import LeserObjekte
from filter.docx.docx_leser_seite import LeserSeite
from filter.docx.docx_leser_tabelle import LeserTabelle
from filter.docx.docx_schutz import lesen as schutz_lesen
from filter.docx.docx_abschnittsnamen import lesen as abschnittsnamen_lesen
from filter.docx.docx_schemas import lesen as schemas_lesen
from filter.docx.import_grenzen import pruefe_paket


class _Leser(LeserNoten, LeserFormate, LeserListen, LeserObjekte, LeserAbsatz, LeserTabelle, LeserSeite):
    """Liest ein DOCX in das Dokumentmodell; die Teile stecken in den Basisklassen."""
    def __init__(self, pfad: str):
        """Legt das Objekt mit den übergebenen Angaben an."""
        import docx
        self.d = docx.Document(pfad)
        self._bezugsteil = self.d.part                    # der Teil, dessen Beziehungen gerade gelten (Dokument, Kopf- oder Fußzeile)
        self.hf_bilder: list = []
        self.stile = _Stile(self.d.styles.element)
        self.dok = neues_dokument()
        self.dok.abschnitte[0].bloecke = []
        self.report = IOReport()
        self.nummern = self._nummerierung()
        self.listen: dict = {}
        self.vorlagen = False
        self.initiale_wartet = None                     # großer Buchstabe einer Initiale (``dropCap``), der zum nächsten Absatz gehört
        self.umbruch_naechster = False                  # Seitenumbruch am Ende eines Absatzes: der nächste beginnt auf neuer Seite
        self.bilder = 0
        self.standard_stil = self.stile.standard
        self.noten_text = {"f": self._noten_lesen("footnotes"), "e": self._noten_lesen("endnotes")}
        self.kommentar_geloest: set = set()
        self._thema_cache = None
        self.kommentar_quelle = self._kommentare_lesen()
        self.kommentar_modell: dict[str, int] = {}          # Kommentar-Nummer der Datei → Id im Modell
        self.offene_kommentare: list[str] = []
        self.frei: list = []                                  # frei verankerte Objekte des Absatzes in Arbeit
        self.in_tabelle = 0
        self.marken: dict[str, list] = {}                    # offene Textmarken: Nummer → [Name, hat Inhalt]
        self.feld: dict | None = None                        # offenes Feld: {"instr", "phase"}
        self.vorlagen_eigen: dict[str, str] = {}             # Stil-Id → Name der Vorlage im Modell
        self.sdt_zaehler = 0                                 # Inhaltssteuerelemente: laufende Nummer (Gruppe)
        self.wasserzeichen: dict | None = None               # Wasserzeichen aus der Kopfzeile des Abschnitts in Arbeit

    def _ordnen(self, bloecke: list) -> list:
        """Vor jeder Tabelle und am Ende eines Abschnitts steht ein Absatz."""
        ordnung: list = []
        for b in bloecke:
            if isinstance(b, Tabelle) and (not ordnung or isinstance(ordnung[-1], Tabelle)):
                ordnung.append(Absatz(self.dok.neue_id()))
            ordnung.append(b)
        if not ordnung or isinstance(ordnung[-1], Tabelle):
            ordnung.append(Absatz(self.dok.neue_id()))
        return ordnung

    def lesen(self):
        """Dokument einlesen."""
        body = self.d.element.body
        teile: list[list] = []
        aktuell: list = []
        for kind in body:
            n = _name(kind)
            if n == "p":
                ini = self.initiale_lesen(kind)
                if ini is not None:                                     # Initiale: der Buchstabe kommt in den folgenden Absatz
                    self.initiale_wartet = ini
                    continue
                aktuell.append(self.absatz(kind, ende_ok=True))
                if kind.find(f"{_W}pPr/{_W}sectPr") is not None:        # der Absatz beschließt einen Abschnitt
                    teile.append(aktuell)
                    aktuell = []
            elif n == "tbl":
                aktuell.extend(self._tabelle_sicher(kind))
            elif n == "sdt":
                aktuell.extend(self._sdt_bloecke(kind))
            elif n in ("sectPr", "proofErr", "bookmarkStart", "bookmarkEnd"):
                self._textmarke_auf_blockebene(kind, n)
                continue
            else:
                aktuell.extend(self._fremder_block(kind, n))
        teile.append(aktuell)
        if len(teile) > len(self.d.sections):                         # mehr Abschnittsenden als Abschnitte (Wechsel in Rahmen o. Ä.): der Rest gehört zum letzten Abschnitt
            rest = [b for t in teile[len(self.d.sections) - 1:] for b in t]
            teile = teile[:len(self.d.sections) - 1] + [rest]
            self.report.warn("Die Abschnittseinteilung der Datei war uneinheitlich; überzählige Abschnittswechsel wurden nicht übernommen.")
        elif len(teile) < len(self.d.sections):
            self.report.warn("Die Datei beschreibt mehr Abschnitte, als Text enthält; die leeren Abschnitte wurden nicht übernommen.")
        dok = self.dok
        seiten: list[PageSettings] = []
        for i, bloecke in enumerate(teile):
            page, beginn = self.seite(i, seiten[-1] if seiten else None)
            seiten.append(page)
            ordnung = self._ordnen(bloecke)
            if i == 0:
                dok.abschnitte[0].bloecke, dok.abschnitte[0].seite = ordnung, page
            else:
                dok.abschnitte.append(Abschnitt(dok.neue_id(), ordnung, page, beginn))
        for abschnitt, name in zip(dok.abschnitte, abschnittsnamen_lesen(self.d.settings.element)):
            abschnitt.name = name
        page = seiten[0]
        if self.vorlagen:
            dok.vorlagen.update(eingebaute_vorlagen())
        z = self._zeichenformat(self.standard_stil, None, None)
        dok.standardformat = {"schrift": z.get("schrift") or "Liberation Sans", "groesse_pt": z.get("groesse_pt") or 11.0}
        grund_absatz, _direkt = self._absatzformat(self.standard_stil, None)           # Absatzabstände der Grundvorlage: gelten auch für Kopf- und Fußzeile
        kopffuss = {k: grund_absatz[k] for k in ("abstand_nach", "zeilenabstand_art", "zeilenabstand") if k in grund_absatz}
        if kopffuss:
            dok.standardformat["kopffuss"] = kopffuss
        kern = self.d.core_properties
        meta = {"title": kern.title or "", "author": kern.author or ""}
        dok.eigenschaften.update({k: v for k, v in meta.items() if v})
        schutz = schutz_lesen(self.d.settings.element)
        if schutz:
            dok.eigenschaften["schutz"] = schutz
        schemas = schemas_lesen(self.d.settings.element)
        if schemas:
            dok.eigenschaften["xml_schemas"] = schemas
        hinweis = hinweis_erhalten(dok)
        if hinweis:
            self.report.warn(hinweis)
        return dok, page, meta, self.report


def lese_docx_dokument(path: str):
    """→ ``(Dokument, PageSettings, meta, IOReport)``. Wirft ``DocumentIOError``, auch wenn die Datei etwas enthält, das dieser Leser noch nicht abbildet
    (es gibt keinen Rückfallweg; die Meldung nennt die Stelle, damit sie hier ergänzt werden kann)."""
    pruefe_paket(path, "DOCX")
    try:
        return _Leser(path).lesen()
    except _Nicht as e:
        raise DocumentIOError(f"Die DOCX-Datei enthält etwas, das Lunivo noch nicht abbilden kann: {e}.") from e
