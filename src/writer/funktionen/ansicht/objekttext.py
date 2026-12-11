"""Schreiben im Text eines Objekts (Textfeld, Form, WordArt) oder einer Kopf-/Fußzeile auf dem Blatt für die Ansicht: ordnet Tasten, Maus und Formatknöpfe den Framework-Befehlen zu.
Stellen zählen im Gesamttext des Objekts; Punkte gelten in Seitenkoordinaten."""
from __future__ import annotations

from dataclasses import dataclass

from framework.befehle import ansicht as _fw
from writer.werte import eigene_kopie


@dataclass(frozen=True)
class Objekttext:
    """Wo im Objekt geschrieben wird: Markierung (``anker``, ``kopf``), Länge des Textes, Zeichenformat an der Schreibmarke bzw. am Anfang der
    Markierung (Schlüssel der Läufe), markierter Text. In einer Kopf-/Fußzeile ist ``objekt_id`` ``None`` (``art`` „kopfzeile“/„fusszeile“)."""
    objekt_id: int | None
    art: str
    anker: int
    kopf: int
    laenge: int
    format: dict
    markiert: str


def objekttext_beginnen(kennung: int, objekt_id: int, alles: bool = False) -> bool:
    """Im Text des Objekts schreiben (``alles``: den ganzen Text markieren)."""
    return _fw.objekttext_beginnen(kennung, int(objekt_id), bool(alles))


def kopffusstext_beginnen(kennung: int, blatt: int, zone: str) -> bool:
    """Auf dem Blatt ``blatt`` (ab 0) in der Kopf- (``kopf``) oder Fußzeile (``fuss``) schreiben."""
    return _fw.kopffusstext_beginnen(kennung, int(blatt), str(zone))


def kopffusstext_laufend(kennung: int) -> str | None:
    """Zone (``kopf``/``fuss``), solange in einer Kopf-/Fußzeile geschrieben wird, sonst ``None``."""
    return _fw.kopffusstext_laufend(kennung)


def objekttext_beenden(kennung: int) -> int | None:
    """Das Schreiben beenden; → Id des Objekts oder ``None``."""
    return _fw.objekttext_beenden(kennung)


def objekttext_laufend(kennung: int) -> int | None:
    """Id des Objekts, in dem geschrieben wird, sonst ``None``."""
    return _fw.objekttext_laufend(kennung)


def objekttext_stand(kennung: int) -> Objekttext | None:
    """Markierung und Format beim Schreiben im Objekt; ``None``, wenn nicht geschrieben wird."""
    s = _fw.objekttext_stand(kennung)
    return None if s is None else Objekttext(s.objekt_id, s.art, s.anker, s.kopf, s.laenge, eigene_kopie(s.format), s.markiert)


def objekttext_einfuegen(kennung: int, text: str) -> bool:
    """Text an der Schreibmarke einfügen."""
    return _fw.objekttext_einfuegen(kennung, str(text))


def objekttext_entfernen(kennung: int, rueckwaerts: bool, wort: bool = False) -> bool:
    """Markierung, Zeichen oder Wort löschen."""
    return _fw.objekttext_entfernen(kennung, bool(rueckwaerts), bool(wort))


def objekttext_formatieren(kennung: int, aenderung: dict) -> bool:
    """Zeichenformat (Schlüssel der Läufe) auf die Markierung, ohne Markierung auf den ganzen Text."""
    return _fw.objekttext_formatieren(kennung, dict(aenderung))


def objekttext_bewegen(kennung: int, art: str, auswaehlen: bool = False) -> bool:
    """Die Schreibmarke bewegen."""
    return _fw.objekttext_bewegen(kennung, str(art), bool(auswaehlen))


def objekttext_alles(kennung: int) -> bool:
    """Den ganzen Text markieren."""
    return _fw.objekttext_alles(kennung)


def objekttext_klicken(kennung: int, seite: int, x: float, y: float, auswaehlen: bool = False, ziehen: bool = False) -> bool:
    """Klick oder Ziehen an den Punkt der Seite; False außerhalb des Objekts."""
    return _fw.objekttext_klicken(kennung, int(seite), float(x), float(y), bool(auswaehlen), bool(ziehen))


def objekttext_wort(kennung: int, seite: int, x: float, y: float) -> bool:
    """Doppelklick: das Wort am Punkt markieren; False außerhalb des Objekts."""
    return _fw.objekttext_wort(kennung, int(seite), float(x), float(y))
