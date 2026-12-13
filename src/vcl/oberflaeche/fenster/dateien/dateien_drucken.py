"""Druckfunktionen des Hauptfensters.

Dieser Baustein wird von DateienBaustein eingebunden, damit die bisherigen
Methodennamen und Aufrufstellen unverändert bleiben.
"""
from __future__ import annotations

from PySide6.QtCore import QTimer
from PySide6.QtPrintSupport import QPrintDialog, QPrinter
from PySide6.QtWidgets import QMessageBox
from vcl.oberflaeche.drucken import vorschau_bild, seitenzahl, dokument_drucken as drucken, Zwischenseiten
from vcl.oberflaeche.widgets.dialoge.dokument import DruckAnsicht, DruckDialog, DruckVorschau
from writer.kommentarwerkzeuge import konfig_lesen, aktiv
import writer.formatierungswerkzeuge.schrift as W


class DateienDruckenBaustein:
    """Fensterbaustein für Drucken und Druckvorschau."""
    def druck_start(self) -> dict:
        """Letzte Wahl im Druckfenster; Hintergrund, Grafik und Leerseiten teilen sich die Schalter mit den Optionen."""
        g, gb = self.settings.get, self.settings.get_bool
        start = {"hintergrund": gb("drucken/hintergrund", True), "zeichnungen": gb("drucken/zeichnungen", True), "leere": gb("drucken/leere", True),
                 "drucker": g("drucken/dlg_drucker", ""), "kopien": 1, "sortieren": gb("drucken/dlg_sortieren", True),
                 "platzhalter": gb("drucken/dlg_platzhalter", False), "steuerelemente": gb("drucken/dlg_steuerelemente", True),
                 "kommentare": g("drucken/dlg_kommentare", "keine"), "schwarz": gb("drucken/dlg_schwarz", False),
                 "vorschau": gb("drucken/dlg_vorschau", True), "beidseitig": g("drucken/dlg_beidseitig", "aus")}
        return start


    def druck_merken(self, e: dict) -> None:
        """Druckoptionen in den Einstellungen speichern."""
        for k in ("hintergrund", "zeichnungen", "leere"):
            self.settings.set(f"drucken/{k}", e[k])
        for k in ("drucker", "sortieren", "platzhalter", "steuerelemente", "kommentare", "schwarz", "vorschau", "beidseitig"):
            self.settings.set(f"drucken/dlg_{k}", e[k])


    def druck_vorschau(self, t):

        """Druckvorschau des Dokuments zeigen."""
        def bilder(nummern, ein):
            """Vorschaubilder für die Seiten erzeugen."""
            return vorschau_bild(t.editor.kennung, nummern, optionen=self.druckoptionen())
        return bilder


    def _druck_args(self, t) -> dict:
        """Startwerte des Druckdialogs."""
        start = self.druck_start()
        if self.settings.get("drucken/vorgabe", "Alle Seiten") == "Aktuelle Seite":
            start.update(bereich="seiten", seiten_text=str(t.editor.aktuelle_seite()))
        ps = t.page
        return dict(seiten=seitenzahl(t.editor.kennung), papier_mm=(ps.width_mm, ps.height_mm), quer=bool(ps.landscape),
                    start=start, auswahl=t.editor.hat_auswahl(), vorschau=self.druck_vorschau(t))


    def druck_ansicht(self, t, parent=None):
        """Das Druckfenster ohne Knopfzeile (Menü ▸ Drucken, zweite Spalte)."""
        a = DruckAnsicht(parent=parent, **self._druck_args(t))
        a.eigenschaften.connect(lambda name: self._drucker_eigenschaften(a, name))
        a.seite_einrichten.connect(lambda: self._seite_einrichten_im_druck(a, t))
        a.druckoptionen.connect(lambda: self.show_options("drucken"))
        return a


    def _seite_einrichten_im_druck(self, a, t) -> None:
        """„Seite einrichten“ aus dem Druckmenü: rechts in der Steuerspalte; danach zeigt die Vorschau das geänderte Dokument."""
        self.page_setup(a)
        ps = t.page
        a.dokument_neu(seitenzahl(t.editor.kennung), (ps.width_mm, ps.height_mm), bool(ps.landscape))


    def print_dialog(self):
        """Drucken (Strg+P, Schnellzugriff, Druckvorschau): die Seite „Drucken“ im Menü, kein eigenes Fenster."""
        if self.current_tab():
            self.backstage_oeffnen("drucken")


    def druckfenster(self):
        """Dasselbe als eigenes Fenster (für Aufrufer ohne Menü)."""
        t = self.current_tab()
        if not t:
            return
        dlg = DruckDialog(self, hilfe=self.druck_hilfe, **self._druck_args(t))
        dlg.ansicht.eigenschaften.connect(lambda name: self._drucker_eigenschaften(dlg.ansicht, name))
        if not dlg.exec():
            return
        self.drucke_nach_wahl(t, dlg.ergebnis())


    def druck_hilfe(self):
        """Hilfetext zum Drucken zeigen."""
        QMessageBox.information(self, "Drucken", "Oben wählen Sie Drucker, Seiten, Kopien und Papier; darunter sehen Sie das Blatt, wie es gedruckt wird. "
                                "Auf „Lunivo-Office“ stehen die Inhalte des Dokuments.")


    def drucke_nach_wahl(self, t, e: dict) -> None:
        """Druckt das Blatt `t` nach der Wahl `e` (Druckfenster oder Menü ▸ Drucken)."""
        from PySide6.QtPrintSupport import QPrinterInfo
        self.druck_merken(e)
        info = QPrinterInfo.printerInfo(e["drucker"]) if e["drucker"] else QPrinterInfo()
        pr = QPrinter(info, QPrinter.HighResolution if self.settings.get_bool("drucken/hoch", True) else QPrinter.ScreenResolution) \
            if not info.isNull() else self._neuer_drucker()
        if not e["drucker"]:                                           # kein Drucker eingerichtet: das Fenster des Systems übernimmt
            if not QPrintDialog(pr, self).exec():
                return
        self._vor_dem_drucken(t)
        opt = self.druckoptionen()
        n = drucken(pr, t.editor.kennung, dict(e, umgekehrt=opt["umgekehrt"], optionen=opt))
        self.statusBar().showMessage(f"An den Drucker gesendet ({n} Blatt)." if n else "Keine Seiten zum Drucken.", 4000)


    def _drucker_eigenschaften(self, dlg, name: str) -> None:
        """Eigenschaften des Druckers öffnen."""
        from PySide6.QtPrintSupport import QPrinterInfo
        pr = QPrinter(QPrinterInfo.printerInfo(name))
        sys_dlg = QPrintDialog(pr, self)
        sys_dlg.setOption(QPrintDialog.PrintPageRange, False)
        if sys_dlg.exec():
            dlg.drucker_setzen(pr.copyCount(), {QPrinter.DuplexLongSide: "lang", QPrinter.DuplexShortSide: "kurz"}.get(pr.duplex(), "aus"))


    def print_preview(self):
        """Druckvorschau öffnen."""
        t = self.current_tab()
        if not t:
            return
        dlg = DruckVorschau(self, Zwischenseiten(t.editor.kennung, self.druckoptionen()))
        dlg.drucken.connect(lambda: QTimer.singleShot(0, self.print_dialog))
        dlg.showMaximized()
        dlg.exec()


    def ausgabe_ppi(self) -> int:
        """Standard-Ausgabeziel: Auflösung für „Als Bild exportieren“."""
        try:
            return int(str(self.settings.get("ausgabe/ppi", "150")).split()[0])
        except (ValueError, IndexError):
            return 150


    def druckoptionen(self) -> dict:
        """Gespeicherte Druckoptionen."""
        return {"umgekehrt": self.settings.get_bool("drucken/umgekehrt", False),
                "duplex": self.settings.get("drucken/duplex", "alle"),
                "hintergrund": self.settings.get_bool("drucken/hintergrund", True),
                "leere": self.settings.get_bool("drucken/leere", True),
                "hervorhebungen": self.settings.get_bool("drucken/hervorhebungen", True),
                "textmarken": self.settings.get_bool("drucken/textmarken", False),
                "textgrenzen": self.settings.get_bool("drucken/textgrenzen", False),
                "zuschnitt": self.settings.get_bool("drucken/zuschnitt", False),
                "silbenfarben": self._silben_fuer_druck(),
                "versteckt": self.settings.get_bool("drucken/versteckt", False),
                "felder_code": self.settings.get_bool("drucken/felder_code", False),
                "zeichnungen": self.settings.get_bool("drucken/zeichnungen", True),
                "balken": self.settings.get("aenderungen/balken", "links"),
                "notenlinks": self.settings.get_bool("pdf/notenlinks", True),
                "blasen": self._blasen_fuer_druck(),
                "nur_formular": self.settings.get_bool("drucken/nur_formular", False)}


    def _blasen_fuer_druck(self):
        """Sprechblasen für den Ausdruck."""
        e = self.current_editor()
        k = konfig_lesen(self.settings)
        if e is None or not self.settings.get_bool("sprechblasen/drucken", False) or not aktiv(k):
            return None
        return {"konfig": k, "schrift": self.settings.get("kommentare/schrift", "mittel")}


    def _silben_fuer_druck(self):
        """Silbenfarben für den Ausdruck."""
        return W.fuer_den_druck(W.einstellung_lesen(self.settings))


    def _neuer_drucker(self):
        """Neues Druckerobjekt mit der gewählten Auflösung."""
        return QPrinter(QPrinter.HighResolution if self.settings.get_bool("drucken/hoch", True) else QPrinter.ScreenResolution)


    def _vor_dem_drucken(self, tab):
        """„Felder vor dem Drucken aktualisieren“: Verzeichnisse neu rechnen."""
        if self.settings.get_bool("drucken/felder", True):
            tab.editor.felder_aktualisieren()
