# Lesen und Schreiben

Lesehilfen und Schreibhilfe sitzen bei Lunivo direkt neben dem Dokument. Hinweise erscheinen als Karten in der rechten Seitenleiste, und ein Vorschlag landet erst im Text, wenn du ihn auswählst. Anders ist es bei Korrekturbefehlen, die du ausdrücklich startest: Die dürfen den Text direkt ändern.

## Lesehilfen

Unter **Optionen → Lesen** stellst du Lesestufe, Papierton, Buchstaben- und Wortabstand, Zeilenluft und Zeilenfokus ein. Die Ansicht ändert sich sofort mit. Beim Drucken bleiben Papierfarbe und die übrigen Bildschirmhilfen außen vor.

![Optionen, Seite Lesen: Lesestufe mit Vorschau, darunter Papierton, Buchstaben- und Wortabstand, Zeilenluft](../../ressourcen/bilder/qt-optionen-lesehilfe.png)

Für leichteres Lesen kannst du die Schriften **OpenDyslexic**, **Lexend** und **Atkinson Hyperlegible** installieren. Fehlen sie, nimmt Lunivo die Schriften, die auf deinem System vorhanden sind. Wie du sie installierst, steht in [Erweiterungen](../entwicklung/erweiterungen.md).

## Schreibhilfe

Im Reiter **Schreibhilfe** stecken Prüfung, Wortvorhersage, AutoKorrektur, Silbentrennung, Vorlesen, Übersetzen und Thesaurus. **F5** blendet die rechte Seitenleiste ein und aus, **F6** erklärt, welche Hilfe für welchen Schritt gedacht ist.

Die eingebaute Prüfung erkennt unter anderem häufige Wortverwechslungen, doppelte Wörter und bestimmte Fehler in Grammatik und Zeichensetzung. Zu jedem Fund bekommst du eine Begründung, und eingesetzt wird ein Vorschlag erst, wenn du ihn auswählst. Wer es gründlicher will, kann zusätzlich LanguageTool lokal einbinden.

![Reiter Schreibhilfe: Wellenlinie im Text, rechts die Karte mit dem Fund „wiedersprechen“ und den Knöpfen Zeigen und Ändern](../../ressourcen/bilder/qt-schreibhilfe.png)

![Dieselbe Ansicht im dunklen Thema](../../ressourcen/bilder/qt-schreibhilfe-dunkel.png)

## Vorlesen

**F4** liest den Text oder deine Markierung vor. Hast du keine Piper-Stimme eingerichtet, nimmt Lunivo die Stimmen, die dein System mitbringt. Piper-Stimmen holst du mit `./skripte/stimme-holen.sh`, sie funktionieren danach auch offline.

## KI

Für KI-Korrektur und KI-Textvorschläge brauchst du entweder einen eingerichteten Online-Anbieter oder ein lokales Modell über Ollama. Übersetzen geht auch ohne KI, nämlich mit Argos Translate und den passenden Sprachpaketen. Richtest du keine KI ein, funktionieren alle anderen Schreibhilfen trotzdem.

Mehr dazu unter [Prüfung, Vorhersage und KI](pruefung-und-ki.md) und [Einstellungen](einstellungen.md).

---

[Zurück zur README](../../README.md)
