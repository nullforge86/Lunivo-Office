"""Anschluss der Seite „Umschläge“ an die rechte Seitenleiste: beim ersten Zeigen bauen, danach wieder zeigen (die Eingaben bleiben)."""
from __future__ import annotations

from .panel import UmschlagPanel


class SeitenleisteUmschlag:
    """Umschlagbereich der Seitenleiste."""
    _umschlag: UmschlagPanel | None = None

    def zeige_umschlag(self) -> None:
        """Umschlagbereich zeigen."""
        if self._umschlag is None:
            self._umschlag = UmschlagPanel(self.fenster)
            self._umschlag.schliessen.connect(lambda: self.zeige_bereich(0))
            self.stapel.addWidget(self._umschlag)
        self.zeige_bereich(self.stapel.indexOf(self._umschlag))
        self._umschlag.empfaenger.setFocus()

    def umschlag_vorn(self) -> bool:
        """Steht die Seite „Umschläge“ gerade vorn?"""
        return self._umschlag is not None and self.stapel.currentWidget() is self._umschlag
