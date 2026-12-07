"""Was in der Seitenleiste „Umschläge“ eingestellt ist (Zustand der Oberfläche, kein Dokumentzustand)."""
from __future__ import annotations

from dataclasses import dataclass

from framework.schnittstellen.datentypen import UmschlagAuftrag

from .werte import LAGE_AUTOMATISCH_CM, MM_JE_CM, STANDARD_FORMAT, STANDARD_ZUFUHR


@dataclass
class UmschlagEingaben:
    """Eingaben des Umschlagdialogs."""
    format_name: str = STANDARD_FORMAT
    empfaenger: str = ""
    absender: str = ""
    weglassen: bool = False
    empfaenger_zeichen: tuple[tuple[str, str | float | bool | None], ...] = ()
    absender_zeichen: tuple[tuple[str, str | float | bool | None], ...] = ()
    empfaenger_links_cm: float = LAGE_AUTOMATISCH_CM
    empfaenger_oben_cm: float = LAGE_AUTOMATISCH_CM
    absender_links_cm: float = LAGE_AUTOMATISCH_CM
    absender_oben_cm: float = LAGE_AUTOMATISCH_CM
    zufuhr: int = STANDARD_ZUFUHR
    oben_bedrucken: bool = True
    drucker: str = ""
    schacht: str = ""                                # Name des Einzugsschachts beim Drucker, "" = Vorgabe des Druckers

    def auftrag(self) -> UmschlagAuftrag:
        """Eingaben als Auftrag für den Umschlag."""
        def mm(cm: float) -> float | None:
            """Zentimeter in Millimeter; negative Werte bedeuten „nicht gesetzt“."""
            return None if cm < 0 else cm * MM_JE_CM
        return UmschlagAuftrag(self.format_name, self.empfaenger, "" if self.weglassen else self.absender, self.empfaenger_zeichen,
                               self.absender_zeichen, mm(self.empfaenger_links_cm), mm(self.empfaenger_oben_cm), mm(self.absender_links_cm),
                               mm(self.absender_oben_cm))

    def einzug_zuruecksetzen(self) -> None:
        """Einzugsangaben auf die Vorgaben zurücksetzen."""
        self.zufuhr, self.oben_bedrucken, self.schacht = STANDARD_ZUFUHR, True, ""
