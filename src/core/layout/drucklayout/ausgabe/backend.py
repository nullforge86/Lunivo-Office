"""Die Schnittstelle des Zeichnens. Koordinaten in Bildpunkten (96 dpi), y nach unten. Jede Methode muss vom Backend umgesetzt werden."""
from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass
from typing import ContextManager, Iterator, Protocol, runtime_checkable

from core.geometrie import Point, Rect


RGBA = tuple[int, int, int, int]


@dataclass(frozen=True)
class LinearGradient:
    """Linearer Farbverlauf von ``start`` nach ``end``; ``stops`` = ((Stelle 0…1, Farbe), …)."""
    start: Point
    end: Point
    stops: tuple[tuple[float, RGBA], ...]


@dataclass(frozen=True)
class RadialGradient:
    """Runder Farbverlauf um ``center`` mit ``radius``; ``stops`` wie beim linearen Verlauf."""
    center: Point
    radius: float
    stops: tuple[tuple[float, RGBA], ...]


@dataclass(frozen=True)
class PatternFill:
    """Muster (``key`` wie in der Mustergalerie) in ``color`` über der Grundfarbe ``ground``."""
    key: str
    color: str = "#000000"
    ground: str = "#ffffff"


@dataclass(frozen=True)
class TextureFill:
    """Eine der mitgelieferten Texturen (``papier``, ``granit``, ``holz``, ``stoff``, ``marmor``, ``sand``)."""
    key: str


@dataclass(frozen=True)
class ImageFill:
    """Ein Bild (Bytes einer Bilddatei), auf die Fläche gestreckt."""
    data: bytes


@dataclass(frozen=True)
class Style:
    """Linien- und Füllangaben: Farbe als (r, g, b, a), Strichstärke in Bildpunkten (0 = keine Linie), Füllung ja/nein, gestrichelt ja/nein."""
    color: tuple[int, int, int, int] = (0, 0, 0, 255)
    width: float = 1.0
    filled: bool = False
    dashed: bool = False
    dash: str | tuple[float, ...] | None = None              # Strichart: "dot", "dash", "dashdot", "dashdotdot" oder ein Muster (Strich, Lücke, …) in Linienbreiten
    cap: str = "square"                                       # Linienenden: "square" (Standard wie bei Qt), "flat" oder "round"
    join: str = "miter"                                       # Ecken der Linie: "miter", "round" oder "bevel"
    outline: RGBA | None = None                              # Linienfarbe, wenn sie von der Füllfarbe abweicht
    fill: LinearGradient | RadialGradient | PatternFill | TextureFill | ImageFill | None = None      # Verlauf als Füllung (gilt statt ``color``, wenn ``filled``)


def rgba(text: str, alpha: int = 255) -> RGBA:
    """Farbe aus ``#rrggbb`` oder ``#rrggbbaa`` (``#rgb`` auch); ``alpha`` gilt, wenn der Text keinen eigenen Alphawert hat."""
    t = text.lstrip("#")
    if len(t) == 3:
        t = "".join(c * 2 for c in t)
    return int(t[0:2], 16), int(t[2:4], 16), int(t[4:6], 16), int(t[6:8], 16) if len(t) >= 8 else alpha


