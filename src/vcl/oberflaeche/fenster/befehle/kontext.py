"""Befehle: Kontext-Reiter: Tabelle, Bild, Formen, Zeichnen.

``KontextBefehle`` bündelt die Fachbereiche: Tabellen (``tabellen.py``, ``tabellen_format.py``), Zeichentools (``zeichentools.py``); Bild- und Formbefehle stehen in
``bildtools.py`` und ``formtools.py``. Hier bleiben Absatzformat, Wort-Extras und RTF-Export. Ein Baustein von ``Befehle`` (siehe ``kern/befehlsliste.py``)."""
from __future__ import annotations

from vcl.oberflaeche.fenster.befehle.tabellen import TabellenBefehle
from vcl.oberflaeche.fenster.befehle.tabellen_format import TabellenFormatBefehle
from vcl.oberflaeche.fenster.befehle.zeichentools import ZeichenToolsBefehle
from writer.funktionen import bearbeiten as _bearbeiten, bearbeiten as WX
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
import vcl.oberflaeche.widgets.bausteine.symbole as symbole


class KontextBefehle(TabellenBefehle, TabellenFormatBefehle, ZeichenToolsBefehle):
    """Befehle des Bandes: Kontext-Reiter: Tabelle, Bild, Formen, Zeichnen. Ein Baustein von ``Befehle`` (siehe ``kern/befehlsliste.py``)."""

    def absatzFormatZuruecksetzen(self, k=None):
        """Absatzformat (Blockformat) der Absätze an der Schreibmarke/Auswahl auf Standard; Zeichenformat bleibt. Ein Rückgängig-Schritt."""
        e = self.ed
        if e:
            e.ansicht._befehl(lambda: _bearbeiten.aenderung_absatzformat_anwenden(e.kennung, {}, ersetzen=True))

    def wortExtras(self, k=None):
        """Wort-Extras: Absätze aufräumen (Markierung, sonst das ganze Dokument)."""
        if self.ed:
            self._popup(self.menue_wortExtrasKlappe())

    def menue_wortExtrasKlappe(self):
        """Das Menü „Wort-Extras“ wie in der Vorlage, mit dem Untermenü „Löschen“; jeder Eintrag ist ein Schritt für Rückgängig."""

        def fuellen(m, eintraege):
            """Menü mit den Wortextras füllen."""
            for e in eintraege:
                if e.trenner:
                    m.trenner()
                elif e.unter:
                    fuellen(m.untermenue(e.text, symbole.symbolbild(e.symbol, 16)), e.unter)
                else:
                    m.eintrag(e.text, lambda t=e.text, b=e.befehl: self.ed and self._wort_extra(t, b), symbol=symbole.symbolbild(e.symbol, 16))
        m = MenueListe()
        fuellen(m, WX.wortextras_menue())
        return m

    def _wort_extra(self, text, befehl):
        """Wortextra ausführen und das Ergebnis melden."""
        n = WX.wortextra_ausfuehren(self.ed.kennung, befehl)
        self.w.statusBar().showMessage(f"{text}: {n} Stelle(n) geändert." if n else f"{text}: nichts zu ändern.", 5000)

    def exportierenRtf(self, k=None):
        """Bedienaktion »exportieren Rtf«."""
        self.w.export_as(".rtf")
