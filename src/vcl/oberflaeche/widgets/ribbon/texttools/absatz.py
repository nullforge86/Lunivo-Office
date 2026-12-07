"""Texttools ▸ Absatz: Aufzählung und Nummerierung, Einzug, Sortieren, Textrichtung, Ausrichtung und Zeilenabstand des markierten Textobjekts."""
from __future__ import annotations

from PySide6.QtCore import QSize

from vcl.oberflaeche.fenster.befehle import ZEILENABSTAENDE
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from writer.anbindung import liste, stile_aus_listen, ist_aufzaehlung
from vcl.oberflaeche.widgets.dialoge.listen import ListenDialog
from vcl.oberflaeche.widgets.dialoge.listen import aufzaehlungen, kachel_bild, nummerierungen
from vcl.oberflaeche.widgets.menues.auswahl import RasterAuswahl, zeilenkachel
from vcl.oberflaeche.widgets.bausteine.zustaende import ausfuehren
from vcl.oberflaeche.widgets.menues.vorschaubilder import textrichtung_zeichner


class TextToolsAbsatz:
    """Befehle „Absatz“ des Reiters „Textwerkzeuge“."""
    def _tt_liste_setzen(self, spec) -> None:
        """Aufzählung/Nummerierung des Objekts: dieselben Angaben wie im Start-Reiter (``core/listen``), ``None`` = keine Liste."""
        self._wa_set(liste=spec or None)

    def _tt_liste_ist(self, aufzaehlung: bool) -> bool:
        """Wahr, wenn eine Liste dieser Art gesetzt ist."""
        spec = self._wa().get("liste")
        if not isinstance(spec, dict):
            return False
        if "ebenen" in spec:
            return ist_aufzaehlung(spec) == aufzaehlung
        return stile_aus_listen().get(spec.get("stil"), ("", None))[1] == aufzaehlung

    def ttPunkte(self, k=None):
        """Bedienaktion »tt Punkte«."""
        self._tt_liste_setzen(None if self._tt_liste_ist(True) else liste("disc"))

    def ttZahlen(self, k=None):
        """Bedienaktion »tt Zahlen«."""
        self._tt_liste_setzen(None if self._tt_liste_ist(False) else liste("dezimal", "", "."))

    def _tt_listenraster(self, art: str, titel: str):
        """Dieselbe Auswahl wie bei Start (alle Aufzählungszeichen und Nummerierungen), gilt für den Text im Objekt."""
        arten = aufzaehlungen() if art == "bullet" else nummerierungen()
        r = RasterAuswahl(self.w, titel=titel, spalten=4, groesse=QSize(96, 68))
        r.kachel("keine", "Keine", kachel_bild(None, QSize(96, 68)))
        for i, spec in enumerate(arten):
            r.kachel(str(i), "", kachel_bild(spec, QSize(96, 68)))
        r.gewaehlt.connect(lambda k: self._tt_liste_setzen(None if k == "keine" else arten[int(k)]))
        r.fuss("Weitere Aufzählungszeichen …" if art == "bullet" else "Weitere Nummerierungen …",
               lambda: self._tt_listendialog("aufzaehlung" if art == "bullet" else "nummerierung"))
        return r

    def _tt_listendialog(self, seite: str) -> None:
        """Listendialog öffnen."""
        d = ListenDialog(self.w, self._wa().get("liste") if isinstance(self._wa().get("liste"), dict) else None, seite=seite)
        if ausfuehren(d):
            self._tt_liste_setzen(d.ergebnis())

    def menue_ttPunkte(self):
        """Klappe „Aufzählungszeichen“."""
        return self._tt_listenraster("bullet", "Aufzählungszeichen")

    def menue_ttZahlen(self):
        """Klappe „Nummerierung“."""
        return self._tt_listenraster("number", "Nummerierung")

    def ttEinzugMehr(self, k=None):
        """Bedienaktion »tt Einzug Mehr«."""
        self._wa_set(einzug=min(8, int(self._wa().get("einzug", 0)) + 1))

    def ttEinzugWeniger(self, k=None):
        """Bedienaktion »tt Einzug Weniger«."""
        self._wa_set(einzug=max(0, int(self._wa().get("einzug", 0)) - 1) or None)

    def ttSortieren(self, k=None):
        """Zeilen des WordArt-Textes sortieren (A–Z, beim nächsten Mal Z–A)."""
        zeilen = str(self._wa().get("text", "")).split("\n")
        auf = sorted(zeilen, key=str.casefold)
        self._wa_set(text="\n".join(auf if zeilen != auf else auf[::-1]))

    def menue_ttTextrichtung(self):
        """Textrichtung wie in der Vorlage (dieselben sechs Einträge mit Bildchen wie bei Start), wirkt auf den Text im Objekt."""
        m = RasterAuswahl(self.w, spalten=1, groesse=QSize(330, 44))
        for art, text in self.TEXTRICHTUNGEN:
            m.kachel(art, text, zeilenkachel(textrichtung_zeichner(art), text, bild_breite=40))
        m.gewaehlt.connect(lambda art: self._wa_set(richtung=None if art == "waagerecht" else art))
        return m

    def _tt_ausr(self, wie):
        """Ausrichtung setzen."""
        self._wa_set(ausr=wie)

    def ttLinks(self, k=None):
        """Bedienaktion »tt Links«."""
        self._tt_ausr("links")

    def ttMitte(self, k=None):
        """Bedienaktion »tt Mitte«."""
        self._tt_ausr("mitte")

    def ttRechts(self, k=None):
        """Bedienaktion »tt Rechts«."""
        self._tt_ausr("rechts")

    def ttBlock(self, k=None):
        """Bedienaktion »tt Block«."""
        self._tt_ausr("block")

    def ttVerteilt(self, k=None):
        """Bedienaktion »tt Verteilt«."""
        self._tt_ausr("verteilt")

    def menue_ttZeilenabstand(self):
        """Klappe „Zeilenabstand“."""
        m = MenueListe()
        for f in ZEILENABSTAENDE:
            m.eintrag(f"{f:g}".replace(".", ","), lambda f=f: self._wa_set(zeilenabstand=f if f != 1.0 else None))
        return m
