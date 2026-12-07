"""Band „Überprüfen“: Aktionen der Schreibhilfe und der Ansicht (Wörter zählen, Rechtschreibung, Wellen, Vorhersage, Autokorrektur, Zeilenfokus, Lesemodus, Thesaurus, Prüfsprache)."""
from __future__ import annotations

from vcl.oberflaeche.widgets.dialoge.dokument import EingabeFenster
from PySide6.QtWidgets import QMessageBox
from vcl.oberflaeche.widgets.dialoge.ueberpruefen import WoerterDialog
from writer.funktionen import bearbeiten as _bearbeiten
from writer.anbindung import zaehlen_aus_statistik
from vcl.oberflaeche.eingabe.pruefung import pruefe
from writer.ueberpruefung.korrektur import pruefsprache, pruefsprache_setzen


class PruefenAktionen:
    # ---- Überprüfen / Schreibhilfe --------------------------------------------------------------------------------------------
    """Aktionen des Reiters Überprüfen."""
    def woerterZaehlen(self, k=None):
        """Wörter zählen wie in der Vorlage: Statistiken des Dokuments, auf Wunsch samt Fuß- und Endnoten."""
        if not self.ed:
            return
        texte = _bearbeiten.texte_des_dokuments(self.ed.kennung)
        noten = [t for art in ("f", "e") for t in self.ed.noten.get(art, {}).values()]
        seiten = self.ed.seitenanzahl
        WoerterDialog(self.w, zaehlen_aus_statistik(texte, seiten), zaehlen_aus_statistik(texte + noten, seiten)).exec()

    def _jetzt_pruefen(self) -> None:
        """Prüfen (F7): ohne Text eine deutliche Rückmeldung statt einer leeren Seitenleiste."""
        if not self.ed or not self.ed.dokumenttext().strip():
            QMessageBox.information(self.w, "Prüfen", "Es steht noch kein Text da, den ich prüfen könnte.")
            return
        self.w.assistant.pruefen(True)

    def rechtschreibung(self, k=None):
        """Bedienaktion »rechtschreibung«."""
        self._jetzt_pruefen()

    def w_pruefen(self, k=None):
        """Bedienaktion »w pruefen«."""
        self._jetzt_pruefen()

    def gruendlichPruefen(self, k=None):
        """Bedienaktion »gruendlich Pruefen«."""
        self.w.assistant.gruendlich()

    def wellen(self, k=None):
        """Rote Wellenlinien beim Schreiben an/aus (derselbe Schalter wie „We“ in der Seitenleiste und in „Welche Hilfe wann“)."""
        self.w.assistant.setze("wellen", not self.w.assistant.an("wellen"))

    def vorhersage(self, k=None):
        """Bedienaktion »vorhersage«."""
        self.w.assistant.setze("vorhersage", not self.w.assistant.an("vorhersage"))

    def autokorrektur(self, k=None):
        """Bedienaktion »autokorrektur«."""
        self.w.assistant.setze("autokorr", not self.w.assistant.an("autokorr"))

    def tafelZeigen(self, k=None):
        """Bedienaktion »tafel Zeigen«."""
        self.w.toggle_sidebar()

    def welcheHilfe(self, k=None):
        """Bedienaktion »welche Hilfe«."""
        self.w.sidebar.welche_hilfe()

    def w_optionenOeffnen(self, k=None, seite=None):
        """Bedienaktion »w optionen Oeffnen«."""
        self.w.show_options(seite) if seite else self.w.show_options()

    # ==== Schreibhilfe: Lesen =====================================================================================================
    def zeilenfokus(self, k=None):
        """Bedienaktion »zeilenfokus«."""
        if self.ed:
            self.ed.zeilenfokus_setzen(not self.ed.zeilenfokus)

    def bearbeitungSperren(self, k=None):
        """Bedienaktion »bearbeitung Sperren«."""
        self.w.toggle_sperre()

    def lesemodus(self, k=None):
        """Bedienaktion »lesemodus«."""
        self.w.toggle_lesemodus()

    def tabstopps(self, k=None):
        """Bedienaktion »tabstopps«."""
        self.w.tabstopp_dialog()

    def geheZu(self, k=None, art="Seite"):
        """„Gehe zu“ (Strg+G): der Reiter im Feld „Suchen und ersetzen“ der linken Seitenleiste."""
        if self.ed:
            self.w.find_dialog_show("Gehe zu", art)

    def vollbild(self, k=None):
        """Bedienaktion »vollbild«."""
        self.w.a_fullscreen.trigger()

    # ---- Überprüfen: Thesaurus, Barrierefreiheit, Korrektursprache ------------------------------------------
    def thesaurus(self, k=None):
        """Bedienaktion »thesaurus«."""
        ki = getattr(self.w, "ki", None)
        ed = self.ed
        if ed is None or ki is None:
            return
        try:
            dokument = ed.kennung
            revision = ed.revision
        except RuntimeError:
            return

        def danach(wort, lst, von, bis):
            # Die Antwort darf nur auf den Editor angewendet werden, von dem
            # aus die Anfrage gestartet wurde – niemals auf den inzwischen aktiven Tab.
            """Synonyme anbieten, wenn Dokument und Stelle noch passen."""
            try:
                if (self.w.current_editor() is not ed or ed.kennung != dokument
                        or ed.revision != revision):
                    self.w.statusBar().showMessage("Das Dokument wurde gewechselt oder geändert — das Synonym wurde nicht eingesetzt.", 6000)
                    return
            except RuntimeError:
                return
            n, ok = EingabeFenster.getItem(self.w, f"Wörter für „{wort}“", "Statt dessen:", lst, 0, False)
            if ok:
                try:
                    if (self.w.current_editor() is ed and ed.kennung == dokument
                            and ed.revision == revision):
                        ed.bereich_ersetzen(von, bis, self._wie_geschrieben(wort, n))
                except RuntimeError:
                    pass
        ki.thesaurus(danach)

    @staticmethod
    def _wie_geschrieben(alt: str, neu: str) -> str:
        """Großschreibung des alten Wortes auf das neue übertragen."""
        return neu[:1].upper() + neu[1:] if alt[:1].isupper() else neu[:1].lower() + neu[1:]

    def barrierefrei(self, k=None):
        """Bedienaktion »barrierefrei«."""
        if not self.ed:
            return
        funde = pruefe(self.ed)
        text = ("\n\n".join(f"{i}. {f}" for i, f in enumerate(funde, 1)) if funde else
                "Nichts gefunden. Bilder beschrieben, Überschriften der Reihe nach, Tabellen mit Kopfzeile, Schrift kräftig genug.")
        QMessageBox.information(self.w, "Barrierefreiheit", text)

    SPRACHEN = [("de-DE", "Deutsch"), ("de-AT", "Deutsch (Österreich)"), ("de-CH", "Deutsch (Schweiz)"), ("en-US", "Englisch"),
                ("en-GB", "Englisch (UK)"), ("fr-FR", "Französisch"), ("es-ES", "Spanisch"), ("it-IT", "Italienisch"),
                ("nl-NL", "Niederländisch"), ("pl-PL", "Polnisch"), ("ru-RU", "Russisch"), ("tr-TR", "Türkisch")]

    def pruefsprache(self, k=None):
        """Bedienaktion »pruefsprache«."""
        self.w_kiSprache()                  # ein Fenster für die Sprache: „KI-Einstellungen → Sprache“ (Prüfsprache und Übersetzungssprache)

    def pruefsprache_aktuell(self) -> str:
        """Prüfsprache des aktuellen Dokuments."""
        t = self.w.current_tab()
        return (t.meta.get("sprache") if t is not None else "") or pruefsprache(self.w.settings)

    def pruefsprache_setzen(self, kennung: str) -> None:
        """Die Sprache des Dokuments für die Korrekturhilfen (wird in der Datei vermerkt) — vom Band und vom Fenster „KI-Einstellungen“ benutzt."""
        n = dict(self.SPRACHEN).get(kennung, kennung)
        if self.w.current_tab() is not None:
            self.w.current_tab().meta["sprache"] = kennung
            if self.ed:
                self.ed.geaendert_setzen(True)
        pruefsprache_setzen(self.w.settings, kennung)
        self.w.statusBar().showMessage(f"Dokumentsprache: {n}.", 4000)
