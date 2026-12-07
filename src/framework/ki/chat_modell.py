"""Zustand des KI-Chats ohne Oberfläche: Nachrichten, Phase, Anfragekennung, Gesprächsliste. Schicht 1 — kennt weder Dienst noch Qt."""
from __future__ import annotations

from collections.abc import Mapping, Sequence

import framework.ki.chat_antwort as CA
from framework.schnittstellen.datentypen import ChatBezug, ChatBild, ChatFehler, ChatGespraech, ChatNachricht, JsonFolge

MAX_GESPRAECHE = 20          # so viele frühere Gespräche merkt sich „Verlauf“ (nur im Speicher)
TITEL_LAENGE = 40
PHASEN = ("leer", "laufend", "fehler", "bereit")


def fehler_objekt(text: str) -> ChatFehler:
    """Aus einer Fehlermeldung des Dienstes Titel, Art und Text; ``art`` steuert die Darstellung."""
    t = text.lower()
    if "zustimmung" in t:
        art, titel = "zustimmung", "Keine Zustimmung"
    elif "schlüssel" in t or "modell" in t:
        art, titel = "konfiguration", "KI nicht eingerichtet"
    else:
        art, titel = "fehler", "Keine Antwort"
    return ChatFehler(titel, art, text)


def gespraechstitel(text: str) -> str:
    """Titel eines Gesprächs aus dem ersten Text, auf eine Zeile gekürzt."""
    z = " ".join(text.split())
    return z if len(z) <= TITEL_LAENGE else z[:TITEL_LAENGE - 1].rstrip() + "…"


