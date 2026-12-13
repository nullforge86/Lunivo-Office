"""Einheitliche Symbole, mit Qt gerendert: zuerst Lunivo Hybrid (symbole_hybrid), sonst 24×24-Strichzeichnungen aus symbole.json oder dem Lucide-Katalog."""
from __future__ import annotations

import json
import os
import re
import tempfile
from typing import Callable

import shiboken6
from system import pfade as paths
from vcl.oberflaeche.widgets.bausteine.farben import Farbe

from PySide6.QtCore import QByteArray, QRectF, Qt
from PySide6.QtGui import QColor, QIcon, QIconEngine, QImage, QPainter, QPalette, QPixmap
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtWidgets import QApplication
import vcl.oberflaeche.widgets.bausteine.symbole.piktogramme as piktogramme
import vcl.oberflaeche.widgets.bausteine.symbole.symbole_hybrid as symbole_hybrid

_PFADE: dict | None = None
_CACHE: dict = {}
STRICH = 1.4         # Strichstärke der Strichsymbole ohne Hybrid-Entsprechung (dokumentation/konzepte/symbolsystem/konzept.md)
FAKTOR = 1.0          # Größe der Symbole (Optionen ▸ Darstellung)
_STAND = [0]          # zählt die Farbwechsel (``leeren``): ein Themensymbol bezieht sein Bild neu, sobald er weitergezählt hat
_THEMENSYMBOLE: set = set()       # hält die Python-Seite der Themensymbole, solange Qt sie braucht; ``leeren`` räumt die abgebauten weg


class _Themensymbol(QIconEngine):
    """Bild eines ``QIcon``, das sich erst beim Malen die Farben des laufenden Themas holt: nach einem Farbwechsel baut ``bauen`` es beim
    nächsten Malen neu. Knöpfe, Menüs und Galerien müssen dafür nicht neu gebaut werden, Verborgenes kostet nichts."""

    def __init__(self, bauen: Callable[[], QIcon], bild: QIcon | None = None):
        """``bild``: das schon gebaute Bild im laufenden Thema (spart das erste Bauen)."""
        super().__init__()
        self._bauen, self._bild = bauen, bild if bild is not None else QIcon()
        self._stand = _STAND[0] if bild is not None else -1
        _THEMENSYMBOLE.add(self)

    def _icon(self) -> QIcon:
        """Das Bild im laufenden Thema."""
        if self._stand != _STAND[0]:
            self._bild, self._stand = self._bauen(), _STAND[0]
        return self._bild

    def paint(self, painter, rect, mode, state) -> None:
        """Malen."""
        self._icon().paint(painter, rect, Qt.AlignCenter, mode, state)

    def pixmap(self, size, mode, state) -> QPixmap:
        """Bild in der Größe ``size``."""
        return self._icon().pixmap(size, 1.0, mode, state)

    def scaledPixmap(self, size, mode, state, scale) -> QPixmap:
        """Bild in der Größe ``size`` für die Bildschirmskalierung ``scale``."""
        return self._icon().pixmap(size, scale, mode, state)

    def actualSize(self, size, mode, state):
        """Tatsächliche Größe in ``size``."""
        return self._icon().actualSize(size, mode, state)

    def availableSizes(self, mode=QIcon.Mode.Normal, state=QIcon.State.Off) -> list:
        """Vorhandene Größen."""
        return self._icon().availableSizes(mode, state)

    def isNull(self) -> bool:
        """Wahr ohne Bild."""
        return self._icon().isNull()

    def clone(self) -> QIconEngine:
        """Kopie mit derselben Bauvorschrift."""
        return _Themensymbol(self._bauen)


def themen_symbol(bauen: Callable[[], QIcon], bild: QIcon | None = None) -> QIcon:
    """Symbol, dessen Bild ``bauen()`` im jeweils laufenden Thema liefert: beim ersten Malen und nach jedem Farbwechsel neu gebaut.
    ``bild``: schon gebautes Bild im laufenden Thema. Für alles, was mit den Farben der Palette gezeichnet wird."""
    return QIcon(_Themensymbol(bauen, bild))


_ORIGINAL: dict | None = None


def pfade_original() -> dict:
    """Die mitgelieferten Symbole, ohne Austausch."""
    global _ORIGINAL
    if _ORIGINAL is None:
        with open(os.path.join(paths.SYMBOLE, "symbole.json"), encoding="utf-8") as fh:
            _ORIGINAL = json.load(fh)
    return _ORIGINAL


def pfade() -> dict:
    """Pfaddaten der Symbole (einmal geladen)."""
    global _PFADE
    if _PFADE is None:
        _PFADE = dict(pfade_original())
    return _PFADE


