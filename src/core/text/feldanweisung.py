"""Hilfen zum Auswerten von Feldanweisungen (Text innerhalb eines Feldes)."""
import re

def ohne_schalter(anweisung: str) -> str:
    """Anweisung ohne die angehängten Schalter (``\\#``, ``\\@``, ``\\*``, ``\\l``, ``\\o``, ``\\h``, ``\\n``) zurückgeben."""
    return re.split(r"\s\\[#@*lohn]", " " + anweisung, maxsplit=1)[0].strip()
