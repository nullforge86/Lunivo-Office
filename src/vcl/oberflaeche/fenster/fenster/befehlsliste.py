"""Befehle des Bandes: Aktionsname aus register.json → Funktion.

Ein Name, den es hier nicht gibt, bleibt im Band sichtbar, aber ausgegraut — mit dem Hinweis,
dass er in der nativen Fassung noch fehlt. So entsteht die Liste dessen, was noch zu tun ist,
von selbst (siehe `fehlende()`), und nichts steht als Attrappe da.

Konvention: Methode `name(self, knopf=None)`; `w.xyz` heißt `w_xyz`.
Zustand eines Schalters: Methode `an_name(self) -> bool`.
Klappe (Pfeilmenü): Methode `menue_name(self) -> QMenu`.
"""
from __future__ import annotations

import json
from PySide6.QtGui import QCursor
from vcl.oberflaeche.widgets.ribbon.ansicht import AnsichtBandBefehle
from vcl.oberflaeche.widgets.ribbon.bearbeiten import BearbeitenBandBefehle
from vcl.oberflaeche.fenster.befehle import DateiBefehle
from vcl.oberflaeche.widgets.ribbon.einfuegen import EinfuegenBandBefehle
from vcl.oberflaeche.fenster.befehle import KIBefehle
from vcl.oberflaeche.widgets.ribbon.ueberpruefen import UeberpruefenBandBefehle
from vcl.oberflaeche.widgets.ribbon.kopffuss import KopfFussBandBefehle
from vcl.oberflaeche.widgets.ribbon.tabellenstil import TabellenStilBandBefehle
from vcl.oberflaeche.widgets.ribbon.tabellentools import TabellenToolsBandBefehle
from vcl.oberflaeche.widgets.ribbon.diagramm import DiagrammBandBefehle
from vcl.oberflaeche.fenster.befehle import KontextBefehle
from vcl.oberflaeche.fenster.befehle import PruefenBefehle
from vcl.oberflaeche.widgets.ribbon.abschnitte import AbschnitteBandBefehle
from vcl.oberflaeche.widgets.ribbon.design import DesignBandBefehle
from vcl.oberflaeche.widgets.ribbon.seitenhintergrund import SeitenhintergrundBandBefehle
from vcl.oberflaeche.widgets.ribbon.seitenlayout import SeitenlayoutBandBefehle
from vcl.oberflaeche.fenster.befehle import TextBefehle
from vcl.oberflaeche.fenster.befehle import BildToolsBefehle
from vcl.oberflaeche.fenster.befehle import DiagrammToolsBefehle
from vcl.oberflaeche.fenster.befehle import FormToolsBefehle
from vcl.oberflaeche.fenster.befehle import SmartArtKnotenZustand
from vcl.oberflaeche.fenster.befehle import SmartArtToolsBefehle
from vcl.oberflaeche.widgets.ribbon.texttools import TextToolsBandBefehle

from vcl.oberflaeche.widgets.ribbon.verweise import VerweiseBandBefehle
from vcl.oberflaeche.fenster.befehle import FreiMenue, farbfeld  # noqa: F401  (andere Module holen sie hier)
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe


