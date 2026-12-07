"""„Als Bild exportieren“: die Bildlayoutkarten und Einstellungen in der rechten Spalte des Datei-Menüs.

Oben zwei Karten — **Jede Seite** (eine Datei je Seite) und **Langes Bild** (alle Seiten untereinander) —, darunter Wasserzeichen,
Qualität, Format und Zielordner, rechts unten **Exportieren**. Die Bildchen auf den Karten zeichnet ``QPainter``; geschrieben wird
in ``vcl/oberflaeche/drucken/bild_export.py``.
"""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_MITTEL as _A_MITTEL

from vcl.oberflaeche.widgets.bausteine.farben import rolle as _rolle

from vcl.oberflaeche.widgets.bausteine.zustaende import raender, spalte as _spalte

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t

import os
from typing import Callable

from PySide6.QtCore import QPointF, QRectF, QSize, QStandardPaths, Qt, QUrl
from PySide6.QtGui import QColor, QDesktopServices, QPainter, QPainterPath, QPalette, QPen
from PySide6.QtWidgets import QAbstractButton, QButtonGroup, QComboBox, QLabel, QLineEdit, QLayout, QPushButton, QWidget

from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.bausteine.abstaende import RADIUS_ZEICHNUNG, STIFT_BETONT, STIFT_SYMBOL
from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_EXPORTKARTE, ICON_GROSS
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld

from vcl.oberflaeche.widgets.bausteine.interaktion import zeilenfeld
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.farben import BILDCHEN_AKZENT_DUNKEL, BILDCHEN_BLATT_DUNKEL   # Sinnbild „dunkles Blatt“: bewusst fest, unabhängig vom Thema
from vcl.oberflaeche.drucken import FORMATE, QUALITAET, BildWahl

from vcl.oberflaeche.widgets.bausteine.zustaende import FELDHOEHE, FormularGitter, abschnittstitel
from vcl.oberflaeche.widgets.bausteine.zustaende import FlussLayout
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.dialoge.dokument import ordner_waehlen


