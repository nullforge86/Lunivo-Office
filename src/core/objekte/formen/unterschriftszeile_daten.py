"""Unterschriftszeile (Einfügen ▸ Unterschrift ▸ Unterschriftszeile): ein Platzhalter, wo unterschrieben wird, wie die Unterschriftszeile in Word.

Über einer Linie bleibt Platz für die Unterschrift, links steht ein „X“, unter der Linie Name und Funktion des Unterzeichners. Alles ist ein einziger
gefüllter Umriss (Glyphen und die Linie als schmales Rechteck), also eine freie Form wie eine getippte Unterschrift: Bildschirm, PDF, Druck und DOCX zeigen
ihn gleich, auch ohne die Schrift. Erkannt wird der Platzhalter an seinem Alternativtext (``ZEILE_KENNUNG`` vorn), denn den behält auch eine DOCX-Datei.

Unterschrieben wird mit einer zweiten freien Form (oder einem Bild) über der Linie: ``unterschrift_lage`` rechnet ihre Lage und Größe aus der Lage
und Größe der Zeile; die Maße unten gelten für die Zeile in ihrer eingefügten Größe und wachsen mit, wenn sie größer gezogen wurde."""
from __future__ import annotations

from collections.abc import Mapping

from core.formatierung.schrift import PX_JE_PT, standard_engine
from core.objekte.formen.unterschrift_daten import ARTEN, Anweisung, koordinaten
from core.textsatz import FontSpec

ZEILE_KENNUNG = "Unterschriftszeile"      # Anfang des Alternativtextes eines Platzhalters
ZEILE_ART = "zeile"                       # Kennzeichen ``unterschrift`` in den Formdaten
ZEILE_SCHRIFT = "Liberation Sans"
ZEILE_BREITE = 240.0                      # Bildpunkte (gut 6 cm)
ZEILE_RAUM = 60.0                         # Platz über der Linie für die Unterschrift
ZEILE_LINIE = 1.0                         # Dicke der Linie
ZEILE_LUFT = 4.0                          # Abstand zwischen Linie und „X“ bzw. Text
ZEILE_KREUZ = "X"
ZEILE_KREUZ_PT = 14.0
ZEILE_KREUZ_BREITE = 24.0                 # so weit rechts beginnt die Unterschrift (hinter dem „X“)
ZEILE_TEXT_PT = 9.0                       # Name und Funktion
ZEILE_ZEILENABSTAND = 1.25                # Abstand der Grundlinien von Name und Funktion, in Schriftgrößen
ZEILE_UNTERLAENGE = 0.3                   # Platz unter der letzten Grundlinie, in Schriftgrößen
ZEILE_TOLERANZ = 1.0                      # Bildpunkte: so genau muss eine Unterschrift auf der Linie sitzen, um als ihre zu gelten

_TEXT_PX = ZEILE_TEXT_PT * PX_JE_PT
_GRUND_NAME = ZEILE_RAUM + ZEILE_LINIE + ZEILE_LUFT + _TEXT_PX
_GRUND_FUNKTION = _GRUND_NAME + _TEXT_PX * ZEILE_ZEILENABSTAND
ZEILE_HOEHE = _GRUND_FUNKTION + _TEXT_PX * ZEILE_UNTERLAENGE              # immer gleich hoch: die Linie steht bei jeder Zeile am selben Anteil


def _text(text: str, groesse_pt: float, grundlinie: float) -> list[Anweisung]:
    """Ein Text als Glyphenumrisse ab dem linken Rand; ist er breiter als die Zeile, wird die Schrift kleiner."""
    text = " ".join(str(text).split())
    if not text:
        return []
    ops = standard_engine().glyphen_pfad(text, FontSpec(ZEILE_SCHRIFT, groesse_pt), 0.0, grundlinie)
    rechts = max((x for x, _y in koordinaten(ops)), default=0.0)
    if rechts > ZEILE_BREITE:
        ops = standard_engine().glyphen_pfad(text, FontSpec(ZEILE_SCHRIFT, groesse_pt * ZEILE_BREITE / rechts), 0.0, grundlinie)
    return list(ops)


