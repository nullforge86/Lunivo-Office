"""Der Umschlag mit frei wählbaren Angaben: Format, Empfänger und Absender (zeilenweise), Zeichenformat und Lage beider Anschriften. Er lässt sich als
eigenes Dokument setzen (zum Drucken) oder als erste Seite vor ein offenes Dokument stellen."""
from __future__ import annotations

from dataclasses import dataclass

from core.bearbeitung.sitzung import Bearbeitungssitzung
from core.dokument.abschnitte import PageSettings
from core.dokument.dokument import Auswahl, Dokument, Position, neues_dokument
from core.dokument.serienbrief.umschlag import UMSCHLAEGE
from core.geometrie import mm_to_px

# Name → (Breite, Höhe) in mm: die Formate der Sendungen und dazu die amerikanischen
UMSCHLAG_GROESSEN = {**UMSCHLAEGE, "Size 10 (241 × 105 mm)": (241.3, 104.8), "Monarch (191 × 98 mm)": (190.5, 98.4),
                     "C6/C5 (229 × 114 mm)": (229, 114), "B5 (250 × 176 mm)": (250, 176)}

ABSENDER_LINKS_MM, ABSENDER_OBEN_MM = 15.0, 12.0
EMPFAENGER_LINKS_ANTEIL, EMPFAENGER_OBEN_ANTEIL = 0.45, 0.5
PLATZ_RECHTS_MM, PLATZ_UNTEN_MM = 25.0, 15.0           # so viel Blatt bleibt neben und unter einer Anschrift mindestens
RAND_REST_MM = 5.0                                    # rechter und unterer Rand
ABSENDER_PT, EMPFAENGER_PT = 8.0, 12.0
ZEILENHOEHE_JE_PT = 96 / 72 * 1.22


@dataclass(frozen=True)
class UmschlagAngaben:
    """``*_zeichen``: ((Merkmal, Wert), …) des Zeichenformats; ``*_mm``: Lage von der linken oberen Blattecke, ``None`` = automatisch.
    Ein leerer ``absender`` lässt die Absenderanschrift weg."""
    format_name: str
    empfaenger: str
    absender: str = ""
    empfaenger_zeichen: tuple = ()
    absender_zeichen: tuple = ()
    empfaenger_links_mm: float | None = None
    empfaenger_oben_mm: float | None = None
    absender_links_mm: float | None = None
    absender_oben_mm: float | None = None


@dataclass(frozen=True)
class UmschlagLage:
    """Blattgröße und die Lage beider Anschriften in Millimetern."""
    breite_mm: float
    hoehe_mm: float
    absender_links_mm: float
    absender_oben_mm: float
    empfaenger_links_mm: float
    empfaenger_oben_mm: float


def umschlag_lage(a: UmschlagAngaben) -> UmschlagLage:
    """Lage von Absender- und Empfängerfeld auf dem Umschlag berechnen."""
    b, h = UMSCHLAG_GROESSEN[a.format_name]

    def lage(wunsch: float | None, automatisch: float, grenze: float) -> float:
        """Lage aus Wunsch oder automatischem Wert, auf die Grenze beschränkt."""
        return min(max(0.0, automatisch if wunsch is None else wunsch), grenze)
    quer, hoch = b - PLATZ_RECHTS_MM, h - PLATZ_UNTEN_MM
    return UmschlagLage(b, h, lage(a.absender_links_mm, ABSENDER_LINKS_MM, quer), lage(a.absender_oben_mm, ABSENDER_OBEN_MM, hoch),
                        lage(a.empfaenger_links_mm, b * EMPFAENGER_LINKS_ANTEIL, quer), lage(a.empfaenger_oben_mm, h * EMPFAENGER_OBEN_ANTEIL, hoch))


def _zeilen(text: str) -> list[str]:
    """Nichtleere Zeilen des Textes."""
    return [z.strip() for z in text.splitlines() if z.strip()]


def _setzen(s: Bearbeitungssitzung, absatz_id: int, a: UmschlagAngaben) -> PageSettings:
    """Schreibt beide Anschriften in den leeren Absatz am Anfang des ersten Abschnitts → die Seiteneinrichtung des Umschlags."""
    lage = umschlag_lage(a)
    oben, unten = _zeilen(a.absender), _zeilen(a.empfaenger)
    links = min(lage.absender_links_mm, lage.empfaenger_links_mm) if oben else lage.empfaenger_links_mm
    rand_oben = lage.absender_oben_mm if oben else lage.empfaenger_oben_mm
    s.text_einfuegen("\n".join(oben + unten), Position(absatz_id, 0), format={})
    absaetze = s.dokument.abschnitte[0].bloecke[:len(oben) + len(unten)]
    groesse = float(dict(a.absender_zeichen).get("groesse_pt") or ABSENDER_PT)
    for teil, zeichen, einzug in ((absaetze[:len(oben)], {"groesse_pt": ABSENDER_PT, **dict(a.absender_zeichen)}, lage.absender_links_mm - links),
                                  (absaetze[len(oben):], {"groesse_pt": EMPFAENGER_PT, **dict(a.empfaenger_zeichen)}, lage.empfaenger_links_mm - links)):
        if not teil:
            continue
        s.zeichenformat_anwenden(zeichen, Auswahl(Position(teil[0].id, 0), Position(teil[-1].id, teil[-1].laenge)))
        s.absatzformat_anwenden({"abstand_vor": 0, "abstand_nach": 0, "einzug_links": mm_to_px(einzug)}, absatz_ids=[p.id for p in teil])
    if oben and unten:
        abstand = mm_to_px(lage.empfaenger_oben_mm - rand_oben) - len(oben) * groesse * ZEILENHOEHE_JE_PT
        s.absatzformat_anwenden({"abstand_vor": max(0.0, abstand)}, absatz_ids=[absaetze[len(oben)].id])
    return PageSettings(width_mm=lage.breite_mm, height_mm=lage.hoehe_mm, margin_top_mm=rand_oben, margin_bottom_mm=min(RAND_REST_MM, lage.hoehe_mm - rand_oben - 1),
                        margin_left_mm=links, margin_right_mm=RAND_REST_MM)


def umschlag_dokument(a: UmschlagAngaben) -> Dokument:
    """Ein neues Dokument, das nur aus dem Umschlag besteht."""
    neu = neues_dokument()
    s = Bearbeitungssitzung(neu)
    seite = _setzen(s, next(neu.absaetze()).id, a)
    neu.abschnitte[0].seite = seite
    return neu


def umschlag_voranstellen(s: Bearbeitungssitzung, a: UmschlagAngaben) -> int:
    """Stellt den Umschlag als eigenen ersten Abschnitt vor den Text (ein Rückgängig-Schritt)."""
    with s.gruppe("Umschlag hinzufügen"):
        b, h = UMSCHLAG_GROESSEN[a.format_name]
        absatz_id = s.abschnitt_voranstellen(PageSettings(width_mm=b, height_mm=h, margin_top_mm=0, margin_bottom_mm=0, margin_left_mm=0, margin_right_mm=0))
        s.seite_ersetzen(0, _setzen(s, absatz_id, a))
    return 1
