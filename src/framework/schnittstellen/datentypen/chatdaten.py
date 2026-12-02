"""Der KI-Chat als unveränderliche Übergabetypen: Nachricht, Bildanhang, Fehler, Bezug zur Stelle im Text, Gespräch, Vorschlag.

Der Bezug liegt nur im Speicher: ``alt`` und ``ganz`` werden nie gesendet, gespeichert oder protokolliert."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ChatBild:
    """Ein geprüfter Bildanhang. ``fehler`` ist ``None``, wenn das Bild taugt; sonst steht dort die Meldung und die übrigen Felder sind leer."""
    pfad: str = ""
    typ: str = ""
    groesse: int = 0                        # Byte
    fehler: str | None = None


@dataclass(frozen=True)
class ChatFehler:
    """Fehlermeldung des Dienstes für die Anzeige; ``art`` („zustimmung“, „konfiguration“, „fehler“) steuert die Darstellung."""
    titel: str
    art: str
    text: str


@dataclass(frozen=True)
class ChatBezug:
    """Die Stelle im Text zum Sendezeitpunkt. ``dokument``: Kennung des Frameworks. ``angewendet``: Die Aktion hat ihr Ergebnis schon selbst
    ins Dokument geschrieben."""
    von: int = 0
    bis: int = 0
    markiert: bool = False
    revision: int = 0
    alt: str = ""                           # der markierte Text
    ganz: str = ""                          # ohne Markierung der Dokumenttext (nur für den Vorher/Nachher-Vergleich)
    dokument: int = 0
    angewendet: bool = False


@dataclass(frozen=True)
class ChatNachricht:
    """Eine Nachricht des Gesprächs. ``rolle``: „mensch“ oder „ki“; ``nr``: fortlaufende Kennung (der Platz in der Liste ist nicht stabil).
    Nur KI: ``einleitung``/``kern``/``erklaerung`` (siehe ``chat_antwort``) und die Hinweise ``notiz``/``kuerzung``/``fundstellen``."""
    rolle: str
    text: str
    nr: int | None = None
    cent: float | None = None
    fehler: ChatFehler | None = None
    bilder: tuple[ChatBild, ...] = ()
    bezug: ChatBezug | None = None
    einleitung: str = ""
    kern: str = ""
    erklaerung: str = ""
    notiz: str = ""
    kuerzung: str = ""
    fundstellen: str = ""


@dataclass(frozen=True)
class ChatGespraech:
    """Ein früheres Gespräch für „Verlauf“."""
    titel: str
    nachrichten: tuple[ChatNachricht, ...] = ()


@dataclass(frozen=True)
class ChatVorschlag:
    """Eine Aufgabe, die der Chat vorschlägt (Chip und Vorlagenmenü). ``aktiv`` ist False, wenn sie Text braucht und das Dokument leer ist."""
    id: str
    titel: str
    anweisung: str
    aktiv: bool = True
    hinweis: str = ""
