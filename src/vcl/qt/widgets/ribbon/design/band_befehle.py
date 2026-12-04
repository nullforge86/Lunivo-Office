"""Baustein „Entwurf“ (Designs) für ``Befehle`` (``vcl/qt/fenster/fenster/befehlsliste.py``): setzt Aktionen und Klappen zusammen."""
from __future__ import annotations

from vcl.qt.widgets.ribbon.design.aktionen import DesignAktionen
from vcl.qt.widgets.ribbon.design.klappen import DesignKlappen


class DesignBandBefehle(DesignAktionen, DesignKlappen):
    pass
