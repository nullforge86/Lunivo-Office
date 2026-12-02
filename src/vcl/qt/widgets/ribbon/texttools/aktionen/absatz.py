"""Texttools ▸ Absatz: Aufzählung und Nummerierung, Einzug, Sortieren, Textrichtung, Ausrichtung und Zeilenabstand des markierten Textobjekts."""
from __future__ import annotations

from PySide6.QtCore import QSize

from vcl.qt.fenster.befehle.hauptreiter import ZEILENABSTAENDE
from vcl.qt.widgets.menues.dropdown import MenueListe


class TextToolsAbsatz:
    def _tt_liste_setzen(self, spec) -> None:
        """Aufzählung/Nummerierung des Objekts: dieselben Angaben wie im Start-Reiter (``core/listen``), ``None`` = keine Liste."""
        self._wa_set(liste=spec or None)

    def _tt_liste_ist(self, aufzaehlung: bool) -> bool:
        from writer.anbindung import listen as L
        from writer.anbindung import mehrstufig as M
        spec = self._wa().get("liste")
        if not isinstance(spec, dict):
            return False
        if "ebenen" in spec:
            return M.ist_aufzaehlung(spec) == aufzaehlung
        return L.stile().get(spec.get("stil"), ("", None))[1] == aufzaehlung

    def ttPunkte(self, k=None):
        from writer.anbindung import listen as L
        self._tt_liste_setzen(None if self._tt_liste_ist(True) else L.liste("disc"))

    def ttZahlen(self, k=None):
        from writer.anbindung import listen as L
        self._tt_liste_setzen(None if self._tt_liste_ist(False) else L.liste("dezimal", "", "."))

    def _tt_listenraster(self, art: str, titel: str):
        """Dieselbe Auswahl wie bei Start (alle Aufzählungszeichen und Nummerierungen), gilt für den Text im Objekt."""
        from vcl.qt.widgets.dialoge.dokument import aufzaehlungen, kachel_bild, nummerierungen
        from vcl.qt.widgets.menues.dropdown.auswahl import RasterAuswahl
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
        from vcl.qt.widgets.bausteine.zustaende.geruest.aufbau import ausfuehren
        from vcl.qt.widgets.dialoge.dokument import ListenDialog
        d = ListenDialog(self.w, self._wa().get("liste") if isinstance(self._wa().get("liste"), dict) else None, seite=seite)
        if ausfuehren(d):
            self._tt_liste_setzen(d.ergebnis())

    def menue_ttPunkte(self): return self._tt_listenraster("bullet", "Aufzählungszeichen")

    def menue_ttZahlen(self): return self._tt_listenraster("number", "Nummerierung")

    def ttEinzugMehr(self, k=None): self._wa_set(einzug=min(8, int(self._wa().get("einzug", 0)) + 1))

    def ttEinzugWeniger(self, k=None): self._wa_set(einzug=max(0, int(self._wa().get("einzug", 0)) - 1) or None)

    def ttSortieren(self, k=None):
        """Zeilen des WordArt-Textes sortieren (A–Z, beim nächsten Mal Z–A)."""
        zeilen = str(self._wa().get("text", "")).split("\n")
        auf = sorted(zeilen, key=str.casefold)
        self._wa_set(text="\n".join(auf if zeilen != auf else auf[::-1]))

    def menue_ttTextrichtung(self):
        """Textrichtung wie in der Vorlage (dieselben sechs Einträge mit Bildchen wie bei Start), wirkt auf den Text im Objekt."""
        from vcl.qt.widgets.menues.dropdown.auswahl import RasterAuswahl, zeilenkachel
        from vcl.qt.widgets.bausteine.symbole.medien import textrichtung_zeichner
        m = RasterAuswahl(self.w, spalten=1, groesse=QSize(330, 44))
        for art, text in self.TEXTRICHTUNGEN:
            m.kachel(art, text, zeilenkachel(textrichtung_zeichner(art), text, bild_breite=40))
        m.gewaehlt.connect(lambda art: self._wa_set(richtung=None if art == "waagerecht" else art))
        return m

    def _tt_ausr(self, wie): self._wa_set(ausr=wie)

    def ttLinks(self, k=None): self._tt_ausr("links")

    def ttMitte(self, k=None): self._tt_ausr("mitte")

    def ttRechts(self, k=None): self._tt_ausr("rechts")

    def ttBlock(self, k=None): self._tt_ausr("block")

    def ttVerteilt(self, k=None): self._tt_ausr("verteilt")

    def menue_ttZeilenabstand(self):
        m = MenueListe()
        for f in ZEILENABSTAENDE:
            m.eintrag(f"{f:g}".replace(".", ","), lambda f=f: self._wa_set(zeilenabstand=f if f != 1.0 else None))
        return m
