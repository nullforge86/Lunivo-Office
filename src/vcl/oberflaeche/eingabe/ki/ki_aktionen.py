"""KIAktionen: fachlich abgegrenzte KI-Dienstlogik."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from writer.funktionen import ki as KD


class KIAktionenMixin:
    """Teilverantwortung des KI-Dienstes; wird von KIDienst eingebunden."""

    def korrigieren(self) -> None:
        """Text von der KI korrigieren lassen."""
        self.ki.gelernt = self.assistant.gelernt.daten
        self.starte("Die KI liest den ganzen Text …", self.ki.korrigieren,
                    lambda r, e: self._einsetzen(r, e, "Korrigiert.", "Markierung korrigiert."))

    def uebersetzen(self, sprache: str | None = None, quelle: str = "") -> None:
        """Die Übersetzung an die Stelle der Markierung setzen (ohne Markierung: an die Stelle des ganzen Textes)."""
        s = sprache or self.konfig["sprache"]
        self.starte(f"Wird nach {s} übersetzt …", lambda t: self.ki.uebersetzen(t, s, quelle),
                    lambda r, e: self._einsetzen(r, e, f"Nach {s} übersetzt{self._methode(r)}.", f"Markierung nach {s} übersetzt{self._methode(r)}."),
                    aufgabe="uebersetzung")

    def uebersetzung_zeigen(self, text: str, sprache: str, quelle: str, fertig) -> None:
        """``text`` übersetzen, das Dokument bleibt unberührt: ``fertig(uebersetzung)`` im Hauptthread, dazu eine Antwort im KI-Chat."""
        ed = self.w.current_editor()
        if ed is None:
            return
        markiert = ed.hat_auswahl() and ed.auswahl_text().replace(" ", "\n") == text
        eing = {"ed": ed, "text": text, "basis": ed.auswahl_grenzen()[0] if markiert else 0, "markiert": True,       # „markiert“: nur dieser Auszug geht hinaus
                "rev": ed.revision}

        def danach(r, e):
            """Übersetzung weitergeben und im Chat anzeigen."""
            fertig(r.text)
            self.aktionErgebnis.emit(_t("uebersetzung.chat_titel").format(sprache) + self._methode(r), r.text, r.cent,
                                     self._aktion_bezug(e) if markiert else None)
        self.starte(_t("uebersetzung.laeuft_nach").format(sprache), lambda t: self.ki.uebersetzen(t, sprache, quelle), danach, eing, aufgabe="uebersetzung")

    @staticmethod
    def _methode(r) -> str:
        """Angabe der verwendeten Methode für die Meldung."""
        return f" ({r.methode})" if r.methode else ""

    def text_aktion(self, aktion: str) -> None:
        """Benannte Textaktion der KI auf den Text anwenden."""
        namen = dict(KD.text_aktionen())
        n = namen.get(aktion, aktion)
        self.starte(f"„{n}“ …", lambda t: self.ki.text_aktion(t, aktion),
                    lambda r, e: self._einsetzen(r, e, n + ".", "Markierung: " + n + "."))

    def assistent(self, a) -> None:
        """Schnelle KI-Aktion (Eigener Assistent): ein Name und ein Prompt. Wirkung „ersetzen“ wie Korrigieren, „anhaengen“ hinter den Text, „hinweis“ wie
        Zusammenfassen. Das Ergebnis geht außerdem als Antwort in den KI-Chat."""
        arbeit = lambda t: self.ki.eigener_assistent(t, a.prompt)           # noqa: E731

        def melden(r, e=None) -> None:         # ersetzen/anhängen haben das Ergebnis schon ins Dokument geschrieben: kein zweites Anwenden
            """Ergebnis des Assistenten melden."""
            self.aktionErgebnis.emit(a.name, r.text, r.cent, self._aktion_bezug(e) if e else KD.bezug_angewendet())
        if a.modus == "ersetzen":
            self.starte(f"„{a.name}“ …", arbeit, lambda r, e: (self._einsetzen(r, e, a.name + ".", "Markierung: " + a.name + "."), melden(r)))
        elif a.modus == "anhaengen":
            self.starte(f"„{a.name}“ …", arbeit, lambda r, e: (self._anhaengen(r, e, a.name), melden(r)))
        else:
            self.starte(f"„{a.name}“ …", arbeit, lambda r, e: (self.hinweis.emit(a.name, r.text, r.cent), melden(r, e)))

    # ---- Fortlaufende Assistenten ---------------------------------------------------------------------------------------

    def zusammenfassen(self) -> None:
        """Text von der KI zusammenfassen lassen."""
        self.starte("Die KI fasst zusammen …", self.ki.zusammenfassen,
                    lambda r, e: self.hinweis.emit("Zusammenfassung", r.text, r.cent))

    def analyse(self) -> None:
        """Text von der KI analysieren lassen."""
        self.starte("Die KI liest den Text …", self.ki.text_analyse,
                    lambda r, e: self.hinweis.emit("Text- und Wortanalyse", r.text, r.cent))

    def vorschlaege_holen(self) -> None:
        """Verbesserungsvorschläge der KI anfordern."""
        def danach(r, e):
            """Vorschläge der Antwort übernehmen und anzeigen."""
            lst = [{"alt": v.alt, "neu": v.neu, "grund": v.grund, "konfidenz": v.konfidenz, "quelle": v.quelle,
                    "_ed": e["ed"], "_dokument": e["dokument"], "_rev": e["rev"]} for v in r.vorschlaege]
            self.assistant.ki_fertig(e.get("rev", -1), lst, dokument=e["dokument"])
            self.vorschlaege.emit(lst)
            self.status.emit((f"{len(lst)} Vorschläge." if lst else "Die KI findet nichts, was sich leichter sagen ließe.")
                             + self._preis(r.cent))
        self.starte("Die KI sucht Sätze, die sich leichter lesen ließen …", self.ki.vorschlaege, danach)

    def thesaurus(self, danach) -> None:
        """Synonyme zum Wort am Zeiger; danach(wort, woerter, von, bis) im Hauptthread."""
        ed = self.w.current_editor()
        if ed is None:
            return
        von, bis = ed.auswahl_grenzen()
        if von == bis:
            von, bis = ed.wort_an_marke()
        wort = ed.rohtext()[von:bis].strip()
        if not wort:
            self._hinweis_fenster("Thesaurus", "Markieren Sie ein Wort oder setzen Sie die Schreibmarke hinein.")
            return
        text = ed.dokumenttext()
        umgebung = text[max(0, von - 120):bis + 120]
        eing = {"ed": ed, "text": umgebung, "basis": von, "markiert": False, "rev": ed.revision}

        def fertig(r, e):
            """Gefundene Synonyme anzeigen."""
            lst = list(r.woerter)
            if not lst:
                self.status.emit("Dazu ist der KI nichts eingefallen." + self._preis(r.cent))
                return
            danach(wort, lst, von, bis)
        self.starte(f"Suche Wörter für „{wort}“ …", lambda _t: self.ki.synonyme(wort, umgebung), fertig, eing)

    def satz_vorschlag(self, fund, danach) -> None:
        """Zu einem Hinweis („Langer Satz …“) einen Umschreibe-Vorschlag holen; ``danach(vorschlag)`` bekommt {alt, neu, grund} im Hauptthread."""
        ed = self.w.current_editor()
        if ed is None:
            return
        if not self.assistant.fund_aktuell(fund):
            self.status.emit("Dieser Fund ist veraltet — bitte das Dokument neu prüfen.")
            return
        satz = fund.stelle or ed.dokumenttext()[fund.von:fund.bis]
        eing = {"ed": ed, "text": satz, "basis": fund.von, "markiert": True, "rev": ed.revision}
        self.starte("Die KI schlägt kürzere Sätze vor …", lambda t: self.ki.satz_umschreiben(t, fund.grund),
                    lambda r, e: danach({"alt": satz, "neu": r.text.strip(), "grund": fund.grund,
                                         "_ed": e["ed"], "_dokument": e["dokument"], "_rev": e["rev"]}), eing=eing)

    def vorschlag_aktuell(self, v: dict) -> bool:
        """Prüft den Herkunftsbezug, auch wenn ein Vorschlag nur verworfen werden soll."""
        ed = self.w.current_editor()
        try:
            return (ed is not None and ed is v.get("_ed") and ed.kennung == v.get("_dokument")
                    and ed.revision == v.get("_rev"))
        except (AttributeError, RuntimeError, TypeError):
            return False

    def vorschlag_einsetzen(self, v: dict) -> bool:
        """Vorschlag in den Text einsetzen, falls er noch aktuell ist."""
        ed = self.w.current_editor()
        if not self.vorschlag_aktuell(v):
            self.status.emit("Das Dokument wurde gewechselt oder geändert — der KI-Vorschlag ist veraltet.")
            return False
        try:
            text = ed.dokumenttext()
        except RuntimeError:
            self.status.emit("Das Dokument ist nicht mehr verfügbar — der KI-Vorschlag ist veraltet.")
            return False
        i = text.find(v["alt"])
        if i < 0:
            self.status.emit("Der Satz steht nicht mehr so im Text — nichts geändert.")
            return False
        return ed.bereich_ersetzen(i, i + len(v["alt"]), v["neu"])

    # ---- Chat ----------------------------------------------------------------------------------
