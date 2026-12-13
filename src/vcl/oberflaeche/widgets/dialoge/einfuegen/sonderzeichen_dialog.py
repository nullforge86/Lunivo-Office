"""Fenster „Symbol“ nach der WPS-Vorlage: Reiter „Symbole“ (Schriftart, Subset, Zeichenraster, zuletzt verwendet, Zeichencode und „Von“),
„Sonderzeichen“ und „Benutzerdefinierte Symbole“. Texte in ``texte.json`` (``symbol.…``), Subsets, „Von“ und Sonderzeichen in ``symbol.json``."""
from __future__ import annotations
from bisect import bisect_left
from vcl.oberflaeche.widgets.bausteine.interaktion import zeilenfeld
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from writer.anbindung import familien
from vcl.oberflaeche.widgets.bausteine.zustaende import spalte as _spalte
from typing import Callable
from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QFont, QFontMetrics, QKeySequence
from PySide6.QtWidgets import QAbstractItemView, QApplication, QDialog, QHeaderView, QLabel, QMessageBox, QScrollArea, QSizePolicy, QTreeWidget, QTreeWidgetItem, QWidget
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste, Knopfzeile
from vcl.oberflaeche.widgets.bausteine.felder import AngepassteReiter
from vcl.oberflaeche.widgets.bausteine.schrift import text_label
from writer.anbindung import sonderzeichen_liste, unicode_bloecke
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import FlussLayout
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, abschnittstitel
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
from vcl.oberflaeche.widgets.bausteine.abstaende import SCHRIFT_SONDERZEICHEN_PX, SONDERZEICHEN_KOPF_ZEILEN, SONDERZEICHEN_SONDER_ZEILEN, SONDERZEICHEN_ZELLEN_REIHEN
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_NORMAL, GEWICHTE_SONDERZEICHEN_CODE, SONDERZEICHEN_BILDSPALTE, SONDERZEICHEN_SYMBOLSPALTE_ANTEIL, SONDERZEICHEN_SYMBOLSPALTE_MIN
from vcl.oberflaeche.widgets.bausteine.abstaende import BREITE_FELD_ZEICHENCODE, BREITE_ZEILENHINWEIS, GROESSE_FENSTER_SONDERZEICHEN, HOEHE_ZEILE_SONDER, ZUGABE_LISTE_KOPF, ZUGABE_LISTE_SONDER, ZUGABE_RAHMEN
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
from vcl.oberflaeche.widgets.bausteine.abstaende import DROPDOWN_ZEICHEN_MITTEL
from vcl.oberflaeche.widgets.dialoge.einfuegen.sonderzeichen_hilfen import SymbolDaten, ZELLE, _TastenFenster
from vcl.oberflaeche.widgets.dialoge.einfuegen.zeichenraster import Zeichenraster


def _beschriftung(stichwort: str, feld: QWidget) -> QLabel:
    """Beschriftung über einem Feld; ihr unterstrichener Buchstabe springt in das Feld."""
    beschriftung = text_label(_t(stichwort), umbruch=False); beschriftung.setBuddy(feld)
    return beschriftung


