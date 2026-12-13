"""Aktives Dokument und Reiter des Hauptfensters: Zugriff, Titel, Umschalten, Verdrahtung neuer Reiter."""
from __future__ import annotations

from PySide6.QtGui import QIcon

from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung import KernEditor as DocumentEditor
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster import DocumentTab
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.bausteine.abstaende import ICON_TAB_GEAENDERT
from vcl.oberflaeche.widgets.bausteine.symbole import SchwebKnopf
from writer.kommentarwerkzeuge import konfig_lesen


class ReiterZustandMixin:
    """Baustein von ``MainWindow`` (siehe ``vcl/oberflaeche/fenster/fenster/programmfenster.py``)."""

    # ==== Hilfen ====================================================================
    def current_tab(self) -> DocumentTab | None:
        """Aktueller Dokumentreiter."""
        w = self.tabs.currentWidget()
        return w if isinstance(w, DocumentTab) else None

    def current_editor(self) -> DocumentEditor | None:
        """Editor des aktuellen Reiters."""
        t = self.current_tab()
        return t.editor if t else None

    def _ed(self, fn):
        """Funktion auf den aktuellen Editor anwenden."""
        self.vorschau.ende()
        e = self.current_editor()
        if e is not None:
            fn(e)

    def _doc_tabs(self) -> list[DocumentTab]:
        """Alle Dokumentreiter."""
        return [self.tabs.widget(i) for i in range(self.tabs.count())
                if isinstance(self.tabs.widget(i), DocumentTab)]

    def _tab_title(self, tab: DocumentTab) -> str:
        """Titel des Reiters."""
        return tab.title

    def _update_tab_titles(self):
        """Reitertitel aktualisieren."""
        for i in range(self.tabs.count()):
            w = self.tabs.widget(i)
            if isinstance(w, DocumentTab):
                self.tabs.setTabText(i, self._tab_title(w))
                self.tabs.setTabIcon(i, symbole.symbolbild("circle", ICON_TAB_GEAENDERT) if w.is_modified() else QIcon())
                self.tabs.setTabToolTip(i, w.path or "Noch nicht gespeichert")
        self._update_window_title()

    def _update_window_title(self):
        """Fenstertitel aktualisieren."""
        t = self.current_tab()
        self.setWindowTitle(f"{self._tab_title(t)} — Lunivo Writer" if t else "Lunivo Writer")

    def _tab_changed(self, _i):
        """Oberfläche nach dem Reiterwechsel anpassen."""
        t = self.current_tab()
        self._refresh_ui()
        self.ki.kontext_pruefen()
        if t:
            t.editor.fokus_setzen()
            t.editor._recount()

    def _refresh_ui(self):
        """Oberfläche an den Zustand anpassen."""
        has = self.current_tab() is not None
        self.docs.stack.setCurrentWidget(self.current_tab() if has else self.leer)
        self.band.aktualisieren(has)
        for a in (self.a_undo, self.a_redo):
            a.setEnabled(has)
        self._update_window_title()
        self._sync_format()
        self._sync_status()
        self._zoom_anzeigen()
        self.assistant.attach(self.current_editor())

    def _connect_tab(self, tab: DocumentTab):
        """Signale des Editors verbinden."""
        e = tab.editor
        e.zoomChanged.connect(lambda f, ed=e: ed is self.current_editor() and self._zoom_anzeigen(f))
        e.formatChanged.connect(self._sync_later)
        e.freiAuswahlGeaendert.connect(self._sync_later)
        e.leseschutzGeaendert.connect(self._sync_later)
        tab._chat_knopf = SchwebKnopf(tab, "chat", "KI-Chat", lambda: self.chat_oeffnen(""))
        self.sidebar.bereich_geaendert.connect(lambda *_: self._chat_knopf_pruefen())
        self._chat_knopf_pruefen(tab)                             # gleich beim Anlegen: nicht zeigen, wenn die Leiste rechts den Chat schon anbietet
        e.formatChanged.connect(self._effekt_sync)
        e.pageInfoChanged.connect(lambda *_: self._sync_status())
        e.aenderungsstandGeaendert.connect(lambda _m: self._update_tab_titles())
        e.textGeaendert.connect(self._sync_status)
        e.textGeaendert.connect(self.assistant.dokument_geaendert)
        for sig in (e.auswahlGeaendert, e.textGeaendert):       # KI-Chat: Markierung/leeres Dokument (nur der aktuelle Editor zählt)
            sig.connect(lambda ed=e: ed is self.current_editor() and self.ki.kontext_pruefen())
        e.textGeaendert.connect(self.navigation.spaeter)
        e.textGeaendert.connect(lambda ed=e: ed is self.current_editor() and self.ki.dauer_geaendert("absatz"))        # fortlaufende KI-Assistenten
        e.auswahlGeaendert.connect(lambda ed=e: ed is self.current_editor() and self.ki.dauer_geaendert("markierung"))
        e.opt = lambda name, std=True: self.settings.get_bool(name, std)
        e.opt_text = lambda name, std="": self.settings.get(name, std)
        e.autor = self.autor_angaben
        e.bearbeiter_melden()
        e.mini_hook = self.mini_zeigen
        e.fenster = self
        e.zusatzGeaendert.connect(self.navigation.spaeter)
        e.noteAngeklickt.connect(lambda art, nid: self.noten_feld.oeffnen(art, nid))
        e.unterschriftszeileGewaehlt.connect(self.befehle.unterschreiben)
        e.textbegrenzungen_setzen(self.settings.get_bool("ui/marken", False))
        e.blasen_setzen(konfig_lesen(self.settings), self.settings.get("kommentare/schrift", "mittel"))
        self.formatzeichen_anwenden(e)
        self.lineale_anwenden(tab)
        self._lesehilfe_auf(e)
        felder = self.band.felder
        if felder and e is not None:
            pass

    def _verbinde_felder(self):
        """Verbindet die Band-Felder; wird erneut aufgerufen, sobald später gebaute Reiter neue Felder liefern (jedes Feld nur einmal)."""
        band = getattr(self, "band", None)
        f = band.felder if band is not None else None
        if not f:
            return
        fertig = self.__dict__.setdefault("_felder_verbunden", set())
        for name in ("font",):                                   # Reiter „Start“
            if name in f and name not in fertig:
                fertig.add(name)
                f[name].activated.connect(lambda index, n=name: self._schrift_gewaehlt(index, n))
        for name in ("groesse",):
            if name in f and name not in fertig:
                fertig.add(name)
                f[name].activated.connect(lambda _index, n=name: self._size_chosen(n))
                f[name].lineEdit().editingFinished.connect(lambda n=name: self._size_chosen(n))
        if "stil" in f and "stil" not in fertig:
            fertig.add("stil")
            f["stil"].activated.connect(lambda _: self.stil_anwenden(f["stil"].currentText()))

    def stil_anwenden(self, name: str):
        """Formatvorlage anwenden."""
        name = "Standard" if name == "Fließtext" else name
        self._ed(lambda e: e.formatvorlage_anwenden(name))

    # ---- Schriftwahl: der einzige Weg von der Oberfläche (Band, Minileiste, Tabellentools) in den Dokumentenkern ----
    def schrift_anwenden(self, familie: str) -> None:
        """Bestätigte Schriftfamilie: erst die Live-Vorschau beenden (sonst nähme sie die Änderung zurück), dann im Kern setzen (Markierung oder Tippformat)."""
        familie = str(familie).strip()
        if not familie:
            return
        self.vorschau.ende()
        self._ed(lambda e: (e.schriftart_setzen(familie), e.fokus_setzen()))
        self.settings.schrift_merken(familie)

    def schriftquellen(self) -> tuple[tuple[str, ...], tuple[str, ...]]:
        """Für die Schriftklappe des Bands: die zuletzt verwendeten Schriften und die Designschriften (Überschriften, Textkörper) des Dokuments."""
        e = self.current_editor()
        return self.settings.letzte_schriften(), (e.designschriften() if e is not None else ())

    def groesse_anwenden(self, pt) -> None:
        """Bestätigte Schriftgröße in Punkt (Komma oder Punkt); ungültige Eingaben bleiben wirkungslos."""
        try:
            pt = float(str(pt).replace(",", "."))
        except ValueError:
            return
        if pt <= 0:
            return
        self.vorschau.ende()
        self._ed(lambda e: (e.schriftgroesse_setzen(pt), e.fokus_setzen()))

    def _schrift_gewaehlt(self, index: int = -1, name: str = "font"):
        """Gewählte Schrift aus dem Feld anwenden."""
        feld = self.band.felder[name]
        self.schrift_anwenden(feld.itemText(index) if index >= 0 else feld.schrift())

    def _size_chosen(self, name: str = "groesse"):
        """Gewählte Schriftgröße aus dem Feld anwenden."""
        self.groesse_anwenden(self.band.felder[name].currentText())
