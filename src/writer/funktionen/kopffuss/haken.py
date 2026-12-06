"""Die vier Haken im Reiter „Kopf- und Fußzeile“ nach der Vorlage, als Daten: (Schlüssel, Beschriftung) je Spalte."""
from __future__ import annotations

ERSTE_SEITE, GERADE_UNGERADE = "erste", "gerade"
KOPF, FUSS = "kopf", "fuss"

SEITEN = ((ERSTE_SEITE, "Erste Seite anders"), (GERADE_UNGERADE, "Gerade/ungerade anders"))
VERKNUEPFT = ((KOPF, "Verknüpft mit vorheriger Kopfzeile"), (FUSS, "Verknüpft mit vorheriger Fußzeile"))
