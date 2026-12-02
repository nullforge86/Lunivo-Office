# Technische Optimierungsanalyse

> Eine erste Bestandsaufnahme anhand der Dateien im Repository. Sie ist eine Prüfliste nach Dringlichkeit. Der Code wurde dafür nicht vollständig geprüft, und gemessene Laufzeitprobleme stecken nicht dahinter.

## Geprüfte Ausgangspunkte

- `pyproject.toml`: Python 3.12; PySide6/Qt Widgets; optionale Offline-Übersetzung; Ruff ist auf ausgewählte Fehlerregeln begrenzt (`E9`, `F63`, `F7`, `F82`).
- `werkzeuge/pruefungen/architektur_grenze.py`: prüft die Schichtenregeln (`vcl/qt → writer → framework → core`, Qt nur in `vcl/qt`) über den Syntaxbaum. Die bekannte Altlast steht in `architektur_grenze_stand.json` und darf nur sinken.
- `vcl/qt/eingabe/korrektur_dienst.py`: Schreibhilfe führt Prüfungen in einem `QThreadPool` mit maximal einem Worker aus, prüft Dokumentrevisionen und verwirft veraltete Ergebnisse.
- `vcl/qt/fenster/befehle/hauptreiter/datei.py`: öffnet einen Eingabedialog direkt aus dem Bandbefehl. Innerhalb von `vcl/qt` ist das erlaubt, die Trennung von Befehl und Dialog bleibt aber zu prüfen.
- `vcl/qt/fenster/fenster/anwendung.py`: initialisiert die Anwendung und richtet Theme und Barrierefreiheit ein. Als Startpunkt der Oberfläche ist das angemessen.

## Priorisierte Maßnahmen

### P0: Altlast der Sperre abbauen

1. Importe an der Paket-Tür vorbei (`an_paket_vorbei`) auf die `__init__.py` der Pakete umstellen.
2. Veränderbare Werte und `object`/`Any` an Framework-Schnittstellen durch unveränderliche Zustandsbeschreibungen ersetzen.
3. Die verbliebenen Richtungsfehler (`filter → framework`, `vcl → filter`) und dynamischen Importe auflösen.

**Abnahmekriterium:** Jede Zahl in `architektur_grenze_stand.json` sinkt bis 0; neue Verstöße schlagen im Git-Haken fehl.

### P1: Test- und Qualitätsbasis erweitern

1. Bestehende pytest-Sammlung und CI-Läufe als Baseline erfassen.
2. Ruff-Regeln schrittweise erweitern, zunächst ohne pauschale Formatierungsänderungen.
3. Tests für kritische Dokumentpfade ergänzen: öffnen, bearbeiten, speichern, erneut öffnen und exportieren.
4. Fehlerfälle für beschädigte oder nicht unterstützte Dateien abdecken.

**Abnahmekriterium:** Jede Erweiterung der Lint-Regeln und jedes neue Testpaket läuft in CI; bestehende Funktionen bleiben unverändert.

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

1. CI- und Testbaseline dokumentieren.
2. Altlast der Sperre weiter abbauen.
3. Einen kleinen, isolierten Architekturverbesserungsschritt umsetzen.
4. Dokument-Roundtrip-Tests ausbauen.
5. Erst danach Performance- und UI-Optimierungen angehen.

## Noch nicht geprüft

- Testabdeckung und tatsächliche CI-Ergebnisse
- Laufzeitprofile und Speicherprofile
- Vollständige Import-/Export-Kompatibilität
- Plattformverhalten unter Windows und macOS

Dafür muss der gesamte Quellcode genauer angesehen werden, und für Aussagen über Laufzeit und CI braucht es echte Testläufe.
