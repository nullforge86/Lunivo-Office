"""Unterschrift (Einfügen ▸ Unterschrift): ordnet die Bedienung den Befehlen des Frameworks zu und führt die Liste der gespeicherten Unterschriften.

Gezeichnete und getippte Unterschriften macht der Kern zu einer freien Form (``framework.befehle.objekte``: ``unterschrift_zeichnung``,
``unterschrift_schriftzug``); ein Unterschriftbild bleibt ein Bild. Gespeichert wird nur auf diesem Rechner, in den Einstellungen unter ``SCHLUESSEL``:
eine Liste, neueste zuerst, je Eintrag Art, Größe im Dokument und die Formdaten bzw. das Bild als PNG (Base64).

Die Unterschriftszeile ist ein Platzhalter mit Name und Funktion des Unterzeichners; ``unterschreiben`` setzt eine Unterschrift über ihre Linie."""
from __future__ import annotations

import base64
import binascii
from collections.abc import Mapping, Sequence
from dataclasses import dataclass

from framework.befehle.objekte import (ist_unterschriftszeile, unterschreiben as _unterschreiben, unterschrift_einpassen, unterschrift_schriftzug,
    unterschrift_zeichnung, unterschriftszeile, unterschriftszeile_einfuegen)
from framework.schnittstellen.datentypen import Daten, Unterschriftform, auftauen, einfrieren
from framework.schnittstellen.programm import Einstellungen
from framework.zeichnen import unterschrift as _vorschau

SCHLUESSEL = "einfuegen/unterschriften"
FORM, BILD = "form", "bild"


@dataclass(frozen=True)
class GespeicherteUnterschrift:
    """Eine gespeicherte Unterschrift: ``FORM`` (gezeichnet oder getippt; ``daten`` sind die Formdaten) oder ``BILD`` (``png``), dazu die Größe im
    Dokument in Bildpunkten."""
    art: str
    breite: float
    hoehe: float
    daten: Mapping[str, Daten]
    png: bytes


# ---- Unterschriften aus Zeichnung, Name und Bild ------------------------------------------------------------------------------------
def _als_form(form: Unterschriftform | None) -> GespeicherteUnterschrift | None:
    """Die freie Form des Kerns als Unterschrift der Oberfläche."""
    return None if form is None else GespeicherteUnterschrift(FORM, form.breite, form.hoehe, form.daten, b"")


def zeichnung(striche: Sequence[Sequence[tuple[float, float]]], staerke_pt: float, farbe: str) -> GespeicherteUnterschrift | None:
    """Die gezeichneten Striche (Bildpunkte der Zeichenfläche) als freie Form; ``None`` ohne Striche."""
    return _als_form(unterschrift_zeichnung(striche, staerke_pt, farbe))


def schriftzug(text: str, schrift: str, farbe: str) -> GespeicherteUnterschrift | None:
    """Der getippte Name als freie Form; ``None`` ohne sichtbare Zeichen."""
    return _als_form(unterschrift_schriftzug(text, schrift, farbe))


def bild_groesse(breite_px: float, hoehe_px: float) -> tuple[float, float]:
    """Größe eines Unterschriftbildes von ``breite_px`` × ``hoehe_px`` Bildpunkten im Dokument."""
    return unterschrift_einpassen(breite_px, hoehe_px)


def bild(png: bytes, breite_px: float, hoehe_px: float) -> GespeicherteUnterschrift:
    """Ein Unterschriftbild (PNG mit ``breite_px`` × ``hoehe_px`` Bildpunkten) in seiner Größe im Dokument."""
    b, h = bild_groesse(breite_px, hoehe_px)
    return GespeicherteUnterschrift(BILD, b, h, einfrieren({}), bytes(png))


def formdaten(u: GespeicherteUnterschrift) -> dict:
    """Die Daten der freien Form als eigene, veränderbare Kopie (zum Einfügen)."""
    return dict(auftauen(u.daten))


