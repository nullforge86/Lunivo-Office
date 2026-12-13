"""Absatzbefehle im Text des markierten Textobjekts, die Start bei gewähltem WordArt, Textfeld oder Form aufruft: Aufzählung und Nummerierung,
Einzug, Sortieren und „Verteilt“. Ausrichtung, Zeilenabstand und die Klappen wirken über ``objekt_texteingabe`` direkt; Textrichtung steht in
Seitenlayout."""
from __future__ import annotations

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

    def ttVerteilt(self, k=None):
        """Bedienaktion »tt Verteilt«."""
        self._wa_set(ausr="verteilt")