@runtime_checkable
class RenderTarget(Protocol):
    """Struktureller Zeichenvertrag: ein Backend implementiert diese Operationen ohne Qt-Basisklasse."""

    def state(self, opacity: float = 1.0, translate: Point | None = None, rotate: float = 0.0, clip: Rect | None = None,
              antialias: bool | None = None, clip_ellipse: Rect | None = None, flip_h: bool = False, flip_v: bool = False) -> ContextManager["RenderTarget"]:
        """Zeichenzustand begrenzt ändern und danach wiederherstellen (Kontextmanager)."""
    def draw_text(self, text: str, position: Point, font, style: Style) -> None:
        """Text an der Position zeichnen."""
    def draw_text_box(self, text: str, rect: Rect, font, style: Style, align: str = "left", wrap: bool = True, valign: str = "center") -> None:
        """Text in ein Rechteck setzen, mit Ausrichtung, Umbruch und senkrechter Lage."""
    def text_bounds(self, text: str, rect: Rect, font, align: str = "left", wrap: bool = True) -> Rect:
        """Rechteck liefern, das der Text im Rechteck mit der Ausrichtung einnimmt."""
    def draw_rect(self, rect: Rect, style: Style) -> None:
        """Rechteck zeichnen."""
    def push_state(self, opacity: float = 1.0, translate: Point | None = None, rotate: float = 0.0, clip: Rect | None = None,
                   antialias: bool | None = None, clip_ellipse: Rect | None = None, flip_h: bool = False, flip_v: bool = False) -> None:
        """Zeichenzustand sichern und Deckkraft, Verschiebung, Drehung, Ausschnitt, Spiegelung und Glättung setzen."""
    def pop_state(self) -> None:
        """Zuletzt gesicherten Zeichenzustand wiederherstellen."""
    def draw_image(self, data: bytes, rect: Rect, smooth: bool = False, wash: float = 0.0, source_rect: Rect | None = None) -> None:
        """Bild in das Rechteck zeichnen, optional geglättet, aufgehellt oder als Ausschnitt."""
    def apply_image_effects(self, data: bytes, rect: Rect, ellipse: bool, effects: dict) -> tuple[bytes, bool]:
        """Bildeffekte auf die Bilddaten anwenden; liefert neue Daten und ob die Ellipsenmaske bereits angewendet ist."""
    def draw_effects_behind(self, data: bytes, rect: Rect, ellipse: bool, effects: dict) -> None:
        """Effekte, die hinter dem Bild liegen (zum Beispiel Schatten und Leuchten), zeichnen."""
    def draw_text_effects(self, text: str, font, origin: Point, color: RGBA, effects: dict | None, contour: dict | None, highlight: RGBA | None,
                          width: float, line_height: float, ascent: float, underline: bool = False) -> None:
        """Texteffekte (Kontur, Hervorhebung, Schatten) für einen Textlauf zeichnen."""
    def draw_text_path(self, text: str, font, origin: Point, style: Style) -> None:
        """Text als Pfad zeichnen."""
    def draw_shadow(self, ops: list, color: RGBA, blur: float, dx: float, dy: float) -> None:
        """Weichen Schatten eines Pfades mit Farbe, Unschärfe und Versatz zeichnen."""
    def draw_path(self, ops: list, style: Style, antialias: bool | None = True, union: bool = False) -> None:
        """Pfad aus Pfadbefehlen mit dem Stil zeichnen."""
    def draw_ellipse(self, center: Point, rx: float, ry: float, style: Style) -> None:
        """Ellipse um den Mittelpunkt zeichnen."""
    def draw_line(self, start: Point, end: Point, style: Style) -> None:
        """Linie zwischen zwei Punkten zeichnen."""


