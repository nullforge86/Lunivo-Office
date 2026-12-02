# Speichern, Dateiformate und Datensicherheit

Hier steht alles zu den Dateiformaten, zum Speichern und zu den bekannten Grenzen an einer Stelle. Der zugehörige Code liegt in `src/framework/dokumentverwaltung/dateizugriff/` (Formate, Laden, Speichern und der sichere Schreibweg), in `src/filter/` (die Formate selbst) und in `src/vcl/qt/fenster/dateien/` (Oberfläche).

Lunivo liest und schreibt alle unterstützten Formate selbst. Beim Öffnen und Speichern startet es kein anderes Office-Programm im Hintergrund. Das sichert der lokale Test `tests/dokument/formate/test_odt_rtf.py::test_kein_fremdes_programm_beim_speichern_und_oeffnen` ab.

## Formate

Lunivo ist eine Textverarbeitung. **Tabellenkalkulationen (XLSX, XLS) und Präsentationen (PPTX, PPT) kann es weder öffnen noch speichern.** Welcher Leser eine Datei öffnet, entscheidet die Endung. Jeder Leser prüft dann aber selbst, ob der Inhalt passt, also ob ein ZIP-Paket oder der richtige Dateikopf vorliegt. Eine falsche oder beschädigte Datei wird als Fehler gemeldet und nicht auf gut Glück geöffnet.

| Format | Öffnen und Lesen | Bearbeiten | Speichern im selben Format (`Strg+S`) | Speichern unter | Export |
|---|---|---|---|---|---|
| DOCX (Office Open XML, ECMA-376) | ja, eigener Leser (python-docx); mit Kennwort über msoffcrypto | ja | ja | ja | – |
| DOTX, DOCM (DOCX-Vorlage, DOCX mit Makros) | ja, wie DOCX; Makros werden nicht ausgeführt und nicht übernommen | ja | nein, öffnet „Speichern unter“ | als DOCX/ODT/… | – |
| ODT (OpenDocument 1.3) | ja, eigener Leser | ja | ja | ja, eigener Schreiber | – |
| FODT (flaches ODT, eine XML-Datei) | ja, eigener Leser | ja | nein, öffnet „Speichern unter“ | als DOCX/ODT/… | – |
| RTF | ja, eigener Leser | ja | ja | ja, eigener Schreiber | – |
| TXT (UTF-8) | ja; UTF-8, sonst cp1252, sonst Latin-1 | ja | ja | ja | – |
| DOC, DOT (Word 97–2003), Textformat (.wps) | **nein**, klare Meldung mit dem Rat, im Ursprungsprogramm als DOCX zu speichern | – | – | – | – |
| PDF | **nein** | – | – | im selben Fenster wählbar, ist aber eine Ausgabe | ja (`QPdfWriter`) |
| PNG (Bild der Seite) | nein | – | – | – | ja, je Seite eine Datei |

DOC ist ein geschlossenes Binärformat. Ohne ein fremdes Programm lässt es sich nicht verlässlich schreiben, deshalb unterstützt Lunivo es nicht.

### Was ODT und RTF mitnehmen

| | ODT | RTF |
|---|---|---|
| Absätze: Ausrichtung, Einzüge, Abstände, Seitenumbruch davor | ja | ja |
| Überschriften (Ebene 1–9) | `text:h` mit Ebene | `\outlinelevel` und Vorlage „heading N“ |
| Zeichen: Schrift, Größe, fett, kursiv, unterstrichen, durchgestrichen, hoch/tief, Farbe, Hintergrund | ja | ja |
| Listen mit Punkten oder Nummern, mehrere Ebenen | ja | ja (`\pn` und angezeigter Listentext) |
| Tabellen, auch verbundene Zellen | ja | ja (verbundene Zellen beim Lesen getrennt) |
| Bilder im Text | PNG in `Pictures/` | PNG (`\pngblip`); beim Lesen auch JPEG und EMF mit Bitmap |
| Frei positionierte Bilder (im Text und in Kopf-/Fußzeile) | ja, Rahmen am Absatz (Lage, vor/hinter dem Text) | **nein**, mit Hinweis |
| Seitengröße, Ränder, Querformat | ja (`styles.xml`) | ja |
| Kopf- und Fußzeile mit Seitenzahl und Seitenanzahl, „Erste Seite anders“ | ja | ja |
| Titel, Autor | `meta.xml` | `\info` |
| Fuß- und Endnoten, Kommentare, Wasserzeichen, Seitenrahmen, Textspalten | **nein**, mit Hinweis | **nein**, mit Hinweis |

### Bekannte Einschränkungen