class _Karte(QAbstractButton):
    """Eine wählbare Karte mit Bildchen und Beschriftung; gewählt mit blauem Rand und Haken in der Ecke."""

    def __init__(self, text: str, lang: bool):
        """Baut _Karte auf."""
        super().__init__()
        self.setText(text)
        self.lang = lang
        self.setCheckable(True)
        self.setCursor(Qt.PointingHandCursor)
        self.setFixedSize(*GROESSE_EXPORTKARTE)
        self.setAccessibleName(text)

    def sizeHint(self) -> QSize:
        """Bevorzugte Größe."""
        return QSize(*GROESSE_EXPORTKARTE)

    def paintEvent(self, _e) -> None:
        """Zeichnet das Widget."""
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        pal = self.palette()
        dunkel = pal.color(QPalette.Window).lightness() < 128
        grund = pal.color(QPalette.Base).darker(104 if not dunkel else 90)
        akzent = QColor(Farbe.AKZENT_DUNKEL if dunkel else Farbe.AKZENT)
        rahmen = akzent if self.isChecked() else pal.color(QPalette.Mid).lighter(125)
        r = QRectF(self.rect()).adjusted(1, 1, -1, -1)
        p.fillRect(r, grund)
        p.setPen(QPen(rahmen, STIFT_BETONT if self.isChecked() else 1))
        p.drawRect(r)
        p.save(); p.translate((self.width() - 130) / 2, 0); p.scale(0.5, 0.5)       # das Bildchen ist für 260 × 200 gezeichnet
        self._bildchen(p, dunkel)
        p.restore()
        p.setPen(pal.color(QPalette.Text) if self.isChecked() else pal.color(QPalette.PlaceholderText))
        p.drawText(QRectF(0, r.bottom() - 34, r.width(), 24), Qt.AlignCenter, self.text())
        if self.isChecked():                                           # Haken in der Ecke rechts unten
            ecke = QPainterPath()
            ecke.moveTo(r.right(), r.bottom() - 36); ecke.lineTo(r.right(), r.bottom()); ecke.lineTo(r.right() - 36, r.bottom())
            ecke.closeSubpath()
            p.fillPath(ecke, akzent)
            p.setPen(QPen(QColor(Farbe.WEISS), STIFT_BETONT, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
            p.drawPolyline([QPointF(r.right() - 17, r.bottom() - 9), QPointF(r.right() - 12, r.bottom() - 5),
                            QPointF(r.right() - 5, r.bottom() - 13)])

    def _bildchen(self, p: QPainter, dunkel: bool) -> None:
        """Sinnbild der Karte zeichnen."""
        blatt = QColor(Farbe.WEISS) if not dunkel else QColor(BILDCHEN_BLATT_DUNKEL)
        linie = QColor(Farbe.GRAU_HELL)
        block = QColor(Farbe.AKZENT).lighter(170) if not dunkel else QColor(Farbe.AKZENT_DUNKEL).darker(130)
        p.setPen(QPen(QColor(Farbe.GRAU_HELL), 1))

        def seite(x: float, y: float, b: float, h: float, zeilen: int) -> None:
            """Eine Seite zeichnen."""
            p.setBrush(blatt)
            p.drawRoundedRect(QRectF(x, y, b, h), RADIUS_ZEICHNUNG, RADIUS_ZEICHNUNG)
            p.fillRect(QRectF(x + 7, y + 8, b * 0.18, b * 0.16), block)
            p.save(); p.setPen(QPen(linie, STIFT_SYMBOL))
            p.drawLine(QPointF(x + 7 + b * 0.26, y + 12), QPointF(x + b - 8, y + 12))
            for k in range(zeilen):
                yy = y + 22 + k * ((h - 30) / max(1, zeilen))
                p.drawLine(QPointF(x + 7, yy), QPointF(x + b - 8, yy))
            p.restore()

        if not self.lang:
            for i, (x, y) in enumerate(((80, 28), (134, 28), (80, 92), (134, 92))):
                seite(x, y, 46, 56, 3)
        else:
            x, y, b, h = 88, 24, 82, 128
            p.setBrush(blatt)
            p.drawRoundedRect(QRectF(x, y, b, h), RADIUS_ZEICHNUNG, RADIUS_ZEICHNUNG)
            p.fillRect(QRectF(x + 10, y + 10, 20, 18), block)
            p.save(); p.setPen(QPen(linie, STIFT_SYMBOL))
            for yy in (14, 22):
                p.drawLine(QPointF(x + 36, y + yy), QPointF(x + b - 10, y + yy))
            for yy in (38, 46, 62, 70, 78, 96, 104, 112):
                links = x + 30 if yy > 86 else x + 10                  # neben dem kleinen Bild unten links
                p.drawLine(QPointF(links, y + yy), QPointF(x + (b - 30 if 54 < yy < 86 else b - 10), y + yy))
            p.restore()
            p.fillRect(QRectF(x + b - 26, y + 54, 16, 24), QColor(Farbe.ORANGE).lighter(175) if not dunkel else QColor(BILDCHEN_AKZENT_DUNKEL))
            p.fillRect(QRectF(x + 10, y + 90, 14, 14), linie)


class BildExportAnsicht(QWidget):
    """Bildexport als Seite in der zweiten Spalte des Datei-Menüs."""

    def __init__(self, parent, startordner: str, dpi: int, exportieren: Callable[[BildWahl], list[str]], zurueck: Callable[[], None]):
        """Baut BildExportAnsicht auf."""
        super().__init__(parent)
        self._exportieren_cb = exportieren
        self._zurueck = zurueck
        v = _spalte("fenster", self)
        titel = QLabel(_t("bild.als_bild_exportieren")); titel.setObjectName("bsTitel"); v.addWidget(titel)
        intro = QLabel(_t("bild.waehle_das_bildlayout_die_qualitaet_und"))
        intro.setWordWrap(True); intro.setObjectName("bsHinweis"); v.addWidget(intro)

        karten = FlussLayout(12)
        self.k_seite = _Karte(_t("bild.jede_seite"), False)
        self.k_lang = _Karte(_t("bild.langes_bild"), True)
        gruppe = QButtonGroup(self); gruppe.setExclusive(True)
        for k in (self.k_seite, self.k_lang):
            gruppe.addButton(k); karten.addWidget(k)
        self.k_seite.setChecked(True)
        v.addWidget(_abschnitt(_t("bild.1_bildlayout"), _t("bild.waehle_eine_bilddatei_pro_seite_oder_ein"), karten))

        g = FormularGitter()
        self.wasser = zeilenfeld("frei", platzhalter=_t("bild.zum_beispiel_vertraulich"))
        self.qualitaet = Auswahlfeld()
        for name, wert in QUALITAET:
            self.qualitaet.addItem(_t("bild.0_1_dpi").format(name, wert), wert)
        if dpi not in [d for _n, d in QUALITAET]:                  # die Auflösung aus den Optionen steht dann zuoberst
            self.qualitaet.insertItem(0, _t("bild.wie_in_den_optionen_0_dpi").format(dpi), dpi)
        self.qualitaet.setCurrentIndex(self.qualitaet.findData(dpi))
        self.format = Auswahlfeld()
        for name in FORMATE:
            self.format.addItem(name)
        self.format.setCurrentText("PNG")
        self.ordner = zeilenfeld("frei", startordner or _bilder_ordner())
        waehlen = self.ordner.addAction(symbole.symbolbild("ellipsis", ICON_GROSS), QLineEdit.TrailingPosition)
        waehlen.setToolTip(_t("bild.ordner_waehlen"))
        waehlen.triggered.connect(self._ordner_waehlen)
        self.k_export = knopf("standard", _t("bild.exportieren"), objektname="optFertig", standard=True)
        self.k_export.setCursor(Qt.PointingHandCursor)
        self.k_export.clicked.connect(self._exportieren)
        self.wasser.setToolTip(_t("bild.optionaler_blasser_schriftzug_auf_jeder"))
        self.qualitaet.setToolTip(_t("bild.hoehere_aufloesung_ergibt_schaerfere_abe"))
        self.format.setToolTip(_t("bild.waehle_png_jpg_bmp_oder_tif"))
        for text, feld in (("&Wasserzeichen", self.wasser), ("&Qualität", self.qualitaet),
                           ("&Format", self.format), (_t("bild.speichern_in"), self.ordner)):
            g.reihe((text, feld))
        for feld in (self.wasser, self.ordner):                       # Textfelder; die Auswahlfelder behalten DROPDOWN_HOEHE
            feld.setMinimumHeight(FELDHOEHE)
        v.addWidget(_abschnitt(_t("bild.2_ausgabe_festlegen"), _t("bild.lege_wasserzeichen_bildqualitaet_dateifo"), g))
        self.k_export.setText(_t("bild.bilder_exportieren"))
        self.ordner.setAccessibleName(_t("bild.ordner_fuer_die_exportierten_bilder"))
        self.wasser.setAccessibleName(_t("bild.wasserzeichen_optional"))
        self.qualitaet.setAccessibleName(_t("bild.bildqualitaet"))
        self.format.setAccessibleName(_t("bild.bildformat"))
        self._wahl: BildWahl | None = None
        self._dateien: list[str] = []

        self.meldung = QLabel(); self.meldung.setWordWrap(True); self.meldung.setObjectName("bsHinweis"); self.meldung.hide()
        v.addWidget(self.meldung)
        aktionen = FlussLayout(8)
        self._datei_oeffnen = knopf("standard", _t("bild.bild_oeffnen"), aktiv=False)
        self._ordner_oeffnen = knopf("standard", _t("bild.ordner_oeffnen"), aktiv=False)
        self._datei_oeffnen.hide(); self._ordner_oeffnen.hide()
        self._datei_oeffnen.clicked.connect(self._erstes_bild_oeffnen)
        self._ordner_oeffnen.clicked.connect(self._zielordner_oeffnen)
        aktionen.addWidget(self._datei_oeffnen); aktionen.addWidget(self._ordner_oeffnen)
        v.addLayout(aktionen)
        v.addStretch(1)
        fuss = FlussLayout(_A_MITTEL); raender(fuss, "oben")
        self.zurueck_knopf = knopf("standard", _t("bild.zurueck_zum_dokument"), rolle="aktion", aktion=self._zurueck)
        fuss.addWidget(self.zurueck_knopf); fuss.addWidget(self.k_export)
        v.addLayout(fuss)

    def _ordner_waehlen(self) -> None:
        """Zielordner wählen."""
        neu = ordner_waehlen(self, _t("bild.ordner_fuer_die_bilder"), self.ordner.text() or _bilder_ordner())
        if neu:
            self.ordner.setText(neu)

    def _exportieren(self) -> None:
        """Seiten als Bilder exportieren."""
        ordner = os.path.expanduser(self.ordner.text().strip())
        if not os.path.isdir(ordner):
            self.meldung.setText(_t("bild.der_gewaehlte_ordner_0_ist_nicht_vorhand").format(ordner))
            self.meldung.show(); self.ordner.setFocus()
            return
        self._wahl = BildWahl(lang=self.k_lang.isChecked(), wasserzeichen=self.wasser.text(), dpi=int(self.qualitaet.currentData()),
                              format=self.format.currentText(), ordner=ordner)
        self._dateien = []
        self._datei_oeffnen.setEnabled(False); self._datei_oeffnen.hide()
        self._ordner_oeffnen.setEnabled(False); self._ordner_oeffnen.hide()
        _rolle(self.meldung, "text")
        self.k_export.setEnabled(False); self.meldung.setText(_t("bild.bilder_werden_erstellt")); self.meldung.show()
        from PySide6.QtWidgets import QApplication
        QApplication.setOverrideCursor(Qt.WaitCursor)
        try:
            dateien = self._exportieren_cb(self._wahl)
        except OSError as e:
            self.meldung.setText(_t("bild.export_nicht_moeglich_0").format(e))
            _rolle(self.meldung, "fehler")
            self.ordner.setFocus()
            return
        finally:
            QApplication.restoreOverrideCursor()
            self.k_export.setEnabled(True)
        self._dateien = dateien
        if not dateien:
            self.meldung.setText(_t("bild.es_wurden_keine_seiten_zum_exportieren_g"))
            return
        _rolle(self.meldung, "text")
        self.meldung.setText(_t("bild.0_bild_1_gespeichert").format(len(dateien), 'er' if len(dateien) != 1 else ''))
        self.meldung.show()
        self._datei_oeffnen.setEnabled(True)
        self._ordner_oeffnen.setEnabled(True)
        self._datei_oeffnen.show(); self._ordner_oeffnen.show()

    def _erstes_bild_oeffnen(self) -> None:
        """Erstes Bild öffnen."""
        if self._dateien:
            QDesktopServices.openUrl(QUrl.fromLocalFile(self._dateien[0]))

    def _zielordner_oeffnen(self) -> None:
        """Zielordner öffnen."""
        if self._dateien:
            QDesktopServices.openUrl(QUrl.fromLocalFile(os.path.dirname(self._dateien[0])))


def _abschnitt(titel: str, hilfe: str, layout: QLayout) -> QWidget:
    """Abschnitt mit Titel und Hilfe."""
    w = QWidget(); v = _spalte("zeile", w)
    t = abschnittstitel(titel)
    h = QLabel(hilfe); h.setObjectName("bsHinweis"); h.setWordWrap(True)
    v.addWidget(t); v.addWidget(h); v.addLayout(layout)
    return w


def _bilder_ordner() -> str:
    """Bilderordner des Benutzers."""
    return QStandardPaths.writableLocation(QStandardPaths.PicturesLocation) or os.path.expanduser("~")
