"""Einfügen ▸ Inhaltsverzeichnis: Fenster „Inhaltsverzeichnis“ und „Verzeichnisse aktualisieren“."""
from __future__ import annotations

import writer.referenzwerkzeuge.steuerung as RW
from writer.anbindung import toc_vorgabe
from vcl.oberflaeche.widgets.bausteine.abstaende import VERZEICHNIS_HINWEIS_MS
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from writer.funktionen import bearbeiten as _bearbeiten
from vcl.oberflaeche.widgets.dialoge.verweise import InhaltsverzeichnisDialog


class EinfuegenVerzeichnisse:
    """Befehle „Verzeichnisse“ des Reiters „Einfügen“."""
    def inhaltsverzeichnis(self, k=None):
        """Fenster „Inhaltsverzeichnis“ (Füllzeichen, Ebenen, Seitenzahlen, Verknüpfungen, Optionen: woraus es gebildet wird); OK fügt es ein
        oder schreibt das vorhandene mit den neuen Einstellungen neu."""
        if not self.ed:
            return
        fw = RW.verweise_befehle(self.ed.kennung)
        d = InhaltsverzeichnisDialog(self.w, _bearbeiten.toc_optionen(self.ed.kennung) or toc_vorgabe(), fw.toc_vorlagen(), fw.toc_vorschau)
        if d.exec() and not fw.verzeichnis_einfuegen("toc", d.ergebnis()):
            self.w.statusBar().showMessage(_t(d.daten["meldungen"]["leer"]), VERZEICHNIS_HINWEIS_MS)

    def verzeichnisseAktualisieren(self, k=None):
        """Bedienaktion »verzeichnisse Aktualisieren«."""
        if self.ed:
            RW.verweise_befehle(self.ed.kennung).verzeichnis_alle_aktualisieren()
