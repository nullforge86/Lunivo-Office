"""Schriftklappe wie in der Vorlage: Die Schriftauswahl klappt eine Liste in Abschnitten auf – „Letzte Schriftarten“, „Designschriftarten“
(Überschriften und Textkörper des Dokuments, zuklappbar) und „Alle Schriftarten“. Jede Schrift steht hinter dem Schriftsymbol in ihrem
eigenen Schriftbild; die Abschnittstitel sind gedämpft, zwischen den Abschnitten steht eine Trennlinie.

Die Klappe ist ein Menü (``MenueListe``) mit einer rollenden Liste. Sie merkt sich nichts: Sie meldet nur, welche Schrift überfahren
(``ueberfahren``) und welche gewählt wurde (``gewaehlt``); wer sie öffnet, setzt den Wert."""
from __future__ import annotations

from PySide6.QtCore import QModelIndex, QPoint, QSize, Qt, Signal
from PySide6.QtGui import QFont, QFontDatabase, QFontMetrics, QGuiApplication, QIcon, QPalette, QStandardItem, QStandardItemModel
from PySide6.QtWidgets import QAbstractItemView, QFrame, QListView, QStyle, QStyledItemDelegate, QStyleOptionViewItem, QWidget

import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.bausteine.abstaende import (ABSTAND_KLEIN, ABSTAND_MITTEL, DROPDOWN_SCHRIFT_POPUP_BREITE, DROPDOWN_ZEILE_PAD_V,
    GROESSE_OBJEKTKLAPPE, ICON_KLEIN, ICON_NORMAL, POPUP_RAND, SCHRIFT_SCHRIFTKLAPPE)
from vcl.oberflaeche.widgets.bausteine.skalierung import text
from vcl.oberflaeche.widgets.menues.dropdown.menue_liste import MenueListe

_ART = int(Qt.ItemDataRole.UserRole)        # "kopf", "trenner" oder "schrift"
_FAMILIE = _ART + 1                          # Schriftfamilie einer Schriftzeile
_ZUSATZ = _FAMILIE + 1                       # gedämpfter Hinweis rechts („(Überschriften)“, „Textkörper“)
_ABSCHNITT = _ZUSATZ + 1                     # Abschnitt der Zeile
_OFFEN = _ABSCHNITT + 1                      # Kopf eines zuklappbaren Abschnitts: aufgeklappt?

_KLAPPBAR = "design"


def _zeile(art: str, anzeige: str = "", *, familie: str = "", zusatz: str = "", abschnitt: str = "") -> QStandardItem:
    """Eine Zeile der Liste; nur Schriften sind wählbar, Köpfe nur anklickbar (Auf- und Zuklappen)."""
    z = QStandardItem(anzeige)
    z.setData(art, _ART)
    z.setData(familie, _FAMILIE)
    z.setData(zusatz, _ZUSATZ)
    z.setData(abschnitt, _ABSCHNITT)
    if art == "schrift":
        z.setFlags(Qt.ItemFlag.ItemIsEnabled | Qt.ItemFlag.ItemIsSelectable)
    elif art == "kopf":
        z.setFlags(Qt.ItemFlag.ItemIsEnabled)
    else:
        z.setFlags(Qt.ItemFlag.NoItemFlags)
    return z


