"""Bearbeiten, Einfügen, Seite."""
from __future__ import annotations

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QColor, QFont
from PySide6.QtWidgets import QApplication, QMessageBox
from vcl.oberflaeche.widgets.dialoge.dokument import EingabeFenster, TabstoppDialog, StimmeDialog
from vcl.oberflaeche.widgets.menues.auswahl import weitere_farben
from vcl.oberflaeche.widgets.dialoge.seite import SeiteEinrichtenDialog
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.bausteine.farben import AUGENSCHUTZ_PAPIER, VORGABE_MARKER
from vcl.oberflaeche.widgets.bausteine.abstaende import PROZENT_GANZ, SCHRIFT_OBERFLAECHE_MIN_PT
from vcl.oberflaeche.fenster.fenster.gemeinsam import _QuickInfo
from vcl.oberflaeche.widgets.dialoge.formatierung import AbsatzDialog, werte_an_marke
from vcl.oberflaeche.widgets.bausteine.zustaende import ausfuehren
from vcl.oberflaeche.widgets.dialoge.lesen_hilfe import PAPIERTOENE
from vcl.oberflaeche.widgets.kontextmenues import MiniLeiste
from writer.kommentarwerkzeuge import konfig_lesen
import writer.formatierungswerkzeuge.schrift as W
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from writer.anbindung import Vorlesefehler, stimmen, vorlesetext, lies_vor, tempo_grenzen, einstellung_stimme, einstellung_tempo
from vcl.oberflaeche.widgets.bausteine.symbole import LeseEndeKnopf
from vcl.oberflaeche.widgets.bausteine.rahmen import apply_theme, stil_anwenden, weich_setzen


