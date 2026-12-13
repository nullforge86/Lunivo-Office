"""Befehle: Kontext-Reiter „Tabellentools“, Gestaltung: Rahmen, Zellausrichtung, Maße, Gitternetz, Textrichtung (Reiter „Tabellenstil“:
``vcl/oberflaeche/widgets/ribbon/tabellenstil``).

Ein Baustein von ``KontextBefehle`` (``vcl/oberflaeche/fenster/befehle/kontextreiter/kontext.py``); nutzt ``_tab`` aus ``TabellenBefehle`` (``tabellen.py``).
Alle Befehle wirken über den ``KernEditor`` auf das Dokumentmodell (Tabellen- und Zellformate)."""
from __future__ import annotations
from writer.funktionen import bearbeiten as _bearbeiten

from vcl.oberflaeche.widgets.dialoge.dokument import EingabeFenster
from vcl.oberflaeche.widgets.dialoge.formatierung import RahmenSchattierungDialog
from vcl.oberflaeche.widgets.bausteine.zustaende import ausfuehren
import writer.referenzwerkzeuge.steuerung as RW
from vcl.oberflaeche.widgets.dialoge.verweise import BeschriftungDialog
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from writer.werte import px_zu_mm as px_to_mm


class TabellenFormatBefehle:
    """Befehle zur Formatierung von Tabellen."""
    def tabelleRahmen(self, k=None):
        """Bedienaktion »tabelle Rahmen«."""
        e, t = self._tab()
        if t:
            e.tabelle_rahmen_umschalten()

    def an_tabelleRahmen(self):
        """Schaltzustand von »tabelle Rahmen«: Wahr, wenn eingeschaltet."""
        e, t = self._tab()
        return bool(t) and e.tabelle_rahmen_an()

    def tabelleRahmenSchattierung(self, k=None):
        """Rechtsklick ▸ Rahmen und Schattierung: der Baustein-Dialog (ohne Reiter Seitenrand), vorbelegt aus Tabelle und Zelle."""
        e, t = self._tab()
        if not t:
            return
        d = RahmenSchattierungDialog(self.w, rahmen=e.tabelle_rahmen_lesen(), fuell=e.zell_fuellung(), mit_seitenrand=False, innen_h=False, fuer=["Tabelle"])
        if ausfuehren(d):
            self._tabelle_rahmen_schattierung_anwenden(e, d.rahmen(), d.schattierung()[0])

    def _tabelle_rahmen_schattierung_anwenden(self, e, linie, fuell) -> None:
        """Rahmen der Tabelle (Linie oder None = ohne) und Füllfarbe der markierten Zellen bzw. der Zelle der Schreibmarke."""
        with _bearbeiten.schritt(e.kennung, "Rahmen und Schattierung"):
            e.tabelle_rahmen_linie(linie)
            e.zellformat({"hintergrund": fuell or None})

    def tabelleBeschriftung(self, k=None, oben: bool = False):
        """„Beschriftung …“ für die Tabelle der Schreibmarke: dasselbe Fenster wie Verweise ▸ Beschriftung (``BeschriftungDialog``),
        Bezeichnung „Tabelle“ vorbelegt, Lage über/unter der Tabelle wählbar (``oben`` stellt „Über“ voreingestellt ein)."""
        import json
        e, t = self._tab()
        if not t:
            return
        try:
            eigene = [str(x) for x in json.loads(self.w.settings.get("verweise/beschriftungen", "[]") or "[]")]
        except (ValueError, TypeError):
            eigene = []
        d = BeschriftungDialog(self.w, eigene, lambda *wahl: RW.verweise_befehle(e.kennung).naechste_nummer(*wahl), objekt=True, label="Tabelle")
        d.pos.setCurrentIndex(1 if oben else 0)
        ok = d.exec()
        if d.eigene != eigene:
            self.w.settings.set("verweise/beschriftungen", json.dumps(d.eigene, ensure_ascii=False))
        if ok:
            r = d.ergebnis()
            RW.verweise_befehle(e.kennung).beschriftung_einfuegen(r["label"], r["oben"], r["nach"], r["ohne"], r["zahl"], r["dicht"], *r["kapitel"])

    def _zelle_ausrichten(self, wo):
        """Zellinhalt senkrecht ausrichten."""
        e, t = self._tab()
        if t:
            e.zell_senkrecht(wo)

    def zelleOben(self, k=None):
        """Bedienaktion »zelle Oben«."""
        self._zelle_ausrichten("oben")

    def zelleMitte(self, k=None):
        """Bedienaktion »zelle Mitte«."""
        self._zelle_ausrichten("mitte")

    def zelleUnten(self, k=None):
        """Bedienaktion »zelle Unten«."""
        self._zelle_ausrichten("unten")

    def _zelle_waagrecht(self, wo):
        """Zellinhalt waagrecht ausrichten."""
        e, t = self._tab()
        if t:
            e.zell_waagrecht(wo)

    def zelleLinks(self, k=None):
        """Bedienaktion »zelle Links«."""
        self._zelle_waagrecht("links")

    def zelleZentriert(self, k=None):
        """Bedienaktion »zelle Zentriert«."""
        self._zelle_waagrecht("mitte")

    def zelleRechts(self, k=None):
        """Bedienaktion »zelle Rechts«."""
        self._zelle_waagrecht("rechts")

    def menue_tabelleAutoAnpassen(self):
        """Menü zur automatischen Anpassung der Tabelle."""
        m = MenueListe()
        m.eintrag("An Inhalt anpassen", lambda: self._tabelle_anpassen("inhalt"))
        m.eintrag("An Fenster anpassen", lambda: self._tabelle_anpassen("fenster"))
        m.eintrag("Spalten gleichmäßig verteilen", lambda: self._tabelle_anpassen("spalten_gleich"))
        m.eintrag("Zeilen gleichmäßig verteilen", lambda: self._tabelle_anpassen("zeilen_gleich"))
        m.eintrag("Feste Spaltenbreite", lambda: self._tabelle_anpassen("fest"))
        m.eintrag("Spaltenbreite festlegen …", self.tabelleBreite)
        return m

    def _tabelle_anpassen(self, art):
        """Tabelle an Inhalt oder Fenster anpassen."""
        e, t = self._tab()
        if t:
            e.tabelle_anpassen(art)

    def tabelleBreite(self, k=None):
        """Breite der Spalte der Schreibmarke in cm festlegen (Eingabe; gesetzt über ``tabelleMasse``)."""
        e, t = self._tab()
        if not t:
            return
        txt, ok = EingabeFenster.getText(self.w, "Spaltenbreite", "Breite in cm:", "3,0")
        try:
            cm = float(txt.replace(",", "."))
        except ValueError:
            return
        if ok and cm > 0:
            self.tabelleMasse(breite_mm=cm * 10)

    def tabelleMasse(self, breite_mm=None, hoehe_mm=None):
        """Band-Zahlenfelder der Tabellentools: Spaltenbreite der Schreibmarke und/oder Mindesthöhe ihrer Zeile in mm setzen."""
        e, t = self._tab()
        if not t:
            return
        with _bearbeiten.schritt(e.kennung, "Tabellenmaße"):
            if breite_mm is not None and breite_mm > 0:
                e.spalte_breite_setzen(float(breite_mm))
            if hoehe_mm is not None and hoehe_mm > 0:
                e.zeile_hoehe_setzen(float(hoehe_mm))

    def tabelleMasseLesen(self):
        """(Breite der Spalte, Höhe der Zeile) der Schreibmarke in mm für die Zahlenfelder des Bandes; ``None`` außerhalb einer Tabelle."""
        e, t = self._tab()
        if not t:
            return None
        gemessen = e.zellmasse()
        if gemessen is None:
            return None
        z, sp = t.tabelle.anker(t.zeile, t.spalte)
        breite = t.tabelle.spaltenbreiten[sp] if t.tabelle.spaltenbreiten[sp] > 0 else gemessen[0]
        return px_to_mm(breite), px_to_mm(gemessen[1])

    def an_tabelleGitternetz(self):
        """Schaltzustand von »tabelle Gitternetz«: Wahr, wenn eingeschaltet."""
        e, t = self._tab()
        return bool(t) and e.tabelle_gitternetz_an()

    def tabelleGitternetz(self, k=None):
        """Gitternetzlinien umschalten: hellgraue gestrichelte Zellränder; wirkt nur bei Tabellen ohne Rahmen."""
        e, t = self._tab()
        if not t:
            return
        if e.tabelle_rahmen_an():
            self.w.lbl_msg.setText("Das Gitternetz wird nur bei Tabellen ohne Rahmen angezeigt.")
            return
        e.tabelle_gitternetz()

    def menue_tabelleTextrichtung(self):
        """Menü der Textrichtung in Zellen."""
        m = MenueListe()
        m.eintrag("Waagrecht (links nach rechts)", lambda: self._tabelle_richtung("ltr"))
        m.eintrag("Rechts nach links", lambda: self._tabelle_richtung("rtl"))
        return m

    def tabelleTextrichtung(self, k=None):
        """Auswahl der Textrichtung der Zelle (waagrecht / rechts nach links)."""
        e, t = self._tab()
        if not t:
            return
        namen = ["Waagrecht (links nach rechts)", "Rechts nach links"]
        n, ok = EingabeFenster.getItem(self.w, "Textrichtung", "Richtung:", namen, 0, False)
        if ok:
            self._tabelle_richtung("ltr" if n == namen[0] else "rtl")

    def _tabelle_richtung(self, richtung):
        """Textrichtung der Zelle der Schreibmarke bzw. aller markierten Zellen setzen."""
        e, t = self._tab()
        if t:
            e.zell_richtung(richtung)
