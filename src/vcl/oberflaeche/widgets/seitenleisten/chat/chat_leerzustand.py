"""Leerzustand des KI-Chats: Symbol, Text „Ihr KI-Assistent für Dokumente“ und darunter die Vorschläge (Chips) passend zu Markierung und Dokument.

Ein Klick auf einen Chip meldet die Anweisung (``gewaehlt``) — der Chat füllt damit das Eingabefeld, gesendet wird erst mit „Senden“. Der Chip
„Text übersetzen“ öffnet stattdessen die Übersetzungsansicht (``uebersetzen``). Die Chips kommen aus
``ki.chat_vorschlaege`` und ``dienst.kontext()``; ``neu_aufbauen`` wird bei ``kontextGeaendert``/``geaendert`` gerufen."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QLabel, QPushButton, QWidget

from writer.funktionen.ki import chat_vorschlaege
from vcl.oberflaeche.widgets.bausteine.zustaende import KartenRaster
from vcl.oberflaeche.widgets.bausteine.farben import als_karte
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_BLOCK, ABSTAND_NORMAL, BREITE_RASTERZELLE_CHIP, CHAT_CHIP_HOEHE, CHAT_LEER_ICON, RAND_KEIN
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_label
import vcl.oberflaeche.widgets.bausteine.symbole as symbole

TEXT = "Ihr KI-Assistent für Dokumente"
UEBERSETZEN = "uebersetzen"                                     # dieser Chip öffnet die Übersetzungsansicht statt einer Anweisung
UEBERSETZEN_HINWEIS = "Öffnet die Übersetzung: ansehen, vergleichen oder die Markierung ersetzen."


class ChatLeerzustand(QWidget):
    """Anzeige des leeren Chats."""
    gewaehlt = Signal(str)
    uebersetzen = Signal()

    def __init__(self, dienst):
        """Baut ChatLeerzustand auf."""
        super().__init__()
        self.d = dienst
        v = _spalte("inhalt", self)
        v.addStretch(1)
        self.symbol = QLabel(); self.symbol.setAlignment(Qt.AlignCenter)
        v.addWidget(self.symbol)
        t = hinweis_label(TEXT); t.setAlignment(Qt.AlignCenter)
        v.addWidget(t)
        v.addStretch(1)
        self.chips = QWidget()
        self._fluss = KartenRaster(self.chips, min_breite=BREITE_RASTERZELLE_CHIP, abstand=ABSTAND_NORMAL, spanne_nach_inhalt=True, zeile_min=CHAT_CHIP_HOEHE)   # Chips im Raster: Spalten nach Textlänge
        v.addWidget(self.chips)
        self.neu_aufbauen()

    def _bild(self) -> None:
        """Symbol setzen."""
        self.symbol.setPixmap(symbole.symbolbild("sparkles", CHAT_LEER_ICON).pixmap(CHAT_LEER_ICON, CHAT_LEER_ICON))

    def changeEvent(self, e) -> None:
        """Reagiert auf Zustandsänderungen wie Design oder Aktivierung."""
        from PySide6.QtCore import QEvent
        if e.type() in (QEvent.PaletteChange, QEvent.StyleChange) and hasattr(self, "symbol"):
            self._bild()
        super().changeEvent(e)

    def neu_aufbauen(self) -> None:
        """Chips aus Markierung, Dokumentstand und Konfiguration neu bilden."""
        self._bild()
        while self._fluss.count():
            it = self._fluss.takeAt(0)
            w = it.widget()
            if w is not None:
                w.hide(); w.setParent(None); w.deleteLater()
        auswahl, leer = self.d.kontext()[:2]
        for e in chat_vorschlaege(auswahl, leer, self.d.konfig):
            b = knopf("standard", e.titel); als_karte(b, "chip"); b.setFixedHeight(CHAT_CHIP_HOEHE); b.setToolTip(e.anweisung[:200])
            b.setCursor(Qt.PointingHandCursor)
            if e.hinweis:                                       # klickbar bleibt jeder Chip (füllt das Eingabefeld); der Hinweis sagt nur, worauf er wirkt
                b.setToolTip(e.hinweis + "\n\n" + e.anweisung[:200])
            if e.id == UEBERSETZEN:
                b.setToolTip((e.hinweis + "\n\n" if e.hinweis else "") + UEBERSETZEN_HINWEIS)
                b.clicked.connect(lambda _=False: self.uebersetzen.emit())
            else:
                b.clicked.connect(lambda _=False, a=e.anweisung: self.gewaehlt.emit(a))
            self._fluss.addWidget(b)