def uebersteuern(tausch: dict) -> None:
    """Austausch {Symbolname: Katalogname} anwenden (Ansicht ▸ Symbol austauschen); leere Zuordnung stellt alles zurück."""
    global _PFADE
    _PFADE = dict(pfade_original())
    kat = katalog()
    for alt, neu in (tausch or {}).items():
        if alt not in _PFADE:
            continue
        if neu in kat:
            _PFADE[alt] = kat[neu]
        elif str(neu).startswith(EIGEN):                         # eigene Zeichnung (siehe eigene_zeichnung)
            _PFADE[alt] = neu
    leeren()


from vcl.oberflaeche.widgets.bausteine.symbole.piktogramme import katalog  # noqa: E402,F401   (der Katalog liegt neutral in kern/, die Oberfläche benutzt ihn von hier aus weiter)


def katalog_bild(name: str, px: int = 96, farbe: str | None = None, strich: float = STRICH) -> QImage:
    """Piktogramm in der Standardfarbe."""
    return piktogramme.katalog_bild(name, px, farbe or Farbe.SYMBOL, strich)


def pfad_bild(pfad: str, px: int = 48, farbe: str | None = None) -> QImage:
    """Eine Zeichnung (Katalogpfad oder eigene) als Bild — für Vorschau und Auswahlfenster."""
    farbe = farbe or Farbe.SYMBOL
    img = QImage(px, px, QImage.Format_ARGB32)
    img.fill(Qt.transparent)
    p = QPainter(img)
    p.setRenderHint(QPainter.Antialiasing)
    QSvgRenderer(QByteArray(_svg(pfad, farbe))).render(p, QRectF(0, 0, px, px))
    p.end()
    return img


# Farbstriche unter Symbolen: Name → Farbe (Schriftfarbe rot, Hervorheben gelb, Tönung blau, Rahmen/Schatten bleiben neutral)
from vcl.oberflaeche.widgets.bausteine.farben import SYMBOL_STRICH_DUNKEL, SYMBOL_STRICH_HELL  # noqa: E402

def hat(name: str) -> bool:
    """Wahr, wenn es das Symbol gibt."""
    return name in pfade() or name in katalog()


def _symbolpfad(name: str) -> str | None:
    """Gibt zuerst das semantische Standardsymbol, sonst das Lucide-Katalogsymbol zurück."""
    return pfade().get(name) or katalog().get(name)


EIGEN = "#e#"          # Vorsatz einer eigenen Zeichnung im Austausch: #e# + JSON {d, s, x, y, f}


def eigene_zeichnung(text: str, gefuellt: bool = False) -> str | None:
    """SVG oder Pfaddaten → Zeichnung, auf 24 × 24 gebracht und mittig eingepasst (Zeichenkette für den Austausch).
    ``None``, wenn daraus nichts Zeichenbares wird. Eine Zeichnung, die schon in 0–24 liegt, bleibt unverändert."""
    text = (text or "").strip()
    pfade_ = re.findall(r'\bd\s*=\s*"([^"]+)"', text)
    d = " ".join(" ".join(pfade_).split()) if pfade_ else (" ".join(text.split()) if "<" not in text else "")
    if not d or not re.fullmatch(r"[MmLlHhVvCcSsQqTtAaZz0-9eE\s,.+\-]+", d):
        return None
    probe = QSvgRenderer(QByteArray(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2000 -2000 6000 6000"><path id="p" d="{d}"/></svg>'.encode()))
    if not probe.isValid():
        return None
    b = probe.boundsOnElement("p")
    if b.width() <= 0 and b.height() <= 0:
        return None
    schon_24 = bool(re.search(r'viewBox\s*=\s*"\s*0[ ,]+0[ ,]+24[ ,]+24\s*"', text)) and b.left() >= -0.5 and b.top() >= -0.5 \
        and b.right() <= 24.5 and b.bottom() <= 24.5
    if schon_24:
        s, x, y = 1.0, 0.0, 0.0
    else:
        s = 20.0 / max(b.width(), b.height(), 0.0001)
        x, y = 12 - s * (b.left() + b.width() / 2), 12 - s * (b.top() + b.height() / 2)
    return EIGEN + json.dumps({"d": d, "s": round(s, 5), "x": round(x, 4), "y": round(y, 4), "f": bool(gefuellt)})


def _svg(pfad: str, farbe: str) -> bytes:
    """SVG-Text des Symbols in der Farbe."""
    if pfad.startswith(EIGEN):
        e = json.loads(pfad[len(EIGEN):])
        s = e["s"]
        zug = f'transform="translate({e["x"]} {e["y"]}) scale({s})"'
        if e.get("f"):
            return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path {zug} fill="{farbe}" d="{e["d"]}"/></svg>').encode()
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="{farbe}" stroke-width="{STRICH / s:.4f}" '
                f'stroke-linecap="round" stroke-linejoin="round"><path {zug} d="{e["d"]}"/></svg>').encode()
    strich = STRICH + (0.05 if QColor(farbe).lightness() > 220 else 0)      # minimaler Ausgleich für helle Symbole auf dunklem Grund
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="{farbe}" '
            f'stroke-width="{strich}" stroke-linecap="round" stroke-linejoin="round"><path d="{pfad}"/></svg>').encode()


