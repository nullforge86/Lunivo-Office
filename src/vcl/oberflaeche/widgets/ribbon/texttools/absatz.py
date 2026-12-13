"""Texttools ▸ Absatz: Aufzählung und Nummerierung, Einzug, Sortieren, Textrichtung, Ausrichtung und Zeilenabstand des markierten Textobjekts.

Die Klappen „Aufzählung“ und „Nummerierung“ sind die des Reiters Start, „Textrichtung“ die des Reiters Seitenlayout: sie wirken bei gewähltem
Textobjekt auf dessen Text."""
from __future__ import annotations

from vcl.oberflaeche.fenster.befehle import ZEILENABSTAENDE
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from writer.anbindung import liste, stile_aus_listen, ist_aufzaehlung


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
        """Textrichtung: dieselbe Klappe wie Seitenlayout ▸ Textrichtung (Blattbilder, aktuelle Richtung markiert, „Textrichtung ändern …“); mit
        markiertem Textfeld, WordArt oder markierter Form wirkt sie auf deren Text. Ohne Genko-Sperre, die nur für den Fließtext gilt."""
        return self.menue_textrichtungKlappe()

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