class _Zeichner(QStyledItemDelegate):
    """Zeichnet Köpfe gedämpft, Trenner als Linie und Schriften mit Symbol in ihrem eigenen Schriftbild."""

    def __init__(self, liste: QListView):
        """Zeichner für ``liste``."""
        super().__init__(liste)
        self._latein: dict[str, bool] = {}
        self._symbol = symbole.symbolbild("type", ICON_NORMAL)

    def _vorschau(self, grund: QFont) -> QFont:
        """Grundschrift der Schriftzeilen (Größe wie in der Vorlage)."""
        f = QFont(grund)
        f.setPointSize(SCHRIFT_SCHRIFTKLAPPE)
        return f

    def _zeigbar(self, familie: str) -> bool:
        """Kann die Schrift ihren lateinischen Namen selbst zeigen? Symbolschriften stehen in der Grundschrift; nicht installierte Schriften
        (etwa eine Designschrift aus einem fremden Dokument) gibt das System an eine Ersatzschrift weiter."""
        if familie not in self._latein:
            arten = QFontDatabase.writingSystems(familie)
            self._latein[familie] = not arten or QFontDatabase.WritingSystem.Latin in arten
        return self._latein[familie]

    def sizeHint(self, option, index) -> QSize:
        """Zeilenhöhe je Art: Trenner schmal, Köpfe in der Menüschrift, Schriften in der Vorschaugröße."""
        art = index.data(_ART)
        if art == "trenner":
            return QSize(0, ABSTAND_MITTEL)
        metrik = option.fontMetrics if art == "kopf" else QFontMetrics(self._vorschau(option.font))
        return QSize(0, metrik.height() + DROPDOWN_ZEILE_PAD_V + DROPDOWN_ZEILE_PAD_V)

    def paint(self, p, option, index) -> None:
        """Zeile zeichnen."""
        art, r, pal = index.data(_ART), option.rect, option.palette
        p.save()
        if art == "trenner":
            p.setPen(pal.color(QPalette.ColorRole.Mid))
            y = r.center().y()
            p.drawLine(r.left() + ABSTAND_MITTEL, y, r.right() - ABSTAND_MITTEL, y)
        elif art == "kopf":
            innen = r.adjusted(ABSTAND_MITTEL, 0, -ABSTAND_MITTEL, 0)
            p.setFont(option.font)
            p.setPen(pal.color(QPalette.ColorRole.PlaceholderText))
            p.drawText(innen, Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter, index.data(Qt.ItemDataRole.DisplayRole))
            offen = index.data(_OFFEN)
            if offen is not None:
                pfeil = QStyle.alignedRect(Qt.LayoutDirection.LeftToRight, Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter,
                                           QSize(ICON_KLEIN, ICON_KLEIN), innen)
                symbole.symbolbild("chevron-up" if offen else "chevron-down", ICON_KLEIN).paint(p, pfeil)
        else:
            self._schrift_zeile(p, option, index)
        p.restore()

    def _schrift_zeile(self, p, option, index) -> None:
        """Schriftzeile: Hintergrund wie jede Listenzeile (Überfahren, Wahl), Symbol, Name im eigenen Schriftbild, Hinweis rechts."""
        opt = QStyleOptionViewItem(option)
        self.initStyleOption(opt, index)
        opt.text, opt.icon = "", QIcon()
        stil = opt.widget.style() if opt.widget is not None else None
        if stil is not None:
            stil.drawPrimitive(QStyle.PrimitiveElement.PE_PanelItemViewItem, opt, p, opt.widget)
        innen = option.rect.adjusted(ABSTAND_MITTEL + ABSTAND_KLEIN, 0, -ABSTAND_MITTEL, 0)
        sym = QStyle.alignedRect(Qt.LayoutDirection.LeftToRight, Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
                                 QSize(ICON_NORMAL, ICON_NORMAL), innen)
        self._symbol.paint(p, sym)
        innen.setLeft(sym.right() + ABSTAND_MITTEL)
        gewaehlt = bool(option.state & QStyle.StateFlag.State_Selected)
        zusatz = index.data(_ZUSATZ)
        if zusatz:
            p.setFont(option.font)
            p.setPen(option.palette.color(QPalette.ColorRole.PlaceholderText))
            p.drawText(innen, Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter, zusatz)
            innen.setRight(innen.right() - option.fontMetrics.horizontalAdvance(zusatz) - ABSTAND_MITTEL)
        familie = index.data(_FAMILIE)
        f = self._vorschau(option.font)
        if self._zeigbar(familie):
            f.setFamilies([familie])
        p.setFont(f)
        p.setPen(option.palette.color(QPalette.ColorRole.HighlightedText if gewaehlt else QPalette.ColorRole.Text))
        p.drawText(innen, Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
                   QFontMetrics(f).elidedText(familie, Qt.TextElideMode.ElideRight, innen.width()))


