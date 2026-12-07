"""Baustein dialog: aus ``vcl.oberflaeche.widgets.dialoge.einfuegen.einfuegen_dialoge`` herausgelöst."""
from __future__ import annotations
from vcl.oberflaeche.widgets.bausteine.zustaende import spalte as _spalte
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QFont, QPixmap
from PySide6.QtWidgets import QDialog, QLabel, QListWidget, QListWidgetItem, QMessageBox
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_stil
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, abschnittstitel
from writer.anbindung import hinzufuegen, entfernen, standard_aus_bausteine, laden, einfuegen
from vcl.oberflaeche.widgets.bausteine.abstaende import SCHRIFT_EINFUEGEN_VORSCHAU_PT, SCHRIFT_GRUPPENKOPF_FAKTOR
from vcl.oberflaeche.widgets.bausteine.schrift import SERIF
from vcl.oberflaeche.widgets.bausteine.interaktion import zeilenfeld
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_FENSTER_EINFUEGEN_GROSS, HOEHE_BEREICH_MITTEL, HOEHE_LISTE_HOCH, RAND_ZEILE
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste


class BausteinDialog(PanelFaehig, QDialog):
    """Textbausteine: links die Liste (mitgelieferte und eigene), rechts die Vorschau; Name und Kürzel oben. „Aus Markierung …“ merkt den markierten Text
    samt Formatierung, „Einfügen“ setzt den Baustein an die Schreibmarke. Das Kürzel plus F3 setzt ihn direkt ein."""

    def __init__(self, parent, ed):
        """Baut BausteinDialog auf."""
        super().__init__(parent)
        from PySide6.QtWidgets import QLineEdit, QTextBrowser
        self.ed = ed
        self.setWindowTitle("Textbausteine")
        self.resize(*GROESSE_FENSTER_EINFUEGEN_GROSS)
        v = _spalte("standard", self)
        felder = FormularGitter(); v.addLayout(felder)
        self.name = zeilenfeld("frei"); self.kuerzel = zeilenfeld("frei")
        felder.zeile("Name:", self.name)
        felder.zeile("Kürzel:", self.kuerzel)
        v.addWidget(abschnittstitel("Bausteine"))
        self.liste = QListWidget(); self.liste.itemDoubleClicked.connect(lambda _: self._einfuegen())
        self.liste.currentItemChanged.connect(lambda *_: self._zeigen())
        self.liste.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff); self.liste.setWordWrap(True)
        self.liste.setTextElideMode(Qt.ElideNone); self.liste.setVerticalScrollMode(QListWidget.ScrollPerPixel)
        self.liste.setMinimumHeight(HOEHE_LISTE_HOCH)
        v.addWidget(self.liste, 3)
        v.addWidget(abschnittstitel("Vorschau"))
        self.vorschau = QTextBrowser(); self.vorschau.setFont(QFont(SERIF, SCHRIFT_EINFUEGEN_VORSCHAU_PT))
        self.vorschau.document().setDocumentMargin(12); self.vorschau.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.vorschau.setMinimumHeight(HOEHE_BEREICH_MITTEL)
        v.addWidget(self.vorschau, 4)
        h = QLabel("Eigene kommen aus dem Markierten, die übrigen sind mitgeliefert. «So gesetzte Stellen» sind Lücken: Tab springt von einer zur nächsten, Tippen ersetzt sie.")
        h.setWordWrap(True); hinweis_stil(h, klein=True); h.setContentsMargins(*RAND_ZEILE)
        v.addWidget(h)
        self.aus_markierung = knopf("standard", "Aus Markierung …", aktion=self._neu)
        self.loeschen = knopf("standard", "Löschen", aktion=self._weg)
        self.einfuegen_knopf = fussleiste(self, v, self.aus_markierung, self.loeschen, nur_ok=True, ok_text="Einfügen", bei_ok=self._einfuegen)
        self._fuellen()

    def _fuellen(self, wahl: str | None = None) -> None:
        """Liste der Textbausteine füllen."""
        self.liste.clear()
        gruppen = (("Standard", standard_aus_bausteine()), ("Eigene", laden()))
        for titel, eintraege in gruppen:
            if not eintraege:
                continue
            kopf = QListWidgetItem(titel.upper()); kopf.setFlags(Qt.NoItemFlags)
            f = kopf.font(); f.setPointSizeF(f.pointSizeF() * SCHRIFT_GRUPPENKOPF_FAKTOR); kopf.setFont(f); self.liste.addItem(kopf)
            for b in eintraege:
                it = QListWidgetItem(b.name); it.setData(Qt.UserRole, b); self.liste.addItem(it)
                if wahl and b.name == wahl:
                    self.liste.setCurrentItem(it)
        if self.liste.currentItem() is None:
            for i in range(self.liste.count()):
                if self.liste.item(i).data(Qt.UserRole):
                    self.liste.setCurrentRow(i); break
        self._zeigen()

    def _aktuell(self):
        """Gewählter Baustein."""
        it = self.liste.currentItem()
        return it.data(Qt.UserRole) if it else None

    def _zeigen(self) -> None:
        """Vorschau des Bausteins."""
        b = self._aktuell()
        self.einfuegen_knopf.setEnabled(b is not None)
        self.loeschen.setEnabled(bool(b) and not b.standard)
        if b is None:
            self.vorschau.clear()
            return
        self.name.setText(b.name); self.kuerzel.setText(b.kuerzel)
        self.vorschau.setPlainText(b.text)

    def _neu(self) -> None:
        """Vorschaubild neu skalieren."""
        if self._bild is None:
            return
        pm = QPixmap.fromImage(self._bild)
        b = min(460, max(40, self.width() - 8))
        if pm.width() > b:
            pm = pm.scaledToWidth(b, Qt.SmoothTransformation)
        self.setPixmap(pm)

    def resizeEvent(self, ev) -> None:
        """Passt den Inhalt an die neue Größe an."""
        super().resizeEvent(ev)
        self._neu()