class ChatModell:
    """Zustand des KI-Chats: laufendes Gespräch, frühere Gespräche und offene Anfrage."""
    def __init__(self) -> None:
        """Leeren Chat anlegen."""
        self._nachrichten: list[ChatNachricht] = []      # das laufende Gespräch
        self._gespraeche: list[ChatGespraech] = []       # frühere Gespräche, neuestes zuerst
        self._offen: int | None = None           # Kennung der Anfrage, auf die noch gewartet wird
        self._zaehler = 0
        self._nr = 0                             # fortlaufende Kennung der Nachrichten (``nr``); der Index ist nicht stabil
        self.teil = ""                           # bisher eingetroffener Antworttext der laufenden Anfrage (Streaming), nur im Speicher
        self._bezug_offen: ChatBezug | None = None       # Bezug (Stelle im Text) der laufenden Anfrage; nur im Speicher
        self.wiederhol_bilder: tuple[ChatBild, ...] = ()   # Anhang der Nachricht, die ``wiederholen()`` zuletzt herausgenommen hat

    # ---- Zustand
    @property
    def nachrichten(self) -> tuple[ChatNachricht, ...]:
        """Die Nachrichten des laufenden Gesprächs."""
        return tuple(self._nachrichten)

    @property
    def gespraeche(self) -> tuple[ChatGespraech, ...]:
        """Frühere Gespräche, neuestes zuerst."""
        return tuple(self._gespraeche)

    @property
    def phase(self) -> str:
        """Aktuelle Phase des Chats (zum Beispiel laufend oder bereit)."""
        if self._offen is not None:
            return "laufend"
        if not self._nachrichten:
            return "leer"
        return "fehler" if self._nachrichten[-1].fehler else "bereit"

    @property
    def titel(self) -> str:
        """Titel des laufenden Gesprächs."""
        for n in self._nachrichten:
            if n.rolle == "mensch":
                return gespraechstitel(n.text)
        return ""

    def verlauf(self) -> JsonFolge:
        """Was an die KI geht: ohne Fehler, im Format des Dienstes."""
        return tuple({"rolle": n.rolle, "text": n.text,
                      **({"bilder": [{"pfad": b.pfad, "typ": b.typ, "bytes": b.groesse} for b in n.bilder]} if n.bilder else {})}
                     for n in self._nachrichten if not n.fehler)

    # ---- Änderungen
    def _neu(self, rolle: str, text: str, cent=None, fehler: ChatFehler | None = None, bilder: Sequence[ChatBild] | None = None,
             bezug: ChatBezug | None = None, zusatz: Mapping[str, str] | None = None) -> ChatNachricht:
        """Neue Nachricht mit fortlaufender Nummer anlegen."""
        self._nr += 1
        einleitung, kern, erklaerung = CA.teilen(text) if rolle == "ki" and fehler is None else ("", "", "")
        n = ChatNachricht(rolle, text, self._nr, cent, fehler, tuple(bilder or ()), bezug or None, einleitung, kern, erklaerung, **(zusatz or {}))
        self._nachrichten.append(n)
        return n

    def anfrage(self, text: str, bilder: Sequence[ChatBild] | None = None, bezug: ChatBezug | None = None) -> int:
        """Nutzernachricht (mit geprüften Bildanhängen) aufnehmen und eine Anfrage beginnen; liefert deren Kennung."""
        self._neu("mensch", text, bilder=bilder)
        return self.beginnen(bezug)

    def beginnen(self, bezug: ChatBezug | None = None) -> int:
        """Neue Anfrage beginnen; liefert ihre Kennung."""
        self._bezug_offen = bezug
        self.teil = ""
        self._zaehler += 1
        self._offen = self._zaehler
        return self._offen

    def teil_setzen(self, kennung: int, text: str) -> bool:
        """Zwischenstand der Antwort; veraltete Anfragen werden verworfen."""
        if kennung != self._offen:
            return False
        self.teil = text
        return True

    def antwort(self, kennung: int, text: str, cent=None, notiz: str = "", kuerzung: str = "", fundstellen: str = "") -> bool:
        """Antwort der KI aufnehmen; falsch, wenn die Anfrage veraltet ist."""
        if kennung != self._offen:
            return False                      # veraltet (neues Gespräch, Abbruch, Wiederholung)
        self._offen = None
        self.teil = ""
        bezug, self._bezug_offen = self._bezug_offen, None
        self._neu("ki", text, cent, bezug=bezug, zusatz={"notiz": notiz, "kuerzung": kuerzung, "fundstellen": fundstellen})
        return True

    def fehler(self, kennung: int, text: str) -> bool:
        """Fehler der Anfrage aufnehmen; falsch, wenn die Anfrage veraltet ist."""
        if kennung != self._offen:
            return False
        self._offen = None
        self.teil = ""
        self._neu("ki", text, None, fehler_objekt(text))
        return True

    def aktion(self, name: str, text: str, cent=None, bezug: ChatBezug | None = None) -> None:
        """Ergebnis einer Schnellen KI-Aktion: Verlauf und Anzeige führen dieselben zwei Nachrichten."""
        self._neu("mensch", f"Aktion „{name}“ auf den Text anwenden.")
        self._neu("ki", text, cent, bezug=bezug)

    def bezug_von(self, index: int) -> ChatBezug | None:
        """Bezug der KI-Nachricht ``index`` (None, wenn es keinen gibt)."""
        if not 0 <= index < len(self._nachrichten):
            return None
        n = self._nachrichten[index]
        return n.bezug if n.rolle == "ki" and not n.fehler else None

    def index_von_nr(self, nr: int | None) -> int | None:
        """Aktueller Platz der Nachricht mit Kennung ``nr`` (None, wenn sie nicht mehr im Gespräch ist)."""
        if nr is None:
            return None
        for i, n in enumerate(self._nachrichten):
            if n.nr == nr:
                return i
        return None

    def abbrechen(self) -> None:
        """Die Antwort der laufenden Anfrage wird nicht mehr angenommen."""
        self.teil = ""
        self._offen = None
        self._bezug_offen = None

    def wiederholen(self) -> str | None:
        """Letzte Nutzernachricht erneut senden: davor liegende Antwort/Fehler fällt weg. Liefert den Text oder None; danach ``beginnen()``."""
        self._offen = None
        self._bezug_offen = None
        self.wiederhol_bilder = ()
        self.teil = ""
        while self._nachrichten and self._nachrichten[-1].rolle != "mensch":
            self._nachrichten.pop()
        if not self._nachrichten:
            return None
        letzte = self._nachrichten.pop()
        self.wiederhol_bilder = letzte.bilder
        return letzte.text

    def neues_gespraech(self) -> None:
        """Laufendes Gespräch ablegen und ein neues beginnen."""
        if self._nachrichten:
            self._gespraeche.insert(0, ChatGespraech(self.titel or "Gespräch", tuple(self._nachrichten)))
            del self._gespraeche[MAX_GESPRAECHE:]
        self._nachrichten = []
        self.wiederhol_bilder = ()              # ein Anhang gehört zum Gespräch und fällt mit ihm weg
        self.teil = ""
        self._offen = None
        self._bezug_offen = None

    def gespraech_laden(self, index: int) -> bool:
        """Früheres Gespräch laden; falsch bei ungültigem Index."""
        if not 0 <= index < len(self._gespraeche):
            return False
        eintrag = self._gespraeche.pop(index)
        self.neues_gespraech()
        self._nachrichten = list(eintrag.nachrichten)
        return True
