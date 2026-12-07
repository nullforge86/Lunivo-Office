"""Nummerierung anpassen dialog: aus ``vcl.oberflaeche.widgets.dialoge.listen.liste_dialog`` herausgelöst."""
from __future__ import annotations
from vcl.oberflaeche.widgets.bausteine.farben import eigenschaft
from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte
from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QColor, QPen
from PySide6.QtWidgets import QDialog, QLabel
from writer.anbindung import liste, marke, stile_aus_listen
from vcl.oberflaeche.widgets.bausteine.rahmen import VorschauFlaeche, fussleiste
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.bausteine.abstaende import BREITE_LISTENVORSCHAU, GROESSE_FENSTER_NUMMERIERUNG_ANPASSEN
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.abstaende import SCHRIFT_LISTE_ZAHL_PX, STIFT_STARK
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelFaehig
from vcl.oberflaeche.widgets.bausteine.zustaende import gruppe
from vcl.oberflaeche.widgets.dialoge.listen.liste_dialog_hilfen import _Zahlenformat
from vcl.oberflaeche.widgets.dialoge.dokument import _Positionen


PLATZHALTER = "①"


class NummerierungAnpassenDialog(PanelFaehig, QDialog):
    """Dialog zum Anpassen einer Nummerierung."""
    def __init__(self, parent=None, spec: dict | None = None):
        """Baut NummerierungAnpassenDialog auf."""
        super().__init__(parent)
        self.setWindowTitle("Nummerierung anpassen"); self.resize(*GROESSE_FENSTER_NUMMERIERUNG_ANPASSEN)
        s = liste("dezimal") if not spec or stile_aus_listen()[spec["stil"]][1] else spec
        v = _spalte("standard", self)
        self.zf = _Zahlenformat(f"{PLATZHALTER} steht für die Nummer; davor und danach darf Text stehen")
        self.format, self.art, self.start, self.schrift = self.zf.format, self.zf.art, self.zf.start, self.zf.schrift
        v.addWidget(self.zf)
        vg = gruppe("Vorschau"); vh = _reihe("standard", vg)
        self.vorschau = VorschauFlaeche(self._male, 190); self.vorschau.setFixedWidth(BREITE_LISTENVORSCHAU) # schmal und in der Mitte, wie in der Vorlage
        vh.addStretch(1); vh.addWidget(self.vorschau); vh.addStretch(1)
        v.addWidget(vg)
        self.hinweis = QLabel(); eigenschaft(self.hinweis, rolle="warnung"); v.addWidget(self.hinweis)
        self.mehr = knopf("standard", "Erweitern", umschaltbar=True); self.mehr.toggled.connect(self._erweitern)
        self.ok = fussleiste(self, v, self.mehr)
        self.position = _Positionen(); v.addWidget(self.position); self.position.setVisible(False)
        pos = s.get("pos") or {}
        self.position.setze(pos.get("ausr", 0.0), pos.get("ausr_art", "links"), pos.get("tab", pos.get("einzug", 8.0)), pos.get("einzug", 8.0))
        self._pos_geaendert = bool(pos)
        self.zf.setze(s["praefix"] + PLATZHALTER + s["suffix"], s["stil"], s["start"], s.get("zeichen"))
        self.zf.geaendert.connect(self._neu)
        self.position.geaendert.connect(self._pos_neu)
        self._neu()

    def _erweitern(self, an: bool) -> None:
        """Positionsfelder zeigen."""
        self.mehr.setText("Reduzieren" if an else "Erweitern"); self.position.setVisible(an)
        self.adjustSize()

    def _pos_neu(self) -> None:
        """Geänderte Position merken."""
        self._pos_geaendert = True
        self._neu()

    def spec(self) -> dict | None:
        """Beschreibung der Nummerierung; ``None`` bei ungültigem Format."""
        t = self.format.text()
        if t.count(PLATZHALTER) != 1:
            return None
        a, b = t.split(PLATZHALTER)
        return liste(self.art.currentData(), a, b, self.start.value(), self._zeichen, self.position.werte() if self._pos_geaendert else None)

    @property
    def _zeichen(self) -> dict:
        """Zeichenformat der Nummer."""
        return self.zf.zeichen

    @_zeichen.setter
    def _zeichen(self, w: dict) -> None:
        """Zeichenformat der Nummer übernehmen."""
        self.zf.zeichen = w

    def _neu(self) -> None:
        """Eingabe prüfen und Vorschau nachführen."""
        ok = self.spec() is not None
        self.hinweis.setText("" if ok else f"Das Zahlenformat braucht genau ein {PLATZHALTER} für die Nummer.")
        self.ok.setEnabled(ok)
        self.vorschau.update()

    def _male(self, p, rect) -> None:
        """Vorschau wie in der Vorlage: oben und unten graue Balken, dazwischen drei Nummern mit je zwei schwarzen Zeilen."""
        s = self.spec()
        r = QRectF(rect)
        grau, schwarz = QPen(QColor(Farbe.GRAU_HELL), STIFT_STARK), QPen(QColor(Farbe.SCHWARZ), STIFT_STARK)
        for y in (r.top() + 6, r.top() + 20):
            p.setPen(grau); p.drawLine(int(r.left() + 4), int(y), int(r.right() - 4), int(y))
        if s:
            marken = marke({**s, "start": 1}).split("|") if marke({**s, "start": 1}) else ["", "", ""]
            f = p.font(); f.setPixelSize(SCHRIFT_LISTE_ZAHL_PX); p.setFont(f)
            y = r.top() + 50
            for t in marken[:3]:
                p.setPen(QColor(Farbe.TINTE_DUNKEL)); p.drawText(QRectF(r.left() + 6, y - 9, 36, 18), Qt.AlignVCenter | Qt.AlignLeft, t)
                p.setPen(schwarz)
                p.drawLine(int(r.left() + 44), int(y), int(r.right() - 6), int(y))
                p.drawLine(int(r.left() + 6), int(y + 16), int(r.right() - 6), int(y + 16))
                y += 38
        for y in (r.bottom() - 20, r.bottom() - 6):
            p.setPen(grau); p.drawLine(int(r.left() + 4), int(y), int(r.right() - 4), int(y))
