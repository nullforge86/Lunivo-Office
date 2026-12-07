"""Suchen und Ersetzen: das Menü „Format“ und „Sonderformat“ mit den Fenstern für Schrift, Absatz, Tabstopps, Formatvorlage und Hervorhebung."""
from __future__ import annotations

from vcl.oberflaeche.widgets.dialoge.formatierung import ABSATZ, AbsatzDialog, SchriftartDialog, TEXTFORMAT_ZEICHEN as ZEICHEN, zu_zeichen
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.suchen_werte import ABSATZ_NAMEN, _absatz_format, _gleich
from PySide6.QtWidgets import QDialog, QLabel, QListWidget
from PySide6.QtCore import Qt
from writer.werkzeugleisten.reiter import STILE_KATALOG
from vcl.oberflaeche.widgets.dialoge.dokument import TabstoppDialog
from vcl.oberflaeche.widgets.bausteine.zustaende import spalte as _spalte
from writer.anbindung import spezial_ersetzen, spezial
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from writer.formatierungswerkzeuge.formatvorlagen import namen


class FormatvorlageWahl(QDialog):
    """Eine Formatvorlage aus der Liste wählen (für „Format ▸ Formatvorlage …“ beim Suchen und Ersetzen)."""

    def __init__(self, parent=None, aktuell: str = ""):
        """Baut FormatvorlageWahl auf."""
        super().__init__(parent)
        self.setWindowTitle("Formatvorlage suchen")
        v = _spalte("standard", self)
        v.addWidget(QLabel("Formatvorlage:"))
        self.liste = QListWidget()
        for n in STILE_KATALOG + [n for n in namen() if n not in STILE_KATALOG]:
            self.liste.addItem(n)
        treffer = self.liste.findItems(aktuell or "Standard", Qt.MatchExactly)
        self.liste.setCurrentItem(treffer[0] if treffer else self.liste.item(0))
        self.liste.itemDoubleClicked.connect(lambda _i: self.accept())
        v.addWidget(self.liste, 1)
        fussleiste(self, v)

    def name(self) -> str:
        """Gewählte Formatvorlage."""
        return self.liste.currentItem().text() if self.liste.currentItem() else ""


class SuchenFormat:
    # ---- Format und Spezial ---------------------------------------------------------------------------------------------------------
    """Formatangaben und Sonderzeichen beim Suchen."""
    def _format_menue_fuellen(self) -> None:
        """Menü „Format“ füllen."""
        m = self.format_menue; m.clear()
        m.eintrag("Schriftart …", self._format_schrift)
        m.eintrag("Absatz …", self._format_absatz)
        m.eintrag("Tabstopps …", self._format_tabs)
        m.eintrag("Formatvorlage …", self._format_stil)
        m.eintrag("Hervorheben", self._format_hervor)
        m.trenner()
        m.eintrag("Formatierung löschen", self._format_loeschen, aktiv=bool(self.formate[self._fokus]))

    def _spezial_menue_fuellen(self) -> None:
        """Menü der Sonderzeichen füllen."""
        m = self.spezial_menue; m.clear()
        liste = spezial_ersetzen() if self._fokus == "ersetzen" else spezial()
        for name, code in liste:
            m.eintrag(name, lambda c=code: self._spezial(c))

    def _spezial(self, code: str) -> None:
        """Sonderzeichen in das Feld einfügen."""
        feld = self.ersatzfeld if self._fokus == "ersetzen" else self.suchfeld
        feld.insert(code); feld.setFocus()

    def _format_schrift(self) -> None:
        """Schriftformat festlegen."""
        d = SchriftartDialog(self)
        vorher = d.werte()
        if not self.unterfenster(d):
            return
        nachher = d.werte()
        schluessel = set(ZEICHEN)
        neu = {k: v for k, v in nachher.items() if k in schluessel and not _gleich(v, vorher.get(k))}
        f = self.formate[self._fokus]
        f["zeichen"] = {**f.get("zeichen", {}), **neu}
        if self._fokus == "ersetzen":                       # nur die geänderten Eigenschaften kommen auf den Ersatztext
            alt, ganz = zu_zeichen({**ZEICHEN, **vorher}), zu_zeichen({**ZEICHEN, **nachher})
            cf = dict(f["zeichen_format"]) if f.get("zeichen_format") is not None else {}
            cf.update({k: v for k, v in ganz.items() if alt.get(k) != v})
            f["zeichen_format"] = cf
        self._geaendert()

    def _format_absatz(self) -> None:
        """Absatzformat festlegen."""
        d = AbsatzDialog(self, dict(ABSATZ))
        vorher = d.werte()
        if not self.unterfenster(d):
            return
        nachher = d.werte()
        neu = {k: v for k, v in nachher.items() if k in ABSATZ_NAMEN and not _gleich(v, vorher.get(k))}
        f = self.formate[self._fokus]
        f["absatz"] = {**f.get("absatz", {}), **neu}
        if self._fokus == "ersetzen":
            f["absatz_format"] = _absatz_format(f["absatz"])
        self._geaendert()

    def _format_tabs(self) -> None:
        """Tabstopps festlegen."""
        d = TabstoppDialog(self, [])
        if self.unterfenster(d) and d.stopps():
            self.formate[self._fokus]["tabs"] = [m for m, _a, _f in d.stopps()]
            self._geaendert()

    def _format_stil(self) -> None:
        """Formatvorlage festlegen."""
        d = FormatvorlageWahl(self, self.formate[self._fokus].get("stil", ""))
        if self.unterfenster(d) and d.name():
            self.formate[self._fokus]["stil"] = d.name()
            self._geaendert()

    def _format_hervor(self) -> None:
        """Wie in der Vorlage: erster Klick „Hervorgehoben“, zweiter „Nicht hervorgehoben“, dritter ohne Bedingung."""
        f = self.formate[self._fokus]
        f["hervor"] = {None: True, True: False, False: None}[f.get("hervor")]
        if f["hervor"] is None:
            f.pop("hervor")
        self._geaendert()

    def _format_loeschen(self) -> None:
        """Formatangaben löschen."""
        self.formate[self._fokus] = {}
        self._geaendert()
