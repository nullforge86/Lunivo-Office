# Lunivo Writer im Überblick

Lunivo Writer ist eine Textverarbeitung für Linux, Windows und macOS. Gebaut ist sie mit Python 3.12 und PySide6 (Qt Widgets). Qt ist eine Programmbibliothek, die die Oberfläche zeichnet, also Fenster, Menüs und Knöpfe. Lunivo läuft also als richtiges Desktop-Programm und nicht im Browser. Deine Dokumente bleiben auf deinem Rechner, und wo sie liegen, entscheidest du selbst.

> **Zum Entwicklungsstand:** Lunivo ist noch in Entwicklung. Ein paar Bandbefehle sind noch nicht angeschlossen und tun im Moment nichts, und sie können sich noch ändern. Das Handbuch beschreibt deshalb an manchen Stellen, was vorgesehen ist. Dass ein Befehl hier steht, heißt nicht, dass er schon funktioniert.

## Schreiben und Prüfen

Im Reiter **Schreibhilfe** findest du Prüfung, Wortvorhersage, AutoKorrektur, Vorlesen, Silbentrennung, Übersetzung und Thesaurus. Die Prüfung erkennt unter anderem häufige Wortverwechslungen, doppelte Wörter und bestimmte Fehler in Rechtschreibung, Grammatik und Zeichensetzung. Was sie findet, erscheint mit Erklärung und Vorschlag in der rechten Seitenleiste neben dem Dokument. Übernommen wird nichts, bevor du es bestätigst. Anders ist es bei Korrekturbefehlen, die du ausdrücklich startest: Die dürfen den Text direkt ändern. Wer es gründlicher will, kann zusätzlich LanguageTool lokal einbinden.

![Reiter Schreibhilfe: Wellenlinie im Text, rechts die Karte mit dem Fund „wiedersprechen“ und den Knöpfen Zeigen und Ändern](../../ressourcen/bilder/schreibhilfe.png)

![Dieselbe Ansicht im dunklen Thema](../../ressourcen/bilder/schreibhilfe-dunkel.png)

Mit **F5** blendest du die Seitenleiste ein und aus. **F6** hilft dir herauszufinden, welche Hilfe für deinen aktuellen Arbeitsschritt passt.

KI-Korrektur und Textvorschläge kannst du nutzen, musst du aber nicht. Sie laufen entweder mit einem lokalen Modell über Ollama oder über einen Online-Anbieter, den du selbst einrichtest. Bei einem Online-Anbieter geht der gewählte Text an diesen Anbieter. Übersetzen geht auch ohne KI, nämlich mit Argos Translate und den passenden Sprachpaketen. Mehr dazu unter [Prüfung, Vorhersage und KI](pruefung-und-ki.md).

## Lesen und Vorlesen

Unter **Optionen → Lesen** stellst du Lesestufe, Papierton, Buchstaben- und Wortabstand, Zeilenluft und Zeilenfokus ein. Die Ansicht ändert sich sofort mit. Beim Drucken bleiben Papierfarbe und die übrigen Bildschirmhilfen außen vor.

![Optionen, Seite Lesen: Lesestufe mit Vorschau, darunter Papierton, Buchstaben- und Wortabstand, Zeilenluft](../../ressourcen/bilder/optionen-lesehilfe.png)

Für leichteres Lesen kannst du die Schriften **OpenDyslexic**, **Lexend** und **Atkinson Hyperlegible** installieren. Fehlen sie, nimmt Lunivo die Schriften, die auf deinem System vorhanden sind.

**F4** liest den Text oder deine Markierung vor. Hast du keine Piper-Stimme eingerichtet, nimmt Lunivo die Stimmen, die dein System mitbringt.

Wie du Schriften und Stimmen installierst, steht unter [Optionale Erweiterungen](../README.md#optionale-erweiterungen).

## Dokumente

Jedes Dokument öffnet Lunivo in einem eigenen Reiter. Ein weiteres Fenster öffnest du über **Ansicht → Fenster → Neues Fenster**. Papierformat, Seitenränder, Kopf- und Fußzeilen, Abschnitte und Formatvorlagen gehören immer zum jeweiligen Dokument.

Unter `☰ Menü → Neu` legst du ein leeres Dokument an oder suchst dir eine Vorlage aus. Es gibt Werkzeuge für Tabellen, Bilder, Formen, Diagramme, Formeln, Formatvorlagen, Kopf- und Fußzeilen, Fuß- und Endnoten, Verzeichnisse und Seriendruck. Einzelne davon sind noch eingeschränkt. Was an einer Stelle gerade nicht geht, ist in der Oberfläche grau.

Im **☰ Menü** stehen bis zu zwölf Dokumente, die du zuletzt geöffnet hast. Gemerkt wird nur der Dateipfad. Hast du eine Datei inzwischen verschoben oder gelöscht, findet Lunivo sie dort nicht mehr.

![Das Datei-Menü mit Informationen zum Dokument](../../ressourcen/bilder/datei.png)

![Das Datei-Menü im dunklen Thema](../../ressourcen/bilder/datei-dunkel.png)

## Dateiformate und Drucken

Lunivo öffnet DOCX, DOTX, DOCM, ODT, FODT, RTF und TXT und speichert DOCX, ODT, RTF und TXT. PDF und PNG gibt es nur als Export. Alte DOC- und DOT-Dateien, Tabellenkalkulationen und Präsentationen kann Lunivo nicht öffnen. Wenn ein Format beim Öffnen oder Speichern etwas nicht vollständig übernehmen kann, sagt Lunivo dir Bescheid. Die Einzelheiten und Grenzen stehen unter [Speichern und Dateiformate](speichern.md).

Die Druckvorschau zeigt die Seiten so, wie Lunivo sie berechnet hat. Im Druckfenster wählst du Drucker, Seitenbereich, Anzahl der Kopien und weitere Optionen. Du kannst auch direkt als PDF exportieren.

## Oberfläche und Einstellungen

Von Haus aus siehst du acht Reiter: Start, Einfügen, Seitenlayout, Verweise, Überprüfen, Schreibhilfe, Ansicht und Abschnitt. Den Reiter Sendungen kannst du dazuschalten. Wählst du ein Objekt im Dokument aus, etwa ein Bild oder eine Tabelle, kommen passende Kontext-Reiter hinzu. Statt des Registerbands kannst du auch Symbolleisten verwenden. Rechts sitzt die Seitenleiste mit der Schreibhilfe und den KI-Funktionen.

Die Optionen öffnest du mit **F9**. Sie haben sechs Seiten: **Lesen**, **Anzeige**, **Schreiben**, **Speichern**, **Drucken und PDF** sowie **Name und KI**. Jede Änderung gilt sofort. Mehr dazu unter [Einstellungen](einstellungen.md).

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
- [Tabellen und Steuerung](tabellen-und-steuerung.md)
- [Prüfung, Vorhersage und KI](pruefung-und-ki.md)
- [Einstellungen](einstellungen.md)
- [Speichern](speichern.md)
- [Dateiformate](formate.md)

---

[Zurück zur README](../../README.md)
