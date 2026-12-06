"""Die Linie unter der Kopfzeile in ODT: der untere Absatzrahmen (``fo:border-bottom``). ODF kennt weniger Linienarten als das Dokument; die genaue
Art steht deshalb zusätzlich in ``lunivo:linie``. Andere Programme zeigen die nächstliegende ODF-Art."""
from __future__ import annotations

import re

from core.dokument.abschnitte import HeaderFooter
from core.layout.drucklayout.ausgabe import KOPFLINIE_VORGABE, KOPFLINIEN, PX_JE_PT, kopflinie_breite, linien_hoehe

_ODF_ART = {"einfach": "solid", "gepunktet": "dotted", "fein_gestrichelt": "fine-dashed", "gestrichelt": "dashed", "strichpunkt": "dash-dot",
            "strichpunktpunkt": "dash-dot-dot", "wellig": "solid", "dashDotStroked": "solid", "threeDEmboss": "ridge", "threeDEngrave": "groove",
            "outset": "outset"}                                    # alle übrigen Arten sind mehrfache Linien
_ODF_DOPPELT = "double"
_AUS_ODF = {"solid": "einfach", "dotted": "gepunktet", "fine-dashed": "fein_gestrichelt", "dashed": "gestrichelt", "dash-dot": "strichpunkt",
            "dash-dot-dot": "strichpunktpunkt", "double": "doppelt", "double-thin": "doppelt", "ridge": "threeDEmboss", "groove": "threeDEngrave",
            "outset": "outset"}
_SCHWARZ = "#000000"


def linie_attribute(hf: HeaderFooter) -> str:
    """Die Attribute für ``style:paragraph-properties``; leer ohne Linie."""
    if not hf.linie:
        return ""
    art = _ODF_ART.get(hf.linie, _ODF_DOPPELT)
    pt = kopflinie_breite(hf.linie)
    breite = max(pt, linien_hoehe(hf.linie, pt, PX_JE_PT) / PX_JE_PT)
    farbe = hf.linie_farbe or _SCHWARZ
    eigen = f' lunivo:linie="{hf.linie}"' + ("" if hf.linie_farbe else ' lunivo:linie-auto="true"')
    return f' fo:border-bottom="{breite:g}pt {art} {farbe}" fo:padding-bottom="1pt"{eigen}'


def linie_lesen(eigenschaften: dict) -> tuple[str, str]:
    """(Art, Farbe) aus den Absatzeigenschaften; ``("", "")`` ohne Linie."""
    rahmen = eigenschaften.get("fo:border-bottom") or eigenschaften.get("fo:border") or ""
    teile = rahmen.split()
    if not teile or "none" in teile or "hidden" in teile:
        return "", ""
    art = eigenschaften.get("lunivo:linie")
    if art not in KOPFLINIEN:
        art = next((_AUS_ODF[t] for t in teile if t in _AUS_ODF), KOPFLINIE_VORGABE)
    farbe = next((t.lower() for t in teile if re.fullmatch(r"#[0-9a-fA-F]{6}", t)), "")
    return art, "" if eigenschaften.get("lunivo:linie-auto") == "true" else farbe
