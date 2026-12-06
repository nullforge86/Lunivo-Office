# Technische Optimierungsanalyse

> Eine erste Bestandsaufnahme anhand der Dateien im Repository. Sie ist eine Prüfliste nach Dringlichkeit. Der Code wurde dafür nicht vollständig geprüft, und gemessene Laufzeitprobleme stecken nicht dahinter.

## Geprüfte Ausgangspunkte

- `pyproject.toml`: Python 3.12; PySide6/Qt Widgets; optionale Offline-Übersetzung; Ruff ist auf ausgewählte Fehlerregeln begrenzt (`E9`, `F63`, `F7`, `F82`).
- Die Schichtenregeln (`vcl/oberflaeche → writer → framework → core`, Qt nur in `vcl/oberflaeche`) werden über den Syntaxbaum geprüft. Die bekannte Altlast darf nur sinken.
- `vcl/oberflaeche/eingabe/korrektur_dienst.py`: Schreibhilfe führt Prüfungen in einem `QThreadPool` mit maximal einem Worker aus, prüft Dokumentrevisionen und verwirft veraltete Ergebnisse.
- `vcl/oberflaeche/fenster/befehle/hauptreiter/datei.py`: öffnet einen Eingabedialog direkt aus dem Bandbefehl. Innerhalb von `vcl/oberflaeche` ist das erlaubt, die Trennung von Befehl und Dialog bleibt aber zu prüfen.
- `vcl/oberflaeche/fenster/fenster/anwendung.py`: initialisiert die Anwendung und richtet Theme und Barrierefreiheit ein. Als Startpunkt der Oberfläche ist das angemessen.

## Priorisierte Maßnahmen

### P0: Altlast der Sperre abbauen

1. Importe an der Paket-Tür vorbei (`an_paket_vorbei`) auf die `__init__.py` der Pakete umstellen.
2. Veränderbare Werte und `object`/`Any` an Framework-Schnittstellen durch unveränderliche Zustandsbeschreibungen ersetzen.
3. Die verbliebenen Richtungsfehler (`filter → framework`, `vcl → filter`) und dynamischen Importe auflösen.

**Abnahmekriterium:** Jede Zahl der Altlast sinkt bis 0.

### P1: Qualitätsbasis erweitern

1. Ruff-Regeln schrittweise erweitern, zunächst ohne pauschale Formatierungsänderungen.
2. Fehlerfälle für beschädigte oder nicht unterstützte Dateien abdecken.

**Abnahmekriterium:** Bestehende Funktionen bleiben unverändert.

### P1: Schreibhilfe robust halten

1. Tests für verspätete Worker-Ergebnisse, Dokumentwechsel und schnelle Folgeänderungen ergänzen.
2. Prüfen, ob Worker-Ergebnisse nach dem Schließen/Wechseln eines Dokuments sicher ignoriert werden.
3. Fehlerzustände und Statusmeldungen der Hintergrundprüfung testen.
4. Performance nur anhand repräsentativer Dokumente messen, bevor Caching oder Parallelisierung geändert wird.

**Abnahmekriterium:** Keine veralteten Prüfergebnisse werden auf einen geänderten Dokumentstand angewendet; UI bleibt während der Prüfung bedienbar.

### P2: Formatkompatibilität und Performance

1. DOCX-/ODT-/RTF-Roundtrip-Testfälle anhand realitätsnaher Beispieldokumente ausbauen.
2. Tabellen, Bilder, Kopf-/Fußzeilen, Listen und Formatvorlagen separat prüfen.
3. Startzeit, Speicherverbrauch und Reaktionszeit bei großen Dokumenten messen.
4. Optimierungen erst nach Profiling umsetzen.

**Abnahmekriterium:** Keine Regression in den dokumentierten Formatfällen; Performanceänderungen sind mit Vorher-/Nachher-Messungen belegt.

## Empfohlene Reihenfolge

1. Altlast der Sperre weiter abbauen.
2. Einen kleinen, isolierten Architekturverbesserungsschritt umsetzen.
3. Erst danach Performance- und UI-Optimierungen angehen.
