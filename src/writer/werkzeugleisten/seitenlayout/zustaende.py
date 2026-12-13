"""Zustände des Reiters „Seitenlayout“: was gerade gilt (``w_…Jetzt``) und welche Schalter gedrückt sind (``an_…``).

``self.w`` ist das Hauptfenster, ``self.ed`` der Editor; die festen Werte kommen aus ``SeitenlayoutWerte``."""
from __future__ import annotations

from writer.anbindung import thema
from writer.anbindung import richtung as richtung_von


class SeitenlayoutZustaende:
    """Zustände der Bedienelemente im Reiter Seitenlayout."""
    def galerie_randVorgaben(self):
        """Die Randvorgaben der Galerie im Band: ``[(art, Beschriftung), ...]``."""
        return list(self.RAND_TEXTE)

    def w_randVorgabeJetzt(self):
        """Aktuell gewählte Randvorgabe."""
        t = self.w.current_tab()
        if not t:
            return ""
        p = t.editor.abschnitt_seite()
        ist = tuple(round(x) for x in (p.margin_top_mm, p.margin_bottom_mm, p.margin_left_mm, p.margin_right_mm))
        for art, v in self.RAND.items():
            if ist == v:
                return art
        return ""

    def w_spaltenJetzt(self):
        """Anzahl der Spalten des Abschnitts."""
        t = self.w.current_tab()
        return t.editor.abschnitt_seite().spalten if t else 1

    def w_papierJetzt(self):
        """Aktuell gewähltes Papierformat."""
        t = self.w.current_tab()
        if not t:
            return ""
        a, b = sorted((round(t.editor.abschnitt_seite().width_mm), round(t.editor.abschnitt_seite().height_mm)))
        for art, (x, y) in self.PAPIER.items():
            if (a, b) == tuple(sorted((x, y))):
                return art
        return ""

    def w_querJetzt(self):
        """Wahr, wenn der Abschnitt im Querformat ist."""
        t = self.w.current_tab()
        return bool(t) and t.editor.abschnitt_seite().landscape

    def w_themaJetzt(self):
        """Aktuell gewähltes Thema."""
        return thema(self.w.settings)

    def _ohne_zeilennr(self) -> bool:
        """Wahr, wenn für den Absatz keine Zeilennummern gelten."""
        return self.ed.absatz_option("ohne_zeilennr")

    def zeilennummernJetzt(self):
        """Zeilennummern des Abschnitts an der Schreibmarke: ``None`` (keine) oder der Neubeginn ("", "seite", "abschnitt")."""
        p = self.ed.page if self.ed else None
        return p.zeilennummern_neu if p and p.zeilennummern else None

    def zeilennummernAngaben(self) -> dict:
        """Alle Angaben der Zeilennummern des Abschnitts für das Fenster „Zeilennummer-Optionen“ (Schlüssel wie ``zeilennummern_einstellen``)."""
        p = self.ed.page
        return {"an": p.zeilennummern, "neu": p.zeilennummern_neu, "start": p.zeilennummern_start, "intervall": p.zeilennummern_intervall,
                "abstand_mm": p.zeilennummern_abstand_mm}

    def an_zeilennummernLeere(self):
        """Schaltzustand von „Zeilennummern für leere Zeilen verstecken“."""
        return bool(self.ed and self.ed.page.zeilennummern_leere_verstecken)

    def an_zeilennummern(self):
        """Schaltzustand von »zeilennummern«: Wahr, wenn eingeschaltet."""
        return bool(self.ed and self.ed.page.zeilennummern)

    def an_silbentrennung(self):
        """Schaltzustand von »silbentrennung«: Wahr, wenn eingeschaltet."""
        return bool(self.ed and self.ed.page.silbentrennung)

    def an_textrichtung(self):
        """Schaltzustand von »textrichtung«: Wahr, wenn eingeschaltet."""
        return bool(self.ed and richtung_von(self.ed.absatzformat()) == "rtl")
