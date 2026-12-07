"""Fensterknöpfe des Systems: Reihenfolge und Aussehen kommen aus den Einstellungen des Fenstermanagers (Cinnamon/GNOME, Metacity-Themen).

Gelesen wird zur Laufzeit: ``button-layout``, ``theme`` (Fenstertheme) und ``gtk-theme`` über ``gsettings``, die Knopfbilder aus
``metacity-1/metacity-theme-*.xml`` des Themas. Findet der Fenstermanager das eingestellte Fenstertheme nicht, nimmt er das GTK-Thema; das tut
auch dieses Modul. Nichts davon ist im Programm festgelegt. Ohne Thema mit Knopfbildern liefern die Aufrufe eine leere Liste."""
from __future__ import annotations

import functools
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

_FENSTER = ("org.cinnamon.desktop.wm.preferences", "org.gnome.desktop.wm.preferences", "org.mate.Marco.general")
_OBERFLAECHE = ("org.cinnamon.desktop.interface", "org.gnome.desktop.interface", "org.mate.interface")
_VERSIONEN = ("metacity-theme-3.xml", "metacity-theme-2.xml", "metacity-theme-1.xml")
_KNOEPFE = ("minimize", "maximize", "close")
_HEX = re.compile(r"^#[0-9a-fA-F]{6}$")
_GTK = re.compile(r"^gtk:custom\([^,]*,\s*(#[0-9a-fA-F]{6})\)$")
_SCHATTEN = re.compile(r"^shade/(.+)/([0-9.]+)$")


def _gsettings(schemata: tuple[str, ...], schluessel: str) -> str:
    """Wert aus den GSettings-Schemata lesen; leer, wenn nicht verfügbar."""
    for schema in schemata:
        try:
            ausgabe = subprocess.run(["gsettings", "get", schema, schluessel], capture_output=True, text=True, timeout=3, check=False).stdout
        except (OSError, subprocess.SubprocessError):
            return ""
        if ausgabe.strip().strip("'"):
            return ausgabe.strip().strip("'")
    return ""


@functools.cache
def knopf_reihenfolge() -> tuple[str, ...]:
    """Die Knöpfe in der Reihenfolge der Systemeinstellung (links vom Doppelpunkt zuerst), z. B. ``("minimize", "maximize", "close")``."""
    layout = _gsettings(_FENSTER, "button-layout")
    return tuple(n for n in layout.replace(":", ",").split(",") if n in _KNOEPFE)


def _themenordner() -> list[Path]:
    """Ordner, in denen Fenster-Themen liegen können."""
    daheim = Path.home()
    return [daheim / ".themes", daheim / ".local/share/themes", Path("/usr/share/themes"), Path("/usr/local/share/themes")]


def _suche(name: str) -> Path | None:
    """Ordner des Themas mit dem Namen suchen."""
    for wurzel in _themenordner():
        for ordner in (wurzel.iterdir() if wurzel.is_dir() else ()):
            if ordner.name.lower() == name.lower() and (ordner / "metacity-1").is_dir():
                return ordner / "metacity-1"
    return None


@functools.cache
def _wurzel() -> tuple[Path, ET.Element] | None:
    """Metacity-Themendatei des aktiven Fensterthemas laden."""
    for name in (_gsettings(_FENSTER, "theme"), _gsettings(_OBERFLAECHE, "gtk-theme")):
        ordner = _suche(name) if name else None
        for datei in _VERSIONEN if ordner else ():
            if (ordner / datei).is_file():
                try:
                    return ordner, ET.parse(ordner / datei).getroot()
                except (ET.ParseError, OSError):
                    continue                                     # nicht wohlgeformte Fassung: die nächste ältere versuchen
    return None


def _farbe(wurzel: ET.Element, wert: str | None, tiefe: int = 0) -> str | None:
    """Farbwert eines ``colorize``: Konstante des Themas, ``#rrggbb``, ``gtk:custom(…, #rrggbb)`` (Rückfallwert) oder ``shade/…/faktor``."""
    if not wert or tiefe > 6:
        return None
    for konstante in wurzel.iter("constant"):
        if konstante.get("name") == wert:
            return _farbe(wurzel, konstante.get("value"), tiefe + 1)
    if _HEX.match(wert):
        return wert
    gtk = _GTK.match(wert)
    if gtk:
        return gtk.group(1)
    schatten = _SCHATTEN.match(wert)
    if schatten:
        basis = _farbe(wurzel, schatten.group(1), tiefe + 1)
        if basis:
            faktor = float(schatten.group(2))
            kanaele = (min(255, round(int(basis[i:i + 2], 16) * faktor)) for i in (1, 3, 5))
            return "#" + "".join(f"{c:02x}" for c in kanaele)
    return None


def _ebenen(wurzel: ET.Element, ordner: Path, ops_name: str, tiefe: int = 0) -> list[tuple[str, str | None]]:
    """Zeichenebenen des Themas für die Titelleiste auslesen, mit Auflösung von Verweisen."""
    ebenen: list[tuple[str, str | None]] = []
    for ops in wurzel.iter("draw_ops"):
        if ops.get("name") != ops_name:
            continue
        for kind in ops:
            if kind.tag == "image" and kind.get("filename") and (ordner / kind.get("filename")).is_file():
                ebenen.append((str(ordner / kind.get("filename")), _farbe(wurzel, kind.get("colorize"))))
            elif kind.tag == "include" and tiefe < 8:
                ebenen += _ebenen(wurzel, ordner, kind.get("name", ""), tiefe + 1)
        break
    return ebenen


def knopf_ebenen(knopf: str, zustand: str, fokus: bool, maximiert: bool) -> tuple[tuple[str, str | None], ...]:
    """Bilddateien (unten zuerst) mit Einfärbung (``#rrggbb`` oder ``None``), aus denen das Thema den Knopf zeichnet.

    ``knopf``: ``minimize``/``maximize``/``close``; ``zustand``: ``normal``/``prelight``/``pressed``."""
    geladen = _wurzel()
    if geladen is None:
        return ()
    ordner, wurzel = geladen
    stil = "normal" + ("_max" if maximiert else "") + ("_focused" if fokus else "_unfocused")
    funktionen = (knopf, "unmaximize") if knopf == "maximize" and maximiert else (knopf,)
    for rahmen in wurzel.iter("frame_style"):
        if rahmen.get("name") != stil:
            continue
        for funktion in funktionen:
            for b in rahmen.iter("button"):
                if b.get("function") == funktion and b.get("state") == zustand:
                    ebenen = _ebenen(wurzel, ordner, b.get("draw_ops", ""))
                    if ebenen:
                        return tuple(ebenen)
    return ()
