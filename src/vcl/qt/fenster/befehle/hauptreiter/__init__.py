"""Befehle der Hauptreiter des Bandes.

Tür des Pakets: Aufrufer außerhalb importieren die hier genannten Namen von hier."""
from __future__ import annotations

from .datei import DateiBefehle
from .einfuegen_objekte import EinfuegenObjektBefehle
from .ki import KIBefehle
from .pruefen import PruefenBefehle
from .serien import SerienBefehle
from .text import TextBefehle
from .text_absatz import ZEILENABSTAENDE
from .textzeichen import TextZeichenAktionen
from .textzeichen import TextZeichenDialoge
from .textzeichen import TextZeichenKlappen
from .textzeichen import TextZeichenZustaende
from .ueberpruefen import PruefenAktionen
from .ueberpruefen import PruefenFormular
from .ueberpruefen import PruefenSendungen
from .ueberpruefen import PruefenVergleich
from .ueberpruefen import PruefenZustaende

__all__ = ["DateiBefehle", "EinfuegenObjektBefehle", "KIBefehle", "PruefenBefehle", "SerienBefehle", "TextBefehle", "ZEILENABSTAENDE",
           "TextZeichenAktionen", "TextZeichenDialoge", "TextZeichenKlappen", "TextZeichenZustaende", "PruefenAktionen", "PruefenFormular",
           "PruefenSendungen", "PruefenVergleich", "PruefenZustaende"]
