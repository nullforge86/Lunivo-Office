"""Zeichenformat im Band „Start“: die Zustände der Knöpfe (eingerastet, Symbol)."""
from __future__ import annotations

from writer.anbindung.formatwerte import schrift as schrift_von


class TextZeichenZustaende:
    def an_fett(self):
        return schrift_von(self._zeichen_dict()).weight >= 600

    def an_kursiv(self): return bool(self._zeichen_dict().get("kursiv"))

    def an_unter(self): return bool(self._zeichen_dict().get("unterstrichen") or self._zeichen_dict().get("unter_stil"))

    def an_durchJetzt(self):
        return self.an_betonung() if getattr(self, "_durch_art", "durch") == "betonung" else self.an_durch()

    def symbolname_durchJetzt(self) -> str:
        return next(s for a, _t, s in self._DURCH if a == getattr(self, "_durch_art", "durch"))

    def an_betonung(self):
        return bool(self._zeichen_dict().get("betonung"))

    def an_zeichenumriss(self):
        e = self._zeichen_dict().get("effekt")
        return bool(e.get("kontur")) if isinstance(e, dict) else bool(e) and "kontur" in str(e)

    def an_zeichenschattierung(self):
        return str(self._zeichen_dict().get("marker") or "")[:7].lower() == self.SCHATTIERUNG.lower()

    def an_durch(self): return bool(self._zeichen_dict().get("durchgestrichen"))

    def an_hoch(self): return self._zeichen_dict().get("hoch_tief") == "hoch"

    def an_tief(self): return self._zeichen_dict().get("hoch_tief") == "tief"

    def symbolname_schreibweise(self) -> str:
        wahl = getattr(self, "_aa", "umwandeln")
        return next(s for a, _t, s, _b in self._AA if a == wahl)
