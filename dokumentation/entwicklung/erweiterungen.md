# Optionale Erweiterungen

Lunivo startet und läuft auch ohne zusätzliche Stimmen, Schriften, LanguageTool oder KI-Anbieter. Erweiterungen installierst du getrennt, und sie liegen außerhalb des Projektordners.

| Erweiterung | Wofür | Einrichtung |
|---|---|---|
| **LanguageTool** | zusätzliche Grammatikprüfung über „Gründlich prüfen“ | LanguageTool samt Java in den Unterordner `languagetool/` des Anwendungsdatenordners legen (siehe [Speicherorte](../benutzerhandbuch/einstellungen.md)) |
| **Piper-Stimmen** | aufgenommene Stimmen zum Vorlesen | `./skripte/stimme-holen.sh`, die Stimmen arbeiten offline |
| **Leseschriften** | OpenDyslexic, Lexend und Atkinson Hyperlegible | `./skripte/schrift-holen.sh`, installiert nur für deinen Benutzer |
| **Argos Translate** | Übersetzen ohne Internet | das optionale Python-Extra `offline` und passende Sprachpakete |
| **Ollama** | KI-Aufgaben mit einem lokalen Modell | Ollama und ein Modell selbst installieren, dann in Lunivo auswählen |
| **Dokumentensuche** | eigene Dokumente im KI-Chat als Quellen nutzen | in den KI-Einstellungen im Reiter „Dokumente“ Ordner freigeben, mehr ist nicht zu installieren |
| **Online-KI** | Korrektur, Vorschläge und Übersetzung über einen Anbieter | Anbieter und deinen API-Schlüssel in den KI-Einstellungen eintragen |

LanguageTool läuft als eigener Prozess auf deinem Rechner und schickt den Text nirgendwohin. Bei Online-KI dagegen geht der Text an den Anbieter, den du ausgewählt hast.

Stimmen und Schriften holst du unter Linux mit den Skripten im Projekt. Bevor sie etwas herunterladen, zeigen sie dir, was sie holen und wohin. Mit `--weg` entfernen sie es wieder.

---

[Zurück zur README](../../README.md)
