"""Bearbeiten des Dokumentmodells ohne Qt.

Maßgeblich ist die ``Bearbeitungssitzung`` (kurz ``Sitzung``) über ``core.dokument.Dokument``: Text, Formate, Listen, Tabellen, Objekte, Abschnitte, Zusatzdaten,
Schreibmarke und Auswahl, Schritte mit Rückgängig/Wiederholen und Beobachter. ``SitzungsAenderung`` ist die Änderungsmeldung an die Beobachter.

Tür des Pakets: Aufrufer außerhalb des Pakets importieren nur von hier."""
from __future__ import annotations

__all__ = []
