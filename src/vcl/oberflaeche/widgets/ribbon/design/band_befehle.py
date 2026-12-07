"""Baustein „Entwurf“ (Designs) für ``Befehle`` (``vcl/oberflaeche/fenster/fenster/befehlsliste.py``): setzt Aktionen und Klappen zusammen."""
from __future__ import annotations

from vcl.oberflaeche.widgets.ribbon.design.aktionen import DesignAktionen
from vcl.oberflaeche.widgets.ribbon.design.klappen import DesignKlappen


class DesignBandBefehle(DesignAktionen, DesignKlappen):
    """Alle Befehle des Reiters „Entwurf“."""
    pass