- **ODT und RTF:** Was fehlt, siehst du in der Tabelle oben. Lunivo meldet es beim Öffnen oder im Bericht „Hinweise zum Speichern“. Formatvorlagen werden als direkte Formatierung geschrieben. Das Aussehen bleibt also erhalten, die Namen der Vorlagen nicht.
- **TXT:** Gespeichert wird nur der Text. Formatierung, Listen, Tabellen, Bilder sowie Kopf- und Fußzeile gehen verloren, darauf weist Lunivo beim Speichern hin.
- **PDF:** Der Export geht nur in eine Richtung. Ein PDF kannst du in Lunivo nicht wieder öffnen oder bearbeiten.
- **DOCX:** Was Lunivo hier nicht übernehmen kann (Textfelder, Formeln, Formen, Wasserzeichen und anderes), steht im Bericht über nicht Übernommenes.
- **Schutz beim Öffnen:** ZIP-Pakete, die entpackt größer als 512 MB wären, und RTF-Dateien über 512 MB lehnt Lunivo ab. Wiederholte Tabellenzeilen und -spalten sind auf 1000 begrenzt.

### Strukturprüfung nach dem Schreiben

| Format | Geprüft |
|---|---|
| DOCX | ZIP-Paket, alle Prüfsummen, `[Content_Types].xml` und `word/document.xml` vorhanden und wohlgeformtes XML; verschlüsselt: OLE-Kopf |
| ODT | ZIP-Paket, Prüfsummen, erster Eintrag `mimetype` unkomprimiert = `application/vnd.oasis.opendocument.text`, `content.xml` und `META-INF/manifest.xml` wohlgeformt |
| RTF | Kopf `{\rtf`, Klammern ausgeglichen |
| PDF | Kopf `%PDF-`, Abschluss `%%EOF` |
| TXT | gültiges UTF-8 |

Das ist **keine vollständige Schemaprüfung** nach ECMA-376 oder ODF. Für ODT kannst du dafür den ODF-Validator unter odf.openpreservation.org nehmen. Die Referenzseiten der Standards waren aus der Arbeitsumgebung, in der diese Prüfung entstand, nicht erreichbar und sind deshalb nicht eingeflossen.

## Sicherer Schreibweg

Jeder Speichervorgang läuft über `sicher_schreiben.schreiben`, egal ob DOCX, TXT, ODT, RTF, PDF oder eine Vorlage. Dabei passiert Folgendes:

1. **Sperre.** Dieselbe Datei kann nicht zweimal gleichzeitig gespeichert werden. Innerhalb des Programms gibt es dafür eine Sperre je Pfad, zwischen mehreren Lunivo-Fenstern ein `flock` auf eine Sperrdatei in `$XDG_RUNTIME_DIR/lunivo-sperren`. Wer als Zweiter kommt, bekommt eine klare Meldung.
2. **Temporäre Datei im Zielordner.** Sie heißt `.<name>.lunivo-XXXX.tmp` und ist versteckt. Weil sie auf demselben Dateisystem liegt wie das Ziel, kann das spätere Ersetzen atomar geschehen.
3. **`fsync` und Strukturprüfung.** Die temporäre Datei wird mit `fsync` auf den Datenträger geschrieben und dann wie oben beschrieben geprüft. Ist die neue Fassung kaputt, wird nichts ersetzt.
4. **Sicherungskopie.** Die bisherige Fassung wandert nach `<Datenordner>/sicherungen/<Kennung>/`. Unter Linux ist der Datenordner `~/.local/share/<Organisation>/<Programm>/`. Aufbewahrt werden je Dokument die letzten **5** Fassungen, höchstens **30 Tage** lang. Ältere räumt das nächste Speichern weg. Die Datei `pfad.txt` im Ordner nennt die Originaldatei. Öffnen kannst du die Kopien über `Optionen → Speichern → Sicherungskopien öffnen …`.
5. **Rechte übernehmen und ersetzen.** Die Dateirechte bleiben, wie sie waren (aus `0644` wird wieder `0644`, neue Dateien folgen der `umask`). Danach ersetzt `os.replace` die Datei, und auch der Ordner bekommt ein `fsync`. Symbolische Verknüpfungen werden aufgelöst: Die Verknüpfung bleibt bestehen, ersetzt wird ihr Ziel.
6. **Aufräumen.** Geht etwas schief, wird die temporäre Datei gelöscht. Reste nach einem Absturz, die älter als 10 Minuten sind, entfernt das nächste Speichern derselben Datei.

