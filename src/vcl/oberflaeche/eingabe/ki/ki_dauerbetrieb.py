"""KIDauerbetrieb: fachlich abgegrenzte KI-Dienstlogik."""
from __future__ import annotations
from writer.funktionen import bearbeiten as _bearbeiten

import threading
from dataclasses import replace
from PySide6.QtWidgets import QMessageBox
from writer.funktionen import ki as KD


class KIDauerbetriebMixin:
    """Teilverantwortung des KI-Dienstes; wird von KIDienst eingebunden."""

    def dauerbetrieb(self) -> bool:
        """Hauptschalter: nur wenn er an ist, läuft irgendein fortlaufender Assistent."""
        return bool(self.konfig["assistenten_dauerbetrieb"])

    def _dauer_einwilligung(self, modell: str | None) -> bool:
        """Klartext-Frage (nur bei Anbietern außerhalb dieses Rechners): „Sendet bei jeder Änderung den geänderten Absatz an <Anbieter>“."""
        ziel = self.ki.schickt_nach_aussen(modell or None)
        if ziel is None or self.konfig.hat_einwilligung(ziel, "dauer"):
            return True
        r = QMessageBox.question(
            self.w, "Fortlaufende Assistenten erlauben?",
            f"Ein fortlaufender Assistent sendet bei jeder Änderung den geänderten Absatz an „{ziel}“ im Internet. "
            "Das kann Kosten verursachen und geschieht, solange der Assistent eingeschaltet ist.\n\n"
            "Die Erlaubnis lässt sich in den KI-Einstellungen unter Datenschutz jederzeit widerrufen. Erlauben?")
        if r != QMessageBox.Yes:
            return False
        self.konfig.einwilligung_geben(ziel, "dauer")
        if not self.konfig.hat_einwilligung(ziel, "auszug"):
            self.konfig.einwilligung_geben(ziel, "auszug")
        return True

    def dauerbetrieb_setzen(self, an: bool) -> bool:
        """Hauptschalter ein-/ausschalten; False, wenn das Einschalten abgelehnt wurde oder nicht möglich ist."""
        an = bool(an)
        if an:
            if not self.verfuegbar():
                self._hinweis_fenster("KI", "Dafür fehlt ein KI-Modell — Ollama auf diesem Rechner oder ein Schlüssel. Beides richten Sie unter „KI-Einstellungen“ ein.")
                return False
            if not self._dauer_einwilligung(None):
                return False
        else:
            self._dauer_timer.stop()
        self._dauer_pause = False
        self.konfig.setze("assistenten_dauerbetrieb", an)
        self.geaendert.emit()
        return True

    def assistent_an_setzen(self, id_: str, an: bool) -> bool:
        """Einen fortlaufenden Assistenten an-/ausschalten (läuft erst, wenn auch ``dauerbetrieb()`` an ist); False bei Ablehnung."""
        a = self.konfig.assistent_holen(id_)
        if a is None or a.art != "fortlaufend":
            return False
        if an and not self._dauer_einwilligung(a.modell or None):
            return False
        self.konfig.assistent_aendern(id_, an=bool(an))
        self.geaendert.emit()
        return True

    def _dauer_aus(self, a, grund: str) -> None:
        """Fehler oder fehlende Erlaubnis: den Assistenten ausschalten und es sagen — nie stumm wiederholen."""
        self.konfig.assistent_aendern(a.id, an=False)
        self.geaendert.emit()
        self._hinweis_fenster(f"Assistent „{a.name}“", f"„{a.name}“ wurde ausgeschaltet: {grund}")

    def dauer_geaendert(self, art: str = "absatz") -> None:
        """Von Dokument-/Markierungssignalen gerufen (vcl/oberflaeche/fenster/fenster/programmfenster.py): startet die Ruhezeit des Assistenten neu."""
        if self._dauer_eigen or not self.dauerbetrieb():
            return
        aktiv = [a for a in self.konfig.assistenten("fortlaufend") if a.an and a.ausloeser == art]
        if not aktiv:
            return
        self._dauer_art = art
        self._dauer_editor = self.w.current_editor()
        try:
            self._dauer_dokument = self._dauer_editor.kennung if self._dauer_editor is not None else None
        except RuntimeError:
            self._dauer_editor = self._dauer_dokument = None
        self._dauer_timer.start(int(min(KD.verzoegerung_begrenzen(a.verzoegerung) for a in aktiv) * 1000))

    def _dauer_eingabe(self, a):
        """Eingabe für einen dauerhaft laufenden Assistenten erfassen."""
        ed = self.w.current_editor()
        if ed is None or ed.nur_lesen():
            return None
        if a.ausloeser == "markierung" or a.umfang == "markierung":
            if not ed.hat_auswahl():
                return None
            text, basis = ed.auswahl_text().replace("\u2029", "\n"), ed.auswahl_grenzen()[0]
            stelle = "markierung"
        else:
            _nummer, von, bis = ed.absatz_bei_marke()
            text, basis, stelle = ed.rohtext()[von:bis], von, "absatz"
        return {"ed": ed, "text": KD.eingabe_kuerzen(text), "basis": basis, "markiert": True, "rev": ed.revision, "stelle": stelle}

    def _dauer_editor_passt(self) -> bool:
        """Der Timer gehört zu dem Editor, dessen Änderung ihn ausgelöst hat; ein Tabwechsel darf keinen Assistenten im neuen Tab starten."""
        ed = getattr(self, "_dauer_editor", None)
        try:
            return not (ed is None or self.w.current_editor() is not ed
                        or ed.kennung != getattr(self, "_dauer_dokument", None))
        except RuntimeError:
            return False

    def _dauer_drossel_frei(self) -> bool:
        """False, wenn die Drossel noch wartet (Timer neu gestellt) oder die Stundengrenze erreicht ist (Pause gemeldet)."""
        wartet = self._drossel.warten_noch()
        if wartet == float("inf"):
            if not self._dauer_pause:
                self._dauer_pause = True
                self.status.emit("Fortlaufende Assistenten pausieren: Höchstzahl der Anfragen in dieser Stunde erreicht.")
            return False
        if wartet > 0:
            self._dauer_timer.start(int(wartet * 1000) + 50)
            return False
        self._dauer_pause = False
        return True

    def _dauer_erlaubt(self, a, modell) -> bool:
        """Modell eingerichtet und Erlaubnis vorhanden? Sonst wird der Assistent mit Meldung ausgeschaltet."""
        if not self.ki.verfuegbar():
            self._dauer_aus(a, "Es ist kein KI-Modell eingerichtet.")
            return False
        if (sperre := self.ki.zustimmung_fehlt(modell, "auszug")) is not None or \
                (self.ki.schickt_nach_aussen(modell) and not self.konfig.hat_einwilligung(self.ki.schickt_nach_aussen(modell), "dauer")):
            self._dauer_aus(a, sperre or "Die Erlaubnis für fortlaufende Assistenten fehlt.")
            return False
        return True

    def _dauer_starten(self, a, eing: dict, schluessel, modell) -> None:
        """Lauf des Assistenten starten."""
        self._dauer_zuletzt[schluessel] = eing["text"]
        eing.update(assistent=a.id, _titel=a.name)
        self._drossel.gesendet()
        nur = a.modus == "kommentar"
        abbruch = threading.Event()                       # der Chat hat Vorrang: ``dauer_verdraengen`` schließt damit die Verbindung
        optionen = {"_strom": lambda _t: None, "_abbruch": abbruch}
        self.starte(f"„{a.name}“ …", lambda t, a=a, nur=nur: self.ki.eigener_assistent(t, a.prompt, a.kommentar and not nur, a.modell, nur, optionen),
                    "dauer", eing, modell=modell)
        if self._arbeit_laeuft:
            self._dauer_lauf = (eing, abbruch, schluessel)

    def dauer_verdraengen(self) -> bool:
        """Interaktive Anfragen (Chat) haben Vorrang: einen laufenden fortlaufenden Assistenten abbrechen und sein Ergebnis verwerfen.
        → True, wenn danach nichts mehr läuft. Der Absatz kommt nach der interaktiven Anfrage wieder dran."""
        lauf = getattr(self, "_dauer_lauf", None)
        if lauf is None:
            return not self._arbeit_laeuft
        eing, abbruch, schluessel = lauf
        self._dauer_lauf = None
        eing["_verworfen"] = True
        abbruch.set()
        self._dauer_zuletzt.pop(schluessel, None)         # nicht als gesendet merken: der Absatz wird später erneut geprüft
        self._dauer_nachholen = True
        self._arbeit_laeuft = False
        self.laeuft.emit(False)
        return True

    def _dauer_nach_vorrang(self) -> None:
        """Nach der interaktiven Anfrage: den verdrängten Assistenten wieder einplanen."""
        if getattr(self, "_dauer_nachholen", False) and not self._arbeit_laeuft:
            self._dauer_nachholen = False
            if self.dauerbetrieb():
                self._dauer_timer.start(int(KD.mindestabstand() * 1000))

    def _dauer_los(self) -> None:
        """Nach der Ruhezeit: den ersten fälligen Assistenten starten (die übrigen kommen nach seinem Ergebnis dran)."""
        if self._arbeit_laeuft or not self.dauerbetrieb():
            return
        if not self._dauer_editor_passt() or not self._dauer_drossel_frei():
            return
        for a in self.konfig.assistenten("fortlaufend"):
            if not a.an or a.ausloeser != self._dauer_art:
                continue
            eing = self._dauer_eingabe(a)
            if eing is None:
                continue
            schluessel = (a.id, eing["stelle"] if eing["stelle"] == "markierung" else eing["ed"].absatz_bei_marke()[0])
            if not KD.absatz_geaendert(self._dauer_zuletzt.get(schluessel), eing["text"]):
                continue
            modell = a.modell or None
            if self._dauer_erlaubt(a, modell):
                self._dauer_starten(a, eing, schluessel, modell)
            return

    def _dauer_fertig(self, r, eing) -> None:
        """Ergebnis des Assistenten verarbeiten."""
        a = self.konfig.assistent_holen(eing.get("assistent"))
        if a is None:
            return
        if not self._eingabe_gueltig(eing):
            self.status.emit(f"„{a.name}“: Das Dokument wurde gewechselt oder geändert — die Antwort wurde verworfen.")
            return
        if r.fehler is not None:
            self._dauer_aus(a, r.fehler)
            return
        modus, alt = a.modus, eing["text"]
        text, begruendung = KD.trenne_begruendung(r.text)
        wirkt = KD.ergebnis_wirkt(alt, text) if modus in ("ersetzen", "anhaengen", "hervorheben") else bool(text.strip())
        if not wirkt:
            self.status.emit(f"„{a.name}“: nichts zu ändern." + self._preis(r.cent))
            return
        self.merke_ergebnis(a.name, text + (f"\n\nBegründung: {begruendung}" if begruendung else ""), alt)
        ed = eing["ed"]
        k = self._preis(r.cent)
        self._dauer_eigen = True
        try:
            if modus == "kommentar":
                self._dauer_kommentar(ed, eing, text, a.name)
                self.status.emit(f"„{a.name}“: Kommentar angelegt." + k)
            elif modus == "hervorheben":
                self.assistant.ki_fertig(eing["rev"], [{"alt": alt, "neu": None, "grund": text + (f" ({begruendung})" if begruendung else ""), "konfidenz": 1.0}], dokument=ed.kennung)
                self.status.emit(f"„{a.name}“: Stelle in der Schreibhilfe markiert." + k)
            elif modus == "ersetzen":
                self._dauer_ersetzen(a, eing, text, begruendung, r)
            else:                                           # hinweis (anhängen wäre unaufgefordert zu eingreifend)
                self.hinweis.emit(a.name, text, r.cent)
                self.aktionErgebnis.emit(a.name, text, r.cent, self._aktion_bezug(eing))
        finally:
            self._dauer_eigen = False
        if self._dauer_timer.isActive() is False and self.dauerbetrieb():
            self._dauer_timer.start(int(KD.mindestabstand() * 1000))      # weitere Assistenten derselben Änderung kommen nach dem Mindestabstand

    def _dauer_kommentar(self, ed, eing, text: str, autor: str) -> None:
        """Hinweis des Assistenten als Kommentar am Text anlegen."""
        alt = _bearbeiten.auswahl(ed.kennung)
        ed.bereich_waehlen(eing["basis"], min(eing["basis"] + len(eing["text"]), len(ed.rohtext())))
        try:
            ed.kommentar_neu(text, autor)
        finally:
            _bearbeiten.auswahl_setzen(ed.kennung, alt[0], alt[1])

    def _dauer_ersetzen(self, a, eing, text: str, begruendung: str, r) -> None:
        """Ersetzen nur nach Bestätigung; ein Undo-Schritt (``_einsetzen``)."""
        ed = eing["ed"]
        vorher = eing["text"] if len(eing["text"]) <= 400 else eing["text"][:400] + " …"
        nachher = text if len(text) <= 400 else text[:400] + " …"
        f = QMessageBox.question(self.w, f"„{a.name}“ übernehmen?", f"Vorher:\n{vorher}\n\nNachher:\n{nachher}\n\nDen Text ersetzen? Strg+Z macht es rückgängig.")
        if f != QMessageBox.Yes:
            self.status.emit(f"„{a.name}“: nicht übernommen.")
            return
        if not self._eingabe_gueltig(eing):
            self.status.emit(f"„{a.name}“: Das Dokument wurde gewechselt oder geändert — nichts wurde ersetzt.")
            return
        self._einsetzen(replace(r, text=text), eing, a.name + ".", a.name + ".")
        self._dauer_zuletzt[(a.id, "markierung" if eing["stelle"] == "markierung" else ed.absatz_bei_marke()[0])] = text
        if begruendung and a.kommentar:
            self._dauer_kommentar(ed, {**eing, "text": text}, begruendung, a.name)
