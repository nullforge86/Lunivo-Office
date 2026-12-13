"""Fenster „Textrichtung ändern“ (Seitenlayout ▸ Textrichtung) wie in der Vorlage: links die Ausrichtung als Kacheln (oben waagerecht, darunter
die vier gedrehten und senkrechten Richtungen, unten die gedrehten asiatischen Zeichen), rechts die Vorschau, darunter „Übernehmen für“; in der
Seitenleiste stehen Ausrichtung und Vorschau untereinander über die volle Breite. Jede Kachel ist ein weißes Kästchen im Raster (Rolle „papierkachel“): die
Kanten der Kachelreihen, der Vorschau und des Auswahlfelds liegen auf denselben Linien.
Kachelreihen, Namen, Mustertext und Ziele kommen vom Aufrufer aus ``writer/werkzeugleisten/seitenlayout/werte.py``."""
from __future__ import annotations

from PySide6.QtCore import QSize
from PySide6.QtWidgets import QDialog, QLabel

from vcl.oberflaeche.widgets.bausteine.abstaende import (ABSTAND_GROSS, GROESSE_TEXTRICHTUNG_BREIT, GROESSE_TEXTRICHTUNG_HOCH,
                                                         GROESSE_TEXTRICHTUNG_VORSCHAU, TEXTRICHTUNG_VORSCHAU_ZEILEN)
from vcl.oberflaeche.widgets.bausteine.farben import rolle
from vcl.oberflaeche.widgets.bausteine.felder import KachelFeld
from vcl.oberflaeche.widgets.bausteine.rahmen import VorschauFlaeche, fussleiste
from vcl.oberflaeche.widgets.bausteine.schrift import text_label
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter, PanelFaehig, reihe as _reihe, spalte as _spalte
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
from vcl.oberflaeche.widgets.menues.vorschaubilder import textrichtung_muster


class TextrichtungDialog(PanelFaehig, QDialog):
    """Dialog „Textrichtung ändern“; ``ergebnis()`` liefert die gewählte Richtung und das Ziel."""
    def __init__(self, parent, jetzt: str, *, reihen, namen: dict, muster: str, ziele):
        """``jetzt``: die geltende Richtung; ``reihen``: Schlüssel der Richtungen je Kachelreihe; ``namen``: Schlüssel → Name (Kurzinfo der Kachel);
        ``muster``: Mustertext der Kacheln und der Vorschau; ``ziele``: (Schlüssel, Name) für „Übernehmen für“."""
        super().__init__(parent)
        self.setWindowTitle("Textrichtung")
        self._muster, self._art = muster, reihen[0][0]
        v = _spalte("standard", self)
        oben = self._oben = _reihe("inhalt")                         # Ausrichtung und Vorschau nebeneinander (in der Seitenleiste untereinander)
        links, rechts = _spalte("standard"), _spalte("standard")
        links.addWidget(text_label("Ausrichtung", fett=True))
        kacheln = _spalte("kachelreihen")                             # Reihen so weit auseinander wie die Kacheln einer Reihe
        links.addLayout(kacheln)
        self._felder: list[KachelFeld] = []
        for reihe in reihen:                                          # eine breite Kachel oder eine Reihe hoher Kacheln je Reihe der Vorlage
            groesse = GROESSE_TEXTRICHTUNG_BREIT if len(reihe) == 1 else GROESSE_TEXTRICHTUNG_HOCH
            feld = KachelFeld(spalten=len(reihe), groesse=QSize(*groesse), mit_text=False, abstand=ABSTAND_GROSS)
            for art in reihe:
                kachel = feld.hinzu(art, namen[art], textrichtung_muster(art, muster))
                kachel.setAutoRaise(False)                            # der Knopf ist das weiße Kästchen (Rolle „papierkachel“): er füllt seine Rasterzelle
                rolle(kachel, "papierkachel")
            feld.gewaehlt.connect(self._waehlen)
            kacheln.addWidget(feld)
            self._felder.append(feld)
        rechts.addWidget(text_label("Vorschau", fett=True))
        self.vorschau = VorschauFlaeche(lambda p, r: textrichtung_muster(self._art, self._muster, TEXTRICHTUNG_VORSCHAU_ZEILEN)(p, r),
                                        GROESSE_TEXTRICHTUNG_VORSCHAU[1])
        self.vorschau.setMinimumWidth(GROESSE_TEXTRICHTUNG_VORSCHAU[0])
        rechts.addWidget(self.vorschau)
        rechts.addStretch(1)
        oben.addLayout(links)
        oben.addLayout(rechts)
        v.addLayout(oben)

        g = FormularGitter()
        self.ziel = Auswahlfeld()
        for schluessel, name in ziele:
            self.ziel.addItem(name, schluessel)
        beschriftung = QLabel("Ü&bernehmen für")
        beschriftung.setBuddy(self.ziel)
        g.zeile(beschriftung, self.ziel)
        v.addLayout(g)
        fussleiste(self, v, ok_text="Bestätigen")
        self._waehlen(jetzt if any(jetzt in f.knoepfe for f in self._felder) else self._art)

    def kompakt_machen(self) -> None:
        """In der Seitenleiste (``ZusatzPanel``): Vorschau unter der Ausrichtung, beide über die volle Breite."""
        self._oben.senkrecht_stellen()
        self.vorschau.setMinimumWidth(0)

    def _waehlen(self, art: str) -> None:
        """Eine Richtung wählen: ihre Kachel markieren (über alle Reihen nur eine) und die Vorschau neu zeichnen."""
        self._art = art
        for feld in self._felder:
            feld.setze(art if art in feld.knoepfe else None)
        self.vorschau.update()

    def ergebnis(self) -> dict:
        """``richtung``: Schlüssel der gewählten Richtung; ``ziel``: Schlüssel aus „Übernehmen für“."""
        return {"richtung": self._art, "ziel": self.ziel.currentData()}