class BearbeitenBaustein:
    """Bearbeiten, Einfügen, Seite. Baustein von ``MainWindow`` (siehe ``vcl/oberflaeche/fenster/fenster/programmfenster.py``)."""


    # ==== Bearbeiten/Einfügen ===================================================================
    def paste_plain(self):
        """Zwischenablage als reinen Text einfügen."""
        e = self.current_editor()
        if e:
            t = QApplication.clipboard().text()
            kf = e._kf()
            if t and kf is not None:
                kf.text_einfuegen(t)
            elif t:
                e.text_einfuegen(t)


    def choose_color(self):
        """Schriftfarbe wählen."""
        c = weitere_farben(self, QColor(Farbe.SCHWARZ), "Schriftfarbe")
        if c is not None:
            self._ed(lambda e: e.textfarbe_setzen(c))


    def choose_highlight(self):
        """Hervorhebungsfarbe wählen."""
        c = weitere_farben(self, QColor(VORGABE_MARKER), "Texthervorhebungsfarbe")
        if c is not None:
            self._ed(lambda e: e.hervorhebung_setzen(c))


    def paragraph_dialog(self):
        """Absatzdialog öffnen."""
        e = self.current_editor()
        if not e:
            return
        vorher = werte_an_marke(e)
        rtl = vorher["rtl"]
        vorher["tab_standard"] = e.standard_tab_mm()
        d = AbsatzDialog(self, vorher)
        if ausfuehren(d):
            w = d.werte()
            if w["ebene"] != vorher["ebene"]:                       # die Gliederungsebene ist die Überschriftsebene des Absatzes
                e.formatvorlage_anwenden("Standard" if not w["ebene"] else f"Überschrift {w['ebene']}")
            e.ausrichtung_setzen({"mitte": Qt.AlignHCenter, "rechts": Qt.AlignRight, "block": Qt.AlignJustify}.get(w["ausr"], Qt.AlignLeft))
            e.seitenumbruch_davor_setzen(w["umbruch"])
            e.absatzoptionen_setzen(w["opt"])
            e.einzuege_setzen(w["einzug"], w["rechts"], w["erste"])
            e.absatzabstand_setzen(w["vor"], w["nach"])
            e.zeilenhoehe_setzen(w["zeilen_art"], w["zeilen"] if w["zeilen_art"] == "faktor" else w["zeilen_pt"])
            e.tabstopps_setzen(w["tabs"])
            if w["tab_standard"] != vorher["tab_standard"]:
                e.standard_tab_mm_setzen(w["tab_standard"])
            if w["rtl"] != rtl:
                e.rtl_umschalten()


    def tabstopp_dialog(self):
        """Tabstoppdialog öffnen."""
        e = self.current_editor()
        if not e:
            return
        standard = e.standard_tab_mm()
        d = TabstoppDialog(self, werte_an_marke(e)["tabs"], standard)
        if d.exec():
            e.tabstopps_setzen(d.stopps())
            if d.standard_abstand() and d.standard_abstand() != standard:
                e.standard_tab_mm_setzen(d.standard_abstand())


    def _lesehilfe_auf(self, e):
        """Lesehilfe auf den Editor anwenden."""
        s = self.settings
        papier = AUGENSCHUTZ_PAPIER if self.befehle.an_augenschutz() else PAPIERTOENE.get(s.get("lesehilfe/papier", "Weiß"), Farbe.WEISS)
        e.lesehilfe_setzen(papier,
                        float(s.get("lesehilfe/buchstaben", 0)), float(s.get("lesehilfe/wort", 0)))
        e.zeilenluft_setzen(float(s.get("lesehilfe/zeilenluft", 1.0)))
        e.zeilenfokus_setzen(s.get_bool("lesehilfe/zeilenfokus", False))
        e.lesefokus_setzen({"etwas": 1.05, "deutlich": 1.10}.get(str(s.get("lesehilfe/groesser", "keine")), 1.0),
                        {"etwas": 0.62, "deutlich": 0.38}.get(str(s.get("lesehilfe/zurueck", "keine")), 1.0))
        e.ablegen_erlauben(s.get_bool("bearbeiten/ziehen", True))          # Text mit der Maus verschieben
        self.silbenfarben_anwenden(e)
        self.versteckt_anwenden(e)


    def mini_zeigen(self, ed, pos, rechtsklick: bool = False, menue=None):
        """Mini-Leiste an der Stelle zeigen; ``ed`` None: das Rechtsklickmenü ist zu (``MiniLeiste.menue_zu``)."""
        if getattr(self, "_mini", None) is None:
            self._mini = MiniLeiste(self)
        if ed is None:
            self._mini.menue_zu()
        else:
            self._mini.zeigen(ed, pos, rechtsklick, menue)


    def markup_neu(self) -> None:
        """Markup- und Sprechblasen-Einstellungen haben sich geändert: Seitenrand für Blasen und Auszeichnung neu aufbauen."""
        for t in self._doc_tabs():
            t.editor.blasen_setzen(konfig_lesen(self.settings), self.settings.get("kommentare/schrift", "mittel"))
            t.editor.ansicht.update()


    def versteckt_anwenden(self, e=None):
        """Anzeige ausgeblendeten Textes anwenden."""
        an = self.settings.get_bool("ui/versteckt_zeigen", False)
        for ed in ([e] if e is not None else [t.editor for t in self._doc_tabs()]):
            ed.versteckt_zeigen_setzen(an)


    def silbenfarben_anwenden(self, e=None):
        """Silbenfarben auf die Editoren anwenden."""
        k = W.einstellung_lesen(self.settings)
        for ed in ([e] if e is not None else [t.editor for t in self._doc_tabs()]):
            ed.silbenfarben_setzen(k)
        if e is None:
            self.lesehilfe_geaendert.emit()


    def lineale_anwenden(self, tab=None):
        """Lineale ein- oder ausblenden."""
        h = self.settings.get_bool("ansicht/lineal", False)
        v = self.settings.get_bool("ansicht/lineal_hoch", False)
        for t in ([tab] if tab is not None else self._doc_tabs()):
            t.zeige_lineale(h, v)
        self.band.aktualisieren(self.current_tab() is not None)


    def formatzeichen_anwenden(self, e=None):
        """Formatierungszeichen für Reiter: Absatzmarken und Leerzeichen/Tabstopps getrennt (Optionen ▸ Ansicht)."""
        alt = self.settings.get_bool("ui/steuerzeichen", False)            # früherer gemeinsamer Schalter
        absatz = self.settings.get_bool("ui/marken_absatz", alt)
        leer = self.settings.get_bool("ui/marken_leer", alt)
        self.marks_on = absatz or leer
        for ed in ([e] if e is not None else [t.editor for t in self._doc_tabs()]):
            ed.formatzeichen_setzen(absatz, leer)


    def marken_setzen(self, absatz: bool | None = None, leer: bool | None = None):
        """Absatzmarken und/oder Leerzeichen und Tabstopps ein- oder ausschalten (None = unverändert)."""
        alt = self.settings.get_bool("ui/steuerzeichen", False)
        a = self.settings.get_bool("ui/marken_absatz", alt) if absatz is None else absatz
        l = self.settings.get_bool("ui/marken_leer", alt) if leer is None else leer
        self.settings.set("ui/marken_absatz", a); self.settings.set("ui/marken_leer", l)
        self.settings.set("ui/steuerzeichen", a or l)
        self.formatzeichen_anwenden()
        if hasattr(self, "a_marks"):
            self.a_marks.blockSignals(True); self.a_marks.setChecked(a or l); self.a_marks.blockSignals(False)


    def ansicht_optionen_anwenden(self):
        """Statusleiste, QuickInfo, Bedienschrift, Symbolgröße — aus den Optionen."""
        self.statusBar().setVisible(self.settings.get_bool("ui/statusleiste", True))
        self.leisten_beschriften()
        app = QApplication.instance()
        if getattr(self, "_quickinfo", None) is None:
            self._quickinfo = _QuickInfo()
        self._quickinfo.an = self.settings.get_bool("ui/quickinfo", True)
        app.removeEventFilter(self._quickinfo)
        if not self._quickinfo.an:                    # nur solange QuickInfo aus ist, sonst prüft er jedes Ereignis des Programms
            app.installEventFilter(self._quickinfo)
        fam = self.settings.get("ui/bedienschrift", "")
        gr = self.settings.get_int("ui/bedienschrift_groesse", 0)
        prozent = self.settings.get_int("ui/bedien_prozent", 100)
        if getattr(self, "_app_font0", None) is None:
            self._app_font0 = QFont(app.font())                       # die Schrift des Systems, Grundlage für die Prozente
        f = QFont(self._app_font0)
        if fam:
            f.setFamily(fam)
        if gr:
            f.setPointSize(gr)
        elif prozent != 100:
            f.setPointSizeF(max(SCHRIFT_OBERFLAECHE_MIN_PT, self._app_font0.pointSizeF() * prozent / PROZENT_GANZ))
        if f != app.font():
            app.setFont(f)
        faktor = {"klein": 0.8, "mittel": 1.0, "gross": 1.3}.get(self.settings.get("ui/icongroesse", "mittel"), 1.0)
        if abs(symbole.faktor() - faktor) > 1e-6:
            symbole.faktor_setzen(faktor)
            symbole.leeren()
            symbole.alle_neu()
            self.neu_bauen_band()


    def lesehilfe_anwenden(self):
        """Lesehilfe auf alle Dokumente anwenden."""
        for t in self._doc_tabs():
            self._lesehilfe_auf(t.editor)
        self.lesehilfe_geaendert.emit()


    def textbegrenzungen_setzen(self, an: bool):
        """Textbegrenzungen ein- oder ausschalten."""
        self.settings.set("ui/marken", an)
        for t in self._doc_tabs():
            t.editor.textbegrenzungen_setzen(an)


    def chat_oeffnen(self, vorlage: str):
        """KI-Chat in der Seitenleiste öffnen."""
        if not self.sidebar.isVisible():
            self.toggle_sidebar()
        self.sidebar.zeige_bereich(1)
        ch = getattr(self.sidebar, "chat", None)
        if ch is not None:
            ch.eingabe.setText(vorlage); ch.eingabe.setFocus()


    def vorlesen(self, ab_hier: bool):
        """Text vorlesen, optional ab der Schreibmarke."""
        e = self.current_editor()
        if e is None:
            return
        if e.hat_auswahl():
            text = vorlesetext(e.kennung, *e.auswahl_grenzen())
        elif ab_hier:
            text = vorlesetext(e.kennung, e.schreibmarke())
        else:
            text = vorlesetext(e.kennung)            # Bilder mit Beschreibung ansagen, dekorative überspringen
        try:
            ok = lies_vor(text, self.settings.get(einstellung_stimme(), ""), self.settings.get_int(einstellung_tempo(), 0))
        except Vorlesefehler as ex:
            QMessageBox.information(self, "Vorlesen", str(ex))
            return
        if ok:
            self.lbl_msg.setText("Vorlesen …")
        else:
            QMessageBox.information(self, "Vorlesen", "Es gibt nichts zum Vorlesen. Schreiben Sie etwas oder markieren Sie eine Stelle.")


    def stimme_waehlen(self):
        """Stimme zum Vorlesen wählen."""
        liste = stimmen()
        if not liste:
            QMessageBox.information(self, "Stimme", "Es ist keine Stimme eingerichtet. Siehe dokumentation/benutzerhandbuch/installation.md.")
            return
        d = StimmeDialog(self, liste, self.settings.get(einstellung_stimme(), ""), self.settings.get_int(einstellung_tempo(), 0),
                         tempo_grenzen())
        if d.exec():
            self.settings.set(einstellung_stimme(), d.stimme())
            self.settings.set(einstellung_tempo(), d.tempo())


    def _nav_aktion(self, name: str, b: dict):
        """Aktion aus der Navigation ausführen."""
        e = self.current_editor()
        if e is None:
            return
        if name == "kommentar_weg":
            e.kommentar_loeschen(int(b["wert"]))
        elif name == "aenderung_an":
            e.aenderung_annehmen(b, True)
        elif name == "aenderung_ab":
            e.aenderung_annehmen(b, False)
        elif name == "note_weg":
            e.note_loeschen(b["art"], b["id"])
        elif name == "note_bearbeiten":
            self.befehle.note_bearbeiten(b["art"], b["id"])
        self.navigation.aktualisieren()


    def zeige_navigation(self, tab: str):
        """Navigation mit dem Reiter einblenden."""
        self.navigation.show()
        self.navigation.zeige_tab(tab)


    def autor_angaben(self) -> tuple[str, str]:
        """Name und Initialen für Kommentare."""
        name = self.settings.get("benutzer/name", "") or "Unbekannt"
        init = self.settings.get("benutzer/initialen", "") or "".join(w[0] for w in name.split()[:2]).upper()
        return name, init


    def toggle_navigation(self):
        """Navigation ein- oder ausblenden."""
        if self.navigation.isVisible():
            self.navigation.hide()
        else:
            self.navigation.show()
            self.navigation.zeige_tab(self.navigation.zuletzt)


    def toggle_lesemodus(self):
        """Lesemodus umschalten."""
        self.lesemodus = not self.lesemodus
        for w in (self.band, self.sidebar):
            w.setVisible(not self.lesemodus and (w is self.band or self.settings.get_bool("ui/seitenleiste", True)))
        for t in self._doc_tabs():
            t.editor.nur_lesen_setzen(self.lesemodus)
        self.lbl_msg.setText("Lesemodus — Tastenkürzel Strg+Umschalt+L oder Schreibhilfe ▸ Lesemodus beendet ihn."
                             if self.lesemodus else "")
        sb = self.statusBar()
        if hasattr(sb, "lesen_ende"):
            sb.lesen_ende.setVisible(self.lesemodus)
        if not hasattr(self, "_lese_ende"):
            self._lese_ende = LeseEndeKnopf(self, self.toggle_lesemodus)
        self._lese_ende.zeigen(self.lesemodus)
        self.ansicht_anzeigen()


    def set_theme(self, wahl: str):
        """Farbschema der Oberfläche setzen: Palette, Symbole und Band sofort, das Stylesheet danach (``_thema_stil``). Qt wertet ein neues
        Stylesheet für jedes lebende Widget aus; das alte Band mit allen Reitern und Klappen ist bis dahin abgebaut (``deleteLater`` läuft vor dem
        Zeitgeber) – sonst kostet der Wechsel viele Sekunden. Bis das Stylesheet sitzt, zeichnet das Fenster nicht: kein halb umgestelltes Bild."""
        self.settings.set("theme", wahl)
        weich_setzen(self.settings.get_bool("ui/weich", False))
        QApplication.setOverrideCursor(Qt.WaitCursor)               # das Umstellen dauert einen Moment: Sanduhr statt scheinbarem Stillstand
        self.setUpdatesEnabled(False)
        try:
            apply_theme(QApplication.instance(), wahl, stil=False)
            symbole.leeren()
            symbole.alle_neu()                                        # Schienen, Schwebeknopf und Datei-Ansicht: Symbole in der neuen Farbe
            self.neu_bauen_band()
        finally:
            QApplication.restoreOverrideCursor()
            QTimer.singleShot(0, self, self._thema_stil)
        self.thema_anzeigen()


    def _thema_stil(self) -> None:
        """Zweiter Schritt des Farbwechsels: das Stylesheet des neuen Themas setzen, dann wieder zeichnen."""
        QApplication.setOverrideCursor(Qt.WaitCursor)
        try:
            stil_anwenden(QApplication.instance())
        finally:
            self.setUpdatesEnabled(True)
            QApplication.restoreOverrideCursor()


    def thema_ist_dunkel(self) -> bool:
        """Wahr, wenn das aktuelle Farbschema dunkel ist."""
        return QApplication.instance().palette().window().color().lightness() < 128


    def thema_wechseln(self):
        """Schneller Zugang zu Hell und Dunkel (Strg+Umschalt+D, Statusleiste, Ansicht-Menü): wechselt zum jeweils anderen."""
        self.set_theme("light" if self.thema_ist_dunkel() else "dark")


    def thema_anzeigen(self) -> None:
        """Farbschema in der Statusleiste anzeigen."""
        sb = self.statusBar()
        if hasattr(sb, "thema_zeigen"):
            sb.thema_zeigen(self.thema_ist_dunkel())


    def _bereiche_bauen(self):
        """Bereiche der Seitenleiste neu aufbauen."""
        self.sidebar.setze_bereiche()
        self.ki_schnell_zeigen()


    def _chat_knopf_pruefen(self, neu=None) -> None:
        """Der schwebende KI-Chat-Knopf ist weg, solange der Chat in der Seitenleiste offen ist – und solange derselbe Chat über das KI-Symbol der
        Leiste rechts erreichbar ist (sonst stünde er doppelt da). Ohne diese Leiste bleibt er der Weg zum Chat."""
        offen = self.sidebar.isVisible() and self.sidebar.stapel.currentIndex() == 1
        in_leiste = getattr(self, "_rechts", {}).get(self.KI)
        erreichbar = in_leiste is not None and not in_leiste.isHidden() and not in_leiste.parentWidget().isHidden()
        for t in (*self._doc_tabs(), *([neu] if neu is not None else ())):     # ``neu``: ein Reiter, der gerade erst angelegt wird
            k = getattr(t, "_chat_knopf", None)
            if k is not None:
                k.setVisible(not offen and not erreichbar)


    def ki_schnell_zeigen(self) -> None:
        """Die Schnellen KI-Aktionen mit Zugriff „Schnellzugriff“ in der Schnellzugriffsleiste zeigen."""
        if hasattr(self.band, "ki_schnell"):
            self.band.ki_schnell([a for a in self.ki.konfig.assistenten("aktion") if a.zugriff == "schnell"], self.ki.assistent)


    # ==== Seite ==================================================================================
    def _page_change(self, fn):
        """Seiteneinrichtung des Dokuments ändern."""
        t = self.current_tab()
        if not t:
            return
        p = t.editor.abschnitt_seite(); fn(p); t.editor.seiteneinrichtung_geaendert(p)


    def set_margins(self, top, bottom, left, right):
        """Seitenränder setzen."""
        def f(p):
            """Ränder in die Seiteneinstellung schreiben."""
            p.margin_top_mm, p.margin_bottom_mm, p.margin_left_mm, p.margin_right_mm = top, bottom, left, right
        self._page_change(f)


    def set_orientation(self, landscape: bool):
        """Hoch- oder Querformat setzen."""
        self._page_change(lambda p: p.set_orientation(landscape))


    def set_paper(self, name: str):
        """Papierformat setzen."""
        self._page_change(lambda p: p.set_paper(name))


    def page_setup(self, eltern=None):
        """„Seite einrichten“ öffnen: in der Seitenleiste oder, aus einer Ansicht mit eigenem Platz (``eltern``, zum Beispiel „Drucken“), dort."""
        t = self.current_tab()
        if not t:
            return
        d = SeiteEinrichtenDialog(t.editor.abschnitt_seite(), eltern or self)
        if d.exec():
            t.editor.seiteneinrichtung_geaendert(d.ergebnis())