class Schriftklappe(MenueListe):
    """Die aufgeklappte Schriftauswahl. ``letzte``: zuletzt verwendete Schriften; ``design``: (Überschriften, Textkörper) des Dokuments
    oder leer; ``alle``: alle Schriften der Auswahl. ``kompakt``: Form für die Minileiste im Dokument (schmal wie die Klappen der Schnellleiste)."""

    ueberfahren = Signal(str)
    gewaehlt = Signal(str)

    def __init__(self, parent: QWidget | None, letzte: tuple[str, ...], design: tuple[str, ...], alle: tuple[str, ...], *, kompakt: bool = False):
        """Baut die Liste in Abschnitten auf."""
        super().__init__(parent)
        self._fertig = False
        self._kompakt = kompakt
        self._modell = QStandardItemModel(self)
        abschnitte = []
        if letzte:
            abschnitte.append(("letzte", [_zeile("schrift", s, familie=s, abschnitt="letzte") for s in letzte]))
        if design:
            kopf, koerper = design
            abschnitte.append((_KLAPPBAR, [
                _zeile("schrift", kopf, familie=kopf, zusatz=text("schriftklappe.ueberschriften"), abschnitt=_KLAPPBAR),
                _zeile("schrift", koerper, familie=koerper, zusatz=text("schriftklappe.textkoerper"), abschnitt=_KLAPPBAR)]))
        abschnitte.append(("alle", [_zeile("schrift", s, familie=s, abschnitt="alle") for s in alle]))
        for i, (name, zeilen) in enumerate(abschnitte):
            if i:
                self._modell.appendRow(_zeile("trenner"))
            kopf_zeile = _zeile("kopf", text("schriftklappe." + name), abschnitt=name)
            if name == _KLAPPBAR:
                kopf_zeile.setData(True, _OFFEN)
            self._modell.appendRow(kopf_zeile)
            for z in zeilen:
                self._modell.appendRow(z)

        self._liste = QListView()
        self._liste.setModel(self._modell)
        self._liste.setItemDelegate(_Zeichner(self._liste))
        self._liste.setFrameShape(QFrame.Shape.NoFrame)
        self._liste.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self._liste.setVerticalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self._liste.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self._liste.setMouseTracking(True)
        self._liste.entered.connect(self._ueber)
        self._liste.clicked.connect(self._klick)
        self._liste.activated.connect(self._klick)
        self._liste.selectionModel().currentChanged.connect(lambda jetzt, _vorher: self._ueber(jetzt))
        self.widget(self._liste)

    def _ueber(self, index: QModelIndex) -> None:
        """Überfahrene (oder mit den Pfeiltasten erreichte) Schrift melden."""
        if index.isValid() and index.data(_ART) == "schrift":
            self.ueberfahren.emit(index.data(_FAMILIE))

    def _klick(self, index: QModelIndex) -> None:
        """Schrift wählen oder den Abschnitt eines Kopfes auf- und zuklappen."""
        if self._fertig or not index.isValid():
            return
        art = index.data(_ART)
        if art == "kopf" and index.data(_OFFEN) is not None:
            self._umschalten(index)
        elif art == "schrift":
            self._fertig = True
            familie = index.data(_FAMILIE)
            self.close()
            self.gewaehlt.emit(familie)

    def _umschalten(self, kopf: QModelIndex) -> None:
        """Abschnitt des Kopfes auf- oder zuklappen."""
        offen = not kopf.data(_OFFEN)
        self._modell.setData(kopf, offen, _OFFEN)
        abschnitt = kopf.data(_ABSCHNITT)
        for i in range(self._modell.rowCount()):
            z = self._modell.item(i)
            if z.data(_ABSCHNITT) == abschnitt and z.data(_ART) == "schrift":
                self._liste.setRowHidden(i, not offen)

    def zeigen_unter(self, anker: QWidget) -> None:
        """Unter ``anker`` aufklappen, links bündig; so hoch wie der Inhalt, höchstens bis an den unteren Bildschirmrand (dann rollt die Liste).
        Kompakt (Minileiste) ist sie so schmal wie die Klappen der Schnellleiste im Dokument (Vorlage)."""
        unten = anker.mapToGlobal(QPoint(0, anker.height()))
        schirm = anker.screen() or QGuiApplication.primaryScreen()
        rand = self.sizeHint().height() - self._liste.sizeHint().height()       # Rahmen und Innenabstand des Menüs um die Liste
        platz = schirm.availableGeometry().bottom() - unten.y() - POPUP_RAND - rand    # sonst rückt die Bildschirmregel die Klappe über das Feld
        inhalt = sum(self._liste.sizeHintForRow(i) for i in range(self._modell.rowCount())) + self._liste.frameWidth() + self._liste.frameWidth()
        breite = GROESSE_OBJEKTKLAPPE[0] if self._kompakt else max(anker.width(), DROPDOWN_SCHRIFT_POPUP_BREITE)
        self._liste.setFixedSize(breite, max(min(inhalt, platz), anker.height()))
        self.popup_anker(anker)
        self.popup(unten)
        self._liste.setFocus()
