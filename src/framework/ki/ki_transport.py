"""Gemeinsames der Anbieter-Anfragen: HTTP-Aufruf, Antwort als Wörterbuch, Nachrichten- und Bildformat, Denkstufe, Stoppwörter.

Die Anbieter selbst stehen in ``ki_claude``, ``ki_ollama`` und ``ki_eigen``. Kein Import von ``ki`` (keine Kreise).
"""
from __future__ import annotations

import base64
import json
import re
import urllib.request
from collections.abc import Mapping, Sequence

import framework.ki.modellfaehigkeit as MF
from framework.schnittstellen.datentypen import JsonFolge, JsonObjekt, JsonWert, Kopfzeilen


def json_dict(r) -> JsonObjekt:
    """Antwort eines Anbieters als Wörterbuch. Alles andere (kein JSON, keine Zeichenfolge, Liste statt Objekt) ist ein ValueError und wird als
    Fehler gemeldet statt das Programm zu stören."""
    daten = json.loads(r.read().decode("utf-8"))
    if not isinstance(daten, dict):
        raise ValueError("Antwort ist kein JSON-Objekt")
    return daten


def post(url: str, kopf: Kopfzeilen, body: JsonObjekt, timeout: float):
    """Sendet über ``post_roh`` dieses Moduls (so bleibt der Transport für Tests und Anbindungen austauschbar)."""
    return post_roh(url, kopf, body, timeout)


def post_roh(url: str, kopf: Kopfzeilen, body: JsonObjekt, timeout: float):
    """JSON-Anfrage senden; liefert die offene Antwort."""
    req = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"),
                                 headers={"content-type": "application/json", **kopf}, method="POST")
    return urllib.request.urlopen(req, timeout=timeout)


def bearer_kopf(schluessel: str) -> Kopfzeilen:
    """Kopfzeile für OpenAI-kompatible Anbieter (leer, wenn kein Schlüssel eingetragen ist)."""
    return {"authorization": "Bearer " + schluessel} if schluessel else {}


def stufe(optionen) -> Mapping[str, str | bool | None]:
    """Die Werte der gewählten Denkstufe je Anbieter, als eigene Kopie."""
    return dict(MF.DENKSTUFEN[MF.denkstufe((optionen or {}).get("denktiefe"))])


def stopp_liste(optionen) -> tuple[str, ...]:
    """Stoppwörter aus den Optionen."""
    return tuple(t.strip() for t in str((optionen or {}).get("stopp", "")).split(",") if t.strip())


def erste_nachricht(daten: JsonObjekt) -> JsonObjekt:
    """``choices[0].message`` einer OpenAI-kompatiblen Antwort, sonst ein leeres Wörterbuch."""
    wahl = daten.get("choices")
    erste = wahl[0] if isinstance(wahl, list) and wahl else None
    nachricht = erste.get("message") if isinstance(erste, dict) else None
    return nachricht if isinstance(nachricht, dict) else {}


def json_nach_marken(roh: str):
    """JSON aus einer Modellantwort, auch wenn sie in ```-Marken steht."""
    return json.loads(re.sub(r"^```(?:json)?\s*|\s*```$", "", roh.strip()))


def ohne_gruebeln(roh: str) -> str:
    """Antwort ohne ``think``-Abschnitte des Modells."""
    ohne = re.sub(r"<think>[\s\S]*?</think>", "", str(roh), flags=re.I)
    return ohne[ohne.rfind("</think>") + 8:] if "</think>" in ohne else ohne


# ---------------------------------------------------------------- Nachrichten und Bilder
def bild_block(b: JsonObjekt, anbieter: str):
    """Ein Bildanhang im Format des Anbieters: „claude“, „ollama“ oder „openai“ (eigene Anbieter). ``b["b64"]`` ist beim Senden schon gelesen."""
    if anbieter == "claude":
        return {"type": "image", "source": {"type": "base64", "media_type": b["typ"], "data": b["b64"]}}
    return {"type": "image_url", "image_url": {"url": f"data:{b['typ']};base64,{b['b64']}"}}


def _bild_inhalt(text: str, bilder: list[dict], anbieter: str) -> dict:
    """Nachrichteninhalt mit Bildern im Format des Anbieters."""
    if anbieter == "ollama":
        return {"content": text, "images": [b["b64"] for b in bilder]}
    bloecke = [bild_block(b, anbieter) for b in bilder]
    wort = [{"type": "text", "text": text}] if text else []
    return {"content": bloecke + wort if anbieter == "claude" else wort + bloecke}      # Claude: Bild vor dem Text


def nachricht(z: JsonObjekt, anbieter: str, letzte: bool) -> JsonObjekt:
    """Nachricht im Format des Anbieters aus einem Chat-Eintrag."""
    rolle = "assistant" if z.get("rolle") == "ki" else "user"
    text, bilder = z["text"], z.get("bilder") or []
    if not bilder:
        return {"role": rolle, "content": text}
    if not letzte:                                   # frühere Bilder werden nicht erneut gesendet
        return {"role": rolle, "content": (text + "\n" if text else "") + "[Bild]"}
    return {"role": rolle, **_bild_inhalt(text, [b for b in bilder if b.get("b64")], anbieter)}


def nachrichten(text, anbieter: str = "claude") -> JsonFolge:
    """Nachrichtenfolge im Format des Anbieters aus Text oder Verlauf."""
    if isinstance(text, (list, tuple)):
        return tuple(nachricht(z, anbieter, i == len(text) - 1) for i, z in enumerate(text))
    return ({"role": "user", "content": text},)


def bilder_lesen(verlauf: Sequence[JsonObjekt]) -> tuple[JsonFolge, str | None]:
    """Liest und kodiert (Base64) nur die Bilder der LETZTEN Nachricht, erst beim Senden. Liefert (Kopie des Verlaufs, Fehlertext)."""
    ergebnis = [dict(z) for z in verlauf]
    if not ergebnis or not ergebnis[-1].get("bilder"):
        return tuple(ergebnis), None
    neu = []
    for b in ergebnis[-1]["bilder"]:
        p = MF.bild_pruefen(b.get("pfad"))
        if p.fehler is not None:
            return tuple(ergebnis), p.fehler
        with open(p.pfad, "rb") as fh:
            neu.append({"pfad": p.pfad, "typ": p.typ, "bytes": p.groesse, "b64": base64.b64encode(fh.read()).decode("ascii")})
    ergebnis[-1]["bilder"] = neu
    return tuple(ergebnis), None