class Befehle(AnsichtBandBefehle, BearbeitenBandBefehle, BildToolsBefehle, DateiBefehle, DiagrammBandBefehle, DiagrammToolsBefehle, EinfuegenBandBefehle, FormToolsBefehle, KIBefehle, UeberpruefenBandBefehle, KopfFussBandBefehle, KontextBefehle, PruefenBefehle, SeitenlayoutBandBefehle, SeitenhintergrundBandBefehle, DesignBandBefehle, AbschnitteBandBefehle, SmartArtKnotenZustand, SmartArtToolsBefehle, TabellenStilBandBefehle, TabellenToolsBandBefehle, TextBefehle,TextToolsBandBefehle, VerweiseBandBefehle):
    """Alle Befehle des Bandes. Die Grundfunktionen (Aktion suchen, ausführen, Zustand) stehen hier, die Befehle selbst in ``vcl/oberflaeche/fenster/befehle/`` (``hauptreiter/``, ``kontextreiter/``) und je Reiter in ``vcl/oberflaeche/widgets/ribbon/``."""

    def __init__(self, win):
        """Baut Befehle auf."""
        self.w = win
        self._laufend: list[tuple] = []          # (Name, Knopf) der Befehle, die gerade laufen — ein Fenster in der Seitenleiste hält seinen Befehl offen


    # ---- Hilfen --------------------------------------------------------------------
    @property
    def ed(self):
        """Aktueller Editor."""
        return self.w.current_editor()


    @staticmethod
    def _teile(name: str):
        """'w.setzePapier:["a4"]' → ('w_setzePapier', ['a4'])"""
        basis, _, rest = name.partition(":")
        return basis.replace(".", "_"), (json.loads(rest) if rest else [])


    def hat(self, name: str) -> bool:
        """Wahr, wenn es den Befehl gibt."""
        return callable(getattr(self, self._teile(name)[0], None))


    def tun(self, name: str, knopf=None):
        """Befehl nach Namen ausführen."""
        basis, args = self._teile(name)
        f = getattr(self, basis, None)
        if callable(f):
            self._laufend.append((name, knopf))
            try:
                return f(knopf, *args)
            finally:
                self._laufend.pop()


    def befehlstiefe(self) -> int:
        """Wie viele Befehle gerade ineinander laufen (ein Befehl, der ein Fenster in der Seitenleiste zeigt, läuft, bis es zu ist)."""
        return len(self._laufend)


    def laufender_befehl(self, ab: int) -> tuple | None:
        """Der äußerste Befehl, der nach den ersten ``ab`` begonnen hat, als (Name, Knopf) — None, wenn seither keiner begann."""
        return self._laufend[ab] if len(self._laufend) > ab else None


    def zustand(self, name: str):
        """Schaltzustand zum Befehl."""
        basis, _ = self._teile(name)
        f = getattr(self, "an_" + basis, None)
        return bool(f()) if callable(f) else None


    def kann(self, name: str):
        """Ob der Befehl gerade geht (Befehl ``kann_<name>``); ``None``: keine eigene Bedingung."""
        basis, _ = self._teile(name)
        f = getattr(self, "kann_" + basis, None)
        return bool(f()) if callable(f) else None


    def band_feld(self, name: str):
        """Ein Eingabefeld fürs Band (Befehl ``feld_<name>``)."""
        f = getattr(self, "feld_" + name, None)
        return f() if callable(f) else None


    def symbolname(self, name: str) -> str | None:
        """Symbol, das ein Knopf nach seiner letzten Wahl zeigt (Befehl ``symbolname_<name>``); ``None``: der Knopf behält seins."""
        basis, _ = self._teile(name)
        f = getattr(self, "symbolname_" + basis, None)
        return f() if callable(f) else None


    def haken_wert(self, item: dict) -> bool | None:
        """Haken eines Menüpunkts: Zustandsfrage des Menüeintrags (z. B. w.randVorgabeJetzt) gegen sein Argument."""
        g = item.get("haken")
        if not isinstance(g, str):
            return None
        f = getattr(self, self._teile(g)[0], None)
        if not callable(f):
            return None
        wert = f()
        _, args = self._teile(item.get("tun", ""))
        n = item.get("name")
        if g.endswith("querJetzt"):
            return bool(wert) if n == "Querformat" else not wert
        return (wert == args[0]) if args else bool(wert)


    _TRAEGE_KLAPPEN = frozenset({"texteffekteKlappe"})       # Menüs mit vielen gerenderten Vorschauen: erst beim Aufklappen bauen

    def klappe(self, name: str):
        """Klappmenü zum Befehl."""
        f = getattr(self, "menue_" + name.replace(".", "_"), None)
        if not callable(f):
            return None
        if name in self._TRAEGE_KLAPPEN:
            return self._traege_klappe(f)
        return f()

    def hat_klappe(self, name: str) -> bool:
        """Wahr, wenn es das Klappmenü gibt – ohne es zu bauen (Galerien rendern beim Bauen alle Vorschauen)."""
        return callable(getattr(self, "menue_" + name.replace(".", "_"), None))

    @staticmethod
    def _traege_klappe(bauer):
        """Leeres Menü mit Platzhalterzeile; beim ersten Aufklappen wird es mit dem echten Inhalt gefüllt."""
        huelle = MenueListe()
        huelle.addAction("…")

        def fuellen():
            """Menü erst beim ersten Öffnen aufbauen."""
            huelle.aboutToShow.disconnect(fuellen)
            echt = bauer()
            huelle.clear()
            for a in echt.actions():
                huelle.addAction(a)
            huelle._echt = echt                               # hält die Untermenüs am Leben
        huelle.aboutToShow.connect(fuellen)
        return huelle


    def _popup(self, menue) -> None:
        """Menü an der Mausposition zeigen (eigene Stelle, damit Tests es abfangen können)."""
        menue.exec(QCursor.pos())


    def fehlende(self, namen) -> list[str]:
        """Namen, zu denen es keinen Befehl gibt."""
        return sorted(n for n in namen if not self.hat(n))

