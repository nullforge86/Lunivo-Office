"""Öffnen und Anlegen von Dokumenten im Hauptfenster."""
from __future__ import annotations

import os

from PySide6.QtGui import QFont
from PySide6.QtWidgets import QMessageBox

from writer.werte import Dateifehler, KennwortNoetig
from writer.anbindung import open_filter
from writer.anbindung import stand
import writer.hauptfenster as dokumente
from vcl.oberflaeche.widgets.dialoge.dokument import EingabeFenster, datei_waehlen
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster import DocumentTab


class DateienOeffnenBaustein:
    """Methoden zum Erstellen und Öffnen von Dokumenten."""

    # ==== Dateien ======================================================================
    def new_document(self):
        """Neues Dokument in einem Reiter anlegen."""
        tab = DocumentTab(dokumente.neu((self.settings.get("standard/schrift", "Liberation Sans"), float(self.settings.get("standard/groesse", 11)))))
        self._add_tab(tab)


    def _add_tab(self, tab: DocumentTab):
        """Dokumentreiter hinzufügen und verbinden."""
        self._connect_tab(tab)
        tab.editor.nur_lesen_setzen(self.lesemodus)
        i = self.tabs.addTab(tab, self._tab_title(tab))
        self.tabs.setCurrentIndex(i)
        self._update_tab_titles()
        tab.editor.fokus_setzen()


    def open_dialog(self):
        """Dateiauswahl zum Öffnen zeigen."""
        start = self.settings.get("last_dir", os.path.expanduser("~"))
        paths = datei_waehlen(self, "Öffnen", start, open_filter(), mehrere=True)
        for p in paths:
            self.open_path(p)


    def open_path(self, path: str) -> bool:
        """Datei öffnen oder zum offenen Reiter wechseln."""
        path = os.path.abspath(path)
        for i, t in enumerate(self._doc_tabs()):
            if t.path == path:
                self.tabs.setCurrentWidget(t); return True
        kennwort = None
        while True:
            try:
                geoeffnet = dokumente.oeffnen_datei(path, kennwort)
                break
            except KennwortNoetig as e:
                kennwort, ok = EingabeFenster.getText(
                    self, "Kennwort", ("Falsches Kennwort. " if e.falsch else "") +
                    f"„{os.path.basename(path)}“ ist geschützt.\nKennwort:", kennwort=True)
                if not ok:
                    return False
                continue
            except Dateifehler as e:
                geoeffnet, fehler = None, e
                break
        if geoeffnet is None:
            QMessageBox.warning(self, "Öffnen nicht möglich", f"{os.path.basename(path)}\n\n{fehler}")
            self.dokumente.vergessen(path)
            return False
        tab = DocumentTab(geoeffnet.kennung, path)
        tab.datei_stand = stand(path)
        self._add_tab(tab)
        tab.editor.geaendert_setzen(False)
        if not self.settings.get_bool("sicherheit/markup_oeffnen", True):
            tab.editor.markup_setzen(False)
        self.dokumente.gelesen(path)
        self._zeige_hinweise(geoeffnet.hinweise, f"Hinweise zu „{os.path.basename(path)}“", "beim Öffnen")
        return True


    def _show_report(self, rep, title: str, when: str):
        """Bericht zum Öffnen oder Speichern anzeigen."""
        if rep:
            self._zeige_hinweise(tuple(rep.warnings), title, when)


    def _zeige_hinweise(self, hinweise: tuple[str, ...], title: str, when: str):
        """Hinweise zum Öffnen oder Speichern anzeigen."""
        if hinweise:
            QMessageBox.information(self, title,
                                    f"Nicht alles konnte {when} übernommen werden:\n\n• " + "\n• ".join(hinweise))


