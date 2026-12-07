"""Speichern-Fenster, Ordnernavigation: Hineingehen, Zurück, Vor, Hoch, Ansicht und Neuer Ordner.

Als Mischklasse vor ``QDialog`` gestellt, von jedem Fenster mit Dateiansicht genutzt (Speichern/Öffnen und Hyperlink). Das Fenster legt
``seitenleiste``, ``leiste`` (Werkzeugzeile) und ``ansichten`` an und ruft einmal ``navigation_vorbereiten()``; ``ordner_gewechselt(pfad)``
kann es überschreiben."""
from __future__ import annotations

import os

from PySide6.QtWidgets import QMessageBox

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.dialoge.dokument.speichern_ordnername import ordner_name_fragen


class Ordnernavigation:
    """Navigation durch Ordner mit Verlauf."""
    def navigation_vorbereiten(self) -> None:
        """Verlauf anlegen."""
        self._zurueck: list[str] = []
        self._vor: list[str] = []
        self.ordner = ""

    def gehe_zu(self, pfad: str, merken: bool = True) -> None:
        """In einen Ordner wechseln."""
        pfad = os.path.abspath(os.path.expanduser(pfad))
        if not os.path.isdir(pfad):
            return
        if merken and self.ordner and pfad != self.ordner:
            self._zurueck.append(self.ordner)
            self._vor.clear()
        self.ordner = pfad
        self.ansichten.wurzel(pfad)
        self.leiste.pfad_zeigen(pfad, self.gehe_zu)
        self.leiste.zustand(bool(self._zurueck), bool(self._vor), pfad != os.path.dirname(pfad))
        self.ordner_gewechselt(pfad)
        self.seitenleiste.markieren(pfad)

    def ordner_gewechselt(self, pfad: str) -> None:
        """Haken für das Fenster, das auf einen Ordnerwechsel reagieren will."""

    def zurueck(self) -> None:
        """Im Verlauf zurück."""
        if self._zurueck:
            self._vor.append(self.ordner)
            self.gehe_zu(self._zurueck.pop(), merken=False)

    def vor(self) -> None:
        """Im Verlauf vor."""
        if self._vor:
            self._zurueck.append(self.ordner)
            self.gehe_zu(self._vor.pop(), merken=False)

    def hoch(self) -> None:
        """In den übergeordneten Ordner."""
        self.gehe_zu(os.path.dirname(self.ordner))

    def ansicht(self, nr: int) -> None:
        """Ansicht wechseln."""
        self.ansichten.zeige(nr)
        self.leiste.ansicht(nr)

    def neuer_ordner(self) -> None:
        """Neuen Ordner anlegen."""
        name = ordner_name_fragen(self)
        if not name:
            return
        if os.sep in name or name in (".", ".."):
            QMessageBox.warning(self, _t("speichern.neuer_ordner"), _t("speichern.der_name_darf_keinen_schraegstrich_entha"))
            return
        try:
            os.mkdir(os.path.join(self.ordner, name))
        except OSError as e:
            QMessageBox.warning(self, _t("speichern.neuer_ordner"), _t("speichern.der_ordner_konnte_nicht_angelegt_werden").format(e.strerror or e))
            return
        self.gehe_zu(os.path.join(self.ordner, name))
