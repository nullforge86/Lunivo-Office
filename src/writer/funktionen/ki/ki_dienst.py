"""KI-Dienst der Oberfläche (Chat, Aktionen, fortlaufende Assistenten): ordnet die Bedienung dem KI-Dienst des Frameworks zu.

Die Oberfläche holt hier die Dienstobjekte (Konfiguration, KI, Chatverlauf, Drossel), die Regeln des Chat-Bezugs und der Assistenten sowie die
Marken und Meldungstexte. Die Fachlogik bleibt im Framework (``framework.ki``)."""
from __future__ import annotations

from collections.abc import Mapping

import framework.ki as _chat
import framework.ki as _dienst
from framework.ki import (MINDESTABSTAND, Drossel, verzoegerung_begrenzen as _assistent_verzoegerung_begrenzen,
                          absatz_geaendert as _assistent_absatz_geaendert, eingabe_kuerzen as _assistent_eingabe_kuerzen,
                          ergebnis_wirkt as _assistent_ergebnis_wirkt, trenne_begruendung as _assistent_trenne_begruendung)
from framework.ki import ersetze_ergebnis as aenderungen_ersetze_ergebnis
import framework.ki as konfiguration
import framework.ki as _anbieter
from framework.schnittstellen.datentypen import ChatBezug, ChatBild, ChatNachricht, ChatVorschlag, KiAntwort
from writer.werte import unveraenderlich

# ---- Marken der Modelle, Textaktionen, Meldungen (als unveränderliche Werte, nie die Objekte des Frameworks) ------------------------


def ollama_marke() -> str:
    """Vorsilbe der Modelle, die Ollama auf diesem Rechner ausführt."""
    return str(konfiguration.OLLAMA_MARKE)


def eigen_marke() -> str:
    """Vorsilbe der Modelle eigener Anbieter."""
    return str(konfiguration.EIGEN_MARKE)


def auto_marke() -> str:
    """Vorsilbe der automatischen Modellwahl."""
    return str(konfiguration.AUTO_MARKE)


def text_aktionen() -> tuple[tuple[str, str], ...]:
    """(Schlüssel, Name) der Textaktionen."""
    return unveraenderlich(konfiguration.TEXT_AKTIONEN)


def mindestabstand() -> float:
    """Sekunden zwischen zwei Anfragen fortlaufender Assistenten."""
    return float(MINDESTABSTAND)


def denkstufen() -> Mapping[str, Mapping[str, str]]:
    return unveraenderlich(_anbieter.DENKSTUFEN)


def werkzeug_modi() -> tuple[str, ...]:
    return unveraenderlich(_anbieter.WERKZEUG_MODI)


_MELDUNGEN = {"editor": "MELDUNG_EDITOR", "geaendert": "MELDUNG_GEAENDERT", "keine_rezension": "MELDUNG_KEINE_REZENSION",
              "kein_bezug": "MELDUNG_KEIN_BEZUG", "ohne_markierung": "MELDUNG_OHNE_MARKIERUNG", "ohne_verfolgung": "MELDUNG_OHNE_VERFOLGUNG",
              "rezension": "MELDUNG_REZENSION"}


def chat_meldung(art: str) -> str:
    """Meldungstext zum Übernehmen einer Chat-Antwort: ``editor``, ``geaendert``, ``keine_rezension``, ``kein_bezug``, ``ohne_markierung``,
    ``ohne_verfolgung`` oder ``rezension``."""
    return str(getattr(_chat, _MELDUNGEN[art]))


# ---- Dienstobjekte -------------------------------------------------------------------------------------------------------------------
def ki_konfiguration(pfad: str):
    """Die KI-Einstellungen aus der Datei ``pfad`` (``KIKonfig`` des Frameworks)."""
    return konfiguration.KIKonfig(pfad)


def ki_anbinden(konfig, gelernt: dict | None = None):
    """Der KI-Dienst des Frameworks für diese Einstellungen (``KI``)."""
    return _dienst.KI(konfig, gelernt)


