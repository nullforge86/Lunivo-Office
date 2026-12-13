"""Klappe des Pfeils am Ende der Schnellzugriffsleiste: „Menüband“ (anzeigen, Gruppennamen, Reiter zentriert) und „Schnellzugriff anpassen“
(Position, Benutzerdefinierte Befehle).

Zeilen und Texte stehen in ``ressourcen/daten/schnellzugriff.json``. Was eine Zeile tut, steht in ``schnellzugriff_aktionen.py``, was sie zeigt,
in ``schnellzugriff_zustaende.py``."""
from __future__ import annotations

from PySide6.QtCore import Qt

from vcl.oberflaeche.widgets.bausteine.skalierung import lade
from vcl.oberflaeche.widgets.menues.dropdown import MenueAnschluss, MenueListe, menue_aus_daten


class SchnellzugriffKlappe:
    """Baut die Klappe ``schnellzugriff`` (über ``Befehle.klappe``)."""

    def menue_schnellzugriff(self) -> MenueListe:
        """Menü, das sich vor jedem Öffnen nach dem aktuellen Stand neu füllt (Haken, gewählte Position, gewählte Befehle)."""
        m = MenueListe()
        m.aboutToShow.connect(lambda: self._schnellzugriff_fuellen(m))
        return m

    def _schnellzugriff_fuellen(self, m: MenueListe) -> None:
        """Die Zeilen der letzten Öffnung samt Untermenüs entfernen und aus den Daten neu bauen."""
        for alt in m.findChildren(MenueListe, options=Qt.FindDirectChildrenOnly):
            alt.deleteLater()
        m.clear()
        menue_aus_daten(m, lade("schnellzugriff")["menue"], MenueAnschluss(
            aktionen={"band": self.schnell_band_zeigen, "gruppennamen": self.schnell_gruppennamen, "zentriert": self.schnell_zentriert,
                      "lage": self.schnell_lage_setzen, "befehl": self.schnell_befehl_umschalten},
            zustaende={"band": self.schnell_band_gezeigt, "gruppennamen": self.schnell_gruppennamen_an, "zentriert": self.schnell_zentriert_an,
                       "lage": self.schnell_lage_jetzt, "befehle": self.schnell_befehle_gewaehlt},
            listen={"befehle": self.schnell_befehle}))