class SonderzeichenDialog(PanelFaehig, QDialog):
    """Dialog Sonderzeichen."""
    def __init__(self, parent, einfuegen: Callable[[str], None], daten: SymbolDaten | None = None, *, bei_tasten: Callable | None = None):
        """Baut SonderzeichenDialog auf."""
        super().__init__(parent)
        self.setWindowTitle(_t("symbol.titel"))
        self.resize(*GROESSE_FENSTER_SONDERZEICHEN)
        self.einfuegen = einfuegen
        self.daten = daten or SymbolDaten()
        self._bei_tasten = bei_tasten
        self._code: int | None = None
        self._sprung = False
        self._cache: dict[str, list[int]] = {}
        self._vorlage = lade("symbol")
        self._normal = _t("symbol.normaler_text")
        v = _spalte("standard", self)
        self.reiter = AngepassteReiter(); v.addWidget(self.reiter, 1)
        self.reiter.addTab(self._symbole(), _t("symbol.reiter.symbole"))
        self.reiter.addTab(self._sonderzeichen(), _t("symbol.reiter.sonderzeichen"))
        self._seite_benutzer = self._benutzer()
        self.reiter.addTab(self._seite_benutzer, _t("symbol.reiter.benutzer"))
        self.bei_benutzer = knopf("standard", _t("symbol.bei_benutzer"))
        self.bei_benutzer.clicked.connect(self._zu_benutzer)
        self.ok = fussleiste(self, v, self.bei_benutzer, bei_ok=self._einfuegen, ok_text=_t("symbol.einfuegen"), abbrechen_text=_t("symbol.abbrechen"))
        self.abbrechen = self.findChild(Knopfzeile).abbrechen
        self.reiter.currentChanged.connect(self._reiter)
        self._schrift_neu()
        self._benutzer_fuellen()
        self._reiter(0)

    # ---- Reiter „Symbole“
    def _symbole(self) -> QWidget:
        """Reiter Symbole: Schriftart und Subset, das Zeichenraster, die zuletzt verwendeten Symbole, Zeichencode und „Von“."""
        s = QWidget(); g = FormularGitter(s)
        self.schrift = Auswahlfeld(); self.schrift.addItem(self._normal)
        self.schrift.addItems(familien())
        self.schrift.zeichen(DROPDOWN_ZEICHEN_MITTEL)
        self.schrift.currentIndexChanged.connect(self._schrift_neu)
        g.zeile(_t("symbol.schriftart"), self.schrift)
        self.subset = Auswahlfeld()
        self.subset.zeichen(DROPDOWN_ZEICHEN_MITTEL)
        self.subset.currentIndexChanged.connect(self._subset_gewaehlt)
        g.zeile(_t("symbol.subset"), self.subset)
        self.raster = Zeichenraster()
        self.rollen = QScrollArea(); self.rollen.setWidgetResizable(True); self.rollen.setWidget(self.raster)
        self.rollen.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff); self.rollen.setFixedHeight(ZELLE * SONDERZEICHEN_ZELLEN_REIHEN + ZUGABE_RAHMEN)
        self.rollen.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Fixed); self.rollen.setMinimumWidth(0)
        self.raster.gewaehlt.connect(self._gewaehlt); self.raster.gewaehlt_doppelt.connect(lambda cp: (self._gewaehlt(cp), self._einfuegen()))
        g.breit(self.rollen)
        g.breit(abschnittstitel(_t("symbol.zuletzt")))
        self.zuletzt = Zeichenraster()
        self.zuletzt.setze([ord(z) for z in self.daten.zuletzt() if len(z) == 1], QApplication.font())
        self.zuletzt.gewaehlt.connect(self._gewaehlt); self.zuletzt.gewaehlt_doppelt.connect(lambda cp: (self._gewaehlt(cp), self._einfuegen()))
        g.breit(self.zuletzt)
        self.zeichencode = zeilenfeld("frei"); self.zeichencode.setMaximumWidth(BREITE_FELD_ZEICHENCODE)
        self.zeichencode.textEdited.connect(self._code_getippt)
        self.von = Auswahlfeld()
        for eintrag in self._vorlage.get("von", []):
            self.von.addItem(_t(eintrag["text"]), eintrag)
        self.von.currentIndexChanged.connect(self._schrift_neu)
        g.reihe((_beschriftung("symbol.zeichencode", self.zeichencode), self.zeichencode), (_beschriftung("symbol.von", self.von), self.von),
                gewichte=GEWICHTE_SONDERZEICHEN_CODE)
        return s

    def _basis(self) -> int:
        """Zahlenbasis des Zeichencodes laut „Von“."""
        return self.von.currentData()["basis"]

    def _bis(self) -> int:
        """Höchster Code, den „Von“ zeigt (ASCII: nur die Zeichen bis 255)."""
        return self.von.currentData()["bis"]

    def _frei(self, cp: int) -> bool:
        """Liegt der Code außerhalb der Bereiche, die das Raster nie zeigt (Steuerzeichen, Ersatzzeichen)?"""
        return not any(von <= cp <= bis for von, bis in self._vorlage["zeichen"]["ohne"])

    def _schrift_neu(self, *_) -> None:
        """Zeichen der gewählten Schrift anzeigen (bei ASCII nur die Zeichen bis 255) und die Subsets dazu füllen."""
        name = self.schrift.currentText()
        if name not in self._cache:
            f = QFont(QApplication.font()) if name == self._normal else QFont(name)
            f.setPixelSize(SCHRIFT_SONDERZEICHEN_PX)
            fm = QFontMetrics(f)
            bereich = self._vorlage["zeichen"]
            self._cache[name] = [cp for cp in range(bereich["von"], bereich["bis"] + 1) if self._frei(cp) and fm.inFontUcs4(cp)]
        f = QFont(QApplication.font()) if name == self._normal else QFont(name)
        for r in (self.raster, self.zuletzt):
            r._schrift = QFont(f); r._schrift.setPixelSize(SCHRIFT_SONDERZEICHEN_PX)
        zeichen = [cp for cp in self._cache[name] if cp <= self._bis()]
        self.raster.setze(zeichen, f)
        if (self._code is None or self._code > self._bis()) and zeichen:
            self._code = zeichen[0]
        self.raster.waehle(self._code)
        self._subsets_fuellen()
        self._code_zeigen()

    def _subsets_fuellen(self) -> None:
        """Feld „Subset“: nur die Unicode-Blöcke, zu denen das Raster Zeichen hat."""
        zeichen = self.raster.zeichen()
        self.subset.blockSignals(True)
        self.subset.clear()
        for kennung, von, bis in unicode_bloecke():                    # die Blöcke liegen im Kern (core.text.sonderzeichen)
            i = bisect_left(zeichen, von)
            if i < len(zeichen) and zeichen[i] <= bis:
                self.subset.addItem(_t(f"symbol.subset.{kennung}"), (von, bis))
        self.subset.blockSignals(False)
        self._subset_zeigen()

    def _subset_zeigen(self) -> None:
        """Im Feld „Subset“ den Block des gewählten Zeichens zeigen."""
        for i in range(self.subset.count()):
            von, bis = self.subset.itemData(i)
            if self._code is not None and von <= self._code <= bis:
                self.subset.blockSignals(True); self.subset.setCurrentIndex(i); self.subset.blockSignals(False)
                return

    def _subset_gewaehlt(self, i: int) -> None:
        """Zum ersten Zeichen des gewählten Subsets springen; es steht dann oben im Raster."""
        block = self.subset.itemData(i)
        zeichen = self.raster.zeichen()
        if block is None:
            return
        j = bisect_left(zeichen, block[0])
        if j < len(zeichen) and zeichen[j] <= block[1]:
            self._gewaehlt(zeichen[j])
            self.rollen.verticalScrollBar().setValue(self.raster.zelle_von(j).top())

    def _gewaehlt(self, cp: int) -> None:
        """Zeichen wählen."""
        self._code = cp
        self.raster.waehle(cp)
        self._code_zeigen()
        self._subset_zeigen()
        self._knoepfe()
        i = self.raster.zeichen().index(cp) if cp in self.raster.zeichen() else -1
        if i >= 0:
            r = self.raster.zelle_von(i)
            self.rollen.ensureVisible(r.center().x(), r.center().y(), 0, ZELLE)

    def _code_zeigen(self) -> None:
        """Zeichencode anzeigen."""
        self.zeichencode.setText("" if self._code is None else format(self._code, self.von.currentData()["format"]))

    def _code_getippt(self, text: str) -> None:
        """Zeichen zum eingegebenen Code wählen."""
        try:
            cp = int(text.strip(), self._basis())
        except ValueError:
            return
        if 0 < cp <= self._bis() and self._frei(cp):
            self._code = cp
            self.raster.waehle(cp)
            self._subset_zeigen()
            self._knoepfe()
            i = self.raster.zeichen().index(cp) if cp in self.raster.zeichen() else -1
            if i >= 0:
                r = self.raster.zelle_von(i)
                self.rollen.ensureVisible(r.center().x(), r.center().y(), 0, ZELLE)

    # ---- Reiter „Sonderzeichen“
    def _sonderzeichen(self) -> QWidget:
        """Reiter Sonderzeichen: Bild und Name je Zeile wie in der Vorlage (Leerraum-Zeichen ohne Bild, das geschützte Leerzeichen als „°“)."""
        s = QWidget(); g = FormularGitter(s)
        zeilen = []
        for kennung, zeichen, bild in sonderzeichen_liste():                     # die Liste liegt im Kern (core.text.sonderzeichen)
            name = _t(f"symbol.sonder.{kennung}")
            it = QTreeWidgetItem([bild, name]); it.setData(0, Qt.UserRole, zeichen)
            it.setTextAlignment(0, Qt.AlignCenter); it.setSizeHint(0, QSize(BREITE_ZEILENHINWEIS, HOEHE_ZEILE_SONDER)); it.setToolTip(it.columnCount() - 1, name)
            zeilen.append(it)
        self.sonder = QTreeWidget(); self.sonder.setColumnCount(max((it.columnCount() for it in zeilen), default=1))     # Bild und Name
        self.sonder.setHeaderHidden(True); self.sonder.setRootIsDecorated(False)
        self.sonder.setUniformRowHeights(True); self.sonder.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.sonder.setFixedHeight(SONDERZEICHEN_SONDER_ZEILEN * HOEHE_ZEILE_SONDER + ZUGABE_LISTE_SONDER); self.sonder.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Fixed)
        self.sonder.header().setSectionResizeMode(0, QHeaderView.Fixed); self.sonder.setColumnWidth(0, SONDERZEICHEN_BILDSPALTE)
        self.sonder.header().setStretchLastSection(True)
        self.sonder.addTopLevelItems(zeilen)
        self.sonder.setCurrentItem(self.sonder.topLevelItem(0))
        self.sonder.currentItemChanged.connect(lambda *_: self._knoepfe())
        self.sonder.itemDoubleClicked.connect(lambda *_: self._einfuegen())
        self.sonder_titel = _beschriftung("symbol.zeichen", self.sonder)
        g.breit(self.sonder_titel); g.breit(self.sonder)
        return s

    # ---- Reiter „Benutzerdefinierte Symbole“
    def _benutzer(self) -> QWidget:
        """Reiter der eigenen Zeichen: Liste mit Tastenkombinationen, darunter das Feld „Tastenkombinationen“ und die Listenknöpfe."""
        s = QWidget(); g = FormularGitter(s)
        self.liste = QTreeWidget(); self.liste.setRootIsDecorated(False); self.liste.setUniformRowHeights(True)
        self.liste.setHeaderLabels([_t("symbol.benutzer"), _t("symbol.tastenkombinationen")]); self.liste.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)   # zwei Spalten
        self.liste.setSelectionMode(QAbstractItemView.SingleSelection)
        self.liste.setFixedHeight(SONDERZEICHEN_KOPF_ZEILEN * HOEHE_ZEILE_SONDER + ZUGABE_LISTE_KOPF); self.liste.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Fixed)
        kopf = self.liste.header(); kopf.setStretchLastSection(True); kopf.setSectionResizeMode(0, QHeaderView.Fixed)
        kopf.setTextElideMode(Qt.ElideRight)
        self.liste.itemChanged.connect(self._haken); self.liste.currentItemChanged.connect(lambda *_: self._liste_knoepfe())
        g.breit(self.liste)
        self.taste = zeilenfeld("frei", _t("symbol.keine"), nur_lesen=True)
        self.taste_setzen = knopf("standard", _t("symbol.tasten_festlegen"), aktion=self._taste_festlegen)
        g.reihe((_beschriftung("symbol.tasten_feld", self.taste), self.taste)); g.breit(self.taste_setzen)
        self.runter, self.hoch = knopf("standard", _t("symbol.nach_unten")), knopf("standard", _t("symbol.nach_oben"))
        self.entfernen, self.zurueck = knopf("standard", _t("symbol.entfernen")), knopf("standard", _t("symbol.zuruecksetzen"))
        self.runter.clicked.connect(lambda: self._verschieben(1)); self.hoch.clicked.connect(lambda: self._verschieben(-1))
        self.entfernen.clicked.connect(self._entfernen); self.zurueck.clicked.connect(self._zuruecksetzen)
        for paar in ((self.runter, self.hoch), (self.entfernen, self.zurueck)):
            f = FlussLayout(ABSTAND_NORMAL)
            for k in paar:
                f.addWidget(k)
            g.breit(f)
        return s

    def _breiten(self) -> None:
        """Spaltenbreiten setzen."""
        self.liste.setColumnWidth(0, max(SONDERZEICHEN_SYMBOLSPALTE_MIN, int(self.liste.viewport().width() * SONDERZEICHEN_SYMBOLSPALTE_ANTEIL)))

    def resizeEvent(self, ev) -> None:
        """Passt den Inhalt an die neue Größe an."""
        super().resizeEvent(ev)
        self._breiten()

    def showEvent(self, ev) -> None:
        """Bereitet den Inhalt beim Anzeigen vor."""
        super().showEvent(ev)
        self._breiten()

    def _benutzer_fuellen(self, wahl: int | None = None) -> None:
        """Liste der eigenen Zeichen füllen."""
        tasten = self.daten.tasten()
        self.liste.blockSignals(True)
        self.liste.clear()
        for z, an in self.daten.benutzer():
            it = QTreeWidgetItem([z, tasten.get(z, "")])
            it.setFlags(it.flags() | Qt.ItemIsUserCheckable); it.setCheckState(0, Qt.Checked if an else Qt.Unchecked)
            it.setData(0, Qt.UserRole, z); it.setSizeHint(0, QSize(BREITE_ZEILENHINWEIS, HOEHE_ZEILE_SONDER))
            self.liste.addTopLevelItem(it)
        self.liste.blockSignals(False)
        n = self.liste.topLevelItemCount()
        if n:
            self.liste.setCurrentItem(self.liste.topLevelItem(min(n - 1, wahl if wahl is not None else 0)))
        self._liste_knoepfe()

    def _liste_aus_widget(self) -> list[tuple[str, bool]]:
        """Eigene Zeichen mit Häkchen auslesen."""
        return [(it.data(0, Qt.UserRole), it.checkState(0) == Qt.Checked)
                for it in (self.liste.topLevelItem(i) for i in range(self.liste.topLevelItemCount()))]

    def _liste_knoepfe(self) -> None:
        """Listenknöpfe freigeben."""
        i = self.liste.indexOfTopLevelItem(self.liste.currentItem()) if self.liste.currentItem() else -1
        n = self.liste.topLevelItemCount()
        self.hoch.setEnabled(i > 0); self.runter.setEnabled(0 <= i < n - 1)
        self.entfernen.setEnabled(i >= 0); self.taste_setzen.setEnabled(i >= 0)
        z = self.liste.currentItem().data(0, Qt.UserRole) if i >= 0 else None
        self.taste.setText(self.daten.tasten().get(z, "") or _t("symbol.keine"))
        self._knoepfe()

    def _haken(self, *_) -> None:
        """Häkchen speichern."""
        self.daten.setze_benutzer(self._liste_aus_widget())

    def _verschieben(self, schritt: int) -> None:
        """Zeichen in der Liste verschieben."""
        i = self.liste.indexOfTopLevelItem(self.liste.currentItem())
        liste = self._liste_aus_widget()
        j = i + schritt
        if i < 0 or not 0 <= j < len(liste):
            return
        liste[i], liste[j] = liste[j], liste[i]
        self.daten.setze_benutzer(liste)
        self._benutzer_fuellen(j)

    def _entfernen(self) -> None:
        """Zeichen entfernen."""
        i = self.liste.indexOfTopLevelItem(self.liste.currentItem())
        liste = self._liste_aus_widget()
        if i < 0:
            return
        z = liste.pop(i)[0]
        self.daten.setze_benutzer(liste)
        tasten = self.daten.tasten(); tasten.pop(z, None); self.daten.setze_tasten(tasten)
        self._benutzer_fuellen(i if i < len(liste) else len(liste) - 1)
        self._tasten_melden()

    def _zuruecksetzen(self) -> None:
        """Liste nach Rückfrage („Möchten Sie wirklich die Symbolleiste zurücksetzen?“) zurücksetzen."""
        frage = QMessageBox(QMessageBox.Warning, self.windowTitle(), _t("symbol.zuruecksetzen_frage"), QMessageBox.Ok | QMessageBox.Cancel, self)
        frage.button(QMessageBox.Ok).setText(_t("symbol.bestaetigen")); frage.button(QMessageBox.Cancel).setText(_t("symbol.abbrechen"))
        if frage.exec() != QMessageBox.Ok:
            return
        self.daten.zuruecksetzen()
        self._benutzer_fuellen()
        self._tasten_melden()

    def _taste_festlegen(self) -> None:
        """Tastenkombination für ein Zeichen festlegen."""
        it = self.liste.currentItem()
        if it is None:
            return
        z = it.data(0, Qt.UserRole)
        tasten = self.daten.tasten()

        def belegt(t: str):
            """Zeichen, das die Taste schon nutzt."""
            return next((f"„{a}“" for a, b in tasten.items() if a != z and QKeySequence(b) == QKeySequence(t)), None)
        d = _TastenFenster(self, tasten.get(z, ""), belegt=belegt)
        d.setWindowTitle(_t("symbol.tasten_titel").format(z))
        if d.exec():
            tasten[z] = d.taste()
            self.daten.setze_tasten(tasten)
            self._benutzer_fuellen(self.liste.indexOfTopLevelItem(it))
            self._tasten_melden()

    def _tasten_melden(self) -> None:
        """Geänderte Tasten melden."""
        if self._bei_tasten:
            self._bei_tasten()

    # ---- Knöpfe unten
    def zeichen_jetzt(self) -> str:
        """Das Zeichen, das „Einfügen“ gerade einfügt: je nach Reiter aus Raster, Sonderzeichen oder benutzerdefinierter Liste."""
        r = self.reiter.currentIndex()
        if r == 0:
            return chr(self._code) if self._code else ""
        it = self.sonder.currentItem() if r == 1 else self.liste.currentItem()
        return (it.data(0, Qt.UserRole) or "") if it is not None else ""

    def _reiter(self, i: int) -> None:
        """Knöpfe beim Reiterwechsel anpassen."""
        self.abbrechen.setText(_t("symbol.schliessen") if self.reiter.widget(i) is self._seite_benutzer else _t("symbol.abbrechen"))
        self._knoepfe()

    def _knoepfe(self) -> None:
        """Knöpfe freigeben."""
        self.bei_benutzer.setEnabled(self.reiter.currentWidget() is not self._seite_benutzer and bool(self.zeichen_jetzt()))
        self.ok.setEnabled(bool(self.zeichen_jetzt()))

    def _einfuegen(self) -> None:
        """Zeichen einfügen."""
        z = self.zeichen_jetzt()
        if not z:
            return
        self.einfuegen(z)
        self.daten.merken(z)
        self.zuletzt.setze([ord(c) for c in self.daten.zuletzt() if len(c) == 1])

    def _zu_benutzer(self) -> None:
        """Zeichen zu den eigenen hinzufügen."""
        z = self.zeichen_jetzt()
        liste = self.daten.benutzer()
        if z and z not in [a for a, _ in liste]:
            self.daten.setze_benutzer(liste + [(z, True)])
            self._benutzer_fuellen(self.liste.currentIndex().row() if self.liste.currentItem() else None)
