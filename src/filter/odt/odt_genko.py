"""Genko (Seitenlayout ▸ Genko-Einstellung) in ODT: das Textraster der Seitenvorlage (``style:layout-grid-*`` an
``style:page-layout-properties``, „Zeilen und Zeichen“, sichtbar und gedruckt), wie es auch LibreOffice zeigt. Was ODF dafür nicht kennt —
Zeichen je Zeile genau, Rasterart, automatische Farbe, Umbruchregeln — steht zusätzlich in ``lunivo:genko-*`` (wie ``odt_kopflinie``)."""
from __future__ import annotations

from xml.sax.saxutils import quoteattr

from core.dokument.abschnitte import PageSettings
from core.geometrie import px_to_mm
from filter.odt.odt_basis import _mm
from filter.odt.odt_xml import _px

ARTEN = ("raster", "unterstreichen", "rahmen")
AUTOMATISCH = "#000000"             # Linienfarbe „Automatisch“ für andere Programme
_WAHR = "true"


def attribute(page: PageSettings) -> str:
    """Die Attribute des Textrasters für ``style:page-layout-properties``; ohne Genko leer."""
    raster = page.genko_raster_px()
    if raster is None:
        return ""
    zelle, zeile = raster
    hoehe = min(zelle, zeile)
    g = page.genko
    farbe = g.get("farbe") or ""
    return (f' style:layout-grid-mode="both" style:layout-grid-lines="{int(g["zeilen"])}"'
            f' style:layout-grid-base-height="{_mm(px_to_mm(hoehe))}" style:layout-grid-ruby-height="{_mm(px_to_mm(zeile - hoehe))}"'
            f' style:layout-grid-base-width="{_mm(px_to_mm(zelle))}" style:layout-grid-ruby-below="false"'
            f' style:layout-grid-color={quoteattr(farbe or AUTOMATISCH)} style:layout-grid-display="true" style:layout-grid-print="true"'
            f' style:layout-grid-snap-to="true" lunivo:genko-zeichen="{int(g["zeichen"])}" lunivo:genko-art={quoteattr(str(g.get("art") or ARTEN[0]))}'
            f' lunivo:genko-auto="{_WAHR if not farbe else "false"}" lunivo:genko-asiat="{_WAHR if g.get("asiat") else "false"}"'
            f' lunivo:genko-haengend="{_WAHR if g.get("haengend", True) else "false"}"')


def lesen(attrs: dict, page: PageSettings) -> dict | None:
    """Genko aus den Attributen der Seitenvorlage (Präfix:Name → Wert): ein sichtbares Raster aus Zeilen und Zeichen; die Zeichen je Zeile aus
    ``lunivo:genko-zeichen``, sonst aus der Textbreite von ``page`` und der Breite eines Zeichens. ``None`` ohne sichtbares Raster."""
    if attrs.get("style:layout-grid-mode") != "both" or attrs.get("style:layout-grid-display") != _WAHR:
        return None
    try:
        zeilen = int(attrs.get("style:layout-grid-lines", ""))
        zeichen = int(attrs["lunivo:genko-zeichen"]) if "lunivo:genko-zeichen" in attrs else \
            round(page.content_width_px / _px(attrs.get("style:layout-grid-base-width")))
    except (ValueError, TypeError, ZeroDivisionError):
        return None
    if zeilen < 1 or zeichen < 1:
        return None
    art = attrs.get("lunivo:genko-art")
    return {"zeilen": zeilen, "zeichen": zeichen, "art": art if art in ARTEN else ARTEN[0],
            "farbe": "" if attrs.get("lunivo:genko-auto") == _WAHR else attrs.get("style:layout-grid-color", ""),
            "asiat": attrs.get("lunivo:genko-asiat") == _WAHR, "haengend": attrs.get("lunivo:genko-haengend", _WAHR) == _WAHR}