def chat_verlauf():
    """Ein leerer Chatverlauf (``ChatModell``)."""
    return _chat.ChatModell()


def assistenten_drossel():
    """Mindestabstand und Höchstzahl je Stunde für fortlaufende Assistenten (``Drossel``)."""
    return Drossel()


def ki_fehler(meldung: str) -> KiAntwort:
    """Ein Ergebnis, das nur eine Fehlermeldung trägt (z. B. wenn der Hintergrundlauf selbst scheitert)."""
    return KiAntwort(fehler=meldung)


# ---- Geld, Ersetzen ------------------------------------------------------------------------------------------------------------------
def als_geld(cent) -> str:
    return _dienst.als_geld(cent)


def ersetze_ergebnis(alt: str, neu: str):
    """→ (Ersetzungen (von, bis, Text) von hinten nach vorn, ganz, Absätze)."""
    return aenderungen_ersetze_ergebnis(alt, neu)


# ---- Chat-Bezug: Antwort und Stelle im Text ----------------------------------------------------------------------------------------------
def bezug_bauen(von: int, bis: int, markiert: bool, revision: int, alt: str, kennung: int, ganz: str = "") -> ChatBezug:
    return _chat.bezug_bauen(von, bis, markiert, revision, alt, kennung, ganz)


def bezug_angewendet() -> ChatBezug:
    return _chat.bezug_angewendet()


def bezug_pruefen(bezug: ChatBezug | None, revision_jetzt: int | None, kennung_jetzt: int | None) -> tuple[bool, str]:
    return _chat.bezug_pruefen(bezug, revision_jetzt, kennung_jetzt)


def ersetz_schritte(alt: str, neu: str) -> tuple[tuple[int, int, str], ...] | None:
    return _chat.ersetz_schritte(alt, neu)


def vorher_der_nachricht(nachricht: ChatNachricht, bezug: ChatBezug | None) -> str:
    return _chat.vorher_der_nachricht(nachricht, bezug)


def vorschau_der_nachricht(nachricht: ChatNachricht, bezug: ChatBezug | None) -> tuple[tuple[str, str], ...] | None:
    return _chat.vorschau_der_nachricht(nachricht, bezug)


def vorschau_einfuegen(neu: str) -> tuple[tuple[str, str], ...]:
    return _chat.vorschau_einfuegen(neu)


def vorschau_stuecke(alt: str, neu: str) -> tuple[tuple[str, str], ...]:
    return _chat.vorschau_stuecke(alt, neu)


def kern_von(nachricht: ChatNachricht) -> str:
    """Der Kern einer Chat-Antwort (ohne Vorrede und Hinweise)."""
    return _chat.kern_von(nachricht)


def chat_vorschlaege(auswahl: bool, leer: bool, konfig=None) -> tuple[ChatVorschlag, ...]:
    return _chat.vorschlaege_fuer_chat(auswahl, leer, konfig)


# ---- Modellfähigkeiten ---------------------------------------------------------------------------------------------------------------
def bild_pruefen(pfad) -> ChatBild:
    return _anbieter.bild_pruefen(pfad)


def denkstufe(schluessel) -> str:
    return _anbieter.denkstufe(schluessel)


# ---- Fortlaufende Assistenten -------------------------------------------------------------------------------------------------------------
def verzoegerung_begrenzen(wert) -> float:
    return _assistent_verzoegerung_begrenzen(wert)


def absatz_geaendert(zuletzt: str | None, jetzt: str) -> bool:
    return _assistent_absatz_geaendert(zuletzt, jetzt)


def eingabe_kuerzen(text: str) -> str:
    return _assistent_eingabe_kuerzen(text)


def ergebnis_wirkt(alt: str, neu: str) -> bool:
    return _assistent_ergebnis_wirkt(alt, neu)


def trenne_begruendung(text: str) -> tuple[str, str]:
    return _assistent_trenne_begruendung(text)
