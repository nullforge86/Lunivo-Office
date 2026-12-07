"""Die KI-Ebene: Korrigieren, Vorschläge, Übersetzen, Zusammenfassen, Text bearbeiten, Chat.

Freiwillig und nach außen nur auf ausdrücklichen Knopfdruck:
  · Ollama — läuft auf diesem Rechner (127.0.0.1:11434), der Text verlässt das Gerät nicht.
  · Claude — Anthropic-API, nur mit eigenem Schlüssel und nur nach Ihrer Zustimmung (siehe KIKonfig.claude_erlaubt).
  · Eigener Anbieter — OpenAI-kompatible Schnittstelle unter einer von Ihnen eingetragenen Adresse.
Schlüssel stehen nie im Quelltext, sondern in einer Datei mit Zugriff nur für den Benutzer (0600).
"""
from __future__ import annotations

import json
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from collections.abc import Sequence
from dataclasses import asdict, replace

import framework.ki.modellfaehigkeit as MF
from framework.schnittstellen.datentypen import AnbieterAntwort, JsonObjekt, KiAntwort, KiOptionen, McpServer

from framework.ki.ki_konfiguration import (OLLAMA_URL, CLAUDE_URL, OLLAMA_MARKE, EIGEN_MARKE, ARGOS_MARKE, AUTO_MARKE, LERN_SCHWELLE, UMFAENGE, EMPFAENGER,
                                           SPRACHEN, MODELLE_FEST, PREISE, TEXT_AKTIONEN, VORLAGE_ANWEISUNG, ANBIETER_TAGS, CHAT_VORGABE, AUFGABEN,
                                           ANBIETER_VORLAGEN, ASSISTENT_ARTEN, AKTIONS_MODI, FORTLAUFEND_MODI, ASSISTENT_AUSLOESER, ASSISTENT_UMFAENGE,
                                           KOMMENTAR_ZUSATZ, KOMMENTAR_NUR, VORLAGEN_ASSISTENT, VORSCHLAG_BAUPLAN, assistent_normiert, KIKonfig, ist_lokale_url)



import framework.ki.chat_antwort as CA
import framework.ki.ki_bildgenerierung as BG
import framework.ki.ki_chat_kontext as CK
from framework.ki.ki_claude import claude_anfrage
from framework.ki.ki_eigen import eigen_anfrage
from framework.ki.ki_ollama import ollama_anfrage
import framework.ki.ki_textaktionen as TA
import framework.ki.ki_transport as T

# Die Bausteine der Anbieter bleiben unter dem bisherigen Importpfad verfügbar.
from framework.ki.ki_transport import json_dict as _json_dict, post_roh as post, bilder_lesen, ohne_gruebeln
from framework.ki.ki_claude import cent_fuer
from framework.ki.ki_ollama import (KEEP_ALIVE_MIN, KEEP_ALIVE_MAX, NUM_CTX_STUFEN, NUM_PREDICT_CHAT, NUM_PREDICT_MIN, NUM_PREDICT_MAX, ZEICHEN_JE_TOKEN,
                                    keep_alive_begrenzen, num_thread_begrenzen, num_ctx_begrenzen, num_predict_fuer, num_ctx_fuer)

# Anweisungen bleiben unter dem bisherigen Importpfad verfügbar.
from framework.ki.ki_anweisungen import (NUR_ZEILEN as _NUR_ZEILEN, zettel as _zettel, steckbrief, anweisung_korrektur, anweisung_uebersetzung,
                                         anweisung_vorschlaege, ANWEISUNG_ZUSAMMENFASSUNG, ANWEISUNG_ANALYSE, anweisung_text_aktion)
import framework.ki.argos as argos
import framework.ki.ki_werkzeugschleife as WS




def als_geld(cent) -> str:
    """Kosten in Cent als Geldbetrag mit Euro-Zeichen; leer ohne Angabe."""
    if cent is None:
        return ""
    return "unter 1 Cent" if cent < 1 else f"{cent / 100:.2f} $".replace(".", ",")



