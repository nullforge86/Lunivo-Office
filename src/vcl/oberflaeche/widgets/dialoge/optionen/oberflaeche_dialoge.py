"""Dialoge zum Anpassen der Oberfläche."""
from __future__ import annotations
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.interaktion import option_option as option
from vcl.oberflaeche.widgets.bausteine.zustaende import spalte as _spalte
import json
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QDialog, QListWidget, QListWidgetItem, QWidget
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from writer.hauptfenster import reiterplan as plan
from vcl.oberflaeche.widgets.bausteine.abstaende import HOEHE_LISTE_KNOEPFE, HOEHE_LISTE_REITER, ICON_GROSS
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.zustaende import FlussLayout
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, UmbruchSchalter
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
from vcl.oberflaeche.widgets.dialoge.optionen_seiten import erklaer_satz, lade_json, IMMER
from vcl.oberflaeche.widgets.ribbon.band import STANDARD_VERSTECKT


class RegisterAnpassenDialog(PanelFaehig, QDialog):
    """Reiter ein-/ausblenden und umordnen — wie „Menüband anpassen“."""

    def __init__(self, parent, settings, daten: dict):
        """Baut RegisterAnpassenDialog auf."""
        super().__init__(parent)
        self.settings = settings
        self.setWindowTitle("Register anpassen")
        v = _spalte("standard", self)
        inhalt = QWidget(); g = FormularGitter(inhalt)
        g.breit(erklaer_satz("Haken = Reiter wird gezeigt. Mit den Pfeilen ändern Sie die Reihenfolge."))
        self.liste = QListWidget(); self.liste.setMinimumHeight(HOEHE_LISTE_REITER); self.liste.setAccessibleName("Reiter")
        g.breit(self.liste)
        namen = [r["name"] for r in plan(daten) if not r.get("kontext")]
        cfg = lade_json(settings, "ui/register_plan", {})
        reihenfolge = [n for n in cfg.get("reihenfolge", []) if n in namen] + [n for n in namen if n not in cfg.get("reihenfolge", [])]
        versteckt = set(cfg["versteckt"] if "versteckt" in cfg else STANDARD_VERSTECKT)
        for n in reihenfolge:
            it = QListWidgetItem(n)
            it.setFlags(it.flags() | Qt.ItemIsUserCheckable)
            it.setCheckState(Qt.Unchecked if n in versteckt else Qt.Checked)
            if n in IMMER:
                it.setFlags(it.flags() & ~Qt.ItemIsUserCheckable)
            self.liste.addItem(it)
        z = FlussLayout(6)
        for text, d in (("▲ Nach oben", -1), ("▼ Nach unten", 1)):
            z.addWidget(knopf("standard", text, aktion=lambda d=d: self._schieben(d)))
        g.breit(z)
        v.addWidget(inhalt)
        fussleiste(self, v, bei_ok=self._speichern)

    def _schieben(self, d: int):
        """Reiter in der Reihenfolge verschieben."""
        i = self.liste.currentRow(); j = i + d
        if i < 0 or not 0 <= j < self.liste.count():
            return
        it = self.liste.takeItem(i)
        self.liste.insertItem(j, it)
        self.liste.setCurrentRow(j)

    def _speichern(self):
        """Reihenfolge und Sichtbarkeit speichern."""
        namen = [self.liste.item(i).text() for i in range(self.liste.count())]
        versteckt = [self.liste.item(i).text() for i in range(self.liste.count())
                     if self.liste.item(i).checkState() == Qt.Unchecked and self.liste.item(i).text() not in IMMER]
        self.settings.set("ui/register_plan", json.dumps({"reihenfolge": namen, "versteckt": versteckt}))
        self.accept()


class SchnellzugriffDialog(PanelFaehig, QDialog):
    """Welche Knöpfe in der Schnellzugriffsleiste neben dem ☰-Menü stehen."""

    def __init__(self, parent, settings, alle: list[tuple[str, str, str]], aktuell: list[str]):
        """Baut SchnellzugriffDialog auf."""
        super().__init__(parent)
        self.settings = settings
        self.setWindowTitle("Symbolleiste für den Schnellzugriff")
        v = _spalte("standard", self)
        v.addWidget(erklaer_satz("Haken = Knopf steht in der Schnellzugriffsleiste."))
        self.liste = QListWidget(); self.liste.setMinimumHeight(HOEHE_LISTE_KNOEPFE); self.liste.setAccessibleName("Knöpfe")
        v.addWidget(self.liste)
        for sym, name, aktion in alle:
            it = QListWidgetItem(symbole.symbolbild(sym, ICON_GROSS), name)
            it.setData(Qt.UserRole, aktion)
            it.setFlags(it.flags() | Qt.ItemIsUserCheckable)
            it.setCheckState(Qt.Checked if aktion in aktuell else Qt.Unchecked)
            self.liste.addItem(it)
        fussleiste(self, v, bei_ok=self._speichern)

    def _speichern(self):
        """Auswahl der Schnellzugriffe speichern."""
        gewaehlt = [self.liste.item(i).data(Qt.UserRole) for i in range(self.liste.count())
                    if self.liste.item(i).checkState() == Qt.Checked]
        self.settings.set("ui/schnellzugriff", json.dumps(gewaehlt))
        self.accept()


class OberflaecheDialog(PanelFaehig, QDialog):
    """Dialog zur Wahl der Oberflächenart."""
    def __init__(self, parent, settings):
        """Baut OberflaecheDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Benutzeroberfläche")
        v = _spalte("standard", self)
        inhalt = QWidget(); g = FormularGitter(inhalt)
        g.breit(erklaer_satz("Wie sollen die Befehle angeordnet sein?"))
        self.reg = option("standard", "Register (Menüband mit Reitern)")
        self.sym = option("standard", "Symbolleisten (zwei Zeilen mit Knöpfen)")
        (self.sym if settings.get("ui/oberflaeche", "register") == "symbolleisten" else self.reg).setChecked(True)
        wahl = FlussLayout(6); wahl.addWidget(self.reg); wahl.addWidget(self.sym)
        g.breit(wahl)
        self.menue = UmbruchSchalter("Menüleiste zusätzlich anzeigen")
        self.menue.setChecked(settings.get_bool("ui/menueleiste", False))
        g.breit(self.menue)
        v.addWidget(inhalt)
        fussleiste(self, v)

    def wahl(self) -> str:
        """Gewählte Oberfläche."""
        return "symbolleisten" if self.sym.isChecked() else "register"
