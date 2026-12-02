# Dateiformate

Welche Dateiendungen Lunivo kennt, legt `src/framework/dokumentverwaltung/dateizugriff/formate.py` fest. Für ein neues Format braucht es dort einen Eintrag und in `src/filter/` die passenden Funktionen zum Lesen oder Schreiben. Die Spalten „Unterstützt“ und „Nicht unterstützt“ beschreiben, was das Format abdecken soll. Eine Garantie, dass jede beliebige Datei fehlerfrei durchläuft, ist das nicht.

| Format | Öffnen | Speichern | Unterstützt | Nicht unterstützt |
|---|---|---|---|---|
| DOCX-Dokument (`.docx`) | ja | ja | Formatvorlagen mit Vererbung; Zeichen- und Absatzformat; Listen; Tabellen mit verbundenen Zellen; Bilder im Text und schwebend; Kopf- und Fußzeilen; Abschnitte; Kommentare; Fuß- und Endnoten; Felder; Lesezeichen und Verweise | Verschachtelte Tabellen; Formeln (OMML); Zeichnungen und SmartArt außer den eigenen Formen; Makros |
| DOCX-Vorlage (`.dotx`) | ja | nein | wie DOCX | Speichern als Vorlage |
| DOCX-Dokument mit Makros (`.docm`) | ja | nein | wie DOCX | Makros |
| OpenDocument-Text (`.odt`) | ja | ja | Absätze, Zeichenformat, Listen, Tabellen, Bilder, Seitenformat | Änderungsverfolgung; Formeln; Formulare |
| Flaches OpenDocument (`.fodt`) | ja | nein | wie ODT | Speichern |
| Rich Text (`.rtf`) | ja | ja | Absätze, Zeichenformat, Listen, Tabellen, Bilder, Kopf- und Fußzeile | Fußnoten; Kommentare; Zeichnungen |
| Textdatei (`.txt`) | ja | ja | Reiner Text (UTF-8; beim Lesen auch Windows-1252 und Latin-1) | Formatierung; Tabellen; Bilder; Kopf- und Fußzeilen |
| PDF (`.pdf`) | nein | nur Export | Ausgabe mit Seitenlayout, Lesezeichen, Verweisen | Öffnen; Bearbeiten nach dem Export |
| PNG (`.png`) | nein | nur Export | ein Bild je Seite | Öffnen |

Mehr zum Speichern, zu Sicherungskopien und zu den Grenzen der einzelnen Formate steht in [Speichern, Dateiformate und Datensicherheit](speichern.md).

---

[Zurück zur README](../../README.md)
