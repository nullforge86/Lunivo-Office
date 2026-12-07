"""Die KI-Konfiguration als unveränderliche Übergabetypen: eigene Anbieter, Assistenten, KI-Werkzeuge (MCP-Server), Einwilligungen, Modelle
und die Einstellungen von Chat, Websuche und Dokumentensuche.

Die Feldnamen der Einstellungen sind die Schlüssel der Konfigurationsdatei; geändert wird über die Befehle der Konfiguration, nie am Wert."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class KiAnbieter:
    """Ein eigener Anbieter (OpenAI-kompatible Schnittstelle). ``verwendungFuer``: Etiketten wie „text“, „bilder“, „visuell“."""
    id: str
    name: str = ""
    url: str = ""
    schluessel: str = ""
    modell: str = ""
    verwendungFuer: tuple[str, ...] = ()


@dataclass(frozen=True)
class KiAssistent:
    """Eine Schnelle KI-Aktion (``art`` „aktion“) oder ein fortlaufender Assistent (``art`` „fortlaufend“)."""
    id: str
    art: str = "aktion"
    name: str = ""
    prompt: str = ""
    modus: str = "hinweis"
    zugriff: str = "kontext"
    symbol: str = ""
    kommentar: bool = False
    modell: str = ""
    an: bool = False
    ausloeser: str = "knopf"
    umfang: str = "absatz"
    verzoegerung: float = 0.0


@dataclass(frozen=True)
class McpServer:
    """Ein KI-Werkzeug: ein Programm, das der Benutzer einträgt (``befehl``) und das Lunivo nur für die Dauer einer Frage startet."""
    id: str
    name: str = ""
    befehl: str = ""
    an: bool = False


@dataclass(frozen=True)
class Einwilligung:
    """Wer (``anbieter``) welchen Umfang an Text bekommen darf, und seit wann (Datum als Text)."""
    anbieter: str
    umfang: str
    seit: str = ""


@dataclass(frozen=True)
class KiModell:
    """Ein wählbares Modell für die Felder „welches Modell?“."""
    id: str
    name: str
    lokal: bool = False
    verwendungFuer: tuple[str, ...] = ()


@dataclass(frozen=True)
class ChatOptionen:
    """Die erweiterten Einstellungen des KI-Chats. ``werkzeuge``: „fragen“ oder (nur für die Sitzung) „automatisch“."""
    maxLaenge: int = 0
    temperatur: float = 0.2
    topP: float | None = 1.0
    stopp: str = ""
    direkt: bool = False
    denktiefe: str = "auto"
    werkzeuge: str = "fragen"
    keepAlive: int = 30
    numCtx: int = 8192
    streaming: bool = True
    numThread: int = 0


@dataclass(frozen=True)
class WebsucheOptionen:
    """Einstellungen der Websuche der KI."""
    an: bool = False
    anbieter: str = "searxng"
    url: str = ""
    schluessel: str = ""
    anzahl: int = 5


@dataclass(frozen=True)
class DokumentsucheOptionen:
    """Lokale Dokumentensuche: ``ordner`` sind die freigegebenen Ordner (absolut), ``anzahl`` die Abschnitte je Frage."""
    an: bool = False
    ordner: tuple[str, ...] = ()
    anzahl: int = 4
