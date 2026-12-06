# Lunivo Writer im Überblick

Lunivo Writer ist eine Textverarbeitung für Linux, Windows und macOS. Gebaut ist sie mit Python 3.12 und PySide6 (Qt Widgets). Qt ist eine Programmbibliothek, die die Oberfläche zeichnet, also Fenster, Menüs und Knöpfe. Lunivo läuft also als richtiges Desktop-Programm und nicht im Browser. Deine Dokumente bleiben auf deinem Rechner, und wo sie liegen, entscheidest du selbst. Build-Konfigurationen gibt es für alle drei Systeme. Ob jede einzelne Funktion überall zuverlässig arbeitet, muss aber pro System getestet werden.

> **Zum Entwicklungsstand:** Lunivo setzt und zeichnet Dokumente inzwischen mit einem eigenen Dokumentenkern, der von der Oberflächenbibliothek Qt unabhängig ist. Dieser Umbau ist noch nicht fertig. Ein paar Bandbefehle sind noch nicht angeschlossen und tun im Moment nichts, und sie können sich bis zum Abschluss noch ändern. Das Handbuch beschreibt deshalb an manchen Stellen, was vorgesehen ist. Dass ein Befehl hier steht, heißt nicht, dass er schon funktioniert.

## Schreiben und Prüfen

Im Reiter **Schreibhilfe** findest du Prüfung, Wortvorhersage, AutoKorrektur, Vorlesen, Silbentrennung, Übersetzung und Thesaurus. Die Prüfung sucht nach typischen Fehlern in Rechtschreibung, Grammatik und Zeichensetzung. Was sie findet, erscheint mit Erklärung und Vorschlag in der rechten Seitenleiste neben dem Dokument. Übernommen wird nichts, bevor du es bestätigst.

Mit **F5** blendest du die Seitenleiste ein und aus. **F6** hilft dir herauszufinden, welche Hilfe für deinen aktuellen Arbeitsschritt passt.

KI-Korrektur und Textvorschläge kannst du nutzen, musst du aber nicht. Sie laufen entweder mit einem lokalen Modell über Ollama oder über einen Online-Anbieter, den du selbst einrichtest. Bei einem Online-Anbieter geht der gewählte Text an diesen Anbieter.

## Dokumente und Formate

Lunivo öffnet DOCX, DOTX, DOCM, ODT, FODT, RTF und TXT und speichert DOCX, ODT, RTF und TXT. PDF und PNG gibt es als Export. Alte DOC- und DOT-Dateien, Tabellenkalkulationen und Präsentationen kann Lunivo nicht öffnen. Die Einzelheiten und Grenzen stehen unter [Speichern und Dateiformate](speichern.md).

Es gibt Werkzeuge für Tabellen, Bilder, Formen, Diagramme, Formeln, Formatvorlagen, Kopf- und Fußzeilen, Notizen, Verzeichnisse und Seriendruck. Solange die Umstellung auf den eigenen Dokumentenkern läuft, sind einzelne davon noch eingeschränkt. Wenn ein Format beim Öffnen oder Speichern etwas nicht vollständig übernehmen kann, sagt Lunivo dir Bescheid.

## Oberfläche und Einstellungen

Von Haus aus siehst du acht Reiter: Start, Einfügen, Seitenlayout, Verweise, Überprüfen, Schreibhilfe, Ansicht und Abschnitt. Den Reiter Sendungen kannst du dazuschalten. Wählst du ein Objekt im Dokument aus, etwa ein Bild oder eine Tabelle, kommen passende Kontext-Reiter hinzu. Statt des Registerbands kannst du auch Symbolleisten verwenden. Rechts sitzt die Seitenleiste mit der Schreibhilfe und den KI-Funktionen.

Die Optionen öffnest du mit **F9**. Sie haben sechs Seiten: **Lesen**, **Anzeige**, **Schreiben**, **Speichern**, **Drucken und PDF** sowie **Name und KI**. Jede Änderung gilt sofort.

## Tastenkürzel

| Taste | Funktion |
|---|---|
| `Strg+N`, `Strg+O`, `Strg+S` | Neues Dokument, Öffnen, Speichern |
| `Strg+Umschalt+S` | Speichern unter |
| `Strg+P` | Drucken |
| `Strg+W`, `Strg+Tab` | Dokument schließen, zum nächsten Dokument wechseln |
| `Strg+Z`, `Strg+Y` | Rückgängig, Wiederholen |
| `Strg+F`, `Strg+H` | Suchen, Ersetzen |
| `F3` | Textbaustein einfügen |
| `F4` | Vorlesen |
| `F5` | Seitenleiste ein- oder ausblenden |
| `F6` | Hilfe zur Wahl der Schreibhilfe |
| `F7` | Dokument prüfen |
| `F8` | KI-Korrektur |
| `F9` | Optionen öffnen |

## Weiterlesen

- [Installation](installation.md)
- [Oberfläche](oberflaeche.md)
- [Lesen und Schreiben](lesen-und-schreiben.md)
- [Schreiben und Dokumente](schreiben-und-dokumente.md)
- [Tabellen und Steuerung](tabellen-und-steuerung.md)
- [Prüfung, Vorhersage und KI](pruefung-und-ki.md)
- [Einstellungen](einstellungen.md)
- [Speichern](speichern.md)
- [Dateiformate](formate.md)

---

[Zurück zur README](../../README.md)
