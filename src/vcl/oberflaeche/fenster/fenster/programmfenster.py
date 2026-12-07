"""Hauptfenster: Menüleiste, Schnellzugriff, Ribbon, Dokumentreiter, Statusleiste."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

import os

from PySide6.QtCore import QByteArray, QTimer, Signal
from PySide6.QtGui import QAction, QActionGroup, QKeySequence, QPalette
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox, QWidget

from writer.anbindung import version_aus_version as _programmversion
from writer.formatierungswerkzeuge.formatvorlagen import laden, laden_neu
from writer import hauptfenster as _dienste
from vcl.oberflaeche.eingabe.ki import KIDienst
from vcl.oberflaeche.eingabe.pruefung import Schreibassistent
from vcl.oberflaeche.widgets.statusleiste import StatusBar
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster import DocTabs
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster import NavigationPanel
from vcl.oberflaeche.widgets.seitenleisten.panel import SchreibhilfePanel
from vcl.oberflaeche.fenster.fenster.befehlsliste import Befehle

from vcl.oberflaeche.fenster.dateien import DateienBaustein
from vcl.oberflaeche.fenster.fenster.bearbeiten import BearbeitenBaustein
from vcl.oberflaeche.fenster.fenster.oberflaeche import OberflaecheBaustein
from vcl.oberflaeche.widgets.menues.backstage import BackstageBaustein, Backstage
from vcl.oberflaeche.fenster.fenster.dokument_sync import DokumentSyncMixin
from vcl.oberflaeche.fenster.fenster.reiter_zustand import ReiterZustandMixin
from vcl.oberflaeche.fenster.fenster.fenster_verwaltung import FensterVerwaltungMixin
from vcl.oberflaeche.fenster.fenster.fensterrahmen import RahmenlosBaustein
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_PROGRAMMFENSTER
from vcl.oberflaeche.widgets.bausteine.abstaende import ICON_NORMAL, RAND_KEIN
from vcl.oberflaeche.widgets.bausteine.felder import set_einheit
from vcl.oberflaeche.widgets.bausteine.hover import LiveVorschau
from vcl.oberflaeche.widgets.dokumentansicht.kopffuss import NotenFeld
from vcl.oberflaeche.widgets.bausteine.rahmen import mint_abstaende
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from vcl.oberflaeche.widgets.dialoge.optionen import OptionenDialog
import vcl.oberflaeche.widgets.dialoge.lesen_hilfe as hilfe_dialoge
MARGIN_PRESETS = {
    "Normal (2,5 cm)": (25, 25, 25, 25),
    "Schmal (1,3 cm)": (12.7, 12.7, 12.7, 12.7),
    "Mittel (1,9 cm)": (19.1, 19.1, 19.1, 19.1),
    "Breit (5,1 cm links/rechts)": (25.4, 25.4, 50.8, 50.8),
}




class MainWindow(RahmenlosBaustein, ReiterZustandMixin, FensterVerwaltungMixin, DokumentSyncMixin, DateienBaustein, BearbeitenBaustein, OberflaecheBaustein, BackstageBaustein, QMainWindow):
    """Hauptfenster, zusammengesetzt aus den Fensterbausteinen."""
    lesehilfe_geaendert = Signal()                  # Lesestufe, Papier, Abstände, Zeilenfokus, Silben farbig: Seitenleiste und Optionen ziehen nach


    def __init__(self, settings=None):
        """Baut MainWindow auf."""
        super().__init__()
        self.settings = settings or _dienste.einstellungen()
        self.setWindowTitle("Lunivo Writer")
        self._rahmenlos_vorbereiten()
        scr = QApplication.primaryScreen().availableGeometry() if QApplication.primaryScreen() else None
        breite_start, hoehe_start = GROESSE_PROGRAMMFENSTER
        self.resize(min(breite_start, scr.width()) if scr else breite_start, min(hoehe_start, scr.height()) if scr else hoehe_start)
        self.marks_on = False
        self.lesemodus = False
        self.docs = DocTabs()
        self.docs.tabCloseRequested.connect(self.close_tab)
        self.docs.currentChanged.connect(self._tab_changed)
        self.docs.newRequested.connect(self.new_document)
        self.docs.kontextGewuenscht.connect(self.reiter_menue)
        self.tabs = self.docs                      # gleiche Schnittstelle wie ein QTabWidget
        self.leer = QWidget()                      # nur der graue Arbeitsgrund, solange kein Dokument offen ist
        self.leer.setBackgroundRole(QPalette.Dark)
        self.leer.setAutoFillBackground(True)
        self.docs.stack.insertWidget(0, self.leer)
        self.docs.stack.setCurrentWidget(self.leer)
        self.assistant = Schreibassistent(_dienste.korrektur_anbieter(self.settings), parent=self)       # das Farmwork meldet seinen Anbieter beim Dienst an
        self.assistant.status.connect(lambda t: self.lbl_msg.setText(t))
        self.ki = KIDienst(self.assistant, self)
        self.ki.status.connect(lambda t: self.lbl_msg.setText(t))
        self.ki.geaendert.connect(lambda: hasattr(self, "band") and self.ki_schnell_zeigen())
        set_einheit(self.settings.get("ui/masseinheit", "Millimeter"))
        self.vorschau = LiveVorschau(self)
        self.dokumente = _dienste.dokumentverwaltung(self.settings)
        self.befehle = Befehle(self)
        self._build_actions()
        self._zusatz_kuerzel()
        self._build_status()
        laden(self.settings.get("stile/aenderungen", ""))
        laden_neu(self.settings.get("stile/eigene", ""))
        self.menubar_wanted = self.settings.get_bool("ui/menueleiste", False)
        self._symbole_anwenden()
        self.band = self._band_erzeugen()
        self.band.menue_knopf.clicked.connect(self.show_main_menu)
        self._build_menu()
        self.menuBar().setVisible(self.menubar_wanted)
        self.sidebar = SchreibhilfePanel(self.assistant)
        self.sidebar.verbinde_ki(self.ki, self)
        self._bereiche_bauen()
        self.sidebar.setVisible(self.settings.get_bool("ui/seitenleiste", True))
        central = QWidget()
        lay = _spalte("kein", central)
        lay.addWidget(self.docs.leiste)
        self.band_lay = lay
        lay.addWidget(self.band)
        mitte = _reihe("kein")
        self.arbeit = QWidget()
        mitte.setContentsMargins(*RAND_KEIN)
        self.navigation = NavigationPanel(self.current_editor, self)
        self.navigation.aktion = self._nav_aktion
        self.navigation.hide()
        mitte.addWidget(self._leiste_links())
        mitte.addWidget(self.navigation)
        mitte.addWidget(self.docs.stack, 1)
        mitte.addWidget(self.sidebar)
        mitte.addWidget(self._leiste_rechts())
        self.arbeit.setLayout(mitte)
        lay.addWidget(self.arbeit, 1)
        self.noten_feld = NotenFeld(self.current_editor)
        self.noten_feld.geaendert.connect(lambda: self.navigation.aktualisieren())
        lay.addWidget(self.noten_feld)
        self._rahmenlos_einbauen(self.docs.leiste, self.docs.bar)
        self.backstage = Backstage(self)
        self.backstage.schliessen.connect(self.backstage_schliessen)
        self.backstage.hide()
        lay.addWidget(self.backstage, 1)
        self._backstage_verbinden()
        self.setCentralWidget(central)
        mint_abstaende(self)                                           # Thema Mint: Außenränder, Bandkarte, runde Dokumentfläche
        geo = self.settings.get("window/geometry")
        if geo:
            self.restoreGeometry(QByteArray.fromBase64(str(geo).encode("ascii")))
        self.autosave = QTimer(self)
        self.autosave.timeout.connect(self.autosave_now)
        self.autosave.start(max(10, self.settings.get_int("autosave_seconds", 60)) * 1000)
        self._sync_timer = QTimer(self)
        self._sync_timer.setSingleShot(True)
        self._sync_timer.setInterval(60)
        self._sync_timer.timeout.connect(self._sync_format)
        self._verbinde_felder()
        self.ansicht_optionen_anwenden()
        self._refresh_ui()


    # ==== Aktionen =======================================================
    def _act(self, text, slot=None, shortcut=None, checkable=False, tip=None, symbol=None) -> QAction:
        """Aktion mit Text, Kürzel und Symbol anlegen."""
        a = QAction(text, self)
        if symbol:
            a.setIcon(symbole.symbolbild(symbol, ICON_NORMAL))
        if shortcut:
            a.setShortcut(QKeySequence(shortcut))
        a.setCheckable(checkable)
        if tip:
            a.setToolTip(tip + (f" ({a.shortcut().toString()})" if shortcut else ""))
        elif shortcut:
            a.setToolTip(f"{text} ({a.shortcut().toString()})")
        if slot:
            (a.toggled if checkable else a.triggered).connect(slot)
        return a


    def _build_actions(self):
        """Aktionen des Fensters anlegen."""
        A = self._act
        self.a_new = A("Neu", self.new_document, "Ctrl+N")
        self.a_open = A("Öffnen …", self.open_dialog, "Ctrl+O")
        self.a_save = A("Speichern", self.save, "Ctrl+S")
        self.a_save_as = A("Speichern unter …", self.save_as, "Ctrl+Shift+S")
        self.a_save_copy = A("Kopie speichern …", self.save_copy)
        self.a_pdf = A("Als PDF exportieren …", self.export_pdf_dialog, "Ctrl+Shift+E")
        self.a_exp_docx = A("Als DOCX exportieren …", lambda: self.export_as(".docx"))
        self.a_exp_odt = A("Als ODT exportieren …", lambda: self.export_as(".odt"))
        self.a_exp_txt = A("Als TXT exportieren …", lambda: self.export_as(".txt"))
        self.a_print = A("Drucken …", self.print_dialog, "Ctrl+P")
        self.a_preview = A("Druckvorschau …", self.print_preview)
        self.a_info = A("Dokumentinformationen …", self.show_info)
        self.a_options = A("Optionen …", self.show_options, "F9")
        self.a_thema = A("Hell/Dunkel wechseln", self.thema_wechseln, "Ctrl+Shift+D")
        self.a_close = A("Schließen", lambda: self.close_tab(self.tabs.currentIndex()), "Ctrl+W")
        self.a_quit = A("Beenden", self.close, "Ctrl+Q")

        self.a_undo = A("Rückgängig", lambda: self._ed(lambda e: e.rueckgaengig()), "Ctrl+Z", tip="Rückgängig", symbol="undo")
        self.a_redo = A("Wiederholen", lambda: self._ed(lambda e: e.wiederholen()), "Ctrl+Y", tip="Wiederholen", symbol="redo")
        self.a_cut = A("Ausschneiden", lambda: self._ed(lambda e: e.ausschneiden()), "Ctrl+X")
        self.a_copy = A("Kopieren", lambda: self._ed(lambda e: e.kopieren()), "Ctrl+C")
        self.a_paste = A("Einfügen", lambda: self._ed(lambda e: e.einsetzen()), "Ctrl+V")
        self.a_paste_plain = A("Einfügen ohne Formatierung", self.paste_plain, "Ctrl+Shift+V")
        self.a_select_all = A("Alles auswählen", lambda: self._ed(lambda e: e.alles_waehlen()), "Ctrl+A")
        self.a_find = A("Suchen …", self.find_dialog_show, "Ctrl+F")
        self.a_replace = A("Ersetzen …", lambda: self.find_dialog_show("Ersetzen"), "Ctrl+H")
        self.a_tabs = A("Tabstopps …", self.tabstopp_dialog)
        self.a_goto = A("Gehe zu …", self.befehle.geheZu, "Ctrl+G")

        self.a_bold = A("Fett", self.befehle.fett, "Ctrl+B", symbol="bold")
        self.a_italic = A("Kursiv", self.befehle.kursiv, "Ctrl+I", symbol="italic")
        self.a_under = A("Unterstrichen", self.befehle.unter, "Ctrl+U", symbol="underline")
        self.a_strike = A("Durchgestrichen", self.befehle.durch, symbol="strikethrough")
        self.a_sup = A("Hochgestellt", self.befehle.hoch, "Ctrl+Shift+=", symbol="superscript")
        self.a_sub = A("Tiefgestellt", self.befehle.tief, "Ctrl+=", symbol="subscript")
        self.a_grow = A("Schrift vergrößern", lambda: self._ed(lambda e: e.schriftgroesse_aendern(1)), "Ctrl+]", tip="Schrift vergrößern", symbol="a-arrow-up")
        self.a_shrink = A("Schrift verkleinern", lambda: self._ed(lambda e: e.schriftgroesse_aendern(-1)), "Ctrl+[", tip="Schrift verkleinern", symbol="a-arrow-down")
        self.a_clear = A("Formatierung löschen", lambda: self._ed(lambda e: e.formatierung_loeschen()), symbol="remove-formatting")
        self.a_color = A("Schriftfarbe", self.choose_color, tip="Schriftfarbe", symbol="paint-bucket")
        self.a_highlight = A("Hervorheben", self.choose_highlight, tip="Texthervorhebungsfarbe", symbol="highlighter")
        self.a_bullets = A("Aufzählung", lambda: self._ed(lambda e: e.liste_umschalten("bullet")), tip="Aufzählung", symbol="list")
        self.a_numbers = A("Nummerierung", lambda: self._ed(lambda e: e.liste_umschalten("number")), tip="Nummerierung", symbol="list-ordered")
        self.a_indent_less = A("Einzug verkleinern", lambda: self._ed(lambda e: e.einzug_aendern(-10)), tip="Einzug verkleinern", symbol="list-indent-decrease")
        self.a_indent_more = A("Einzug vergrößern", lambda: self._ed(lambda e: e.einzug_aendern(10)), tip="Einzug vergrößern", symbol="list-indent-increase")
        self.align_group = QActionGroup(self)
        self.a_left = A("Linksbündig", self.befehle.links, "Ctrl+L", symbol="text-align-start")
        self.a_center = A("Zentriert", self.befehle.mitte, "Ctrl+E", symbol="text-align-center")
        self.a_right = A("Rechtsbündig", self.befehle.rechts, "Ctrl+R", symbol="text-align-end")
        self.a_justify = A("Blocksatz", self.befehle.block, "Ctrl+J", symbol="text-align-justify")
        for a in (self.a_left, self.a_center, self.a_right, self.a_justify):
            self.align_group.addAction(a)
        self.a_para = A("Absatz …", self.paragraph_dialog)
        self.a_marks = A("Formatierungszeichen", self.toggle_marks, "Ctrl+Shift+8", True, "Formatierungszeichen ein-/ausblenden", symbol="pilcrow")

        self.a_pagebreak = A("Seitenumbruch", lambda: self._ed(lambda e: e.seitenumbruch_einfuegen()), "Ctrl+Return")
        self.a_table = A("Tabelle …", self.insert_table)
        self.a_image = A("Bild …", self.insert_image)
        self.a_link = A("Hyperlink …", self.insert_link, "Ctrl+K")
        self.a_header = A("Kopfzeile …", lambda: self.edit_header_footer(True))
        self.a_footer = A("Fußzeile …", lambda: self.edit_header_footer(False))
        self.a_pagenum = A("Seitenzahl", self.insert_page_number)
        self.a_date = A("Datum", self.insert_date)
        self.a_pagesetup = A("Seite einrichten …", self.page_setup)
        self.a_wordcount = A("Wortanzahl", self.word_count)
        self.a_fullscreen = A("Vollbild", self.toggle_fullscreen, "F11", True)
        self.a_about = A("Über Lunivo Writer", self.about)
        self.a_lesemodus = A("Lesemodus", self.toggle_lesemodus, "Ctrl+Shift+L")
        self.a_navigation = A("Navigationsbereich", self.toggle_navigation, "Ctrl+Shift+N")
        for name, a in list(vars(self).items()):
            if name.startswith("a_") and isinstance(a, QAction):
                self.addAction(a)            # Tastenkürzel gelten auch bei verstecktem Menü


    # ==== Menü ============================================================
    def _build_menu(self):
        """Menüleiste aufbauen."""
        mb = self.menuBar()
        m = MenueListe.in_leiste(mb, "&Datei")
        m.vorhanden(self.a_new); m.vorhanden(self.a_open)
        self.recent_menu = m.untermenue("Zuletzt verwendete Dokumente")
        self.recent_menu.aboutToShow.connect(self._fill_recent)
        m.addSeparator()
        m.vorhanden(self.a_save); m.vorhanden(self.a_save_as); m.vorhanden(self.a_save_copy)
        ex = m.untermenue("Exportieren")
        for a in (self.a_pdf, self.a_exp_docx, self.a_exp_odt, self.a_exp_txt):
            ex.vorhanden(a)
        pr = m.untermenue("Drucken")
        pr.vorhanden(self.a_print); pr.vorhanden(self.a_preview)
        m.addSeparator()
        m.vorhanden(self.a_info); m.vorhanden(self.a_options)
        m.addSeparator()
        m.vorhanden(self.a_close); m.vorhanden(self.a_quit)
        e = MenueListe.in_leiste(mb, "&Bearbeiten")
        for a in (self.a_undo, self.a_redo, None, self.a_cut, self.a_copy, self.a_paste,
                  self.a_paste_plain, None, self.a_find, self.a_replace, self.a_goto, self.a_select_all):
            e.addSeparator() if a is None else e.vorhanden(a)
        v = MenueListe.in_leiste(mb, "&Ansicht")
        v.vorhanden(self.a_marks); v.vorhanden(self.a_fullscreen); v.vorhanden(self.a_thema)
        h = MenueListe.in_leiste(mb, "&Hilfe")
        h.vorhanden(self.a_about)


    def _fill_recent(self):
        """Liste der zuletzt verwendeten Dateien füllen."""
        self.recent_menu.clear()
        items = self.settings.recent()
        if not items:
            self.recent_menu.eintrag("(leer)", aktiv=False)
            return
        for p in items:
            self.recent_menu.eintrag(os.path.basename(p), lambda p=p: self.open_path(p), tip=p)
        self.recent_menu.addSeparator()
        self.recent_menu.eintrag("Liste leeren", self._clear_recent)


    def _clear_recent(self):
        """Liste der zuletzt verwendeten Dateien leeren."""
        self.settings.clear_recent()


    # ==== Statusleiste ============================================================
    def _build_status(self):
        """Statusleiste aufbauen."""
        sb = StatusBar()
        self.setStatusBar(sb)
        self.statusleiste = sb
        self.lbl_msg, self.lbl_words, self.lbl_page, self.lbl_zoom = sb.lbl_msg, sb.lbl_words, sb.lbl_page, sb.lbl_zoom
        self.zoom_regler = sb.zoom_regler
        sb.thema_wechseln.connect(self.thema_wechseln)
        sb.lesemodus_beenden.connect(self.toggle_lesemodus)
        sb.zoom_kleiner.connect(lambda: self.befehle.kleiner())
        sb.zoom_groesser.connect(lambda: self.befehle.groesser())
        sb.zoom_geaendert.connect(self._regler_bewegt)
        sb.zoom_breite.connect(lambda: self.befehle.zoomBreite())
        sb.zoom_text.connect(lambda: self.befehle.zoomText())
        sb.zoom_seite.connect(lambda: self.befehle.zoomSeite())
        sb.augenschutz_umschalten.connect(lambda: self.befehle.augenschutz())
        sb.ansicht_gewaehlt.connect(self._ansicht_gewaehlt)
        sb.vollbild_umschalten.connect(lambda: self.befehle.vollbild())
        self.thema_anzeigen()
        self.ansicht_anzeigen()
        self.schutz_meldungen_verbinden()


    # ---- Backstage (Reiter „Datei“) ------------------------------------------------------------------------------
    _letzter_reiter = 1

    _bs_zeit = 0.0


    # ==== Sonstiges ===============================================================================
    def word_count(self):
        """Wörter zählen (Fenster wie Überprüfen ▸ Wörter zählen)."""
        self.befehle.woerterZaehlen()


    def show_info(self):
        """Dokumenteigenschaften zeigen."""
        t = self.current_tab()
        if not t:
            return
        size = os.path.getsize(t.path) if t.path and os.path.exists(t.path) else None
        QMessageBox.information(self, "Dokumentinformationen",
                                f"Name: {t.title}\nOrt: {t.path or 'noch nicht gespeichert'}\n"
                                f"Größe: {f'{size/1024:.1f} KB' if size is not None else '–'}\n"
                                f"Papier: {t.page.paper_name()} {'quer' if t.page.landscape else 'hoch'}\n"
                                f"Seiten: {t.editor.seitenanzahl}   Wörter: {t.editor.wortzahl()}")


    def show_options(self, seite: str | None = None):
        """Die Optionen stehen in der Datei-Ansicht („☰ Menü ▸ Optionen“); ohne Register-Band als Fenster."""
        if hasattr(self.band, "reiter") and hasattr(self.band, "stapel"):
            self.backstage_oeffnen("optionen", seite)
            return
        d = OptionenDialog(self, seite)
        d.exec()
        self.ki.geaendert.emit()


    def toggle_fullscreen(self, on: bool):
        """Vollbild ein- oder ausschalten."""
        self.showFullScreen() if on else self.showNormal()
        self.ansicht_anzeigen()


    def about(self):
        """Dialog „Über“ zeigen."""
        hilfe_dialoge.ueber(self, _programmversion()).exec()
