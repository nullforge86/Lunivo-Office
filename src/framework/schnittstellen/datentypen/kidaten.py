"""Ergebnisse der KI als unveränderliche Übergabetypen: die Antwort eines Anbieters und das Ergebnis einer KI-Aufgabe.

``fehler`` ist ``None``, wenn die Anfrage geklappt hat; sonst steht dort die Meldung für den Benutzer und die übrigen Felder sind leer."""
from __future__ import annotations

import threading
from collections.abc import Callable, Mapping
from dataclasses import dataclass

from framework.schnittstellen.datentypen.jsondaten import JsonWert

# Einstellungen einer Anfrage: Werte aus der Konfiguration, dazu der Rückruf für den Strom (``_strom``) und der Abbruch (``_abbruch``).
type KiOptionen = Mapping[str, JsonWert | Callable[[str], None] | threading.Event]


@dataclass(frozen=True)
class AnbieterAntwort:
    """Was ein Anbieter (Claude, Ollama, eigener Anbieter) auf eine Anfrage geliefert hat."""
    ergebnis: str = ""
    fehler: str | None = None
    cent: float | None = None
    abgeschnitten: bool = False


@dataclass(frozen=True)
class KiVorschlag:
    """Ein Vorschlag der KI: ``alt`` steht zeichengenau im Text, ``neu`` soll an seine Stelle."""
    alt: str
    neu: str
    grund: str = ""
    konfidenz: float = 0.5
    quelle: str = "ki"


@dataclass(frozen=True)
class KiAntwort:
    """Ergebnis einer KI-Aufgabe für die Oberfläche. Je nach Aufgabe ist ``text``, ``vorschlaege``, ``woerter`` oder ``bild`` gefüllt."""
    text: str = ""
    fehler: str | None = None
    cent: float | None = None
    abgeschnitten: bool = False
    methode: str = ""                       # „KI“ oder „Lokal“ (Übersetzung)
    kuerzung: str = ""                      # Hinweis, dass die Antwort an der Längengrenze endet
    fundstellen: str = ""                   # Fundstellen der Dokumentensuche
    notiz: str = ""                         # Notiz für den Benutzer (z. B. nicht ausgeführte Websuche)
    vorschlaege: tuple[KiVorschlag, ...] = ()
    woerter: tuple[str, ...] = ()
    bild: bytes = b""