def unterschriftszeile(name: str, funktion: str, farbe: str) -> tuple[float, float, dict]:
    """Der Platzhalter: Größe im Dokument (Bildpunkte) und die Daten seiner freien Form, gefüllt in ``farbe``."""
    linie_unten = ZEILE_RAUM + ZEILE_LINIE
    ops: list[Anweisung] = _text(ZEILE_KREUZ, ZEILE_KREUZ_PT, ZEILE_RAUM - ZEILE_LUFT)
    ops += [("M", 0.0, ZEILE_RAUM), ("L", ZEILE_BREITE, ZEILE_RAUM), ("L", ZEILE_BREITE, linie_unten), ("L", 0.0, linie_unten), ("Z",)]
    ops += _text(name, ZEILE_TEXT_PT, _GRUND_NAME) + _text(funktion, ZEILE_TEXT_PT, _GRUND_FUNKTION)

    def norm(o: Anweisung) -> list:
        """Eine Anweisung in Anteilen der Zeile."""
        return [o[0]] + [v / ZEILE_BREITE if i % 2 == 0 else v / ZEILE_HOEHE for i, v in enumerate(o[1:])]
    daten = {"form": "freiform", "pfad_norm": [norm(o) for o in ops], "fuell": farbe, "linie": "", "strich": 0.0, "text": "", "unterschrift": ZEILE_ART}
    return ZEILE_BREITE, ZEILE_HOEHE, daten


def zeile_alt(name: str, funktion: str) -> str:
    """Alternativtext des Platzhalters: ``ZEILE_KENNUNG``, dahinter Name und Funktion."""
    angaben = ", ".join(t for t in (" ".join(str(name).split()), " ".join(str(funktion).split())) if t)
    return f"{ZEILE_KENNUNG}: {angaben}" if angaben else ZEILE_KENNUNG


def ist_zeile(alt_text: str) -> bool:
    """Ist das Objekt mit diesem Alternativtext ein Platzhalter für eine Unterschrift?"""
    return str(alt_text).startswith(ZEILE_KENNUNG)


def unterschrift_lage(x: float, y: float, breite: float, hoehe: float, u_breite: float, u_hoehe: float) -> tuple[float, float, float, float, float]:
    """Lage und Größe einer Unterschrift (``u_breite`` × ``u_hoehe``) auf der Zeile, die bei ``x``, ``y`` steht und ``breite`` × ``hoehe`` groß ist
    (gleicher Bezug): hinter dem „X“, unten auf der Linie, höchstens so groß wie der Platz darüber. → (x, y, Breite, Höhe, Verkleinerung)."""
    fx, fy = breite / ZEILE_BREITE, hoehe / ZEILE_HOEHE
    faktor = min(1.0, (ZEILE_BREITE - ZEILE_KREUZ_BREITE) * fx / max(u_breite, 1.0), ZEILE_RAUM * fy / max(u_hoehe, 1.0))
    b, h = u_breite * faktor, u_hoehe * faktor
    return x + ZEILE_KREUZ_BREITE * fx, y + ZEILE_RAUM * fy - h, b, h, faktor


def auf_zeile(zeile: tuple[float, float, float, float], objekt: tuple[float, float, float, float]) -> bool:
    """Sitzt das Objekt (x, y, Breite, Höhe) als Unterschrift auf der Zeile (x, y, Breite, Höhe; gleicher Bezug): beginnt hinter dem „X“ und steht
    unten auf der Linie?"""
    zx, zy, zb, zh = zeile
    ox, oy, _ob, oh = objekt
    fx, fy = zb / ZEILE_BREITE, zh / ZEILE_HOEHE
    return abs(ox - (zx + ZEILE_KREUZ_BREITE * fx)) <= ZEILE_TOLERANZ and abs(oy + oh - (zy + ZEILE_RAUM * fy)) <= ZEILE_TOLERANZ


def verkleinert(daten: Mapping, faktor: float) -> dict:
    """Formdaten einer gezeichneten Unterschrift, die um ``faktor`` kleiner auf die Zeile kommt: der Strich wird mit dünner."""
    neu = dict(daten)
    if neu.get("unterschrift") == ARTEN[0]:
        neu["strich"] = float(neu.get("strich") or 0.0) * faktor
    return neu
