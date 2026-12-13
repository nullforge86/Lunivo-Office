"""TextVorlagenBefehle: fachlich abgegrenzte Bandbefehle."""
from __future__ import annotations
from PySide6.QtCore import QSize, Qt  # noqa: F401
from PySide6.QtGui import QColor, QFont  # noqa: F401
from PySide6.QtWidgets import QMenu, QMessageBox  # noqa: F401
from vcl.oberflaeche.rendering.formen.flaechen import Linie  # noqa: F401
from vcl.oberflaeche.widgets.menues.auswahl import FarbPalette
from vcl.oberflaeche.widgets.menues.auswahl import RahmenMenue
from vcl.oberflaeche.widgets.menues.auswahl import RasterAuswahl  # noqa: F401
from writer.formatierungswerkzeuge.formatvorlagen import (namen, anlegen, ist_eigen, loeschen, aendern, als_json, als_json_neu, definition, eigene_angaben,
                                                          formatvorlage_aus_auswahl)
from vcl.oberflaeche.widgets.seitenleisten.vorlagen import FormatvorlageDialog
from vcl.oberflaeche.widgets.bausteine.zustaende import ausfuehren
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t


class TextVorlagenBefehle:
    """Teilbereich der Textbefehle; wird von TextBefehle zusammengesetzt."""

    def _stile_fertig(self) -> None:
        """Nach jeder Änderung an den Vorlagen: Galerie neu füllen, Tastenkombinationen der Vorlagen in allen Dokumenten neu setzen."""
        getattr(self.w.band, "stile_aktualisieren", lambda: None)()
        for t in self.w._doc_tabs():
            t.editor.stil_tasten()

    def _taste_belegt(self, taste: str, eigene: str | None = None) -> str | None:
        """Name dessen, was die Tastenkombination schon hat (Befehl im Fenster oder andere Vorlage), sonst None."""
        from PySide6.QtGui import QAction, QKeySequence
        seq = QKeySequence(taste)
        for a in self.w.findChildren(QAction):
            if any(s == seq for s in a.shortcuts()):
                return a.text().replace("&", "").replace(" …", "").strip() or taste
        for n in namen():
            if n != eigene and definition(n).get("taste") == taste:
                return f"Formatvorlage „{n}“"
        return None

    def neueFormatvorlage(self, k=None):
        """Fenster „Neue Formatvorlage“ (Baukasten); die Werte kommen vom Absatz an der Schreibmarke."""
        d = FormatvorlageDialog(self.w, start=(self.ed.stil_aus_auswahl() if self.ed else None), belegt=self._taste_belegt,
                                standard_tab_mm=self.ed.standard_tab_mm() if self.ed else None)
        if not ausfuehren(d):
            return
        erg = d.ergebnis()
        std = erg.pop("tab_standard", None)
        if self.ed and std:
            self.ed.standard_tab_mm_setzen(std)
        merken = erg.pop("zur_vorlage", True)                 # „Zur Vorlage hinzufügen“: auch für künftige Dokumente speichern
        grund = anlegen(erg.pop("name"), basis=erg.pop("basis"), folge=erg.pop("folge"), **erg)
        if grund:
            QMessageBox.warning(self.w, "Neue Formatvorlage", grund)
            return
        if merken:
            self.w.settings.set("stile/eigene", als_json_neu())
        self._stile_fertig()

    def formatvorlageAendern(self, name: str):
        """Rechtsklick auf eine Vorlage in der Galerie ▸ Ändern …: dasselbe Fenster, der Name steht fest."""
        d = FormatvorlageDialog(self.w, aendern=name, belegt=self._taste_belegt, standard_tab_mm=self.ed.standard_tab_mm() if self.ed else None)
        if not ausfuehren(d):
            return
        erg = d.ergebnis()
        std = erg.pop("tab_standard", None)
        if self.ed and std:
            self.ed.standard_tab_mm_setzen(std)
        erg.pop("zur_vorlage", None)
        erg.pop("name"); basis, folge = erg.pop("basis"), erg.pop("folge")
        if ist_eigen(name):
            loeschen(name)
            anlegen(name, basis=basis, folge=folge, **erg)
        else:
            aendern(name, **erg)
        self.w.settings.set("stile/aenderungen", als_json())
        self.w.settings.set("stile/eigene", als_json_neu())
        for t in self.w._doc_tabs():
            t.editor.stil_neu_anwenden(name)
        self._stile_fertig()

    def formatvorlageAusAuswahl(self, name: str):
        """Die Vorlage ``name`` übernimmt die Formatierung des Absatzes an der Schreibmarke; alle Absätze mit ihr ziehen nach."""
        if not self.ed:
            return
        werte = dict(formatvorlage_aus_auswahl(self.ed.kennung))
        werte.pop("basis", None)
        if ist_eigen(name):
            alt = eigene_angaben(name)
            basis, folge = alt.pop("basis", ""), alt.pop("folge", "")
            alt.pop("name", None)
            loeschen(name)
            anlegen(name, basis=basis, folge=folge, **{**alt, **werte})
        else:
            aendern(name, **werte)
        self.w.settings.set("stile/aenderungen", als_json())
        self.w.settings.set("stile/eigene", als_json_neu())
        for t in self.w._doc_tabs():
            t.editor.stil_neu_anwenden(name)
        self._stile_fertig()

    def formatvorlageLoeschen(self, name: str):
        """Eigene Formatvorlage nach Rückfrage löschen; bei einer eingebauten sagt ein Hinweis, warum das nicht geht."""
        if not name:
            return
        if not ist_eigen(name):
            QMessageBox.information(self.w, _t("stile.formatvorlage_loeschen"), _t("stile.eingebaut_nicht_loeschbar_0").format(name))
            return
        if QMessageBox.question(self.w, "Formatvorlage löschen", f"„{name}“ löschen? Absätze behalten ihr Aussehen, gelten aber wieder als „Standard“.") != QMessageBox.Yes:
            return
        for t in self.w._doc_tabs():
            t.editor.stil_entfernen(name)
        loeschen(name)
        self.w.settings.set("stile/eigene", als_json_neu())
        self._stile_fertig()


    vorlageNeu = neueFormatvorlage                                  # Menüleiste ▸ Start ▸ Stile ▸ Neue Formatvorlage …
