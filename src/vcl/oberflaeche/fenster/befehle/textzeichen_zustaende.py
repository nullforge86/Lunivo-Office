"""Zeichenformat im Band „Start“: die Zustände der Knöpfe (eingerastet, Symbol)."""
from __future__ import annotations

from writer.anbindung import schrift as schrift_von


class TextZeichenZustaende:
    """Zustände der Bedienelemente der Zeichenformatierung."""
    def an_fett(self):
        """Schaltzustand von »fett«: Wahr, wenn eingeschaltet."""
        return schrift_von(self._zeichen_dict()).weight >= 600

    def an_kursiv(self):
        """Schaltzustand von »kursiv«: Wahr, wenn eingeschaltet."""
        return bool(self._zeichen_dict().get("kursiv"))

    def an_unter(self):
        """Schaltzustand von »unter«: Wahr, wenn eingeschaltet."""
        return bool(self._zeichen_dict().get("unterstrichen") or self._zeichen_dict().get("unter_stil"))

    def an_durchJetzt(self):
        """Schaltzustand von »durch Jetzt«: Wahr, wenn eingeschaltet."""
        return self.an_betonung() if getattr(self, "_durch_art", "durch") == "betonung" else self.an_durch()

    def symbolname_durchJetzt(self) -> str:
        """Symbol zur gewählten Durchstreich-Art."""
        return next(s for a, _t, s in self._DURCH if a == getattr(self, "_durch_art", "durch"))

    def an_betonung(self):
        """Schaltzustand von »betonung«: Wahr, wenn eingeschaltet."""
        return bool(self._zeichen_dict().get("betonung"))

    def an_zeichenumriss(self):
        """Schaltzustand von »zeichenumriss«: Wahr, wenn eingeschaltet."""
        e = self._zeichen_dict().get("effekt")
        return bool(e.get("kontur")) if isinstance(e, dict) else bool(e) and "kontur" in str(e)

    def an_zeichenschattierung(self):
        """Schaltzustand von »zeichenschattierung«: Wahr, wenn eingeschaltet."""
        return str(self._zeichen_dict().get("marker") or "")[:7].lower() == self.SCHATTIERUNG.lower()

    def an_durch(self):
        """Schaltzustand von »durch«: Wahr, wenn eingeschaltet."""
        return bool(self._zeichen_dict().get("durchgestrichen"))

    def an_hoch(self):
        """Schaltzustand von »hoch«: Wahr, wenn eingeschaltet."""
        return self._zeichen_dict().get("hoch_tief") == "hoch"

    def an_tief(self):
        """Schaltzustand von »tief«: Wahr, wenn eingeschaltet."""
        return self._zeichen_dict().get("hoch_tief") == "tief"

    def symbolname_schreibweise(self) -> str:
        """Symbol zur gewählten Schreibweise."""
        wahl = getattr(self, "_aa", "umwandeln")
        return next(s for a, _t, s, _b in self._AA if a == wahl)
