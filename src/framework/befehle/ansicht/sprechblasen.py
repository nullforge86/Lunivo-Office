"""Sprechblasen (Kommentare und Änderungen im Seitenrand): Abfragen. Einstellungen, Blasen, Maße und Stapelung berechnet der Kern; die Oberfläche
erhält unveränderliche Beschreibungen und Kopien."""
from __future__ import annotations

from collections.abc import Sequence
from dataclasses import asdict

from core.objekte import formen as modell
from core.formatierung.schrift import standard_engine
from framework.sitzungen import sitzung as _steuerung
from framework.schnittstellen.programm import Einstellungen
from framework.schnittstellen.datentypen import BlasenEinstellung, BlasenKatalog, BlasenSchrift, Sprechblase
from core.bearbeitung.sitzung import Bearbeitungssitzung


def _einstellung(k: dict) -> BlasenEinstellung:
    """Einstellung der Sprechblasen aus den Werten des Kerns."""
    return BlasenEinstellung(verwenden=k["verwenden"], breite_mm=float(k["breite_mm"]), empfohlen=bool(k["empfohlen"]), rand=k["rand"],
                             linien=bool(k["linien"]), ausrichtung=k["ausrichtung"])


def sprechblasen_katalog() -> BlasenKatalog:
    """Auswahlmöglichkeiten, Standardwerte und Maße."""
    return BlasenKatalog(verwenden=tuple(modell.VERWENDEN), rand=tuple(modell.RAND), ausrichtung=tuple(modell.AUSRICHTUNG),
                         standard=_einstellung(modell.STANDARD), luecke_mm=modell.LUECKE_MM, kopf_hoehe=modell.KOPF_HOEHE,
                         blase_rand=modell.BLASE_RAND, blase_ueberabtastung=modell.BLASE_UEBERABTASTUNG)


def konfig_lesen(e: Einstellungen) -> BlasenEinstellung:
    """Die Einstellungen der Sprechblasen (fehlende oder ungültige Werte bekommen den Standard)."""
    return _einstellung(modell.konfig_lesen(e))


def breite_mm(konfig: BlasenEinstellung) -> float:
    """Breite der Sprechblasen in mm."""
    return modell.breite_mm(asdict(konfig))


def aktiv(konfig: BlasenEinstellung) -> bool:
    """Wahr, wenn Sprechblasen verwendet werden."""
    return modell.aktiv(asdict(konfig))


def blasen_px(schluessel: str) -> int:
    """Schriftgröße der Blasen im Editor (Bildpunkte bei 100 % Zoom) zu „klein“, „mittel“, „gross“."""
    return modell.blasen_px(schluessel)


def karten_pt(schluessel: str) -> float:
    """Schriftgröße der Kommentarkarten in Punkt zu „klein“, „mittel“, „gross“."""
    return modell.karten_pt(schluessel)


def blasen_schrift(px: float) -> BlasenSchrift:
    """Die Schrift der Blasen: Grundschrift des Dokuments, Größe aus Bildpunkten (96 dpi) in Punkt."""
    f = modell.blasen_schrift(px)
    return BlasenSchrift(f.family, f.size_pt, f.weight, f.italic)


def _sitzung(kennung: int):
    """Bearbeitungssitzung zur Dokumentkennung."""
    return _steuerung._sitzungen[kennung].sitzung


def sammeln(kennung: int, verwenden: str = "Nur für Kommentare") -> tuple[Sprechblase, ...]:
    """Alle Blasen des Dokuments in Textreihenfolge als unveränderliche Beschreibungen."""
    return _beschreibungen(modell.sammeln_modell(_sitzung(kennung), verwenden))


def _blasen(dokument, verwenden: str) -> tuple[Sprechblase, ...]:
    """Wie ``sammeln`` für ein Dokument ohne Kennung (Druckausgabe): gelesen auf einer eigenen Sitzung über dasselbe Dokument."""
    return _beschreibungen(modell.sammeln_modell(Bearbeitungssitzung(dokument), verwenden))


def _beschreibungen(gefunden) -> tuple[Sprechblase, ...]:
    """Sprechblasen als Beschreibungen für die Oberfläche."""
    return tuple(Sprechblase(b.von, b.bis, b.autor, b.datum, b.art, b.text, b.farbe, b.kid) for b in gefunden)


def messen(blase: Sprechblase, breite: float, schrift: BlasenSchrift) -> float:
    """Höhe der Blase bei gegebener Breite (Bildpunkte des Zeichengeräts)."""
    return modell.messen(standard_engine(), blase, breite, schrift)


def stapeln(anker_y: Sequence[float], hoehen: Sequence[float], unten: float, abstand: float = 6.0) -> tuple[float, ...]:
    """Obere Kanten der Blasen: so nah wie möglich am Anker, ohne Überlappung."""
    return tuple(modell.stapeln(list(anker_y), list(hoehen), unten, abstand))


def ortszeit(iso: str) -> str:
    """Zeitangabe der Blase in der Ortszeit."""
    return modell.ortszeit(iso)