def svg_datei(name: str, farbe: str) -> str:
    """Lucide-SVG als Datei für Qt-Stylesheets, die SVG-Daten nicht direkt annehmen."""
    pfad = _symbolpfad(name)
    if pfad is None:
        return ""
    ordner = os.path.join(tempfile.gettempdir(), "lunivo-writer-icons")
    os.makedirs(ordner, exist_ok=True)
    # Strichstärke im Cache-Schlüssel halten: alte SVGs aus früheren Starts
    # dürfen nach einer Stiländerung nicht weiter in Qt-Stylesheets auftauchen.
    datei = os.path.join(ordner, f"{name}_{farbe.lstrip('#')}_{STRICH:g}.svg")
    if not os.path.exists(datei):
        with open(datei, "wb") as fh:
            fh.write(_svg(pfad, farbe))
    return datei.replace("\\", "/")


def symbol_pixmap(name: str, farbe: str, px: int) -> QPixmap:
    """Symbol als Pixmap (zwischengespeichert)."""
    key = (name, farbe, px)
    if key in _CACHE:
        return _CACHE[key]
    ratio = 2
    img = QImage(px * ratio, px * ratio, QImage.Format_ARGB32_Premultiplied)
    img.fill(Qt.transparent)
    # Auch Katalognamen und semantische Namen werden durch denselben Renderer gezeichnet.
    pfad = _symbolpfad(name)
    if pfad is None:
        return QPixmap()
    r = QSvgRenderer(QByteArray(_svg(pfad, farbe)))
    p = QPainter(img)
    r.render(p, QRectF(0, 0, px * ratio, px * ratio))
    p.end()
    pm = QPixmap.fromImage(img)
    pm.setDevicePixelRatio(ratio)
    _CACHE[key] = pm
    return pm


def _hybrid_pixmap(datei: str, px: int, aus: bool) -> QPixmap:
    """Farbiges Lunivo-Hybrid-Symbol (eigene SVG-Datei); „aus“ = abgeblendet für deaktivierte Knöpfe."""
    key = ("hybrid", datei, px, aus)
    if key in _CACHE:
        return _CACHE[key]
    ratio = 2
    img = QImage(px * ratio, px * ratio, QImage.Format_ARGB32_Premultiplied)
    img.fill(Qt.transparent)
    p = QPainter(img)
    p.setRenderHint(QPainter.Antialiasing)
    p.setOpacity(0.38 if aus else 1.0)
    QSvgRenderer(datei).render(p, QRectF(0, 0, px * ratio, px * ratio))
    p.end()
    pm = QPixmap.fromImage(img)
    pm.setDevicePixelRatio(ratio)
    _CACHE[key] = pm
    return pm


def _hybrid_icon(name: str, px: int) -> QIcon | None:
    """Das Hybrid-Symbol zu ``name`` in hell oder dunkel — nur, wenn es eines gibt und das Symbol nicht vom Nutzer getauscht wurde."""
    if pfade().get(name) != pfade_original().get(name):
        return None
    dunkel = QApplication.palette().color(QPalette.Window).lightness() < 128      # Grund dunkel (nicht die Schriftfarbe: Band und Knöpfe setzen sie teils eigens)
    datei = symbole_hybrid.datei(name, dunkel)
    if not datei:
        return None
    ic = QIcon()
    ic.addPixmap(_hybrid_pixmap(datei, px, False), QIcon.Normal)
    ic.addPixmap(_hybrid_pixmap(datei, px, True), QIcon.Disabled)
    return ic


def icon(name: str, px: int = 20, farbe: str | None = None) -> QIcon:
    """Symbol in den Farben der aktuellen Palette (hell/dunkel), ausgegraut wenn deaktiviert; folgt einem Farbwechsel von selbst."""
    px = max(10, int(round(px * FAKTOR)))
    bild = _icon_jetzt(name, px, farbe)
    return bild if bild.isNull() else themen_symbol(lambda: _icon_jetzt(name, px, farbe), bild)