class RenderBackend:
    """Gemeinsame Grundlage der Zeichenziele: sichere Zustandsverwaltung und die Grundformen, die jedes Ziel liefern muss."""
    @contextmanager
    def state(self, opacity: float = 1.0, translate: Point | None = None, rotate: float = 0.0, clip: Rect | None = None,
              antialias: bool | None = None, clip_ellipse: Rect | None = None, flip_h: bool = False, flip_v: bool = False) -> Iterator["RenderBackend"]:
        """Zeichenzustand begrenzt ändern und bei jedem Ausgang sicher wiederherstellen."""
        self.push_state(opacity=opacity, translate=translate, rotate=rotate, clip=clip, antialias=antialias, clip_ellipse=clip_ellipse, flip_h=flip_h, flip_v=flip_v)
        try:
            yield self
        finally:
            self.pop_state()

    def draw_text(self, text: str, position: Point, font, style: Style) -> None:
        """Text an der Position zeichnen; jedes Ziel setzt das um."""
        raise NotImplementedError

    def draw_text_box(self, text: str, rect: Rect, font, style: Style, align: str = "left", wrap: bool = True, valign: str = "center") -> None:
        """Text in einem Rechteck: vertikal nach ``valign`` ("top", "center"), horizontal nach ``align`` ("left", "center", "right"), mit Zeilenumbruch bei ``wrap``."""
        raise NotImplementedError

    def text_bounds(self, text: str, rect: Rect, font, align: str = "left", wrap: bool = True) -> Rect:
        """Die Fläche, die ``draw_text_box`` mit denselben Angaben belegen würde."""
        raise NotImplementedError

    def draw_rect(self, rect: Rect, style: Style) -> None:
        """Rechteck zeichnen; jedes Ziel setzt das um."""
        raise NotImplementedError

    def push_state(self, opacity: float = 1.0, translate: Point | None = None, rotate: float = 0.0, clip: Rect | None = None,
                   antialias: bool | None = None, clip_ellipse: Rect | None = None, flip_h: bool = False, flip_v: bool = False) -> None:
        """Zeichenzustand sichern und ändern: Ausschnitt ``clip`` (Rechteck) oder ``clip_ellipse`` (Ellipse im Rechteck, im bisherigen Koordinatensystem), Kantenglättung, Deckkraft (mit der bisherigen multipliziert),
        dann Verschiebung, dann Drehung (Grad) um den neuen Ursprung."""
        raise NotImplementedError

    def pop_state(self) -> None:
        """Den mit ``push_state`` gesicherten Zustand wiederherstellen."""
        raise NotImplementedError

    def draw_image(self, data: bytes, rect: Rect, smooth: bool = False, wash: float = 0.0, source_rect: Rect | None = None) -> None:
        """Bild aus Bytes zeichnen. ``source_rect`` wählt einen normalisierten Quellausschnitt (0…1), ohne Quelldaten zu verändern."""
        raise NotImplementedError

    def apply_image_effects(self, data: bytes, rect: Rect, ellipse: bool, effects: dict) -> tuple[bytes, bool]:
        """Effekte, die das Bild selbst verändern (weiche Kanten, 3D-Format, 3D-Drehung): → (neue Bilddaten als PNG, ob die Ellipsenform noch gilt)."""
        raise NotImplementedError

    def draw_effects_behind(self, data: bytes, rect: Rect, ellipse: bool, effects: dict) -> None:
        """Leuchten, Schatten, Tiefe und Spiegelung hinter dem Bild."""
        raise NotImplementedError

    def draw_text_effects(self, text: str, font, origin: Point, color: RGBA, effects: dict | None, contour: dict | None, highlight: RGBA | None,
                          width: float, line_height: float, ascent: float, underline: bool = False) -> None:
        """Eine Textzeile mit Texteffekten (Schatten, Spiegelung, Leuchten, 3D, Kontur, Füllarten …): ``origin`` = Anfang der Grundlinie, ``width`` = Breite der Zeile,
        ``effects`` = Effekte (``vcl/oberflaeche/rendering/wordart/textfx.py``), ``contour`` = {"farbe", "breite", "stil"}, ``highlight`` = Farbe hinter der Zeile."""
        raise NotImplementedError

    def draw_text_path(self, text: str, font, origin: Point, style: Style) -> None:
        """Den Umriss der Buchstaben als Pfad füllen und/oder mit einer Kontur zeichnen (``origin`` = Anfang der Grundlinie; Füllung auch als Verlauf)."""
        raise NotImplementedError

    def draw_shadow(self, ops: list, color: RGBA, blur: float, dx: float, dy: float) -> None:
        """Schatten eines Pfades: die Fläche in ``color`` (mit ihrem Alphawert), um (dx, dy) versetzt und mit Radius ``blur`` weichgezeichnet."""
        raise NotImplementedError

    def draw_path(self, ops: list, style: Style, antialias: bool | None = True, union: bool = False) -> None:
        """Linienzug oder Fläche aus Anweisungen: ``("M", x, y)``, ``("L", x, y)``, ``("Q", cx, cy, x, y)``, ``("C", x1, y1, x2, y2, x, y)``, ``("Z",)`` (Teilpfad schließen),
        ``("E", mx, my, rx, ry)`` (Ellipse) und ``("R", x, y, b, h)`` (Rechteck) als eigene Teilpfade. Gefüllt bei ``style.filled``; ``style.width`` 0 = ohne Linie.
        ``antialias=None``: die Einstellung des Zeichners bleibt. Mit ``union`` wird die Vereinigung aller Teilpfade gezeichnet (eine Außenlinie ohne innere Kanten)."""
        raise NotImplementedError

    def draw_ellipse(self, center: Point, rx: float, ry: float, style: Style) -> None:
        """Ellipse zeichnen; jedes Ziel setzt das um."""
        raise NotImplementedError

    def draw_line(self, start: Point, end: Point, style: Style) -> None:
        """Linie zeichnen; jedes Ziel setzt das um."""
        raise NotImplementedError
