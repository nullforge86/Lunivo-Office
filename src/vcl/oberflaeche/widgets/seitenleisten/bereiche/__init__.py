"""Tür des Pakets ``vcl.oberflaeche.widgets.seitenleisten.bereiche``: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .anschluss import SeitenleisteBereiche
from .seite import BereichSeite
from .titelmenue import bereiche_menue, bereichstitel

__all__ = ["BereichSeite", "SeitenleisteBereiche", "bereiche_menue", "bereichstitel"]
