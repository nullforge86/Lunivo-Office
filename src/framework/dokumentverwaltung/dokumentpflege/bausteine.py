"""Textbausteine: markierter Text mit Formatierung unter einem Namen merken und später einfügen."""
from __future__ import annotations

import json
import os
from collections.abc import Sequence

from core.dokument.daten import bloecke_aus_daten, bloecke_zu_daten
from core.dokument import Absatz, Lauf
from framework.schnittstellen.datentypen import JsonFolge, JsonObjekt
from system.pfade import data_dir
from system import pfade


def _pfad() -> str:
    """Pfad der Bausteindatei."""
    return os.path.join(data_dir(), "bausteine.json")


def laden() -> JsonFolge:
    """Die eigenen Bausteine, frisch aus der Datei gelesen."""
    try:
        with open(_pfad(), encoding="utf-8") as fh:
            d = json.load(fh)
        return tuple(b for b in d if isinstance(b, dict) and b.get("name") and (b.get("absaetze") or b.get("text")))
    except (OSError, ValueError):
        return ()


def speichern(liste: Sequence[JsonObjekt]) -> None:
    """Bausteine sicher speichern."""
    try:
        tmp = _pfad() + ".tmp"
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(list(liste), fh, ensure_ascii=False, indent=1)
        os.replace(tmp, _pfad())
    except OSError:
        pass


def standard() -> JsonFolge:
    """Die mitgelieferten Bausteine (Briefe, Bewerbungen …); sie lassen sich einfügen, aber nicht ändern."""
    try:
        with open(os.path.join(pfade.RESSOURCEN, "bausteine_standard.json"), encoding="utf-8") as fh:
            return tuple(dict(b, standard=True) for b in json.load(fh))
    except (OSError, ValueError, ImportError):
        return ()


def alle() -> JsonFolge:
    """Mitgelieferte und eigene Bausteine (Eigene zuletzt)."""
    return standard() + laden()


def finde_kuerzel(kuerzel: str) -> JsonObjekt | None:
    """Der Baustein zu einem Kürzel (Eigene gehen vor den mitgelieferten)."""
    k = (kuerzel or "").strip()
    return next((b for b in reversed(alle()) if k and b.get("kuerzel") == k), None) if k else None


def hinzufuegen(name: str, bloecke_daten: Sequence[JsonObjekt], text: str, kuerzel: str = "") -> None:
    """Merkt den Ausschnitt unter ``name``: ``bloecke_daten`` sind die Blöcke als Daten (``blockdaten``), ``text`` ihr reiner Text."""
    liste = [b for b in laden() if b["name"] != name]
    liste.append({"name": name, "kuerzel": (kuerzel or "").strip(), "bloecke": list(bloecke_daten), "text": text})
    speichern(liste)


def blockdaten(bloecke) -> tuple[JsonFolge, str]:
    """Die Blöcke des Dokumentmodells als Daten und ihr reiner Text — so, wie ``hinzufuegen`` sie speichert."""
    return tuple(bloecke_zu_daten(bloecke)), "\n".join(b.text() for b in bloecke if hasattr(b, "text"))


def entfernen(name: str) -> None:
    """Baustein mit dem Namen entfernen."""
    speichern([b for b in laden() if b["name"] != name])


def _alte_bloecke(absaetze: list) -> list:
    """Bausteine im älteren Format (``absaetze``: Textstücke mit ``fett``, ``kursiv`` … je Absatz) als Absätze des Dokumentmodells."""
    aus = []
    for a in absaetze:
        laeufe = []
        for r in a.get("runs", []):
            fmt = {}
            for alt, neu in (("fett", "fett"), ("kursiv", "kursiv"), ("unter", "unterstrichen"), ("durch", "durchgestrichen"), ("farbe", "farbe"),
                             ("marker", "marker"), ("pt", "groesse_pt"), ("schrift", "schrift")):
                if r.get(alt):
                    fmt[neu] = r[alt]
            if r.get("hoch"):
                fmt["hoch_tief"] = "hoch"
            elif r.get("tief"):
                fmt["hoch_tief"] = "tief"
            if r.get("t"):
                laeufe.append(Lauf(r["t"], fmt))
        aus.append(Absatz(0, laeufe, {"ausrichtung": a["ausr"]} if a.get("ausr") in ("mitte", "rechts", "block") else {}))
    return aus


def bloecke_von(baustein):
    """Die Blöcke des Bausteins mit seiner Formatierung; ``None`` für einen Eintrag ohne Blockdaten (einfacher Text)."""
    if baustein.get("bloecke"):
        return bloecke_aus_daten(baustein["bloecke"])
    if baustein.get("absaetze"):
        return _alte_bloecke(baustein["absaetze"])
    return None
