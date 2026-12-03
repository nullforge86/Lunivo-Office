"""Bearbeiten des Dokumentmodells ohne Qt.

Maßgeblich ist die ``Bearbeitungssitzung`` (kurz ``Sitzung``) über ``core.dokument.Dokument``: Text, Formate, Listen, Tabellen, Objekte, Abschnitte, Zusatzdaten,
Schreibmarke und Auswahl, Schritte mit Rückgängig/Wiederholen und Beobachter. ``SitzungsAenderung`` ist die Änderungsmeldung an die Beobachter.

Tür des Pakets: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

from .einfuegen_hilfen import WORDART_VORLAGEN
from .texteingabe import NICHT_ERSETZEN, alle_absaetze, tippformat_bei
from .verlauf import BearbeitungsFehler, Aenderung as SitzungsAenderung, schritt
from .formatbearbeitung import FormatTeil
from .abschnittsbearbeitung import AbschnittTeil, KOPF_FUSS

__all__ = ["BearbeitungsFehler", "NICHT_ERSETZEN", "SitzungsAenderung", "WORDART_VORLAGEN", "alle_absaetze", "schritt", "tippformat_bei",
           "FormatTeil", "AbschnittTeil", "KOPF_FUSS"]
