"""Einfügen ▸ Inhaltsverzeichnis: Fenster „Inhaltsverzeichnis“ und „Verzeichnisse aktualisieren“."""
from __future__ import annotations

from writer import referenzwerkzeuge as RW
from writer.anbindung import verzeichnis as _verzeichnis
from writer.funktionen import bearbeiten as _bearbeiten


class EinfuegenVerzeichnisse:
    def inhaltsverzeichnis(self, k=None):
        """Fenster „Inhaltsverzeichnis“ (Füllzeichen, Ebenen, Seitenzahlen, Verknüpfungen); OK fügt es ein oder schreibt das
        vorhandene mit den neuen Einstellungen neu."""
        if not self.ed:
            return
        from vcl.qt.widgets.dialoge.verweise import InhaltsverzeichnisDialog
        d = InhaltsverzeichnisDialog(self.w, _bearbeiten.toc_optionen(self.ed.kennung) or _verzeichnis.toc_vorgabe())
        if d.exec() and not RW.verweise_befehle(self.ed.kennung).verzeichnis_einfuegen("toc", d.ergebnis()):
            self.w.statusBar().showMessage("Im Dokument gibt es keine Überschriften. Legen Sie sie mit Verweise ▸ Inhaltsverzeichnis "
                                           "(Ebene 1–9) oder den Formatvorlagen „Überschrift 1–9“ fest.", 6000)

    def verzeichnisseAktualisieren(self, k=None):
        if self.ed:
            RW.verweise_befehle(self.ed.kennung).verzeichnis_alle_aktualisieren()
