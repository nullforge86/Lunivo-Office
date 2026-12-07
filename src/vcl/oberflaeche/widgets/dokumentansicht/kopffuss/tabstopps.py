"""Ausrichtungstabstopps im Eingabefeld der Kopf- und Fußzeile: die Tabulatoren springen an den linken Rand, die Mitte oder den rechten Rand der
Zeile, ihre Strecke trägt auf Wunsch Füllzeichen. Baustein von ``KopfFussFeld``; die Marke eines Tabulators steht im Zeichenformat."""
from __future__ import annotations

from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QPainter, QTextCursor, QTextOption

from writer.anbindung import tabstopp_fuellzeichen

MARKE_BEGINN = "PTAB:"                                       # so beginnt die Marke eines Ausrichtungstabstopps
_STOPPS = {"center": (0.5, QTextOption.CenterTab), "right": (1.0, QTextOption.RightTab)}      # Anteil der Zeilenbreite, Art
_SPIEL = 0.05                                                # der rechte Stopp liegt knapp vor dem Rand, damit die Zeile nicht umbricht


class TabstoppTeil:
    """Für ein ``QPlainTextEdit``. ``ausrichtung_zeigen`` merkt die Ausrichtung der Zeile; mit Tabstopps steht die Zeile links."""
    _flagge = Qt.AlignLeft

    def _tabmarken(self, eigenschaft: int) -> list:
        """(Stelle, Marke) jedes Ausrichtungstabstopps."""
        gefunden = []
        block = self.document().begin()
        while block.isValid():
            it = block.begin()
            while not it.atEnd():
                stueck = it.fragment()
                art = stueck.charFormat().property(eigenschaft)
                if art and art.startswith(MARKE_BEGINN):
                    gefunden.extend((stueck.position() + i, art) for i in range(stueck.length()))
                it += 1
            block = block.next()
        return gefunden

    def ausrichtung_zeigen(self, flagge, eigenschaft: int) -> None:
        """Ausrichtung anzeigen und Tabstopps anwenden."""
        self._flagge = flagge
        self.stopps_anwenden(eigenschaft)

    def stopps_anwenden(self, eigenschaft: int | None = None) -> None:
        """Tabstopps und wirksame Ausrichtung an das Dokument des Feldes geben (nach neuem Text, neuer Breite oder neuer Ausrichtung)."""
        self._eigenschaft = eigenschaft if eigenschaft is not None else getattr(self, "_eigenschaft", None)
        if self._eigenschaft is None:
            return
        arten = {art.split(":")[1] for _stelle, art in self._tabmarken(self._eigenschaft)}
        breite = max(0.0, self.viewport().width() - 2 * self.document().documentMargin())
        flagge = Qt.AlignLeft if arten else self._flagge
        stand = (tuple(sorted(arten)), breite, int(flagge.value))
        wahl = self.document().defaultTextOption()
        if stand == getattr(self, "_stopp_stand", None) and wahl.alignment() == (flagge | Qt.AlignVCenter):
            return
        self._stopp_stand = stand
        stopps = [QTextOption.Tab(breite * anteil - (_SPIEL if anteil == 1.0 else 0.0), art)
                  for name, (anteil, art) in _STOPPS.items() if name in arten]
        wahl.setTabs(stopps)
        wahl.setAlignment(flagge | Qt.AlignVCenter)
        blockiert = self.blockSignals(True)                  # Lage und Ausrichtung sind keine Änderung des Textes
        self.document().setDefaultTextOption(wahl)
        c = self.textCursor()
        c.select(QTextCursor.SelectionType.Document)
        absatz = c.blockFormat()
        absatz.setAlignment(flagge)
        c.joinPreviousEditBlock()
        c.setBlockFormat(absatz)
        c.endEditBlock()
        self.blockSignals(blockiert)

    def fuellzeichen_zeichnen(self, p: QPainter, eigenschaft: int) -> None:
        """Die Füllzeichen in die Strecken der Tabstopps schreiben."""
        c = QTextCursor(self.document())
        for stelle, art in self._tabmarken(eigenschaft):
            zeichen = tabstopp_fuellzeichen(art.split(":")[3])
            if not zeichen:
                continue
            c.setPosition(stelle)
            anfang = self.cursorRect(c)
            c.setPosition(stelle + 1)
            ende = self.cursorRect(c)
            p.setFont(self.font())
            je = p.fontMetrics().horizontalAdvance(zeichen)
            if je <= 0 or ende.top() != anfang.top():
                continue
            anzahl = int((ende.left() - anfang.left()) // je)
            p.setPen(self.palette().text().color())
            p.drawText(QRectF(anfang.left(), anfang.top(), ende.left() - anfang.left(), anfang.height()), Qt.AlignRight | Qt.AlignVCenter,
                       zeichen * anzahl)

    def resizeEvent(self, ev) -> None:
        """Passt den Inhalt an die neue Größe an."""
        super().resizeEvent(ev)
        self.stopps_anwenden()