class KI:
    """Zugang zur KI: wählt Modell und Anbieter und führt Anfragen für Korrektur, Übersetzung, Zusammenfassung und weitere Aufgaben aus."""
    def __init__(self, konfig: KIKonfig, gelernt: dict | None = None):
        """KI über den gespeicherten Einstellungen anlegen, optional mit gelernten Wörtern."""
        self.k = konfig
        self.gelernt = gelernt if gelernt is not None else {"woerter": {}, "inRuhe": {}}

    def modell(self, aufgabe: str | None = None) -> str:
        """Modell für die Aufgabe; ohne eigene Zuweisung das Standardmodell."""
        return (self.k["aufgaben"].get(aufgabe) if aufgabe else None) or self.k["modell"]

    def verfuegbar(self) -> bool:
        """Wahr, wenn das gewählte Modell benutzbar ist (Schlüssel, Dienst oder eigener Anbieter vorhanden)."""
        m = self.k["modell"]
        if m.startswith(EIGEN_MARKE):
            return self.k.anbieter_holen(m[len(EIGEN_MARKE):]) is not None
        return m.startswith(OLLAMA_MARKE) or bool(self.k["apiKey"])

    def verfuegbar_fuer(self, aufgabe: str | None = None) -> bool:
        """Wie ``verfuegbar``, aber für das Modell der Aufgabe: argos: und auto: gehen auch ohne Standardmodell (lokal)."""
        m = self.modell(aufgabe)
        return True if m.startswith((ARGOS_MARKE, AUTO_MARKE)) else self.verfuegbar()

    def schickt_nach_aussen(self, modell: str | None = None) -> str | None:
        """Name des Empfängers, wenn der Text das Gerät verlässt — sonst None."""
        m = modell or self.k["modell"]
        if m.startswith(ARGOS_MARKE):
            return None
        if m.startswith(AUTO_MARKE):
            return self.schickt_nach_aussen(self.k["modell"]) if self.verfuegbar() else None
        if m.startswith(OLLAMA_MARKE):
            return None
        if m.startswith(EIGEN_MARKE):
            a = self.k.anbieter_holen(m[len(EIGEN_MARKE):])
            return None if (a and ist_lokale_url(a.url)) else (a.name if a else "einen eigenen Anbieter")
        return "Anthropic (Claude)"

    # ---- Fähigkeiten des Chat-Modells (denken, Bild) — nie die Oberfläche blockieren
    _faehig: dict = {}                       # Ollama-Modell -> (Zeitpunkt, {Fähigkeiten} | None bei Fehler)
    _faehig_laeuft: set = set()
    FAEHIG_NEU_NACH = 30.0                   # Sekunden, bis ein fehlgeschlagenes Abfragen wiederholt wird
    faehigkeit_bekannt = staticmethod(lambda: None)       # vom KI-Dienst ersetzt: wird (aus einem Faden) gerufen, wenn eine Abfrage fertig ist

    def _ollama_faehigkeiten(self, name: str, warten: bool) -> set | None:
        """Fähigkeiten laut Ollama (/api/show → capabilities), mit Zwischenspeicher. ``warten=False``: nur aus dem Speicher, sonst im
        Hintergrund holen (None = noch unbekannt)."""
        alt = KI._faehig.get(name)
        if alt and (alt[1] is not None or time.monotonic() - alt[0] < self.FAEHIG_NEU_NACH):
            return alt[1]
        if not warten:
            if name not in KI._faehig_laeuft:
                KI._faehig_laeuft.add(name)
                threading.Thread(target=self._ollama_faehigkeiten_holen, args=(name,), daemon=True).start()
            return None
        return self._ollama_faehigkeiten_holen(name)

    def _ollama_faehigkeiten_holen(self, name: str) -> set | None:
        """Fähigkeiten eines Ollama-Modells vom Dienst abfragen; ``None`` bei Fehler."""
        try:
            with post(OLLAMA_URL + "/api/show", {}, {"model": name}, 3) as r:
                f = _json_dict(r).get("capabilities")
            erg = {str(x) for x in f} if isinstance(f, list) else set()
        except (urllib.error.URLError, OSError, ValueError):
            erg = None                                              # unbekannt = nicht fähig
        KI._faehig[name] = (time.monotonic(), erg)
        KI._faehig_laeuft.discard(name)
        try:
            self.faehigkeit_bekannt()
        except Exception:                                           # die Rückmeldung an die Oberfläche darf die Abfrage nie stören
            pass
        return erg

    def faehigkeit(self, modell: str, warten: bool = True) -> tuple[bool, bool]:
        """(denken, bild) für die Modellkennung (claude-…, ollama:…, eigen:…). Mit ``warten=False`` nie blockierend."""
        m = modell or ""
        if m.startswith(OLLAMA_MARKE):
            f = self._ollama_faehigkeiten(m[len(OLLAMA_MARKE):], warten) or set()
            return ("thinking" in f, "vision" in f)
        if m.startswith(EIGEN_MARKE):
            a = self.k.anbieter_holen(m[len(EIGEN_MARKE):])
            return (a is not None, bool(a) and "visuell" in a.verwendungFuer)   # Denktiefe wird nur bei Wahl gesendet, mit Rückfall bei 400
        if m.startswith((ARGOS_MARKE, AUTO_MARKE)):
            return (False, False)
        return MF.claude_faehig(m)

    def kann_bild(self, modell: str | None = None) -> bool:
        """Für die Oberfläche: nie blockierend; während die Abfrage bei Ollama läuft (oder scheitert) False."""
        return self.faehigkeit(modell or self.modell("chatbot"), False)[1]

    def kann_denken(self, modell: str | None = None) -> bool:
        """Wahr, wenn das Modell Denkschritte unterstützt."""
        return self.faehigkeit(modell or self.modell("chatbot"), False)[0]

    def websuche_ziel(self) -> str | None:
        """Wohin die Frage der Websuche geht, wenn das nicht dieser Rechner ist (Brave oder eine nicht lokale Adresse), sonst None."""
        ws = self.k.websuche_optionen()
        if not ws.an:
            return None
        if ws.anbieter == "brave":
            return "Websuche (Brave Search)"
        url = (ws.url or "").strip()
        if not url or ist_lokale_url(url):
            return None
        return "Websuche (" + (urllib.parse.urlparse(url).hostname or url) + ")"

    def zustimmung_fehlt(self, modell: str | None = None, umfang: str = "auszug") -> str | None:
        """Sperre an der Sendestelle: Geht der Text an einen Dienst außerhalb dieses Rechners und liegt dafür keine Einwilligung vor, kommt eine
        Fehlermeldung zurück (sonst None). Unabhängig von der Rückfrage in der Oberfläche — ohne Zustimmung wird nichts gesendet."""
        ziel = self.schickt_nach_aussen(modell)
        if ziel is None or self.k.hat_einwilligung(ziel, umfang):
            return None
        return f"Es liegt keine Zustimmung vor, Text an „{ziel}“ zu senden ({UMFAENGE[umfang]}). Nichts wurde gesendet."

    def anfrage(self, anweisung: str, text, bauplan=None, modell: str | None = None, optionen: KiOptionen | None = None) -> AnbieterAntwort:
        """Anfrage an das Modell stellen; vorher wird die Einwilligung geprüft."""
        m = modell or self.k["modell"]
        if self.verfuegbar() and (sperre := self.zustimmung_fehlt(m)) is not None:      # fehlt schon der Schlüssel, nennt der Zweig unten den eigentlichen Grund
            return AnbieterAntwort(fehler=sperre)
        if m.startswith(EIGEN_MARKE):
            return self._eigen(self.k.anbieter_holen(m[len(EIGEN_MARKE):]), anweisung, text, bauplan, optionen)
        if m.startswith(OLLAMA_MARKE):
            return self._ollama(anweisung, text, bauplan, m[len(OLLAMA_MARKE):], optionen)
        return self._claude(anweisung, text, bauplan, m, optionen)

    _stufe = staticmethod(T.stufe)
    _stopp = staticmethod(T.stopp_liste)

    def _claude(self, anweisung, text, bauplan, modell, optionen=None) -> AnbieterAntwort:
        """Anfrage an Claude richten."""
        return claude_anfrage(CLAUDE_URL, self.k["apiKey"], anweisung, text, bauplan, modell, optionen)

    def _ollama(self, anweisung, text, bauplan, modell, optionen=None) -> AnbieterAntwort:
        """Anfrage an den lokalen Ollama-Dienst richten."""
        return ollama_anfrage(OLLAMA_URL, self.k.chat_optionen(), anweisung, text, bauplan, modell, optionen)

    def _eigen(self, a, anweisung, text, bauplan, optionen=None) -> AnbieterAntwort:
        """Anfrage an einen selbst eingerichteten Anbieter richten."""
        return eigen_anfrage(a, anweisung, text, bauplan, optionen)

    # ---- die Anwendungen
    def _als_text(self, r: AnbieterAntwort, methode: str = "") -> KiAntwort:
        """Die Antwort des Anbieters als Ergebnis der Aufgabe; die Kosten werden dabei verbucht."""
        if r.fehler is not None:
            return KiAntwort(fehler=r.fehler)
        self._kosten(r.cent)
        return KiAntwort(text=r.ergebnis, cent=r.cent, abgeschnitten=r.abgeschnitten, methode=methode)

    def _text(self, anweisung, text, aufgabe=None, optionen: KiOptionen | None = None) -> KiAntwort:
        """Anfrage stellen und die Antwort als Text liefern."""
        return self._als_text(self.anfrage(anweisung, text, None, self.modell(aufgabe), optionen))

    def _kosten(self, cent) -> None:
        """Kosten der Anfrage zur Summe addieren."""
        if cent:
            self.k.setze("kosten", self.k["kosten"] + cent)

    def korrigieren(self, text):
        """Text korrigieren lassen."""
        return self._text(anweisung_korrektur(self.k, self.gelernt), text)
    def uebersetzen(self, text, sprache, quelle: str = "") -> KiAntwort:
        """Je nach Modell der Aufgabe: Argos (lokal), KI oder Automatisch (KI wenn eingeschaltet, erlaubt und erreichbar, sonst lokal;
        schlägt die KI fehl, einmal lokal). Im Ergebnis steht ``methode`` („KI“ oder „Lokal“). Ohne ``quelle`` wird die Ausgangssprache erkannt."""
        m = self.modell("uebersetzung")
        if m.startswith(ARGOS_MARKE):
            return argos.uebersetze(text, sprache, quelle or None)
        if m.startswith(AUTO_MARKE):
            std = self.k["modell"]
            if self.verfuegbar() and self.zustimmung_fehlt(std) is None:
                r = self._uebersetzen_ki(text, sprache, std, quelle)
                if r.fehler is None:
                    return r
            return argos.uebersetze(text, sprache, quelle or None)
        r = self._text(anweisung_uebersetzung(sprache, quelle), text, "uebersetzung")
        return r if r.fehler is not None else replace(r, methode="KI")

    def _uebersetzen_ki(self, text, sprache, modell, quelle: str = "") -> KiAntwort:
        """Text mit dem Modell in die Sprache übersetzen."""
        r = self._als_text(self.anfrage(anweisung_uebersetzung(sprache, quelle), text, None, modell), "KI")
        return r if r.fehler is not None else replace(r, abgeschnitten=False)
    def zusammenfassen(self, text):
        """Text zusammenfassen lassen."""
        return self._text(ANWEISUNG_ZUSAMMENFASSUNG, text, "zusammenfassen")
    def text_analyse(self, text):
        """Text analysieren lassen."""
        return self._text(ANWEISUNG_ANALYSE, text, "textanalyse")
    def eigener_assistent(self, text, prompt, kommentar: bool = False, modell: str = "", nur_kommentar: bool = False,
                          optionen: KiOptionen | None = None) -> KiAntwort:
        """``kommentar``: die KI begründet ihre Änderung nach ``KOMMENTAR_ZUSATZ``; ``nur_kommentar``: sie antwortet nur mit einem Kommentar;
        ``modell``: Modell des Assistenten (leer = Standard); ``optionen``: z. B. ``_strom``/``_abbruch`` (abbrechbare Hintergrundanfrage)."""
        prompt = prompt + (KOMMENTAR_NUR if nur_kommentar else KOMMENTAR_ZUSATZ if kommentar else "")
        return self._als_text(self.anfrage(prompt, text, None, modell or self.modell(None), optionen))

    def satz_umschreiben(self, satz: str, grund: str = "") -> KiAntwort:
        """Ein zu langer oder verschachtelter Satz in kürzere Sätze — der Sinn bleibt, nichts kommt dazu."""
        anweisung = ("Der folgende deutsche Satz ist zu lang oder zu verschachtelt (" + grund.rstrip(".") + "). Schreibe ihn in zwei oder mehr kürzere, klare Sätze um. "
                     "Ändere den Sinn nicht, erfinde nichts dazu, behalte Ton und Wortwahl bei. "
                     + EMPFAENGER.get(self.k["empfaenger"], EMPFAENGER["egal"])
                     + " Antworte ausschließlich mit den neuen Sätzen: keine Erklärung, keine Anführungszeichen, keine Vorrede.")
        return self._text(anweisung, satz, "textanalyse")

    def text_aktion(self, text, aktion):
        """Textaktion (zum Beispiel kürzen, umformulieren) ausführen lassen."""
        return self._text(anweisung_text_aktion(self.k, aktion), text)

    werkzeug_frage = staticmethod(lambda name, argumente, server, art="unbekannt": False)      # vom KI-Dienst ersetzt: fragt den Benutzer vor jedem Werkzeugaufruf
    server_frage = staticmethod(lambda name, befehl: False)       # vom KI-Dienst ersetzt: zeigt den vollständigen Startbefehl und fragt vor dem Start
    _server_erlaubt: set = set()                                    # Befehle, deren Start in dieser Sitzung erlaubt wurde (Zustimmung gilt nicht für Werkzeugaufrufe)

    def chat(self, verlauf: Sequence[JsonObjekt], dokumenttext: str = "", markiert: bool = False, strom=None, abbruch=None) -> KiAntwort:
        """``markiert``: ``dokumenttext`` ist nur die Markierung (Umfang „auszug“ genügt), sonst das ganze Dokument („dokument“)."""
        modell = self.modell("chatbot")
        if (sperre := CK.sperre(self, modell, verlauf, dokumenttext, markiert)) is not None:
            return KiAntwort(fehler=sperre)
        verlauf, fehler = CK.bilder(self, modell, verlauf)
        if fehler is not None:
            return KiAntwort(fehler=fehler)
        system = CK.system_text(self, dokumenttext)
        web, notiz = CK.websuche(self, verlauf)
        dok, notiz_dok, quellen = CK.dokumentensuche(self, verlauf, modell)
        system, notiz = system + web + dok, notiz + notiz_dok
        server = [m for m in self.k.mcp_server() if m.an and m.befehl]
        if server and modell.startswith((EIGEN_MARKE, OLLAMA_MARKE)):
            r = self._chat_werkzeuge(system, verlauf, server, modell, asdict(self.k.chat_optionen()))
        else:
            r = self._text(system, verlauf, "chatbot", self._chat_optionen(strom, abbruch))
        return CK.abschliessen(r, quellen, notiz)

    def _chat_optionen(self, strom, abbruch) -> dict:
        """Optionen für den Chat, mit Strom und Abbruch."""
        opt = asdict(self.k.chat_optionen())
        if strom is None:
            return opt
        return {**opt, "_strom": (lambda t: strom(CA.strom_text(t))), "_abbruch": abbruch}

    def _chat_ziel(self, modell: str):
        """(Adresse, Modellname beim Anbieter, Kopfzeilen) für den Chat mit Werkzeugen; None, wenn der eigene Anbieter fehlt."""
        if not modell.startswith(EIGEN_MARKE):
            return OLLAMA_URL + "/v1/chat/completions", modell[len(OLLAMA_MARKE):], {}
        a = self.k.anbieter_holen(modell[len(EIGEN_MARKE):])
        return (a.url + "/chat/completions", a.modell, T.bearer_kopf(a.schluessel)) if a else None

    def _chat_werkzeuge(self, system: str, verlauf: Sequence[JsonObjekt], server: Sequence[McpServer], modell: str, optionen: KiOptionen) -> KiAntwort:
        """Chat mit MCP-Werkzeugen über die OpenAI-kompatible Schnittstelle (Ollama und eigene Anbieter), siehe ``ki_werkzeugschleife``."""
        ziel = self._chat_ziel(modell)
        if ziel is None:
            return KiAntwort(fehler="Der gewählte Anbieter ist nicht mehr da.")
        return WS.chat(self, system, verlauf, server, ziel, optionen)

    def vorschlaege(self, text: str) -> KiAntwort:
        """Verbesserungsvorschläge zum Text holen."""
        r = self.anfrage(anweisung_vorschlaege(self.k), text, VORSCHLAG_BAUPLAN, self.modell("textanalyse"))
        if r.fehler is not None:
            return KiAntwort(fehler=r.fehler)
        self._kosten(r.cent)
        lst = TA.liste_lesen(r.ergebnis, "vorschlaege")
        if lst is None:
            return TA.FEHLER_FORM
        return KiAntwort(vorschlaege=TA.vorschlaege_bereinigen(lst, text), cent=r.cent)

    def synonyme(self, wort: str, umgebung: str = "") -> KiAntwort:
        """Wörter, die statt `wort` an dieser Stelle stehen könnten (Thesaurus — geht nur mit KI)."""
        r = self.anfrage(TA.anweisung_synonyme(wort), umgebung or wort, TA.SYNONYM_BAUPLAN)
        if r.fehler is not None:
            return KiAntwort(fehler=r.fehler)
        self._kosten(r.cent)
        lst = TA.liste_lesen(r.ergebnis, "woerter")
        if lst is None:
            return TA.FEHLER_FORM
        return KiAntwort(woerter=TA.synonyme_bereinigen(lst, wort), cent=r.cent)

    def bild_erzeugen(self, beschreibung: str) -> KiAntwort:
        """Bild aus Text: nur eigene Anbieter mit „Bilder“, siehe ``ki_bildgenerierung``."""
        modell = self.k.aufgabe("bildgenerierung")
        a, fehler = BG.anbieter_pruefen(self.k, modell)
        if fehler is not None:
            return fehler
        if (sperre := self.zustimmung_fehlt(modell)) is not None:
            return KiAntwort(fehler=sperre)
        return BG.erzeugen(a, beschreibung)

    def ollama_modelle(self) -> tuple[str, ...]:
        """Namen der lokal installierten Ollama-Modelle; leer, wenn der Dienst nicht antwortet."""
        try:
            with urllib.request.urlopen(OLLAMA_URL + "/api/tags", timeout=3) as r:
                return tuple(sorted(m["name"] for m in _json_dict(r).get("models", []) if isinstance(m, dict) and m.get("name")))
        except (OSError, ValueError, KeyError, TypeError):
            return ()


def anbieter_modelle(url: str, schluessel: str = "") -> tuple[str, ...]:
    """GET <URL>/models — so fragen OpenAI und die meisten OpenAI-kompatiblen Dienste (auch Ollama unter /v1)."""
    req = urllib.request.Request(url.rstrip("/") + "/models", headers={"accept": "application/json",
                                 **({"authorization": "Bearer " + schluessel} if schluessel else {})})
    with urllib.request.urlopen(req, timeout=6) as r:
        d = _json_dict(r)
    return tuple(sorted({m.get("id") or m.get("name") for m in (d.get("data") or d.get("models") or []) if isinstance(m, dict)} - {None}))



# Wort-Diff bleibt unter dem bisherigen Importpfad verfügbar.
from framework.ki.ki_diff import STUECKE as _STUECKE, aenderungen, ersetze_ergebnis