def _icon_jetzt(name: str, px: int, farbe: str | None) -> QIcon:
    """Symbol in den Farben der Palette, wie sie gerade ist."""
    if not farbe:
        hybrid = _hybrid_icon(name, px)
        if hybrid is not None:
            return hybrid
    pfad = _symbolpfad(name)
    if pfad is None:
        return QIcon()
    pal = QApplication.palette()
    normal = pal.color(QPalette.ButtonText).name()
    if QColor(normal).lightness() > 128:                 # dunkler Hintergrund: Symbole fast weiß, damit man sie gut erkennt
        normal = Farbe.SYMBOL_HELL
    off = pal.color(QPalette.Disabled, QPalette.ButtonText).name()
    if not farbe:                                        # Symbole ohne Hybrid-Entsprechung: Strichsymbol in der Konturfarbe der Hybrid-Familie
        normal = SYMBOL_STRICH_HELL if QApplication.palette().color(QPalette.Window).lightness() < 128 else SYMBOL_STRICH_DUNKEL
    if farbe:                                            # feste Farbe
        normal, off = farbe, Farbe.SYMBOL_AUS_AKZENT
    ic = QIcon()
    ic.addPixmap(symbol_pixmap(name, normal, px), QIcon.Normal)
    ic.addPixmap(symbol_pixmap(name, off, px), QIcon.Disabled)
    return ic


def in_rechteck(p: QPainter, name: str, rc, farbe: str, rand: int = 4) -> None:
    """Ein Symbol mittig in ein Rechteck malen — für Knöpfe, die eine Zeichenfläche selbst zeichnet (Knöpfe neben Objekten, Tabellengriffe).
    ``farbe`` fest, weil diese Knöpfe einen eigenen (hellen) Grund haben, unabhängig vom Thema."""
    r = rc.toRect().adjusted(rand, rand, -rand, -rand)
    icon(name, r.width(), farbe).paint(p, r)


def icon_aus_pfad(pfad: str, px: int = 20) -> QIcon:
    """Ein Liniensymbol aus einem Pfad (24er-Raster, Strichstil wie die übrigen Symbole) in den Farben der Palette; folgt einem Farbwechsel."""
    px = max(10, int(round(px * FAKTOR)))
    return themen_symbol(lambda: _pfad_icon_jetzt(pfad, px), _pfad_icon_jetzt(pfad, px))


def _pfad_icon_jetzt(pfad: str, px: int) -> QIcon:
    """Liniensymbol aus einem Pfad in den Farben der Palette, wie sie gerade ist."""
    pal = QApplication.palette()
    normal = pal.color(QPalette.ButtonText).name()
    if QColor(normal).lightness() > 128:
        normal = Farbe.SYMBOL_HELL
    off = pal.color(QPalette.Disabled, QPalette.ButtonText).name()
    ic = QIcon()
    for farbe, modus in ((normal, QIcon.Normal), (off, QIcon.Disabled)):
        img = QImage(px * 2, px * 2, QImage.Format_ARGB32_Premultiplied)
        img.fill(Qt.transparent)
        p = QPainter(img)
        QSvgRenderer(QByteArray(_svg(pfad, farbe))).render(p, QRectF(0, 0, px * 2, px * 2))
        p.end()
        pm = QPixmap.fromImage(img)
        pm.setDevicePixelRatio(2)
        ic.addPixmap(pm, modus)
    return ic


def faktor() -> float:
    """Aktuelle Größe der Symbole."""
    return FAKTOR


def faktor_setzen(wert: float) -> None:
    """Setzt die Größe der Symbole."""
    global FAKTOR
    FAKTOR = wert


def leeren() -> None:
    """Symbolzwischenspeicher leeren; die Themensymbole beziehen ihr Bild beim nächsten Malen neu."""
    _CACHE.clear()
    _STAND[0] += 1
    _THEMENSYMBOLE.difference_update([s for s in _THEMENSYMBOLE if not shiboken6.isValid(s)])      # von Qt abgebaut


def setze(knopf, name: str, px: int = 20) -> None:
    """Symbol auf einen Knopf setzen und den Namen merken: beim Wechsel zwischen hell und dunkel bekommt er sein Symbol in der neuen Farbe zurück."""
    knopf.setProperty("symbolName", name)
    knopf.setProperty("symbolPx", px)
    knopf.setIcon(icon(name, px))


def alle_neu() -> None:
    """Nach einem Farbwechsel: alle Knöpfe mit gemerktem Symbol neu beziehen (der Zwischenspeicher ist dann schon geleert)."""
    for w in QApplication.allWidgets():
        name = w.property("symbolName")
        if not name:
            continue
        px = int(w.property("symbolPx") or 20)
        if hasattr(w, "setIcon"):
            w.setIcon(icon(str(name), px))
        elif hasattr(w, "setPixmap"):
            w.setPixmap(icon(str(name), px).pixmap(px, px))
