"""Befehle der Funktion „Ansicht“, die den Editor betreffen: Zoom, ausgeblendeter Text, Marken und Gliederung. Der Editor kommt über den ``EditorPort``
herein; Meldungen gehen als Ereignis an den ``Melder``. Fenster, Band und Dialoge sind Sache der Oberfläche."""
from __future__ import annotations

from framework.schnittstellen.datentypen import Art, Ereignis
from framework.schnittstellen.anzeigeports import EditorPort
from framework.ereignisse import Melder

GLIEDERUNG_AN = "Gliederung: nur Überschriften. Alt+Umschalt+←/→ ändert die Ebene."
GLIEDERUNG_AUS = "Gliederung beendet."


class AnsichtBefehle:
    """Befehle der Ansicht: Zoom, Gliederung, Marken und versteckter Text."""
    def __init__(self, editor: EditorPort, melder: Melder):
        """Befehle über dem Editor-Port anlegen."""
        self._e = editor
        self._melder = melder

    # ---- Zoom -----------------------------------------------------------------------------------------------------------------
    def zoom(self) -> float:
        """Aktueller Zoomfaktor."""
        return float(self._e.zoom)

    def zoom_um(self, faktor: float) -> None:
        """Zoom mit dem Faktor multiplizieren."""
        self._e.zoom_setzen(self._e.zoom * faktor)

    def zoom_setzen(self, wert: float) -> None:
        """Zoomfaktor setzen."""
        self._e.zoom_setzen(wert)

    # ---- Text -----------------------------------------------------------------------------------------------------------------
    def ausblenden_umschalten(self) -> None:
        """Markierten Text als „ausgeblendet“ formatieren (Strg+Umschalt+H)."""
        self._e.versteckt_setzen(not self._e.ist_versteckt())

    def ausgeblendet(self) -> bool:
        """Wahr, wenn versteckter Text ausgeblendet ist."""
        return bool(self._e.ist_versteckt())

    def marken_an(self) -> bool:
        """Wahr, wenn Formatierungsmarken angezeigt werden."""
        return bool(self._e.marken)

    # ---- Gliederung -------------------------------------------------------------------------------------------------------------
    def gliederung_an(self) -> bool:
        """Wahr, wenn die Gliederungsansicht eingeschaltet ist."""
        return bool(self._e.gliederung)

    def gliederung_umschalten(self) -> bool:
        """Gliederungsansicht umschalten; liefert den neuen Zustand."""
        neu = not self._e.gliederung
        self._e.gliederung_setzen(neu)
        self._melder.melden(Ereignis(Art.MELDUNG, GLIEDERUNG_AN if neu else GLIEDERUNG_AUS, {"dauer_ms": 5000}))
        return neu
