# Prüfung, Vorhersage und KI

Was Lunivo in deinem Text findet und was es dabei bewusst nicht tut.

![Reiter Überprüfen](../../ressourcen/bilder/qt-ueberpruefen.png)

## Welche Hilfe wann?

**F6** öffnet eine Übersicht über die sechs Stufen der Schreibhilfe. Von dort aus kannst du jede Hilfe ein- und ausschalten oder direkt starten.

## Prüfen

Der Knopf *Prüfen* (F7) legt jeden Fund als Karte in die Seitenleiste und unterstreicht die Stelle im Text mit einer Wellenlinie. Wenn dich die Wellenlinien stören, schalte sie aus, entweder über die Marke *Wellen*, über *Schreibhilfe ▸ Beim Schreiben ▸ Rechtschreibprüfung* oder über *Überprüfen ▸ Rechtschreibprüfung*. Die Funde bleiben dann in der Seitenleiste, im Text wird aber nichts mehr angestrichen, auch nicht nach *Prüfen*.

Auf jeder Karte ist ein **Ohr**. Ein Klick darauf liest den Vorschlag mitsamt Begründung vor. Das hilft zum Beispiel, wenn du bei „das“ und „dass“ unsicher bist und die Erklärung lieber hörst als liest.

## Wie die Stufen zusammenarbeiten

Lunivo prüft auf drei Wegen: mit der eigenen Prüfung (Rechtschreibung, Grammatik und Stil), mit LanguageTool (*Gründlich prüfen*) und mit KI-Vorschlägen. Alle Funde laufen über eine gemeinsame Vermittlungsstelle, den Korrekturdienst der Schreibhilfe. Jede Stufe liefert ihre Funde getrennt nach Herkunft, und keine ersetzt die Funde einer anderen. Startest du die eigene Prüfung neu, bleiben die Funde von LanguageTool und KI also stehen.

Überschneiden sich Funde an einer Stelle, wird der beste angezeigt. Entschieden wird zuerst nach Sicherheit, dann nach Art und zuletzt nach Herkunft. Die anderen verschwinden aus der Anzeige, werden aber vermerkt.

Außerdem gleicht der Korrekturdienst die Stufen miteinander ab. Melden zwei Stufen dieselbe Stelle mit demselben Vorschlag, gilt der Fund als bestätigt. Widersprechen sie sich, wird aus dem „Fehler“ ein „Tipp“, damit nichts Unsicheres als sicherer Fehler angestrichen wird. Wörter, die du bewusst stehen gelassen hast, meldet keine Stufe mehr als Fehler. Das gilt auch für Wörter, die Lunivo von dir gelernt hat.

Eine zusätzliche Gegenprobe stuft eigene Funde herab, die unbestätigt und unsicher sind, wenn LanguageTool oder die KI dieselbe Stelle geprüft und nichts gefunden haben. Sie ist vorsichtshalber ausgeschaltet (`schreibhilfe/konsens_gegenprobe`) und blendet auch eingeschaltet nie etwas aus. Ein herabgestufter Fund bleibt sichtbar, nur „Alles Eindeutige übernehmen“ ändert ihn nicht mehr automatisch.

Jeder Schalter gilt nur für seine Stufe. *Wellen* steuert die Wellenlinien im Text und sonst nichts, Prüfung, Seitenleiste und Rechtsklick-Menü bleiben davon unberührt.

*KI-Korrektur* (F8) ist etwas anderes: ein Bearbeitungsbefehl, den du ausdrücklich startest. Er ersetzt den Text direkt und legt keine Karten an. KI-Vorschläge dagegen erscheinen als Karten und kommen erst in den Text, wenn du sie auswählst.

## Wortvorhersage

Ab dem dritten Buchstaben bekommst du passende Wörter zur Auswahl. Ein Wort wiederzuerkennen ist leichter, als es aus dem Gedächtnis zu buchstabieren.

## Phonetische Suche

Wer „kwalität“ schreibt, meint *Qualität*, und wer „fileicht“ schreibt, meint *vielleicht*. Über den Buchstabenabstand findet man das nicht, über den Klang schon (Kölner Phonetik). Gedacht ist das für Menschen, die Wörter so schreiben, wie sie sie hören, etwa bei Legasthenie.

