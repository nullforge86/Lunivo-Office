# Die Einstellungen

Die **Optionen** öffnest du über `☰ Menü → Optionen` oder mit **F9**. Links findest du ein Suchfeld und sechs Bereiche, rechts erscheint die gewählte Seite. Jede Änderung gilt sofort.

| Seite | Inhalt |
|---|---|
| **Lesen** | Lesestufe, Papierton, Abstände, Zeilenfokus und Silbenfarben |
| **Anzeige** | Oberfläche, Lineale, Hilfszeichen, Schrift- und Symbolgröße, Namen unter den Symbolen der Randleisten |
| **Schreiben** | Standardschrift, Sprache, Prüfung und AutoKorrektur |
| **Speichern** | Standardformat, Ordner, Sicherung und Wiederherstellung |
| **Drucken und PDF** | Druckverhalten und PDF-Ausgabe |
| **Name und KI** | Benutzerdaten, KI-Anbieter und gelernte Schreibweisen |

Die Suche findet auch Einstellungen in Gruppen, die gerade eingeklappt sind. Wie die Seiten aufgebaut sind, steht in [Aufbau der Optionen](../architektur/aufbau-optionen.md).

![Optionen, Seite Schreiben: Standardschrift und -größe, Prüfung, AutoKorrektur](../../ressourcen/bilder/qt-optionen-schriften.png)

## Dokumentkennwort

Ein Kennwort richtest du für jedes DOCX-Dokument einzeln ein. Lunivo verschlüsselt dann die Datei, und ohne Kennwort kann auch Lunivo sie nicht mehr öffnen. Zurücksetzen lässt sich ein vergessenes Kennwort nicht.

## Speicherorte

Die Einstellungen liegen in einer JSON-Datei. Wo sie liegt, hängt vom Betriebssystem ab:

| System | Einstellungen | Anwendungsdaten |
|---|---|---|
| Linux | `~/.config/lunivo/einstellungen.json` | `~/.local/share/Lunivo/Lunivo Writer/` |
| Windows | `%APPDATA%/lunivo/einstellungen.json` | `%APPDATA%/Lunivo/Lunivo Writer/` |
| macOS | `~/Library/Application Support/lunivo/einstellungen.json` | `~/Library/Application Support/Lunivo/Lunivo Writer/` |

Unter Linux kannst du die Ordner mit `XDG_CONFIG_HOME` und `XDG_DATA_HOME` verlegen. Deine Dokumente bleiben davon unberührt dort, wo du sie gespeichert hast.

---

[Zurück zur README](../../README.md)