def vorschau(u: GespeicherteUnterschrift, faktor: float) -> tuple[int, int, bytes]:
    """Eine gezeichnete oder getippte Unterschrift so, wie das Dokument sie zeigt, als Rasterbild (Breite, Höhe, RGBA) im Maßstab ``faktor``."""
    r = _vorschau(u.daten, u.breite, u.hoehe, faktor)
    return r.breite, r.hoehe, bytes(r.daten)


# ---- Unterschriftszeile ------------------------------------------------------------------------------------------------------------
def zeile(name: str, funktion: str, farbe: str) -> GespeicherteUnterschrift:
    """Der Platzhalter als Form (für die Vorschau des Fensters)."""
    return _als_form(unterschriftszeile(name, funktion, farbe))


def zeile_einfuegen(kennung: int, name: str, funktion: str, farbe: str) -> int | None:
    """Den Platzhalter an der Schreibmarke einfügen. → Id des Objekts."""
    return unterschriftszeile_einfuegen(kennung, name, funktion, farbe)


def ist_zeile(kennung: int, objekt_id: int) -> bool:
    """Ist das frei positionierte Objekt ein Platzhalter für eine Unterschrift?"""
    return ist_unterschriftszeile(kennung, objekt_id)


def unterschreiben(kennung: int, zeile_id: int, u: GespeicherteUnterschrift, alt: str) -> int | None:
    """Die Unterschrift über die Linie der Zeile ``zeile_id`` setzen (eine dort schon sitzende ersetzt sie). → Id der Unterschrift."""
    if u.art == FORM:
        return _unterschreiben(kennung, zeile_id, "form", u.breite, u.hoehe, None, u.daten, alt)
    return _unterschreiben(kennung, zeile_id, "bild", u.breite, u.hoehe, u.png, u.daten, alt)


# ---- Gespeicherte Unterschriften ---------------------------------------------------------------------------------------------------
def _lesen(e: Mapping) -> GespeicherteUnterschrift | None:
    """Ein Eintrag der Einstellungen; ``None``, wenn er nicht lesbar ist."""
    try:
        art, b, h = str(e["art"]), float(e["breite"]), float(e["hoehe"])
        if art == FORM and isinstance(e.get("daten"), Mapping):
            return GespeicherteUnterschrift(FORM, b, h, einfrieren(e["daten"]), b"")
        if art == BILD and isinstance(e.get("png"), str):
            return GespeicherteUnterschrift(BILD, b, h, einfrieren({}), base64.b64decode(e["png"], validate=True))
    except (KeyError, TypeError, ValueError, binascii.Error):
        pass
    return None


def _eintrag(u: GespeicherteUnterschrift) -> dict:
    """Der Eintrag für die Einstellungen."""
    e = {"art": u.art, "breite": u.breite, "hoehe": u.hoehe}
    if u.art == FORM:
        e["daten"] = auftauen(u.daten)
    else:
        e["png"] = base64.b64encode(u.png).decode("ascii")
    return e


def gespeicherte(einstellungen: Einstellungen) -> tuple[GespeicherteUnterschrift, ...]:
    """Die gespeicherten Unterschriften, neueste zuerst."""
    liste = einstellungen.get(SCHLUESSEL, [])
    if not isinstance(liste, Sequence) or isinstance(liste, str):
        return ()
    return tuple(u for u in (_lesen(e) for e in liste if isinstance(e, Mapping)) if u is not None)


def speichern(einstellungen: Einstellungen, u: GespeicherteUnterschrift, hoechstens: int) -> None:
    """Die Unterschrift vorn in die Liste setzen (eine gleiche fällt weg); mehr als ``hoechstens`` behält die Liste nicht."""
    alte = [x for x in gespeicherte(einstellungen) if _eintrag(x) != _eintrag(u)]
    einstellungen.set(SCHLUESSEL, [_eintrag(x) for x in [u] + alte][:max(1, int(hoechstens))])


def vergessen(einstellungen: Einstellungen, index: int) -> None:
    """Die gespeicherte Unterschrift an der Stelle ``index`` entfernen."""
    liste = list(gespeicherte(einstellungen))
    if 0 <= index < len(liste):
        del liste[index]
        einstellungen.set(SCHLUESSEL, [_eintrag(x) for x in liste])