**Vor dem Überschreiben fragt Lunivo nach**, und zwar in zwei Fällen. Erstens, wenn die Datei seit dem Öffnen oder dem letzten Speichern **außerhalb von Lunivo geändert** wurde, also Änderungszeit oder Größe nicht mehr stimmen. Das passiert etwa, wenn ein anderes Programm sie bearbeitet oder ein Cloud-Ordner sie synchronisiert hat. Brichst du ab, bleibt die Datei, wie sie ist. Überschreibst du, landet die fremde Fassung bei den Sicherungskopien. Zweitens fragt Lunivo, wenn ein anderes Office-Programm die Datei geöffnet hat (erkennbar an der Sperrdatei `.~lock.<name>#`).

**Erfolg** meldet die Statusleiste erst, wenn die Datei wirklich ersetzt ist. Bei einem Fehler bekommst du eine verständliche Meldung, zum Beispiel „Auf dem Datenträger ist nicht genug Platz. Die bisherige Datei ist unverändert.“ Das Dokument bleibt dann offen, bearbeitbar und als geändert markiert.

Die **automatische Sicherung** für die Wiederherstellung nach einem Absturz (`<Datenordner>/recovery/`) nutzt denselben Schreibweg, legt aber keine Sicherungskopien an.

### Was das System zusichert und was nicht

- **Lokale Linux-Dateisysteme (ext4, btrfs, xfs):** Hier ist `rename` atomar. Wird das Programm mitten im Schreiben abgebrochen, liegt danach entweder die alte oder die neue Fassung vollständig vor. Das ist getestet (`test_prozessabbruch_waehrend_des_schreibens`). Bei einem Stromausfall gilt es nur, wenn Datenträger und Treiber `fsync` ehrlich umsetzen, Stichwort Schreibcache der Platte. Einen Stromausfall kann man nicht testen.
- **Netz- und FUSE-Laufwerke** (SMB/CIFS, NFS, sshfs, rclone- und andere Cloud-Mounts): Atomares Ersetzen und `fsync` sind dort nicht garantiert, `fsync` auf Ordnern fehlt unter Umständen ganz. Lunivo versucht es trotzdem und macht weiter.
- **Cloud-Ordner** (Nextcloud, Dropbox, Google Drive über ein Synchronisierungsprogramm): Lunivo schreibt nur lokal, die Synchronisierung erledigt ein anderes Programm. Hat dieses die Datei zwischendurch geändert, merkt Lunivo das und fragt nach. Konflikte innerhalb des Synchronisierungsprogramms, etwa Konfliktkopien, löst Lunivo nicht.
- **Dateisperren** sind unter Linux nur beratend. Andere Programme erkennt Lunivo ausschließlich an ihrer Sperrdatei `.~lock.<name>#`.

## Prüfen

Ein Teil der früheren Tests unter `tests/dokument/` gibt es in diesem Branch nicht mehr. Der folgende Aufruf nutzt das Prüfwerkzeug, das noch da ist. Du brauchst dafür eine eingerichtete Python-Umgebung mit den Projektabhängigkeiten:

```bash
.venv/bin/python werkzeuge/pruefungen/speicherpruefung.py
```

Das Prüfprotokoll landet in `~/.cache/lunivo-writer/speicherpruefung.sqlite3`. Es enthält Test-ID, Zeit, Format, Testfall, Ergebnisse, Größe, SHA-256 und Fehlerkategorie, aber keine Dokumentinhalte. Abfragen kannst du es zum Beispiel mit `sqlite3 <datei> "select format, testfall, fehlerkategorie from pruefung"`.

Von Hand geht es so, am besten in einem eigenen Testordner und nicht mit echten Dokumenten:

1. Ein neues Dokument mit Umlauten schreiben und über `Speichern unter` nacheinander als DOCX, ODT, RTF, TXT und PDF speichern. Jede Datei wieder öffnen (das PDF in einem PDF-Betrachter) und den Text vergleichen.
2. Eine DOCX-Datei öffnen, etwas ändern und dreimal `Strg+S` drücken. Unter `Optionen → Speichern → Sicherungskopien öffnen …` sollten die Vorfassungen auftauchen.
3. Eine Datei öffnen, sie in einem anderen Programm (oder mit `touch`) ändern und in Lunivo `Strg+S` drücken. Jetzt muss die Rückfrage kommen, und „Abbrechen“ lässt die Datei unverändert.
4. Den Ordner schreibschützen (`chmod a-w ordner`) und speichern. Es erscheint „Keine Schreibrechte …“, und das Dokument bleibt offen. Danach mit `chmod u+w ordner` wieder freigeben.
5. Zum Schluss mit `ls -la ordner` nachsehen, dass keine `.lunivo-*.tmp`-Reste übrig sind.

---

[Zurück zur README](../../README.md)