Der Klang-Prüfer ist ein eigener Prüfer der Schreibhilfe (`klang`, Schalter `schreibhilfe/pruefer_klang`). Er arbeitet nicht nur im Rechtsklick-Menü, sondern meldet solche Wörter auch bei *Prüfen* (F7) als Karte mit „Klingt wie …“. Er meldet nur eindeutige Fälle, und zwar als Tipp. Bei Namen, Fachwörtern und Zusammensetzungen hält er sich heraus. Abgedeckt sind v/f/w und ph, ie/i/ih, Dehnungs-h, Doppelkonsonanten, sch/sp/st, ß/ss, b/p, b/d und p/q. Vertauschte und ausgelassene Buchstaben bleiben Sache des Tippfehler-Prüfers.

## Die Wortliste

Rechtschreibung, Klang-Prüfer, Vorhersage und Rechtsklick-Vorschläge schlagen alle in derselben Liste nach: `src/system/ressourcen/daten/woerter.txt` mit rund 355.000 Wörtern. Sie stammt aus meinem früheren Projekt [schreibhilfe](https://github.com/nullforge86/schreibhilfe) und ist eigene Arbeit, fremde Lizenzen betreffen sie nicht.

## KI, wenn du willst

Korrigieren, Umformulieren und Übersetzen gehen über Claude im Netz oder über ein Modell auf deinem eigenen Rechner (Ollama). Die Korrektur richtet sich danach, **für wen** der Text gedacht ist. Ein Brief ans Amt wird anders korrigiert als eine Nachricht an einen Freund. Die *Vorschläge* der KI erscheinen wie alle anderen Funde als Karten in der Seitenleiste und lassen die Karten der übrigen Stufen stehen.

## Eigene Dokumente durchsuchen

In den KI-Einstellungen gibst du im Reiter „Dokumente“ Ordner frei. Lunivo liest darin DOCX, ODT, RTF, TXT und PDF (sofern das PDF Text enthält). Die Dateien werden nach Überschriften in Abschnitte zerlegt, PDFs nach Seiten, und landen in einem Suchindex (SQLite FTS5) namens `dokumentindex.sqlite` im Programmdatenordner. Stellst du im KI-Chat eine Frage, bekommt die KI die passenden Abschnitte als Quellen. Unter der Antwort stehen die Fundstellen mit Dateiname und Abschnitt oder Seite.

Aktualisiert wird der Index, wenn du fragst (dann höchstens ein paar Sekunden lang), und wenn du auf „Jetzt indexieren“ klickst. Dabei werden nur neue oder geänderte Dateien gelesen. Gelöschte Dateien und zurückgenommene Freigaben fliegen aus dem Index. Einen Hintergrunddienst gibt es nicht. Lunivo liest nur innerhalb der freigegebenen Ordner und folgt dabei weder Links noch versteckten Ordnern. Bei einem Online-Modell verlassen die Auszüge deinen Rechner nur, wenn du für „Auszug“ zugestimmt hast. Mit Ollama bleibt alles lokal.

Es gibt Grenzen: Gescannte PDFs ohne Textebene und Tabellen in PDFs werden nicht gelesen. Die Suche findet Wörter und Wortanfänge, sie versteht aber keine Bedeutung. Der Code steht in `src/framework/ki/suche/dokumentensuche.py` und `dokument_abschnitte.py`.

## Übersetzen, auch ohne KI

Für die Aufgabe „Übersetzung“ bietet die Modellzuweisung drei Wege. Du kannst ein bestimmtes KI-Modell wählen oder **Lokal (offline)** mit Argos Translate, dann verlässt der Text deinen Rechner nie. Die dritte Möglichkeit ist **Automatisch**: Dann übersetzt die KI, wenn eine eingeschaltet, erreichbar und erlaubt ist, sonst wird lokal übersetzt. Scheitert die KI oder lehnst du den Datenschutz-Hinweis ab, übersetzt Lunivo einmal lokal. Am Ergebnis steht jeweils, womit übersetzt wurde („KI“ oder „Lokal“).

Deutsch ↔ Englisch liegt dem `.deb`-Paket bei. Weitere Sprachen lädst du bei Bedarf im Bereich „Offline-Sprachen“ der Schreibhilfe-Einstellungen. Die Bibliothek selbst ist ein optionales Extra (`pip install .[offline]`). Fehlt sie, startet Lunivo trotzdem, nur die lokale Übersetzung meldet dann, dass sie nicht da ist. Der Code steht in `src/framework/ki/anbieter/argos.py`.

---

[Zurück zur README](../../README.md)