class BausteinDialog(PanelFaehig, QDialog):
    """Textbausteine: links die Liste (mitgelieferte und eigene), rechts die Vorschau; Name und Kürzel oben. „Aus Markierung …“ merkt den markierten Text
    samt Formatierung, „Einfügen“ setzt den Baustein an die Schreibmarke. Das Kürzel plus F3 setzt ihn direkt ein."""

    def __init__(self, parent, ed):
        """Baut den Dialog für Textbausteine auf."""
        super().__init__(parent)
        from PySide6.QtWidgets import QLineEdit, QTextBrowser
        self.ed = ed
        self.setWindowTitle("Textbausteine")
        self.resize(*GROESSE_FENSTER_EINFUEGEN_GROSS)
        v = _spalte("standard", self)
        felder = FormularGitter(); v.addLayout(felder)
        self.name = zeilenfeld("frei"); self.kuerzel = zeilenfeld("frei")
        felder.zeile("Name:", self.name)
        felder.zeile("Kürzel:", self.kuerzel)
        v.addWidget(abschnittstitel("Bausteine"))
        self.liste = QListWidget(); self.liste.itemDoubleClicked.connect(lambda _: self._einfuegen())
        self.liste.currentItemChanged.connect(lambda *_: self._zeigen())
        self.liste.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff); self.liste.setWordWrap(True)
        self.liste.setTextElideMode(Qt.ElideNone); self.liste.setVerticalScrollMode(QListWidget.ScrollPerPixel)
        self.liste.setMinimumHeight(HOEHE_LISTE_HOCH)
        v.addWidget(self.liste, 3)
        v.addWidget(abschnittstitel("Vorschau"))
        self.vorschau = QTextBrowser(); self.vorschau.setFont(QFont(SERIF, SCHRIFT_EINFUEGEN_VORSCHAU_PT))
        self.vorschau.document().setDocumentMargin(12); self.vorschau.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.vorschau.setMinimumHeight(HOEHE_BEREICH_MITTEL)
        v.addWidget(self.vorschau, 4)
        h = QLabel("Eigene kommen aus dem Markierten, die übrigen sind mitgeliefert. «So gesetzte Stellen» sind Lücken: Tab springt von einer zur nächsten, Tippen ersetzt sie.")
        h.setWordWrap(True); hinweis_stil(h, klein=True); h.setContentsMargins(*RAND_ZEILE)
        v.addWidget(h)
        self.aus_markierung = knopf("standard", "Aus Markierung …", aktion=self._neu)
        self.loeschen = knopf("standard", "Löschen", aktion=self._weg)
        self.einfuegen_knopf = fussleiste(self, v, self.aus_markierung, self.loeschen, nur_ok=True, ok_text="Einfügen", bei_ok=self._einfuegen)
        self._fuellen()

    def _fuellen(self, wahl: str | None = None) -> None:
        """Liste der Textbausteine füllen."""
        self.liste.clear()
        gruppen = (("Standard", standard_aus_bausteine()), ("Eigene", laden()))
        for titel, eintraege in gruppen:
            if not eintraege:
                continue
            kopf = QListWidgetItem(titel.upper()); kopf.setFlags(Qt.NoItemFlags)
            f = kopf.font(); f.setPointSizeF(f.pointSizeF() * SCHRIFT_GRUPPENKOPF_FAKTOR); kopf.setFont(f); self.liste.addItem(kopf)
            for b in eintraege:
                it = QListWidgetItem(b.name); it.setData(Qt.UserRole, b); self.liste.addItem(it)
                if wahl and b.name == wahl:
                    self.liste.setCurrentItem(it)
        if self.liste.currentItem() is None:
            for i in range(self.liste.count()):
                if self.liste.item(i).data(Qt.UserRole):
                    self.liste.setCurrentRow(i); break
        self._zeigen()

    def _aktuell(self):
        """Gewählter Baustein."""
        it = self.liste.currentItem()
        return it.data(Qt.UserRole) if it else None

    def _zeigen(self) -> None:
        """Vorschau des Bausteins."""
        b = self._aktuell()
        self.einfuegen_knopf.setEnabled(b is not None)
        self.loeschen.setEnabled(bool(b) and not b.standard)
        if b is None:
            self.vorschau.clear()
            return
        self.name.setText(b.name); self.kuerzel.setText(b.kuerzel)
        if b.absaetze:
            self._vorschau_fuellen(b.absaetze)
        else:
            self.vorschau.setPlainText(b.text)

    def _vorschau_fuellen(self, absaetze) -> None:
        """Die Vorschau (ein eigenes Anzeigefeld) mit den Absätzen eines mitgelieferten Bausteins füllen (``Baustein.absaetze``)."""
        from PySide6.QtGui import QColor, QFont, QTextBlockFormat, QTextCharFormat, QTextCursor
        self.vorschau.clear()
        c = QTextCursor(self.vorschau.document())
        for i, a in enumerate(absaetze):
            bf = QTextBlockFormat()
            bf.setAlignment({"mitte": Qt.AlignHCenter, "rechts": Qt.AlignRight, "block": Qt.AlignJustify}.get(a.ausr, Qt.AlignLeft))
            c.insertBlock(bf) if i else c.setBlockFormat(bf)
            for r in a.laeufe:
                cf = QTextCharFormat()
                cf.setFontWeight(QFont.Bold if r.fett else QFont.Normal)
                cf.setFontItalic(r.kursiv); cf.setFontUnderline(r.unter); cf.setFontStrikeOut(r.durch)
                if r.farbe:
                    cf.setForeground(QColor(r.farbe))
                if r.marker:
                    cf.setBackground(QColor(r.marker))
                if r.pt:
                    cf.setFontPointSize(r.pt)
                if r.schrift:
                    cf.setFontFamilies([r.schrift])
                c.insertText(r.t, cf)

    def _neu(self) -> None:
        """Auswahl als neuen Textbaustein speichern."""
        from PySide6.QtWidgets import QInputDialog
        if not self.ed.hat_auswahl():
            QMessageBox.information(self, "Textbaustein", "Bitte zuerst den Text markieren, der gemerkt werden soll.")
            return
        n = self.name.text().strip()
        if not n:
            n, ok = QInputDialog.getText(self, "Textbaustein", "Name des Bausteins:")
            if not ok or not n.strip():
                return
            n = n.strip()
        if any(b.name == n for b in standard_aus_bausteine()):
            QMessageBox.information(self, "Textbaustein", "Dieser Name gehört zu einem mitgelieferten Baustein. Bitte einen anderen wählen.")
            return
        hinzufuegen(self.ed.kennung, n, self.kuerzel.text())
        self._fuellen(n)

    def _weg(self) -> None:
        """Eigenen Baustein löschen."""
        b = self._aktuell()
        if b and not b.standard:
            entfernen(b.name); self._fuellen()

    def _einfuegen(self) -> None:
        """Baustein einfügen."""
        b = self._aktuell()
        if b:
            self.ed.ansicht._befehl(lambda: einfuegen(self.ed.kennung, b)); self.accept()
