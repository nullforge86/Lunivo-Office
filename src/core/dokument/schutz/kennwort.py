"""Das Kennwort des Dokumentschutzes: nur gesalzen und vielfach gehasht (SHA-512, Verfahren wie in OOXML: ``H(salz + kennwort)``, dann
``H(vorher + Nummer)``). Der Schutz verhindert versehentliches Bearbeiten; er verschlüsselt die Datei nicht."""
from __future__ import annotations

import base64
import hashlib
import hmac
import os

RUNDEN = 100000
MAX_RUNDEN = 1000000                      # aus einer Datei gelesen: nie beliebig lange rechnen
SALZ_BYTES = 16


def _hash(kennwort: str, salz: bytes, runden: int) -> bytes:
    """Kennwort mit Salz und ``runden`` Durchläufen hashen."""
    h = hashlib.sha512(salz + kennwort.encode("utf-16-le")).digest()
    for i in range(runden):
        h = hashlib.sha512(h + i.to_bytes(4, "little")).digest()
    return h


def erzeugen(kennwort: str) -> dict:
    """Angaben zum Speichern; leer, wenn kein Kennwort gesetzt ist."""
    if not kennwort:
        return {}
    salz = os.urandom(SALZ_BYTES)
    return {"salz": base64.b64encode(salz).decode("ascii"), "wert": base64.b64encode(_hash(kennwort, salz, RUNDEN)).decode("ascii"),
            "runden": RUNDEN}


def passt(angaben: dict, kennwort: str) -> bool:
    """Wahr, wenn das Kennwort zu den gespeicherten Angaben passt; ohne Angaben immer."""
    if not angaben:
        return True
    try:
        salz, wert = base64.b64decode(angaben["salz"]), base64.b64decode(angaben["wert"])
        runden = int(angaben["runden"])
    except (KeyError, TypeError, ValueError):
        return False
    if not 0 <= runden <= MAX_RUNDEN:
        return False
    return hmac.compare_digest(_hash(kennwort or "", salz, runden), wert)
