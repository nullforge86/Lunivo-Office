"""Das Fenster „Eingeschlossene Zeichen“ als Baustein: Vorlage (Ohne, Text reduzieren, Symbol erweitern), Text und Form (Kreis, Quadrat, Dreieck, Raute).

    d = UmschlosseneZeichenDialog(parent, "Hal", "kreis", "reduzieren")
    if d.exec(): d.werte()                              # {"text": str, "form": str, "vorlage": str}

Das Fenster ändert keinen Text; der Aufrufer setzt ``P_UMSCHLOSSEN`` (``Befehle.umschlosseneZeichen``). Gezeichnet wird in ``vcl/oberflaeche/rendering/wordart/textfx.py``.
"""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from PySide6.QtCore import QPointF, QRectF, QSize, Qt
from PySide6.QtGui import QColor, QFont, QIcon, QPainter, QPen, QPixmap, QPolygonF
from PySide6.QtWidgets import QButtonGroup, QDialog, QLabel, QLineEdit, QListWidget, QListWidgetItem, QToolButton

from writer.anbindung import formen_aus_zeichenzusatz as formen
from writer.anbindung import vorlagen_aus_zeichenzusatz as vorlagen
from vcl.oberflaeche.widgets.bausteine.rahmen import fussleiste
from vcl.oberflaeche.widgets.bausteine.zustaende import FlussLayout
from vcl.oberflaeche.widgets.bausteine.zustaende import abschnittstitel
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.bausteine.abstaende import ANTEIL_SCHRIFT_UMSCHLOSSEN, ANTEIL_SCHRIFT_UMSCHLOSSEN_GROSS
from vcl.oberflaeche.widgets.bausteine.abstaende import SCHRIFT_RUBY_VORSCHAU_PX, SCHRIFT_VORSCHAU, STIFT_BILDCHEN_LINIE
from vcl.oberflaeche.widgets.bausteine.schrift import SERIF
from vcl.oberflaeche.widgets.bausteine.interaktion import zeilenfeld
from vcl.oberflaeche.widgets.bausteine.interaktion import werkzeugknopf
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_NORMAL, GROESSE_UMSCHLOSSEN_VORLAGENBILD, HOEHE_BEREICH_MITTEL, HOEHE_KNOPF, HOEHE_VORSCHAU_KLEIN, ICON_FORMENLISTE, RAND_PANEL_KLEIN

VORSCHLAEGE = ("√", "A", "a", "!", "?", "1", "2", "3", "★", "●", "✓", "※")


def form_bild(form: str, px: int = 18, gross: bool = False, text: str = "") -> QPixmap:
    """Die Form als kleines Bild (für die Liste) oder, mit ``text``, als Beispiel für die Vorlage."""
    pm = QPixmap(px, px); pm.fill(Qt.transparent)
    p = QPainter(pm); p.setRenderHint(QPainter.Antialiasing)
    p.setPen(QPen(QColor(Farbe.TINTE), STIFT_BILDCHEN_LINIE)); r = QRectF(px * 0.12, px * 0.12, px * 0.76, px * 0.76)
    if text:
        f = QFont(); f.setPixelSize(int(px * (ANTEIL_SCHRIFT_UMSCHLOSSEN_GROSS if gross else ANTEIL_SCHRIFT_UMSCHLOSSEN))); p.setFont(f)
    if form == "kreis":
        p.drawEllipse(r)
    elif form == "quadrat":
        p.drawRect(r)
    elif form == "dreieck":
        p.drawPolygon(QPolygonF([QPointF(r.center().x(), r.top()), QPointF(r.right(), r.bottom()), QPointF(r.left(), r.bottom())]))
    elif form == "raute":
        p.drawPolygon(QPolygonF([QPointF(r.center().x(), r.top()), QPointF(r.right(), r.center().y()), QPointF(r.center().x(), r.bottom()),
                                 QPointF(r.left(), r.center().y())]))
    if text:
        p.drawText(pm.rect(), Qt.AlignCenter, text)
    p.end()
    return pm


def _vorlagenbild(vorlage: str) -> QIcon:
    """Vorschaubild einer Vorlage."""
    pm = QPixmap(56, 40); pm.fill(QColor(Farbe.PAPIER))
    p = QPainter(pm); p.setRenderHint(QPainter.Antialiasing); p.setPen(QColor(Farbe.TINTE_DUNKEL))
    f = QFont(SERIF); f.setPixelSize(SCHRIFT_RUBY_VORSCHAU_PX if vorlage == "ohne" else SCHRIFT_VORSCHAU); p.setFont(f)
    if vorlage == "ohne":
        p.drawText(pm.rect(), Qt.AlignCenter, "I")
    else:
        p.drawEllipse(QRectF(16, 6, 24, 24) if vorlage == "reduzieren" else QRectF(13, 3, 30, 30))
        p.drawText(pm.rect().adjusted(0, -1, 0, -4), Qt.AlignCenter, "1")
    p.end()
    return QIcon(pm)


class UmschlosseneZeichenDialog(PanelFaehig, QDialog):
    """Dialog für umschlossene Zeichen."""
    def __init__(self, parent=None, text: str = "", form: str = "kreis", vorlage: str = "reduzieren"):
        """Baut UmschlosseneZeichenDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Eingeschlossene Zeichen")
        v = _spalte("panel", self)
        v.addWidget(abschnittstitel("Formatvorlage"))
        zeile = FlussLayout(8)
        self._vorlage = QButtonGroup(self)
        for i, (k, t) in enumerate(vorlagen()):
            b = werkzeugknopf("standard", t, umschaltbar=True, an=k == vorlage, flach=False); b.setIcon(_vorlagenbild(k)); b.setIconSize(QSize(*GROESSE_UMSCHLOSSEN_VORLAGENBILD))
            b.setToolButtonStyle(Qt.ToolButtonTextUnderIcon); b.setAutoRaise(False)
            self._vorlage.addButton(b, i); zeile.addWidget(b)
        v.addLayout(zeile)
        v.addWidget(abschnittstitel("Umschließen"))
        v.addWidget(QLabel("Text:"))
        self.text = zeilenfeld("standard", text); v.addWidget(self.text)
        self.vorschlaege = QListWidget(); self.vorschlaege.setMaximumHeight(HOEHE_VORSCHAU_KLEIN)
        self.vorschlaege.addItems(VORSCHLAEGE)
        self.vorschlaege.itemClicked.connect(lambda i: self.text.setText(i.text()))
        v.addWidget(self.vorschlaege)
        v.addWidget(QLabel("Umschließen mit:"))
        self.formen = QListWidget(); self.formen.setIconSize(QSize(ICON_FORMENLISTE, ICON_FORMENLISTE)); self.formen.setMaximumHeight(HOEHE_BEREICH_MITTEL)
        for k, t in formen():
            it = QListWidgetItem(QIcon(form_bild(k, 20)), ""); it.setData(Qt.UserRole, k); it.setToolTip(t); self.formen.addItem(it)
            if k == form:
                self.formen.setCurrentItem(it)
        v.addWidget(self.formen); v.addStretch(1)
        fussleiste(self, v)

    def werte(self) -> dict:
        """Eingaben des Dialogs."""
        it = self.formen.currentItem()
        return {"text": self.text.text(), "form": it.data(Qt.UserRole) if it else "kreis", "vorlage": vorlagen()[max(0, self._vorlage.checkedId())][0]}
