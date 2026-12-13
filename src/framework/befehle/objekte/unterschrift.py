"""Unterschrift (Einfügen ▸ Unterschrift): Striche der Zeichenfläche und getippte Namen macht der Kern zu einem Umriss
(``core/objekte/formen/unterschrift_daten.py``); hinaus gehen nur Größe und eingefrorene Formdaten. Eingefügt wird die Form auf dem Weg aller freien
Objekte (``framework.befehle.bearbeiten.objekt_frei_einfuegen``), ein Unterschriftbild wie jedes Bild.

Die Unterschriftszeile ist ein Platzhalter (``core/objekte/formen/unterschriftszeile_daten.py``): ``zeile_einfuegen`` legt ihn an der Schreibmarke an,
``unterschreiben`` setzt eine Unterschrift über seine Linie; eine Unterschrift, die dort schon sitzt, ersetzt sie (ein Rückgängig-Schritt)."""
from __future__ import annotations

from collections.abc import Mapping, Sequence

from core.bearbeitung.protokoll import BearbeitungsFehler
from core.objekte import formen as kern
from framework.befehle.ausfuehrung import ausfuehren, lesen
from framework.schnittstellen.datentypen import Daten, Unterschriftform, auftauen, einfrieren

ARTEN: tuple[str, ...] = tuple(kern.UNTERSCHRIFT_ARTEN)


def _form(u: kern.Umriss | None, farbe: str) -> Unterschriftform | None:
    """Der Umriss des Kerns als unveränderliche Beschreibung der freien Form."""
    if u is None:
        return None
    return Unterschriftform(float(u.breite), float(u.hoehe), einfrieren(kern.unterschrift_form_daten(u, str(farbe))))


def zeichnung(striche: Sequence[Sequence[tuple[float, float]]], staerke_pt: float, farbe: str) -> Unterschriftform | None:
    """Die Striche der Zeichenfläche (je Strich die Punkte in Bildpunkten) als geglättete Linie in ``farbe`` und ``staerke_pt``; ``None`` ohne Striche."""
    return _form(kern.zeichnung([[(float(x), float(y)) for x, y in s] for s in striche], float(staerke_pt)), farbe)


def schriftzug(text: str, schrift: str, farbe: str) -> Unterschriftform | None:
    """Der getippte Name in der Schrift ``schrift`` als gefüllte Umrisse in ``farbe``; ``None`` ohne sichtbare Zeichen."""
    return _form(kern.schriftzug(str(text), str(schrift)), farbe)


def einpassen(breite: float, hoehe: float) -> tuple[float, float]:
    """Größe eines Unterschriftbildes im Dokument (höchstens so groß wie eine gezeichnete Unterschrift, Seitenverhältnis bleibt)."""
    return kern.einpassen(float(breite), float(hoehe))


# ---- Unterschriftszeile ---------------------------------------------------------------------------------------------------------
def zeile(name: str, funktion: str, farbe: str) -> Unterschriftform:
    """Der Platzhalter mit Name und Funktion des Unterzeichners als freie Form in ``farbe`` (für die Vorschau)."""
    b, h, daten = kern.unterschriftszeile(str(name), str(funktion), str(farbe))
    return Unterschriftform(float(b), float(h), einfrieren(daten))


def zeile_einfuegen(kennung: int, name: str, funktion: str, farbe: str) -> int | None:
    """Den Platzhalter am Absatz der Schreibmarke anlegen; der Text weicht ihm oben und unten aus. → Id des Objekts."""
    b, h, daten = kern.unterschriftszeile(str(name), str(funktion), str(farbe))
    alt = kern.unterschriftszeile_alt(str(name), str(funktion))
    return ausfuehren(kennung, lambda s: s.objekt_frei_einfuegen("form", b, h, None, daten={"daten": daten}, alt_text=alt, umbruch="oben_unten"))


def ist_zeile(kennung: int, objekt_id: int) -> bool:
    """Ist das frei positionierte Objekt ein Platzhalter für eine Unterschrift?"""
    def abfrage(s) -> bool:
        """Platzhalter erkennen."""
        o = s.dokument.objekte.get(objekt_id)
        return o is not None and kern.ist_unterschriftszeile(o.alt_text)
    return bool(lesen(kennung, abfrage))


def unterschreiben(kennung: int, zeile_id: int, art: str, breite: float, hoehe: float, bilddaten: bytes | None, daten: Mapping[str, Daten],
                   alt_text: str) -> int | None:
    """Die Unterschrift (``art`` ``form`` mit ``daten`` oder ``bild`` mit ``bilddaten``) über die Linie der Zeile ``zeile_id`` setzen, vor den Text und
    am selben Absatz verankert. → Id der Unterschrift; ``None``, wenn das Objekt keine Unterschriftszeile ist."""
    def arbeit(s) -> int:
        """Alte Unterschrift der Zeile entfernen, neue einsetzen."""
        z = s.dokument.objekte.get(zeile_id)
        if z is None or not kern.ist_unterschriftszeile(z.alt_text):
            raise BearbeitungsFehler(f"Keine Unterschriftszeile mit der Id {zeile_id}")
        x, y, b, h, faktor = kern.unterschrift_lage(z.x, z.y, z.breite, z.hoehe, float(breite), float(hoehe))
        bezug = (z.anker, z.bezug_h, z.bezug_v, z.ausr_h, z.ausr_v)
        alte = [o.id for o in s.dokument.objekte.values() if o.id != z.id and o.alt_text == alt_text and (o.anker, o.bezug_h, o.bezug_v, o.ausr_h, o.ausr_v) == bezug
                and kern.auf_unterschriftszeile((z.x, z.y, z.breite, z.hoehe), (o.x, o.y, o.breite, o.hoehe))]
        innen = kern.unterschrift_verkleinert(auftauen(daten), faktor)
        with s.gruppe("Unterschreiben"):
            for oid in alte:
                s.objekt_entfernen(oid)
            return s.objekt_frei_einfuegen(str(art), b, h, z.anker, bilddaten=bilddaten, daten={"daten": innen} if innen else {}, alt_text=str(alt_text),
                                           bezug_h=z.bezug_h, x=x, ausr_h=z.ausr_h, bezug_v=z.bezug_v, y=y, ausr_v=z.ausr_v, wiederholen=z.wiederholen,
                                           umbruch="vor")
    return ausfuehren(kennung, arbeit)
