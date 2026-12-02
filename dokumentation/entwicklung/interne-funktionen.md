# Interne Funktionen — Inventar

Vollständiges Inventar der Module, Klassen, Funktionen und Methoden unter `src/` (Schichten `core`, `framework`, `filter`, `system`, `vcl`, `writer`, `pdf`, `praesentation`). Erzeugt mit `werkzeuge/erstellung/inventar_bauen.py` aus dem Quelltext (`ast`, ohne Import); nicht von Hand ändern, sondern neu erzeugen. Die Beschreibung stammt aus der ersten Docstring-Zeile.

Stand: 1406 Module, 773 Klassen, 9362 Funktionen und Methoden.

## Inhalt

- `core` — 1 Module
- `core/aenderungsverfolgung/vergleich` — 5 Module
- `core/auswahl/text` — 3 Module
- `core/bearbeitung` — 9 Module
- `core/diagramme` — 1 Module
- `core/diagramme/achsen` — 2 Module
- `core/diagramme/daten` — 3 Module
- `core/diagramme/formatierung` — 3 Module
- `core/diagramme/legenden` — 2 Module
- `core/diagramme/typen` — 7 Module
- `core/dokument` — 17 Module
- `core/dokument/abschnitte` — 4 Module
- `core/dokument/kopf_fusszeilen` — 3 Module
- `core/formatierung` — 2 Module
- `core/formatierung/absatz` — 5 Module
- `core/formatierung/farben` — 2 Module
- `core/formatierung/schrift` — 10 Module
- `core/formatvorlagen` — 3 Module
- `core/formatvorlagen/zeichen` — 3 Module
- `core/geometrie` — 7 Module
- `core/korrektur` — 4 Module
- `core/korrektur/grammatik` — 3 Module
- `core/korrektur/rechtschreibung` — 4 Module
- `core/korrektur/silbentrennung` — 3 Module
- `core/korrektur/sprache` — 4 Module
- `core/korrektur/woerterbuecher` — 3 Module
- `core/layout` — 1 Module
- `core/layout/drucklayout` — 16 Module
- `core/layout/drucklayout/ausgabe` — 5 Module
- `core/layout/drucklayout/ausgabe/bild` — 7 Module
- `core/layout/drucklayout/ausgabe/diagramm` — 5 Module
- `core/layout/drucklayout/ausgabe/objekte` — 6 Module
- `core/layout/drucklayout/ausgabe/seite` — 7 Module
- `core/layout/drucklayout/ausgabe/tabelle` — 3 Module
- `core/layout/drucklayout/ausgabe/text` — 7 Module
- `core/layout/seitenumbruch` — 3 Module
- `core/listen` — 2 Module
- `core/listen/aufzaehlungen` — 2 Module
- `core/listen/mehrstufig` — 2 Module
- `core/objekte/anordnung` — 5 Module
- `core/objekte/basis` — 2 Module
- `core/objekte/bilder/modell` — 2 Module
- `core/objekte/formen` — 9 Module
- `core/objekte/smartart` — 3 Module
- `core/objekte/textfelder/modell` — 4 Module
- `core/objekte/wordart` — 4 Module
- `core/referenzen/literaturverzeichnis` — 4 Module
- `core/referenzen/querverweise` — 6 Module
- `core/suche/ersetzen` — 2 Module
- `core/suche/textsuche` — 2 Module
- `core/tabellen/formatierung` — 2 Module
- `core/tabellen/modell` — 6 Module
- `core/tabellen/zeilen` — 2 Module
- `core/tabellen/zellen` — 2 Module
- `core/text` — 5 Module
- `core/textsatz` — 9 Module
- `core/verzeichnisse/abbildungsverzeichnis` — 2 Module
- `core/verzeichnisse/inhaltsverzeichnis` — 3 Module
- `filter/docx` — 9 Module
- `filter/odt` — 9 Module
- `filter/pdf` — 4 Module
- `filter/rtf` — 11 Module
- `filter/txt` — 2 Module
- `filter/xlsx` — 2 Module
- `framework` — 1 Module
- `framework/anbindung` — 2 Module
- `framework/anbindung/absatzoptionen` — 2 Module
- `framework/anbindung/autokorrektur` — 2 Module
- `framework/anbindung/bildeffekte_daten` — 2 Module
- `framework/anbindung/bildformat` — 2 Module
- `framework/anbindung/diagramm_format_daten` — 2 Module
- `framework/anbindung/diagramm_stile_modell` — 2 Module
- `framework/anbindung/diagramm_zusatz` — 2 Module
- `framework/anbindung/diagrammtypen` — 2 Module
- `framework/anbindung/dokument` — 2 Module
- `framework/anbindung/einfuegen_hilfen` — 2 Module
- `framework/anbindung/felder_text_kern` — 2 Module
- `framework/anbindung/formatwerte` — 2 Module
- `framework/anbindung/formen_daten` — 2 Module
- `framework/anbindung/formen_stile_daten` — 2 Module
- `framework/anbindung/frei_objekt_text_daten` — 2 Module
- `framework/anbindung/freie_bilder_daten` — 2 Module
- `framework/anbindung/fund` — 2 Module
- `framework/anbindung/geometrie` — 2 Module
- `framework/anbindung/grundformen` — 2 Module
- `framework/anbindung/inkrement` — 2 Module
- `framework/anbindung/ki_markdown` — 2 Module
- `framework/anbindung/linie_daten` — 2 Module
- `framework/anbindung/linien` — 2 Module
- `framework/anbindung/listen` — 2 Module
- `framework/anbindung/listen_listen` — 2 Module
- `framework/anbindung/mehrstufig` — 2 Module
- `framework/anbindung/objekte` — 2 Module
- `framework/anbindung/pruefung` — 2 Module
- `framework/anbindung/schriften` — 2 Module
- `framework/anbindung/seite` — 2 Module
- `framework/anbindung/seitenrahmen` — 2 Module
- `framework/anbindung/seitenzahl` — 2 Module
- `framework/anbindung/statistik` — 2 Module
- `framework/anbindung/suche` — 2 Module
- `framework/anbindung/tabelle_text` — 2 Module
- `framework/anbindung/tabelleneigenschaften` — 2 Module
- `framework/anbindung/tabellenstil` — 2 Module
- `framework/anbindung/tabfuell` — 2 Module
- `framework/anbindung/texteffekte` — 2 Module
- `framework/anbindung/textfx_daten` — 2 Module
- `framework/anbindung/verzeichnis` — 2 Module
- `framework/anbindung/vorhersage` — 2 Module
- `framework/anbindung/vorlagen` — 2 Module
- `framework/anbindung/wordartobjekt` — 2 Module
- `framework/anbindung/zahlformat` — 2 Module
- `framework/anbindung/zeichenzusatz` — 2 Module
- `framework/anbindung/zusatz` — 2 Module
- `framework/befehle` — 3 Module
- `framework/befehle/ansicht` — 11 Module
- `framework/befehle/bearbeiten` — 16 Module
- `framework/befehle/datei` — 4 Module
- `framework/befehle/diagramm` — 5 Module
- `framework/befehle/felder` — 3 Module
- `framework/befehle/ki` — 2 Module
- `framework/befehle/kopffuss` — 6 Module
- `framework/befehle/korrektur` — 4 Module
- `framework/befehle/objekte` — 12 Module
- `framework/befehle/ueberpruefen` — 9 Module
- `framework/befehle/verweise` — 5 Module
- `framework/dokumentverwaltung/ausgabe` — 3 Module
- `framework/dokumentverwaltung/dateizugriff` — 7 Module
- `framework/dokumentverwaltung/dokumentpflege` — 5 Module
- `framework/dokumentverwaltung/integrationen` — 3 Module
- `framework/dokumentverwaltung` — 1 Module
- `framework/ereignisse` — 2 Module
- `framework/ki` — 1 Module
- `framework/ki/anbieter` — 9 Module
- `framework/ki/chat` — 6 Module
- `framework/ki/dienst` — 8 Module
- `framework/ki/suche` — 5 Module
- `framework/pruefung` — 5 Module
- `framework/schnittstellen` — 12 Module
- `framework/schnittstellen/datentypen` — 15 Module
- `framework/serienbriefe` — 3 Module
- `framework/serienbriefe/datenquellen` — 2 Module
- `framework/serienbriefe/erstellung` — 4 Module
- `framework/serienbriefe/platzhalter` — 3 Module
- `framework/sitzungen` — 3 Module
- `framework/zeichnen` — 6 Module
- `pdf/anbindung` — 1 Module
- `pdf/funktionen` — 1 Module
- `pdf/hauptfenster` — 1 Module
- `pdf/kontextmenues` — 1 Module
- `pdf/werkzeugleisten` — 1 Module
- `pdf/werte` — 1 Module
- `praesentation/anbindung` — 1 Module
- `praesentation/funktionen` — 1 Module
- `praesentation/hauptfenster` — 1 Module
- `praesentation/kontextmenues` — 1 Module
- `praesentation/werkzeugleisten` — 1 Module
- `praesentation/werte` — 1 Module
- `system` — 1 Module
- `system/dateisystem` — 2 Module
- `system/daten` — 2 Module
- `system/konfiguration` — 2 Module
- `system/pfade` — 5 Module
- `system/plattform` — 5 Module
- `vcl/qt/drucken` — 3 Module
- `vcl/qt/eingabe` — 4 Module
- `vcl/qt/eingabe/ki` — 6 Module
- `vcl/qt/fenster` — 2 Module
- `vcl/qt/fenster/befehle` — 3 Module
- `vcl/qt/fenster/befehle/hauptreiter` — 12 Module
- `vcl/qt/fenster/befehle/kontextreiter` — 11 Module
- `vcl/qt/fenster/dateien` — 8 Module
- `vcl/qt/fenster/fenster` — 10 Module
- `vcl/qt/rendering/diagramme` — 5 Module
- `vcl/qt/rendering/formen` — 25 Module
- `vcl/qt/rendering/smartart` — 3 Module
- `vcl/qt/rendering/textfelder` — 7 Module
- `vcl/qt/rendering/wordart` — 7 Module
- `vcl/qt/schrift` — 2 Module
- `vcl/qt/widgets/bausteine` — 1 Module
- `vcl/qt/widgets/bausteine/abstaende` — 6 Module
- `vcl/qt/widgets/bausteine/drag_drop` — 2 Module
- `vcl/qt/widgets/bausteine/farben` — 7 Module
- `vcl/qt/widgets/bausteine/farben/thema` — 2 Module
- `vcl/qt/widgets/bausteine/interaktion/feld` — 5 Module
- `vcl/qt/widgets/bausteine/interaktion/felder` — 25 Module
- `vcl/qt/widgets/bausteine/interaktion/haken` — 5 Module
- `vcl/qt/widgets/bausteine/interaktion/knopf` — 5 Module
- `vcl/qt/widgets/bausteine/interaktion/option` — 5 Module
- `vcl/qt/widgets/bausteine/rahmen` — 4 Module
- `vcl/qt/widgets/bausteine/rahmen/rahmen` — 5 Module
- `vcl/qt/widgets/bausteine/schrift` — 4 Module
- `vcl/qt/widgets/bausteine/skalierung` — 2 Module
- `vcl/qt/widgets/bausteine/symbole/bauteile` — 9 Module
- `vcl/qt/widgets/bausteine/symbole/medien` — 11 Module
- `vcl/qt/widgets/bausteine/symbole/piktogramme` — 2 Module
- `vcl/qt/widgets/bausteine/tastaturnavigation` — 2 Module
- `vcl/qt/widgets/bausteine/zustaende/geruest` — 14 Module
- `vcl/qt/widgets/bausteine/zustaende/pruefung` — 2 Module
- `vcl/qt/widgets/dialoge` — 11 Module
- `vcl/qt/widgets/dialoge/dokument` — 22 Module
- `vcl/qt/widgets/dialoge/einfuegen` — 26 Module
- `vcl/qt/widgets/dialoge/formatierung` — 26 Module
- `vcl/qt/widgets/dialoge/ki` — 14 Module
- `vcl/qt/widgets/dialoge/kopffuss` — 2 Module
- `vcl/qt/widgets/dialoge/lesen_hilfe` — 5 Module
- `vcl/qt/widgets/dialoge/optionen_seiten` — 8 Module
- `vcl/qt/widgets/dialoge/sendungen` — 9 Module
- `vcl/qt/widgets/dialoge/ueberpruefen` — 3 Module
- `vcl/qt/widgets/dialoge/verweise` — 10 Module
- `vcl/qt/widgets/dokumentansicht/ansicht` — 13 Module
- `vcl/qt/widgets/dokumentansicht/bearbeitung` — 10 Module
- `vcl/qt/widgets/dokumentansicht/dokumentfenster` — 7 Module
- `vcl/qt/widgets/dokumentansicht/kopffuss` — 17 Module
- `vcl/qt/widgets/menues` — 2 Module
- `vcl/qt/widgets/menues/backstage` — 8 Module
- `vcl/qt/widgets/menues/dropdown` — 17 Module
- `vcl/qt/widgets/menues/dropdown/auswahl` — 11 Module
- `vcl/qt/widgets/menues/dropdown/objektmenues` — 11 Module
- `vcl/qt/widgets/objektwerkzeuge/diagramme` — 7 Module
- `vcl/qt/widgets/ribbon` — 14 Module
- `vcl/qt/widgets/ribbon/ansicht/aktionen` — 4 Module
- `vcl/qt/widgets/ribbon/ansicht/band` — 2 Module
- `vcl/qt/widgets/ribbon/bearbeiten/aktionen` — 4 Module
- `vcl/qt/widgets/ribbon/bearbeiten/band` — 2 Module
- `vcl/qt/widgets/ribbon/diagramm` — 1 Module
- `vcl/qt/widgets/ribbon/diagramm/aktionen` — 6 Module
- `vcl/qt/widgets/ribbon/diagramm/band` — 2 Module
- `vcl/qt/widgets/ribbon/kopffuss/aktionen` — 3 Module
- `vcl/qt/widgets/ribbon/kopffuss/band` — 2 Module
- `vcl/qt/widgets/ribbon/kopffuss/felder` — 3 Module
- `vcl/qt/widgets/ribbon/ueberpruefen/aktionen` — 5 Module
- `vcl/qt/widgets/ribbon/ueberpruefen/band` — 4 Module
- `vcl/qt/widgets/ribbon/ueberpruefen/felder` — 2 Module
- `vcl/qt/widgets/ribbon/verweise/aktionen` — 3 Module
- `vcl/qt/widgets/ribbon/verweise/band` — 2 Module
- `vcl/qt/widgets/seitenleisten` — 5 Module
- `vcl/qt/widgets/seitenleisten/chat` — 6 Module
- `vcl/qt/widgets/seitenleisten/vorlagen` — 4 Module
- `vcl/qt/widgets/statusleiste` — 4 Module
- `vcl/rendering/seitenlayout` — 2 Module
- `writer/anbindung` — 1 Module
- `writer/anbindung/absatzoptionen` — 2 Module
- `writer/anbindung/ansicht_einstellungen` — 2 Module
- `writer/anbindung/autokorrektur` — 2 Module
- `writer/anbindung/bausteine` — 2 Module
- `writer/anbindung/bildeffekte_daten` — 2 Module
- `writer/anbindung/bildformat` — 2 Module
- `writer/anbindung/datei_einstellungen` — 2 Module
- `writer/anbindung/dateiformate` — 2 Module
- `writer/anbindung/dateizugriff` — 2 Module
- `writer/anbindung/diagramm_format_daten` — 2 Module
- `writer/anbindung/diagramm_stile_modell` — 2 Module
- `writer/anbindung/diagramm_zusatz` — 2 Module
- `writer/anbindung/diagrammtypen` — 2 Module
- `writer/anbindung/dokument` — 2 Module
- `writer/anbindung/einfuegen_hilfen` — 2 Module
- `writer/anbindung/felder_text_kern` — 2 Module
- `writer/anbindung/formatwerte` — 2 Module
- `writer/anbindung/formen_daten` — 2 Module
- `writer/anbindung/formen_stile_daten` — 2 Module
- `writer/anbindung/frei_objekt_text_daten` — 2 Module
- `writer/anbindung/freie_bilder_daten` — 2 Module
- `writer/anbindung/fund` — 2 Module
- `writer/anbindung/geometrie` — 2 Module
- `writer/anbindung/grundformen` — 2 Module
- `writer/anbindung/inkrement` — 2 Module
- `writer/anbindung/ki_markdown` — 2 Module
- `writer/anbindung/kopffuss_menues` — 2 Module
- `writer/anbindung/languagetool` — 2 Module
- `writer/anbindung/linie_daten` — 2 Module
- `writer/anbindung/linien` — 2 Module
- `writer/anbindung/listen` — 2 Module
- `writer/anbindung/listen_listen` — 2 Module
- `writer/anbindung/mehrstufig` — 2 Module
- `writer/anbindung/objekte` — 2 Module
- `writer/anbindung/orte` — 2 Module
- `writer/anbindung/pruefung` — 2 Module
- `writer/anbindung/schriften` — 2 Module
- `writer/anbindung/seite` — 2 Module
- `writer/anbindung/seitenrahmen` — 2 Module
- `writer/anbindung/seitenzahl` — 2 Module
- `writer/anbindung/sendungsformate` — 2 Module
- `writer/anbindung/serienquelle` — 2 Module
- `writer/anbindung/statistik` — 2 Module
- `writer/anbindung/suche` — 2 Module
- `writer/anbindung/tabelle_text` — 2 Module
- `writer/anbindung/tabelleneigenschaften` — 2 Module
- `writer/anbindung/tabellenstil` — 2 Module
- `writer/anbindung/tabfuell` — 2 Module
- `writer/anbindung/texteffekte` — 2 Module
- `writer/anbindung/textfx_daten` — 2 Module
- `writer/anbindung/ueberpruefen_anzeige` — 2 Module
- `writer/anbindung/ueberpruefen_einstellungen` — 2 Module
- `writer/anbindung/version` — 2 Module
- `writer/anbindung/verweise_konstanten` — 2 Module
- `writer/anbindung/verzeichnis` — 2 Module
- `writer/anbindung/vorhersage` — 2 Module
- `writer/anbindung/vorlagen` — 2 Module
- `writer/anbindung/vorlagenordner` — 2 Module
- `writer/anbindung/vorlesen` — 2 Module
- `writer/anbindung/wiederherstellung` — 2 Module
- `writer/anbindung/wordartobjekt` — 2 Module
- `writer/anbindung/zahlformat` — 2 Module
- `writer/anbindung/zeichenzusatz` — 2 Module
- `writer/anbindung/zeichnen` — 2 Module
- `writer/anbindung/zusatz` — 2 Module
- `writer/formatierungswerkzeuge` — 1 Module
- `writer/formatierungswerkzeuge/schrift` — 2 Module
- `writer/funktionen/ansicht` — 7 Module
- `writer/funktionen/bearbeiten` — 14 Module
- `writer/funktionen/ki` — 4 Module
- `writer/funktionen/kopffuss` — 5 Module
- `writer/funktionen/korrektur` — 1 Module
- `writer/funktionen/objekte` — 14 Module
- `writer/hauptfenster` — 3 Module
- `writer/kontextmenues` — 4 Module
- `writer/referenzwerkzeuge` — 3 Module
- `writer/referenzwerkzeuge/band` — 3 Module
- `writer/serienbriefwerkzeuge` — 2 Module
- `writer/serienbriefwerkzeuge/band` — 3 Module
- `writer/ueberpruefung` — 1 Module
- `writer/ueberpruefung/aktionen` — 5 Module
- `writer/ueberpruefung/band` — 2 Module
- `writer/ueberpruefung/befehle` — 2 Module
- `writer/ueberpruefung/korrektur` — 1 Module
- `writer/ueberpruefung/korrektur/band` — 2 Module
- `writer/ueberpruefung/korrektur/einstellungen` — 2 Module
- `writer/vorlagenkatalog` — 2 Module
- `writer/werkzeugleisten` — 2 Module
- `writer/werkzeugleisten/ansicht` — 1 Module
- `writer/werkzeugleisten/ansicht/aktionen` — 6 Module
- `writer/werkzeugleisten/ansicht/band` — 3 Module
- `writer/werkzeugleisten/bearbeiten` — 1 Module
- `writer/werkzeugleisten/bearbeiten/aktionen` — 2 Module
- `writer/werkzeugleisten/bearbeiten/band` — 2 Module
- `writer/werkzeugleisten/diagramm` — 1 Module
- `writer/werkzeugleisten/diagramm/aktionen` — 2 Module
- `writer/werkzeugleisten/diagramm/band` — 3 Module
- `writer/werkzeugleisten/gruppen` — 2 Module
- `writer/werkzeugleisten/kopffuss` — 1 Module
- `writer/werkzeugleisten/kopffuss/aktionen` — 3 Module
- `writer/werkzeugleisten/kopffuss/band` — 3 Module
- `writer/werkzeugleisten/reiter` — 9 Module
- `writer/werte` — 7 Module

## `core`

### `core/__init__.py`

Qt-unabhängiger Kern von Lunivo: Geometrie, später Dokumentenmodell, Textlayout, Layout und Rendering.


## `core/aenderungsverfolgung/vergleich`

### `core/aenderungsverfolgung/vergleich/__init__.py`

Tür des Pakets ``core.aenderungsverfolgung.vergleich``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/aenderungsverfolgung/vergleich/fassungen.py`

Fassungen eines Dokuments mit verfolgten Änderungen, für die Anzeige „Original“: eine Kopie, in der jede Einfügung fehlt und jede

- `_stuecke(dok)` — (Art, Autor, Datum) jedes Stücks mit Änderungsmarke.
- `original(dok)` — Die Kopie des Dokuments, in der alle verfolgten Änderungen abgelehnt sind (Einfügungen fehlen, Löschungen stehen wieder da).
- `bearbeiter(dok)`
- `zeiten(dok)`

### `core/aenderungsverfolgung/vergleich/markup_filter.py`

Markup-Filter (Überprüfen ▸ Markup anzeigen): welche Kommentare und nachverfolgten Änderungen gezeigt werden – Kommentare, Einfügungen und

- `ist_sichtbar(aenderung, filter_)` — Gehört die Änderung (``{"autor", "datum", …}``) zum gewählten Markup?
- `ist_gefiltert(filter_)` — Zeigt das Markup nur einen Teil der Änderungen?

### `core/aenderungsverfolgung/vergleich/vergleich.py`

Dokumente vergleichen und zusammenführen — das Ergebnis sind verfolgte Änderungen (einfügen/löschen, mit Autor und Datum). Ohne Qt.

- `ops_bestimmen(basis, andere, autor)` — Änderungen von ``basis`` nach ``andere`` als Operationen auf den Absätzen von ``basis`` (Nummer des Absatzes in Dokumentreihenfolge).
- `_bereich(op)`
- `zusammenlegen(listen)` — Operationen mehrerer Autoren vereinen; überschneidende Löschungen verschiedener Autoren → die erste gilt, die andere ist Konflikt.
- `_jetzt()`
- `_freie_strecken(a, von, bis)` — Die Strecken von ``von`` bis ``bis`` im Absatz ohne Änderungsmarke (bereits verfolgte Zeichen bleiben, wie sie sind).
- `anwenden(s, ops, datum)` — Operationen als verfolgte Änderungen in die Sitzung schreiben (von hinten nach vorn, damit die Stellen stimmen).
- `vergleichen(basis, andere, autor)`
- `zusammenfuehren(basis, fassungen)`

### `core/aenderungsverfolgung/vergleich/vergleich_datum_kern.py`

- `_jetzt()`

## `core/auswahl/text`

### `core/auswahl/text/__init__.py`

Paket.


### `core/auswahl/text/auswahl.py`

Schreibmarke und Auswahl der Bearbeitungssitzung. Ohne Qt.

- **class `AuswahlTeil`** — Hält ``self._auswahl`` (Anker und Kopf; ist die Auswahl leer, ist der Kopf die Schreibmarke).
  - `auswahl()`
  - `setze_auswahl(anker, kopf)`
  - `auswahl_nachtragen(auswahl)` — Setzt die Auswahl nach einem Schritt, der sie nicht kannte (Eingabe in der Ansicht): sie gilt auch als Auswahl nach dem
  - `_setze(pos)`
  - `_pruefe_position(pos)`
  - `_absatz(absatz_id)`
  - `_bereich(auswahl)` — (Anfang, Ende) der Auswahl in Dokumentreihenfolge.
  - `_stuecke(start, ende)` — Die Absätze zwischen zwei Stellen als (Absatz, von, bis) in Dokumentreihenfolge.
  - `_ziel_absaetze(auswahl, absatz_ids)`
  - `_auswahl_retten(ersatz)` — Nach einer Operation, die Text entfernt hat: Eine Schreibmarke hinter dem Absatzende rückt ans Ende; steht sie in einem

### `core/auswahl/text/position.py`

Gemeinsame Positionsangaben innerhalb eines Dokuments.

- **class `Caret`**

## `core/bearbeitung`

### `core/bearbeitung/__init__.py`

Bearbeiten des Dokumentmodells ohne Qt.

- `__getattr__(name)`

### `core/bearbeitung/anmeldung.py`

Ereignis-Anmeldung im Kern: Der Kern meldet Ereignisse an Empfänger, die nur das Framework bei ihm anmeldet.

- `anmelden(empfaenger)`
- `melden(art, daten)`

### `core/bearbeitung/bearbeitungssitzung.py`

Die zentrale Bearbeitungssitzung — der eine Weg, auf dem ein ``Dokument`` fachlich geändert wird. Ohne Qt.

- **class `Bearbeitungssitzung`**(TextTeil, SuchTeil, ZwischenablageTeil, FormatTeil, TabellenTeil, ObjektTeil, AbschnittTeil, ZusatzTeil, ErsatzTeil, AuswahlTeil, Verlauf)
  - `__init__(dokument)`
  - `pruefe()` — Prüft den Aufbau des Dokuments; gibt die gefundenen Fehler als Texte zurück (leer = in Ordnung).
  - `dokument_ersetzen(neu)` — Setzt den ganzen Inhalt des Dokuments (Abschnitte, Vorlagen, Listen, Zusatzdaten …) auf den von ``neu`` — etwa nach dem

### `core/bearbeitung/einfuegen_hilfen.py`

Einfuegen hilfen: aus ``vcl.qt.rendering.formen.einfuegen`` herausgelöst.


### `core/bearbeitung/kontext.py`

Kontext einer Kern-Funktion: was sie über das Dokument an der Schreibmarke braucht – berechnet aus der Bearbeitungssitzung, ohne Oberfläche.

- **class `Kontext`**
  - `__init__(sitzung, layout_optionen)`
  - `aendern(arbeit)` — Führt ``arbeit(sitzung)`` aus; ``False``, wenn der Kern die Änderung ablehnt.
  - `auswaehlen(von, bis)`
  - `springe(bereiche, delta)` — Wählt den nächsten (``delta`` 1) oder vorigen (-1) Bereich hinter bzw. vor der Schreibmarke (mit Umlauf); ``None``, wenn es keinen gibt.
  - `position()` — Stelle der Schreibmarke (Kopf der Auswahl).
  - `auswahl_stellen()`
  - `layout()` — Das Layout des Dokuments (einmal je Kontext berechnet).
  - `aktuelle_seite()` — Seite der Schreibmarke (ab 1).
  - `seiten_von(stellen)` — Die Seitenzahlen der Stellen (``"?"``, wenn eine Stelle nirgends steht) – aus dem Druck-Layout.
  - `absatzformat()` — Das wirksame Absatzformat des Absatzes an der Schreibmarke.
  - `auswahl_text()`
  - `quellen()`
  - `zitierweise()`
  - `noten()`
  - `kommentare()`
  - `_format_bei(pos)`
  - `kommentar_bereiche()` — [{"von", "bis", "wert"}] der kommentierten Bereiche (``wert``: Kommentar-Id).
  - `kommentar_am_zeiger()` — Id des Kommentars, in dem die Schreibmarke steht (sonst ``None``).
  - `aenderungen()` — Die nachverfolgten Änderungen: [{"von", "bis", "wert" ("ins"/"del"), "autor", "datum"}] in Dokumentreihenfolge.
  - `aenderung_am_zeiger()` — Die Änderung, in der die Schreibmarke steht oder die die Auswahl berührt (sonst ``None``).
  - `bereich(von, bis)` — Die ``Auswahl`` zwischen zwei Stellen des Rohtextes.
  - `noten_stellen()`
  - `seite()` — Die Seiteneinrichtung des Abschnitts an der Schreibmarke.
  - `tabelle_an_marke()` — Die Tabelle, in der die Schreibmarke steht (sonst ``None``).

### `core/bearbeitung/texteingabe.py`

Textoperationen der Sitzung: einfügen, löschen, ersetzen, Absätze teilen, suchen. Ohne Qt.

- `ohne_marken(fmt)`
- `tippformat_bei(a, versatz)` — Das Format für Text, der an dieser Stelle getippt wird: das des Zeichens davor. Markierungen (Verknüpfung, Feld, Textmarke …)
- `alle_absaetze(bloecke)` — Alle Absätze einer Blockliste, auch die in Tabellen und Rahmen.
- **class `TextTeil`**
  - `text_einfuegen(text, pos, format)` — Fügt Text ein; ``\n`` beginnt einen neuen Absatz (U+2029 ebenso, U+2028 bleibt ein Zeilenumbruch im Absatz). Ohne ``pos``
  - `_einsetzen(a, versatz, elemente)`
  - `absatz_teilen(pos)` — Neuer Absatz an der Stelle (Eingabetaste). Gibt den Anfang des neuen Absatzes zurück.
  - `_teilen(pos)`
  - `loeschen(auswahl)` — Löscht den markierten Bereich. Liegen Anfang und Ende im selben Textfluss, fallen die Blöcke dazwischen weg und die
  - `_schneiden(a, von, bis)`
  - `_loeschen_markieren(start, ende)` — Nachverfolgtes Löschen: selbst eingefügter Text verschwindet, alles andere wird als gelöscht markiert.
  - `_bloecke_entfernen(bloecke, index, anzahl)` — Nimmt Blöcke aus einer Liste und mit ihnen die Objekte, die an ihren Absätzen verankert sind.
  - `_umankern(von_id, zu_id)`
  - `_verwaiste_entfernen(entfernt)` — Kommentare und Noten, deren letzte Markierung gerade gelöscht wurde, fallen aus dem Dokument.
  - `zeichen_loeschen(vorwaerts)` — Entf (``vorwaerts``) oder Rücktaste. Am Absatzrand wachsen zwei Absätze zusammen; vor und hinter Tabellen geschieht nichts.
  - `ersetzen(text, auswahl, format)` — Ersetzt den Bereich durch Text; ohne ``format`` behält der neue Text das Format des Bereichsanfangs.
  - `inhalt_setzen(text)` — Der ganze Dokumenttext wird durch reinen Text ersetzt (ein Abschnitt, Absätze je Zeile).
  - `absaetze_umstellen(absatz_ids, ordnung)` — Stellt aufeinanderfolgende Absätze eines Textflusses um: ``ordnung`` sind die Indizes in ``absatz_ids`` in der neuen Reihenfolge.
  - `suche(muster, *, gross_klein, ganzes_wort, regex)` — Alle Fundstellen als ``Auswahl`` in Dokumentreihenfolge (Treffer reichen nicht über Absatzgrenzen).
  - `alle_ersetzen(muster, ersatz, **optionen)`
  - `text(auswahl)`
  - `ist_im_haupttext(absatz_id)`
  - `nachbar(block_id, schritt_weite)` — Der nächste (``+1``) oder vorige (``-1``) Block im selben Textfluss, sonst ``None``.
  - `tabelle_von(absatz_id)` — (Tabelle, Zeile, Spalte) der innersten Zelle, in der der Absatz steht — ``None`` im Fließtext.

### `core/bearbeitung/verlauf.py`

Änderungsprotokoll der Bearbeitungssitzung: Schritte, Rückgängig/Wiederholen, Ereignisse, Änderungsstatus. Ohne Qt.

- **class `BearbeitungsFehler`**(Exception) — Eine Operation ist an dieser Stelle oder mit diesen Angaben nicht möglich. Das Dokument ist unverändert.
- **class `Aenderung`** — Was ein Schritt geändert hat — Layout und Ansicht gleichen damit ihre Darstellung ab.
- **class `_Schritt`**
- `schritt(name, bereich)` — Macht aus einer Methode eine Operation: ein Schritt im Verlauf, bei Fehler alles zurück.
- **class `Verlauf`** — Grundlage der Sitzung: Protokoll, Transaktionen, Beobachter. Erwartet ``self.dokument`` und ``self._auswahl`` (siehe ``AuswahlTeil``).
  - `__init__()`
  - `beobachte(ruf)`
  - `vergiss(ruf)`
  - `beobachte_zwischen(ruf)` — Wie ``beobachte``, aber ``ruf`` hört auch innerhalb eines offenen Blocks nach jeder Operation, was seit der letzten Meldung
  - `vergiss_zwischen(ruf)`
  - `_nach_op()`
  - `_zwischenmeldung()`
  - `block_beginnen(name, anhaengen)` — Beginnt einen Schritt, den die Aufrufer selbst beenden. Verschachtelt sich (Zähler); alles darin ist ein Rückgängig.
  - `block_beenden()`
  - `block_abbrechen(fehler)` — Rollt einen von außen geöffneten Bearbeitungsblock vollständig zurück.
  - `block_offen()`
  - `block_schliessen()` — Schließt einen vergessenen Block.
  - `_melde(s, herkunft)`
  - `gruppe(name)` — Fasst mehrere Operationen zu einem Schritt zusammen (ein Rückgängig).
  - `_struktur_ordnen()` — Regel des Modells: Vor jeder Tabelle und jedem Rahmen und am Ende jedes Textflusses steht ein Absatz. Fehlende werden leer ergänzt.
  - `_abschliessen(s)`
  - `kann_rueckgaengig()`
  - `kann_wiederholen()`
  - `rueckgaengig()`
  - `wiederholen()`
  - `verlauf_laenge()`
  - `verlauf_zurueck_auf(laenge)` — Nimmt Schritte zurück, bis der Verlauf wieder ``laenge`` Schritte hat, und verwirft die Wiederholen-Schritte (Vorschauen).
  - `verlauf_leeren()`
  - `geaendert()`
  - `als_gespeichert_merken()`
  - `schrittnamen()` — (Name des nächsten Rückgängig-Schritts, Name des nächsten Wiederholen-Schritts) — leer, wenn es keinen gibt.
  - `_muss_offen()`
  - `_attr(obj, name, neu)`
  - `_liste(liste, index, anzahl, neu)` — Ersetzt ``liste[index:index+anzahl]`` durch ``neu``.
  - `_dict(d, schluessel, neu)` — Setzt ``d[schluessel]``; ohne ``neu`` wird der Eintrag entfernt.
  - `_id()`
  - `_beruehrt(*block_ids)`
- `_zurueck(e)`
- `_vorwaerts(e)`

### `core/bearbeitung/zusatzbearbeitung.py`

Zusatzdaten der Sitzung: Kommentare, Fuß-/Endnoten, Textmarken, Felder, Verweise, Stichwörter, Zitate und Quellen,

- **class `ZusatzTeil`**
  - `_markiere(start, ende, wandle)` — Wendet ``wandle(format) -> format`` auf alle Inhalte des Bereichs an.
  - `_wandle_ueberall(trifft, wandle)` — Ändert das Format aller Inhalte im Dokument, auf die ``trifft(format)`` zutrifft.
  - `bereiche(trifft, wert)` — Zusammenhängende Bereiche (je Absatz), deren Format ``trifft(format)`` erfüllt, als ``Auswahl`` in Dokumentreihenfolge.
  - `_wort_bei(pos)` — Das Wort um die Stelle; gibt es keines, das Zeichen daneben. Leerer Absatz: Fehler.
  - `_bereich_oder_wort(auswahl)`
  - `kommentar_einfuegen(text, autor, initialen, datum, auswahl, antwort_auf)` — Kommentiert den markierten Text (ohne Markierung: das Wort an der Schreibmarke). Mit ``antwort_auf`` entsteht eine
  - `kommentar_aendern(kommentar_id, text, geloest)`
  - `kommentar_loeschen(kommentar_id)` — Löscht einen Kommentar samt Antworten und Markierung; ohne Id alle Kommentare.
  - `note_einfuegen(text, art, pos)` — Fügt an der Stelle das Notenzeichen ein (hochgestellt) und legt den Notentext ab. ``art``: ``f`` Fußnote, ``e`` Endnote.
  - `note_aendern(art, note_id, text)`
  - `note_loeschen(art, note_id)`
  - `_noten_nummerieren()` — Schreibt die Notenzeichen in Dokumentreihenfolge neu: Fußnoten 1, 2, 3 …, Endnoten i, ii, iii …
  - `noten_reihenfolge(art)` — Die Ids der Noten in der Reihenfolge ihrer Zeichen im Text.
  - `textmarke_setzen(name, auswahl)` — Setzt eine Textmarke auf den markierten Text (ohne Markierung: auf das Wort an der Schreibmarke). Eine gleichnamige
  - `_marke_weg(name)`
  - `textmarke_loeschen(name)`
  - `textmarken()` — Name → ``Auswahl`` (vom Anfang des ersten bis zum Ende des letzten markierten Stücks).
  - `link_setzen(ziel, auswahl, text)` — Macht den markierten Text zur Verknüpfung auf ``ziel`` (Adresse oder ``#Textmarke``); ``None`` hebt sie auf. Mit ``text``
  - `feld_einfuegen(anweisung, ergebnis, pos, format)` — Fügt ein Feld ein: Der sichtbare Text ist das Feldergebnis, die Feldanweisung hängt am Format. Gibt die Stelle dahinter zurück.
  - `felder()` — Alle Felder als (Auswahl, Anweisung, Ergebnistext) in Dokumentreihenfolge. Aufeinanderfolgende Stücke mit derselben
  - `felder_aktualisieren(rechner, auswahl)` — Rechnet Feldergebnisse neu: ``rechner(anweisung, bisheriger_text, absatz_id) -> str \| None`` (``None``: unverändert).
  - `querverweis_einfuegen(marke, text, pos)` — Verweist auf eine Textmarke: ein Feld ``REF marke \h``, das zugleich dorthin springt.
  - `index_eintragen(stichwort, optionen, auswahl)` — Merkt den markierten Text (oder das Wort an der Schreibmarke) für das Stichwortverzeichnis vor; ``None`` entfernt den Eintrag.
  - `quelle_setzen(quelle)` — Legt eine Literaturquelle an oder ersetzt die mit demselben ``tag``.
  - `quelle_loeschen(tag)`
  - `zitat_einfuegen(tag, text, pos)` — Fügt den Zitattext ein und verknüpft ihn mit der Quelle ``tag``.
  - `beschriftung_einfuegen(bezeichnung, text, nach_block, davor, zahlenart)` — Setzt unter (oder über) den Block einen Beschriftungsabsatz „Abbildung 3: Text“ mit zählendem SEQ-Feld. Gibt die Id des
  - `beschriftungen_nummerieren()` — Zählt alle SEQ-Felder je Bezeichnung in Dokumentreihenfolge durch.
  - `ueberschriften()` — (Absatz-Id, Ebene, Text) aller Überschriften in Dokumentreihenfolge.
  - `verzeichnis_setzen(art, titel, zeilen, pos, optionen)` — Schreibt ein Verzeichnis (``toc`` Inhalt, ``abb``, ``tab``, ``index``, ``lit``): einen Kopfabsatz und je Eintrag eine Zeile
  - `verzeichnis_entfernen(art)`
  - `aenderungen()` — Alle nachverfolgten Änderungen als (Auswahl, Art ``ins``/``del``, Autor, Datum).
  - `_aenderungen_abschliessen(auswahl, weg)` — Entfernt die Stücke der Art ``weg`` und nimmt den übrigen die Markierung.
  - `aenderungen_annehmen(auswahl)` — Nimmt Änderungen an (im Bereich, an der Schreibmarke — oder mit ``None`` alle): Eingefügtes bleibt, Gelöschtes verschwindet.
  - `aenderungen_ablehnen(auswahl)` — Lehnt Änderungen ab: Eingefügtes verschwindet, Gelöschtes bleibt.

### `core/bearbeitung/zwischenablage.py`

Ausschnitte der Sitzung: Bereiche als Blockliste kopieren und einfügen (Zwischenablage, Textbausteine). Ohne Qt.

- **class `ZwischenablageTeil`**
  - `ausschnitt(auswahl)` — Eine unabhängige Kopie des Bereichs als Blockliste. Liegt der Bereich in einem Textfluss, sind Tabellen dazwischen
  - `ausschnitt_einfuegen(bloecke, pos)` — Fügt eine Blockliste (aus ``ausschnitt`` oder selbst gebaut) ein. Ein einzelner Absatz fließt in den Text; bei mehreren
  - `_neue_ids(bloecke)`

## `core/diagramme`

### `core/diagramme/__init__.py`

Zeichnen, Geometrie und Formatierung von Diagrammen.


## `core/diagramme/achsen`

### `core/diagramme/achsen/__init__.py`

Paket.


### `core/diagramme/achsen/skala.py`

Skala: aus ``core.layout.drucklayout.ausgabe.diagramm.diagrammzeichner`` herausgelöst.

- `_schritt(spanne)`
- `_skala(w, werte, prozent)` — (Minimum, Maximum, Intervall) der Wertachse: Angaben der Datei, sonst wie Word.
- `_zahl(wert, stellen)`
- `_printf(muster, wert)`

## `core/diagramme/daten`

### `core/diagramme/daten/__init__.py`

Tür des Pakets ``core.diagramme.daten``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/diagramme/daten/diagramm_zusatz.py`

Diagramm: Elemente (Diagrammelemente-Liste) und die Daten-Schlüssel der Teilformate; gezeichnet wird im Kern. Keine Oberfläche.

- `elemente_wirksam(d)` — Alle neun Elemente mit ihrem Wert: Wahrheitswerte, bei ``legende`` die Lage (``oben`` … ``rechts``) oder ``aus``.

### `core/diagramme/daten/element_varianten.py`

Diagrammelemente mit ihren Varianten: was das Menü „Diagrammelement hinzufügen“ je Element anbietet, was gerade gilt und was eine Wahl ändert.

- `_waagrecht(d)`
- `elemente_aufgeloest(el, waagrecht)` — Die Varianten mit ihren Vorgaben: jede Achse, jeder Achsentitel und jedes Gitter einzeln, dazu die Arten und Lagen.
- `element_stand(d, element)` — Was für ``element`` gerade gilt: bei den Schalter-Elementen {Schlüssel: an}, sonst der Schlüssel der geltenden Wahl (``aus``, wenn es fehlt).
- `element_waehlen(d, element, wahl)` — Die Daten, die eine Wahl im Menü ändert (für ``frei_objekt_aendern``); leer, wenn ``element`` oder ``wahl`` unbekannt ist.

## `core/diagramme/formatierung`

### `core/diagramme/formatierung/__init__.py`

Tür des Pakets ``core.diagramme.formatierung``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/diagramme/formatierung/diagramm_format_daten.py`

Diagramm format daten: aus ``vcl.qt.rendering.diagramme.diagramm_format`` herausgelöst.

- `fuell_dict(f)` — Die Füllung als Wörterbuch; None bei Automatisch (nicht gesetzt) und bei „Keine Füllung“ (``""``).
- `ist_keine(f)`
- `hauptfarbe(f)` — Die Farbe, mit der eine Reihe (Legende, Linien, Kreisstücke) gezeichnet wird, wenn der Pinsel selbst nicht möglich ist.
- `strich_schluessel(art)` — Der Schlüssel der Auswahl ``STRICHTYPEN`` zu einer gespeicherten Strichart (ältere Dokumente: ``gepunktet`` …).
- `linie_keine(linie)`
- `feld_von(t, teil)` — Das Textfeld eines Teils mit Vorgaben; ``teil="titel"`` belegt die Ränder vor (``RAENDER_TITEL``), alle anderen Teile bleiben bei 0.
- `textwinkel(t)` — Der Winkel des Textes in Grad (im Uhrzeigersinn): Textrichtung und benutzerdefinierter Winkel zusammen.
- `effekt_von(t)`
- `text_eigen(t)` — Muss der Text selbst gezeichnet werden (QtCharts kann Verläufe, Kontur, Schatten … nicht)? Gilt für Titel und Legende.
- `schrift_aus(basis, t)` — Die Schrift (``FontSpec`` des Kerns) mit den Angaben des Textformats ``t`` (Name, Größe, fett, kursiv) über der Grundschrift ``basis``.
- `achse_anwenden(achse, opt, wert)` — Die Optionen einer Achse (``achse`` im Teilformat) auf die QtCharts-Achse. ``wert``: Wertachse (Minimum, Maximum, Hauptintervall).
- `_wertachse_anwenden(achse, opt)` — Bereich, Hauptintervall, Nebenintervall und Zahlenmuster der Wertachse.
- `luecke_zu_breite(prozent)` — Lückenbreite in Prozent der Säulenbreite → ``barWidth`` der Serie (Anteil der Kategorie, den die Säulen füllen).
- `pfeil_groessen(linie)` — (Größe des Anfangspfeils, Größe des Endpfeils); fehlt die eigene, gilt die gemeinsame ``pfeil_groesse`` älterer Dokumente.

### `core/diagramme/formatierung/diagramm_stile_modell.py`

Diagramm stile modell: aus ``vcl.qt.rendering.diagramme.diagramm_stile`` herausgelöst.

- `stile_liste()` — Alle Formatvorlagen (Diagrammstile) für die Galerie: {nr, name, grund, schrift, raster, **Zusätze}.

## `core/diagramme/legenden`

### `core/diagramme/legenden/__init__.py`

Paket.


### `core/diagramme/legenden/legende.py`

Legende: aus ``core.layout.drucklayout.ausgabe.diagramm.diagrammzeichner`` herausgelöst.

- `_eintraege(z)`
- `_legende(z, flaeche)`

## `core/diagramme/typen`

### `core/diagramme/typen/__init__.py`

Tür des Pakets ``core.diagramme.typen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/diagramme/typen/diagramm_typen.py`

Diagrammarten: Katalog der Untertypen, Kombinationen, Vorlagen, Altnamen, Beispieldaten. Der Katalog liegt Qt-frei im Kern (``core/rendering/diagrammtypen.py``);


### `core/diagramme/typen/elementrechnung.py`

Rechnung zu den Varianten der Diagrammelemente: Verlauf der Trendlinie, Spanne der Fehlerindikatoren, Feld einer Datenbeschriftung.

- `gerade(werte)` — Lineare Regression y = a + b·x über x = 0 … n-1 → (a, b).
- `trend_punkte(art, werte)` — Der Verlauf der Trendlinie als (Rubrikstelle, Wert); die Stelle 0 ist die erste Rubrik. Leer, wenn die Art nicht zu den Werten passt
- `fehler_spanne(art, werte, wert)` — Die halbe Länge des Fehlerindikators am Wert ``wert`` der Reihe ``werte``.
- `beschriftungsfeld(lage, x, y, balken, waagrecht)` — Feld und Ausrichtung (waagerecht, senkrecht) der Datenbeschriftung am Punkt (x, y); ``balken`` ist die Säule oder der Balken des Werts.

### `core/diagramme/typen/kartesisch.py`

Kartesisch: aus ``core.layout.drucklayout.ausgabe.diagramm.diagrammzeichner`` herausgelöst.

- `_marke(z, x, y, farbe, r)`
- `_glatt(pts)` — Geglättete Linie (Catmull-Rom) als Pfadanweisungen durch die Punkte.
- `_spezifikation(v)` — Je Reihe: (Art ``saeule``/``linie``/``flaeche``, gestapelt, Sekundärachse, Punkte, Linie, glatt, Blase).
- `_kartesisch(z, flaeche)`
- `dataclasses_ersetzen(st, **kw)`

### `core/diagramme/typen/kreisdiagramm.py`

Kreisdiagramm: aus ``core.layout.drucklayout.ausgabe.diagramm.diagrammzeichner`` herausgelöst.

- `_sektor(b, mx, my, rx, ry, w0, w1, farbe, innen, tiefe)`
- `_kreis(z, f)`

### `core/diagramme/typen/kursdiagramm.py`

Kursdiagramm: aus ``core.layout.drucklayout.ausgabe.diagramm.diagrammzeichner`` herausgelöst.

- `_kurs(z, f)`

### `core/diagramme/typen/netzdiagramm.py`

Netzdiagramm: aus ``core.layout.drucklayout.ausgabe.diagramm.diagrammzeichner`` herausgelöst.

- `_netz(z, f)`

## `core/dokument`

### `core/dokument/__init__.py`

Dokumentenmodell ohne Qt.

- `__getattr__(name)`

### `core/dokument/bericht.py`

Bericht über das, was beim Öffnen/Speichern nicht verlustfrei ging.

- **class `IOReport`**
  - `warn(text)`
  - `__bool__()`
- **class `DocumentIOError`**(Exception) — Datei nicht lesbar oder nicht schreibbar — Text ist für Anwender gedacht.
- **class `PasswortNoetig`**(DocumentIOError) — Das Dokument ist verschlüsselt; ohne (richtiges) Kennwort lässt es sich nicht öffnen.
  - `__init__(falsch)`

### `core/dokument/dokument.py`

Das maßgebliche Dokumentmodell — reine Python-Daten, ohne Qt.

- **class `Position`**(NamedTuple)
- **class `Auswahl`**(NamedTuple)
  - `leer()`
- **class `Lauf`** — Ein Textstück mit einheitlichem Zeichenformat.
- **class `InlineObjekt`** — Ein Objekt, das wie ein Zeichen im Text steht (Bild, Form, Textfeld, Formel …). Zählt als eine Textstelle.
- **class `Absatz`**
  - `laenge()`
  - `text()`
- **class `Zelle`**
- **class `Tabelle`**
  - `zeilen()`
  - `spalten()`
  - `anker(zeile, spalte)` — Die Gitterstelle der sichtbaren Zelle, zu der (zeile, spalte) gehört.
  - `zelle(zeile, spalte)`
- **class `Rahmen`** — Ein Textrahmen im Fluss: enthält eigene Blöcke, hat Rahmen, Ränder, Breite und Umfluss. Wie eine Tabelle steht er immer hinter
- **class `Abschnitt`**
- **class `ListenEbene`**
- **class `ListenDefinition`**
- **class `Formatvorlage`**
- **class `Kommentar`**
- **class `Note`**
- **class `FreiesObjekt`** — Ein frei positioniertes Objekt, an einem Absatz verankert (Bild, Form, Textfeld …).
- **class `Dokument`**
  - `neue_id()`
  - `behaelter()` — Alle Blocklisten in Dokumentreihenfolge als (Besitzer, Liste); Besitzer ist ein Abschnitt, eine Zelle oder ein Rahmen.
  - `absaetze()` — Alle Absätze in Dokumentreihenfolge — der Inhalt einer Tabelle steht an der Stelle der Tabelle, Zelle für Zelle.
  - `tabellen()` — Alle Tabellen in Dokumentreihenfolge, eine äußere vor den Tabellen in ihren Zellen.
  - `finde(block_id)` — (Besitzer, Blockliste, Index, Block) zu einer Absatz-, Tabellen- oder Rahmen-Id; ``None``, wenn es sie nicht gibt.
  - `absatz(absatz_id)`
  - `tabelle(tabellen_id)`
  - `abschnitt_von(block_id)`
  - `reihenfolge()` — Absatz-Id → laufende Nummer in Dokumentreihenfolge (zum Vergleichen von Positionen).
  - `text()`
  - `anfang()`
  - `ende()`
- `_behaelter(besitzer)`
- `absaetze_in(bloecke)` — Alle Absätze einer Blockliste, auch die in Tabellen und Rahmen, in Dokumentreihenfolge.
- `_tabellen(bloecke)`
- `neues_dokument(seite)` — Ein leeres Dokument: ein Abschnitt mit einem leeren Absatz.
- `normalisiere(inhalte)` — Leere Läufe weglassen, benachbarte Läufe mit gleichem Format zusammenziehen.
- `teile(inhalte, versatz)` — Teilt eine Inhaltsliste an der Textstelle ``versatz`` in (davor, danach).
- `format_an(absatz, versatz)` — Das Zeichenformat, mit dem an dieser Stelle weitergeschrieben wird (das des Zeichens davor, am Absatzanfang das des ersten).

### `core/dokument/felder_text_kern.py`

- `_ohne_schalter(anweisung)`

### `core/dokument/formate.py`

Formate des Dokumentmodells: Zeichen, Absatz, Tabelle, Zelle, Rahmen — als einfache Wörterbücher mit festem Schema.

- **class `FormatFehler`**(ValueError) — Ein Format enthält einen unbekannten Namen oder einen Wert der falschen Art.
- `pruefe(art, werte, *, leer_erlaubt)` — Prüft ``werte`` gegen das Schema ``art`` und gibt eine Kopie zurück. ``None`` ist nur mit ``leer_erlaubt`` zulässig
- `verschmelze(basis, aenderung)` — Neues Format: ``basis`` mit den Werten aus ``aenderung``; ein Wert ``None`` entfernt die Eigenschaft.

### `core/dokument/formularfelder.py`

Formularfelder im Text: Textfeld, Kontrollkästchen, Schaltfläche. Arbeitet auf einer Bearbeitungssitzung (``s``); die Änderung gelangt über den Aufrufer

- `form_textfeld(s, text)`
- `form_kasten(s, beschriftung)`
- `form_knopf(s, aufschrift)`
- `kasten_ziel(s, pos)` — Die Auswahl und der neue Text für den Klick auf ein Kontrollkästchen ☐/☒ an Zeichenstelle ``pos``; ``None``, wenn dort keines steht.

### `core/dokument/gehe_zu.py`

„Gehe zu“: Sprungziele im Dokument — Seite, Zeile (Absatz), Überschrift, Textmarke, Kommentar, Fußnote, Endnote, Tabelle, Bild,

- `_kurz(t, n)`
- `_stellen(dok)` — Absatz-Id → Stelle des Absatzanfangs im Rohtext.
- `_seitenzahl(k)`
- `maximum(k, art)` — Obergrenze für Seite und Zeile.
- `seitenstart(k, n)` — Stelle des ersten Textes auf der Seite ``n`` (ab 1); hat die Seite keinen Text, der Anfang der nächsten mit Text.
- `zeilenstart(k, n)`
- `_ziele_ueberschrift(k)`
- `_ziele_textmarke(k)`
- `_ziele_beschriftung(k)`
- `_ziele_kommentar(k)`
- `_ziele_note(art)`
- `_tabellen(bloecke, stellen)` — (Tabelle, Stelle des Tabellenanfangs) aller Tabellen in Dokumentreihenfolge (auch geschachtelte).
- `_ziele_tabelle(k)`
- `_objekte(k, nur_art)` — [(Stelle, Art)] aller Objekte (im Text und frei positioniert) in Dokumentreihenfolge.
- `_ziele_bild(k)`
- `_ziele_abschnitt(k)`
- `ziele(k, art)` — [(Beschriftung, Position)] für die Listen-Arten.
- `springen(k, pos)` — Setzt die Schreibmarke an ``pos``; die Oberfläche zeigt die Stelle auf die Meldung des Frameworks hin.
- `positionen(k, element)` — Die Anfänge aller Elemente einer Art, der Reihe nach.
- `_ziel_index_leer(alle, element, i, hier, richtung)` — Index für „Weiter“/„Zurück“ ohne Eingabe.
- `ziel(k, element, eingabe, richtung)` — Wohin „Weiter“ (``richtung`` 1) oder „Zurück“ (-1) springt. ``eingabe``: leer = nächstes/voriges Element, „4“ = das vierte,

### `core/dokument/je_stand.py`

Zwischenspeicher je Dokumentstand: Ergebnisse, die nur vom Inhalt des Dokuments abhängen, einmal je Änderung berechnen.

- `je_stand(doc, name, bauen)` — ``bauen(doc)``, gemerkt am Dokument unter ``name``, bis sich das Dokument ändert (Qt vergibt dann eine neue Revision).
- `im_blick(p, b)` — Liegt der Absatz ``b`` im Ausschnitt, den der Maler ``p`` gerade zeichnet? Ohne Ausschnitt (ganzes Dokument): immer.

### `core/dokument/kompatibilitaet.py`

Kompatibilitätsregeln für Dateiformate (zuerst DOCX): Welche Eigenschaft einer Datei das Modell abbildet, erhält oder nicht kennt. Ohne Qt.

- **class `Regel`**
- `_r(element, umgang, wirkt, quelle, modell, verlust)`
- `regel(element)` — Die Regel zu einem Pfad wie ``w:rPr/w:spacing``; ``None``, wenn keine Vorgabe dazu aufgenommen ist.
- `umgang(art, name)` — Wie mit dem Element ``name`` (ohne Namensraum, zum Beispiel ``spacing``) unter ``art`` (``rPr``, ``pPr``, ``tblPr``, ``trPr``, ``tcPr``, ``sectPr``) umgegangen wird; ``None``: unbekannt.
- `erhaltene_elemente(dok)` — Zählt die erhaltenen (nicht dargestellten) Elemente im Dokument: Name („rPr/spacing“) → Anzahl. Nur Elemente, deren Regel sichtbare Wirkung angibt oder die keine Regel haben.
- `hinweis_erhalten(dok)` — Ein Satz für den Importbericht über Eigenschaften, die erhalten, aber nicht dargestellt werden; ``None``, wenn es keine gibt.

### `core/dokument/musterschluessel.py`

Die Schlüssel der Füllmuster (Prozentraster und Linienmuster) und ihre Namen in DOCX/OOXML — Qt-frei, für Oberfläche, DOCX und ODT gemeinsam.

- `_pct_name(p)`
- `patt_von_schluessel(schluessel)` — Der Name der Mustervorgabe (``a:pattFill/@prst``) zu einem Schlüssel; Prozentraster behalten ihren Namen (``pct25_5`` → ``pct25``).
- `schluessel_von_patt(prst)`

### `core/dokument/objekt_angabe.py`

Die „Angabe“ eines frei positionierten Objekts: Wörterbuch mit den Schlüsseln ``b``, ``h``, ``bh``, ``xh``, ``ah``, ``bv``, ``yv``, ``av``, ``hinter``, ``n``,

- `angabe_von(o)` — Die Angabe eines frei positionierten Objekts (``FreiesObjekt``).
- `felder_aus_angabe(a)` — Die Felder des ``FreiesObjekt``, die eine (geänderte) Angabe beschreibt, für ``objekt_aendern``.

### `core/dokument/orte.py`

Orte außerhalb des Kerns, die er braucht: Programmdaten, Vorlagenordner und Schriftordner.

- `anmelden(ressourcen, vorlagen, schriften)` — Das Framework meldet den Ordner der Programmdaten und je einen Anbieter für den Vorlagenordner und die Schriftordner an.
- `_angemeldet()`
- `ressourcen()` — Ordner der Programmdaten (Wortschatz, Vorlagenmuster, Texte).
- `vorlagen_dir()` — Standardordner der eigenen Vorlagen.
- `schrift_ordner()` — Die Ordner, in denen Schriften liegen.

### `core/dokument/pruefung.py`

Prüfung des Dokumentaufbaus. Ohne Qt.

- `pruefe_dokument(d)` — Gibt die Fehler als Texte zurück; eine leere Liste heißt: Der Aufbau stimmt.

### `core/dokument/serialisierung.py`

Das Dokumentmodell als einfache Daten (JSON-tauglich, ohne Markup) und zurück. Ohne Qt.

- `seite_zu_daten(seite)`
- `seite_aus_daten(daten)`
- `_fmt(fmt)`
- `bloecke_zu_daten(bloecke)`
- `bloecke_aus_daten(daten)`
- `dokument_zu_daten(d)`
- `dokument_aus_daten(daten)`

### `core/dokument/values.py`

Neutrale Werte für Formateigenschaften (ohne Qt): was eine Eigenschaft eines Zeichen-, Absatz-, Tabellen- oder Rahmenformats annehmen kann.

- **class `Color`**
- **class `Brush`** — Pinsel; ``style`` ist der Musterindex (0 = kein Pinsel, 1 = Vollfarbe, weitere Muster zählen wie in Qt). Farbverläufe und Bildmuster kennt das Modell noch nicht.
- **class `GradientBrush`** — Pinsel mit Farbverlauf: ``kind`` ``linear`` (``punkte`` = x1, y1, x2, y2), ``radial`` (Mitte x, y, Radius, Brennpunkt x, y) oder ``conical`` (Mitte x, y, Winkel);
- **class `TextureBrush`** — Pinsel mit Bildmuster: ``style`` der Musterindex, ``png`` das Muster als PNG.
- **class `Pen`** — Stift (zum Beispiel die Kontur von Text): Pinsel, Breite, Strichart, Linienende und Ecken (Zahlen wie bei Qt).
- **class `Length`** — Längenangabe: ``kind`` ist ``variable``, ``fixed`` (Bildpunkte) oder ``percentage`` (Prozent).
- **class `LineSpacing`** — Absatzzeilenabstand: ``single``, ``proportional`` (Prozent), ``multiple`` (Faktor), ``fixed`` oder ``minimum`` (Bildpunkte).
- **class `RowHeight`** — Tabellenzeilenhöhe: ``minimum`` oder ``exact`` in Bildpunkten.
- **class `TabStop`** — Tabstopp: Position in Bildpunkten, Art (Zählung wie in Qt: 0 links, 1 rechts, 2 zentriert, 3 Trennzeichen) und Trennzeichen.

### `core/dokument/vorlagen.py`

Die mitgelieferten Gerüste (Brief, Bewerbung, Lebenslauf …) und eigene Vorlagen.

- `muster()`
- `_benutzer_zeilen(b, mit_name)`
- `_ersetze(text, b)`
- `geruest_schreiben(s, zeilen, benutzer, heute)` — Schreibt das Gerüst einer Dokumentvorlage über die zentrale Bearbeitung (``Bearbeitungssitzung`` ``s``) in das leere Dokument: Absätze,
- `vorlagenordner(settings)`
- `rubriken(ordner)` — Der Vorlagenordner nach Rubriken: jeder Unterordner ist eine Rubrik (Name → Dateien); lose Dateien liegen im Ordner selbst.
- `eigene_vorlagen(ordner)`

### `core/dokument/zusatz.py`

Zusatzdaten am Text: Kommentare, Fuß-/Endnoten, nachverfolgte Änderungen.

- `roemisch(n)`
- `neue_id(vorhanden)`
- `leere_meta()`
- `kommentar_farbe(geloest)`

## `core/dokument/abschnitte`

### `core/dokument/abschnitte/__init__.py`

Tür des Pakets ``core.dokument.abschnitte``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/dokument/abschnitte/abschnittsbearbeitung.py`

Abschnittsoperationen der Sitzung: Abschnittswechsel, Seiteneinrichtung, Kopf- und Fußzeilen, Dokumenteigenschaften. Ohne Qt.

- **class `AbschnittTeil`**
  - `_abschnitt(index)`
  - `abschnitt_index(block_id)` — Der Abschnitt (Index), in dem der Absatz oder die Tabelle steht.
  - `abschnitt_einfuegen(pos, beginn, seite)` — Beginnt an der Stelle einen neuen Abschnitt (nur im Fließtext, nicht in einer Tabelle). Der neue Abschnitt übernimmt die
  - `abschnitt_vor_einfuegen(block_id, beginn, seite)` — Beginnt einen neuen Abschnitt unmittelbar vor dem Block (Absatz, Tabelle oder Rahmen) im Haupttext — der Block davor beschließt
  - `abschnitt_entfernen(index, behalte)` — Hebt den Wechsel vor dem Abschnitt ``index`` auf: Sein Text gehört danach zum Abschnitt davor. ``behalte`` bestimmt,
  - `abschnitt_beginn_setzen(index, beginn)`
  - `seite_setzen(index, einrichtung, **felder)` — Ändert die Seiteneinrichtung eines Abschnitts (``index``; ``None``: aller Abschnitte) — entweder ganz (``einrichtung``)
  - `seite_ersetzen(index, einrichtung, ressourcen)` — Setzt die Seiteneinrichtung eines Abschnitts ganz; ``ressourcen`` sind die Bilddaten, auf die sie (Kopf-/Fußzeilenbilder)
  - `kopf_fuss_setzen(index, welche, text, align, fmt)` — Setzt Text, Ausrichtung oder Format einer Kopf-/Fußzeile (``welche``: header, footer, first_header, first_footer,
  - `eigenschaft_setzen(name, wert)` — Titel, Autor, Sprache, Zitierweise, Kennwort … — ``None`` entfernt die Eigenschaft.

### `core/dokument/abschnitte/deckblatt_vorlagen.py`

Deckblatt vorlagen: aus ``vcl.qt.rendering.textfelder.deckblatt`` herausgelöst.

- **class `Feld`** — Ein Platzhalter-Absatz: ``y`` = Oberkante als Anteil der Blatthöhe, ``x`` = linker Rand als Anteil der Blattbreite (bei links).
- **class `Gestaltung`**
- `_kontakt(y, farbe, x, ausrichtung, abstand)`
- `_arbeit(y, farbe)`
- `gestaltung(name)`
- `_stil(farbe, alpha)`
- `_verlauf(r, farben, senkrecht)`
- `_flaeche(b, r, fuellung)` — Rechteck füllen: Farbe (``#rrggbb``) oder Verlauf.
- `_wolken(b, r, y, farbe, n)`
- `_dreieck(x1, y1, x2, y2, x3, y3)`
- `_segelboot(b, x, y, s)`
- `_puzzle(b, x, y, s, farbe)`
- `_blume(b, cx, cy, s)`
- `_g_mosaik(b, r, w, h, x0, y0, R)`
- `_g_himmel(b, r, w, h, x0, y0, R)`
- `_g_sonne(b, r, w, h, x0, y0, R)`
- `_g_kopfbalken(b, r, w, h, x0, y0, R)`
- `_g_wellen(b, r, w, h, x0, y0, R)`
- `_g_blaurand(b, r, w, h, x0, y0, R)`
- `_g_stadt(b, r, w, h, x0, y0, R)`
- `_g_notizzettel(b, r, w, h, x0, y0, R)`
- `_g_sonnenblume(b, r, w, h, x0, y0, R)`
- `_g_gruen(b, r, w, h, x0, y0, R)`
- `_g_puzzle(b, r, w, h, x0, y0, R)`
- `_g_segel(b, r, w, h, x0, y0, R)`
- `_g_rahmen(b, r, w, h, x0, y0, R)`
- `_g_linien(b, r, w, h, x0, y0, R)`
- `_g_siegel(b, r, w, h, x0, y0, R)`
- `grafik(b, name, r)` — Die Grafik einer Gestaltung (ohne Text) auf das Blatt ``r``.
- `_grafik(b, name, r)` — Die Grafik einer Gestaltung (ohne Text) auf das Blatt ``r``.
- `_schrift(f, blatt_hoehe_px, quer)` — Schrift eines Feldes im Maßstab des Blattes (Original: A4 hoch = 1123 Bildpunkte; quer etwas kleiner).
- `zeichnen_mit(b, name, r, mit_text, engine)` — Gestaltung ``name`` auf das Blatt ``r`` (weißer Grund, Grafik, auf Wunsch die Platzhalter) über ein beliebiges Rendering-Backend.
- `hat_deckblatt(dok)` — Beginnt das Dokument mit einem Deckblatt (erster Absatz trägt die Angabe ``deckblatt``)?
- `entfernen(s)` — Das Deckblatt (erster Abschnitt) der Bearbeitungssitzung ``s`` herausnehmen; das Dokument bekommt die Einrichtung des zweiten Abschnitts.

### `core/dokument/abschnitte/seite.py`

Seiteneinrichtung: Papier, Ränder, Ausrichtung, Kopf- und Fußzeile.

- **class `HeaderFooter`** — Text mit Platzhalter {PAGE} und {PAGES}. Ausrichtung: left\|center\|right, dazu aussen\|innen (ungerade Seiten rechts bzw. links,
  - `kopie(text, align)`
  - `laeufe()` — (Text, Zeichenformat)-Stücke in Reihenfolge. Ohne gültige eigene Läufe gilt ein Stück: der ganze Text mit ``fmt``.
  - `is_empty()`
- **class `PageSettings`**
  - `landscape()`
  - `set_orientation(landscape)`
  - `set_paper(name)`
  - `paper_name()`
  - `content_width_px()`
  - `content_height_px()` — Höhe der Textfläche einer Seite, im Raster des Seitenumbruchs (``umbruchraster``).
  - `kopf_fuss_art(blatt, nummer)` — Welche Kopf-/Fußzeile ein Blatt trägt: "first" (Blatt 1 bei „Erste Seite anders“), "even" (gerade angezeigte Seitenzahl bei
  - `kopf_fuss(blatt, nummer)` — (Kopfzeile, Fußzeile) für das Blatt, siehe ``kopf_fuss_art``.
  - `erste_seite_versatz_px()` — Wie weit der Text der ersten Seite nach unten rückt, weil die Kopfzeile länger ist als der obere Rand: Der Text beginnt erst unter der
  - `copy()`
  - `spaltenraster_px()` — Das Spaltenraster der Textfläche: [(x, Breite)] je Spalte in Bildpunkten, x vom linken Textrand. Gleich breit oder — mit
  - `spalten_breite_px()` — Breite einer Textspalte (bei einer Spalte: die ganze Textbreite).

## `core/dokument/kopf_fusszeilen`

### `core/dokument/kopf_fusszeilen/__init__.py`

Tür des Pakets ``core.dokument.kopf_fusszeilen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/dokument/kopf_fusszeilen/optionen.py`

Optionen der Kopf- und Fußzeile auf einer Seiteneinrichtung (``PageSettings``): erste Seite anders, gerade/ungerade Seiten, Verknüpfung mit dem

- `erste_seite_anders_umschalten(seite)`
- `gerade_ungerade_umschalten(seite)` — Gerade Seiten bekommen eine eigene Kopf-/Fußzeile (zuerst eine Kopie der gewöhnlichen).
- `verknuepft(seite, was)`
- `verknuepfung_setzen(seite, was, an)`
- `leeren(seite, felder)`
- `abstand_mm(seite, zone)` — Der eingestellte Abstand, sonst der feste Abstand, den Lunivo zeichnet.
- `abstand_setzen(seite, zone, mm)`

### `core/dokument/kopf_fusszeilen/seitenzahl.py`

Seitenzahlen in Kopf- oder Fußzeile setzen und entfernen (Einfügen ▸ Seitenzahl). Arbeitet auf ``PageSettings``; keine Oberfläche.

- `_ohne_zahl(text)`
- `seitenzahl_setzen(page, ort, ausrichtung, muster, format, start, kapitel)` — Seitenzahl in Kopf- (``ort="kopf"``) oder Fußzeile setzen. Eine vorhandene Seitenzahl dort wird ersetzt, übriger Text bleibt;
- `seitenzahlen_entfernen(page)` — Seitenzahl (mit „Seite … von …“) aus Kopf- und Fußzeile entfernen. → ob es eine gab.
- `seitenzahl_loeschen_bereich(page, art, blatt)` — Seitenzahl nur auf einem Teil der Seiten eines Abschnitts entfernen (Seitenzahl löschen ▾ in der Kopf-/Fußzeilenleiste).
- `nummer(n, page, kapitel)` — Die Seitennummer ``n`` in der Zahlenart der Einrichtung, mit Kapitelnummer davor („2-1“).
- `text(vorlage, n, gesamt, page, kapitel)`
- `ausrichtung(align, n)` — „außen“: ungerade (rechte) Seiten rechts, gerade links; „innen“ umgekehrt. Andere Werte bleiben.
- `erste_nummer(page)` — Nummer der ersten Seite eines Abschnitts, wenn er nicht fortsetzt (sonst 1).
- `absatz_oben(lay, b)` — y der ersten Zeile des Absatzes im Textfluss — danach richtet sich, auf welcher Seite er beginnt. Nicht ``blockBoundingRect(b).top()``:
- `seitenwechsel(d, seitenhoehe)` — Zeichenstellen, an denen eine neue Seite beginnt (erste Zeile der Seiten 2, 3, …), nach der Höhe einer Seite im Layout.

## `core/formatierung`

### `core/formatierung/__init__.py`

Paket.


### `core/formatierung/formatbearbeitung.py`

Formatoperationen der Sitzung: Zeichen- und Absatzformat, Formatvorlagen, Listen und Nummerierung. Ohne Qt.

- **class `FormatTeil`**
  - `zeichenformat_anwenden(aenderung, auswahl, ersetzen)` — Setzt Eigenschaften im Bereich (``None`` als Wert entfernt eine). Ohne markierten Text gilt das Format für den Text, der
  - `zeichenformat_bei(pos)` — Das Zeichenformat an der Schreibmarke (das Tippformat, wenn eines gesetzt ist).
  - `absatzformat_anwenden(aenderung, auswahl, absatz_ids, ersetzen)`
  - `absatz_zeichenformat_anwenden(aenderung, auswahl, absatz_ids, ersetzen)` — Das Zeichenformat der Absatzmarke (gilt für Text, der in den leeren Absatz getippt wird).
  - `vorlage_setzen(vorlage)` — Legt eine Formatvorlage an oder ersetzt die gleichnamige.
  - `vorlage_loeschen(name)` — Entfernt die Vorlage; Text, der sie trägt, fällt auf ihre Basisvorlage zurück.
  - `vorlage_umbenennen(alt, neu)`
  - `_absaetze_mit_vorlage(name)`
  - `_vorlage_umhaengen(alt, neu)`
  - `vorlage_anwenden(name, auswahl, absatz_ids)` — Weist eine Vorlage zu. Absatzvorlage: das Absatzformat wird auf die Vorlage zurückgesetzt (Ortsangaben wie Seitenumbruch
  - `liste_anlegen(ebenen, name)` — Legt eine Listendefinition an. ``ebenen``: Liste von ``ListenEbene`` oder der Name einer Zahlen-/Aufzählungsart für eine
  - `_ebenen(ebenen)`
  - `liste_aendern(liste_id, ebenen, name)`
  - `_liste_holen(liste_id)`
  - `liste_anwenden(liste_id, auswahl, absatz_ids, ebene)`
  - `liste_entfernen(auswahl, absatz_ids)`
  - `listenebene_aendern(schritte, auswahl, absatz_ids)` — Stuft Listenabsätze tiefer (``+1``) oder höher (``-1``).
  - `liste_neu_beginnen(absatz_id, start)` — Die Zählung beginnt an diesem Absatz mit ``start``; ``None`` setzt die Zählung wieder fort.
  - `listenmarken()`

## `core/formatierung/absatz`

### `core/formatierung/absatz/__init__.py`

Tür des Pakets ``core.formatierung.absatz``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/formatierung/absatz/absatzopt.py`

Absatzoptionen des Absatz-Fensters: Die Logik liegt Qt-frei im Kern (``core/document/absatzoptionen.py``); dieses Modul bleibt für die Oberfläche erreichbar.


### `core/formatierung/absatz/absatzoptionen.py`

Absatzoptionen des Absatz-Fensters (Reiter „Zeilen- und Seitenumbruch“ und die Raster-Haken): Vorgaben, Speichern am Absatz, DOCX.

- `als_text(w)` — Die Abweichungen von der Vorgabe als ``Schlüssel=Wert;…`` (für eine Formatvorlage; leer = nur Vorgaben).
- `aus_text(text)`
- `in_ppr(ppr, w)` — Abweichungen von der Vorgabe als Elemente an ``w:pPr`` schreiben (in der Reihenfolge, die das Schema verlangt).
- `aus_ppr(ppr)` — Das Gegenstück zu ``in_ppr``: die Absatzoptionen aus ``w:pPr`` (nur, was gesetzt ist).

### `core/formatierung/absatz/tabfuell.py`

Füllzeichen vor Tabstopps (Punkte, Striche, Linie): Qt kennt sie nicht, Lunivo zeichnet sie selbst.

- `aus_docx(wert)`

### `core/formatierung/absatz/tabtext.py`

Tabstopps als Text, wie Formatvorlagen des Katalogs sie speichern: ``30.0:rechts:punkt;80.0:mitte:`` (Millimeter, Ausrichtung, Füllzeichen;

- `tabs_als_text(stopps)`
- `tabs_aus_text(text)`

## `core/formatierung/farben`

### `core/formatierung/farben/__init__.py`

Paket.


### `core/formatierung/farben/farben.py`

Die Grundfarben des Programms mit Namen — der eine Ort, an dem ein Farbwert steht.

- **class `Farbe`**

## `core/formatierung/schrift`

### `core/formatierung/schrift/__init__.py`

Die Schrift im Dokumentenkern, von der Datei bis zum Pixel — ohne Oberfläche und ohne fremde Textsatz-Systeme.

- `__getattr__(name)`

### `core/formatierung/schrift/datenbank.py`

Die Schriftdatenbank des Kerns: Sie ist die einzige Quelle dafür, welche Schriften es gibt und welche Datei zu einer Familie, einem Gewicht und Kursiv gehört.

- **class `Schnitt`** — Ein Schnitt einer Familie in einer Schriftdatei.
- `_namen_der_schrift(face)` — Die Namen aus der Namenstabelle, unter denen die Schrift in Listen stehen kann.
- `_schnitte_der_datei(pfad)` — Alle Schnitte einer Schriftdatei als ``(Schnitt, weitere Namen)``; nicht lesbare Dateien liefern nichts.
- **class `SchriftDatenbank`**
  - `__init__(ordner)`
  - `_ordner()`
  - `_gelesen()`
  - `familien()` — Die Familien aller gefundenen Schriften, alphabetisch: das, was die Auswahl der Oberfläche anbietet.
  - `hat_familie(familie)`
  - `_schluessel(familie)`
  - `finden(familie, gewicht, kursiv)` — Der Schnitt, der Familie, Gewicht (ab 600 fett) und Kursiv am besten trifft; ohne die Familie ihr Ersatz.

### `core/formatierung/schrift/engine.py`

Die Textsatz-Engine des Kerns: Schriftauflösung (Datenbank), Formen (HarfBuzz), Maße und Konturen (FreeType), Zeilenumbruch nach Wortgrenzen.

- `_stellen(vorschuebe)` — Stelle, Abstand vom Zeilenanfang und Breite jedes Zeichens.
- **class `HarfBuzzEngine`**(TextLayoutEngine)
  - `__init__(datenbank)`
  - `schrift_von(font)` — Die geladene Schrift (HarfBuzz-Font, FreeType-Schrift, Bruchgröße) für Ausgabewege des Kerns.
  - `schnitt_von(font)` — Der Schnitt (Datei und Index) der Schrift, zum Einbetten.
  - `font_metrics(font)`
  - `measure_text(text, font)`
  - `shape_text(text, font)`
  - `layout_paragraph(text, font, width)`
  - `glyphen_pfad(text, font, x, grundlinie)` — Der Text als Pfadanweisungen (M, L, Q, C, Z) mit der Grundlinie bei ``grundlinie`` in Bruchteilen von Bildpunkten.
  - `text_deckung(text, font, x, grundlinie, massstab)` — Der Text als Deckungsbilder in Geräte-Pixeln (FreeType-Raster in Gerätegröße) für Rasterflächen.

### `core/formatierung/schrift/ersatz.py`

Ersatzfamilien für Schriften, die auf dem System fehlen. Ohne Oberfläche, ohne fremde Programme.

- `_zeichenketten(element)`
- `_regeln_aus_datei(pfad, regeln)`
- `_alle_regeln()`
- `ersatzfamilien(name)` — Die Familien, die in dieser Reihenfolge für ``name`` versucht werden (kleingeschrieben, ohne Doppelte): Fontconfig-Regeln, metrisch gleiche Schrift, Standardschriften.

### `core/formatierung/schrift/formen.py`

Text formen: HarfBuzz setzt Zeichen zu Glyphen (Kerning, Ligaturen, Verschiebungen). Das Ergebnis gilt in Schrifteinheiten und ist unabhängig von der Größe; Vorschübe,

- **class `Glyphe`**(NamedTuple)
- `forme(s, text)` — Die Glyphen des Textes in einer Zeile.
- `vorschuebe(s, text)` — Vorschub je Zeichen in Bildpunkten. Mehrere Glyphen eines Clusters und mehrere Zeichen eines Clusters (Ligaturen, Zeichenhaufen) teilen ihren Vorschub gleichmäßig auf.

### `core/formatierung/schrift/konturen.py`

Glyphenkonturen als Pfade: Text wird zu Pfadanweisungen (``M``, ``L``, ``Q``, ``C``, ``Z``), die jede Zeichenfläche füllen kann (gedrehter Text, PDF, Texteffekte).

- `_kontur(s, glyphe)` — Anweisungen der Glyphe in Schrifteinheiten (y nach oben): ``("M", x, y)``, ``("L", x, y)``, ``("Q", cx, cy, x, y)``, ``("C", …)``, ``("Z",)``.
- `text_pfad(s, text, x, grundlinie)` — Pfadanweisungen des Textes ab ``x`` auf der Grundlinie ``grundlinie`` (Bildpunkte, y nach unten).

### `core/formatierung/schrift/raster.py`

Scharfer Text für Rasterflächen: FreeType rastert jede Glyphe in der tatsächlichen Gerätegröße (Zoom mal Bildschirmfaktor) mit leichtem senkrechtem Hinting,

- `_flaeche(s, geraete_px)` — Die Schrift, eingestellt auf ``geraete_px`` (Bruchteile von Geräte-Pixeln, nie auf ganze Pixel gerundet).
- `_glyphe(s, geraete_px, nummer, viertel)` — Deckungsbild einer Glyphe: ``(links, oben, breite, hoehe, zeilen)``; ``oben`` zählt von der Grundlinie nach oben.
- `text_deckung(s, text, x, grundlinie, massstab)` — Die Glyphen des Textes als Deckungsbilder ``(x, y, breite, hoehe, bytes)`` in Geräte-Pixeln. ``x`` und ``grundlinie`` sind Geräte-Koordinaten (y nach unten),

### `core/formatierung/schrift/schrift.py`

Eine geladene Schrift in einer Größe: HarfBuzz-Font zum Formen, FreeType-Schrift für Konturen und Maße, dazu die Zeilenmaße.

- **class `Schrift`**
  - `schluessel()` — Die Schriftdatei samt Schnitt: unabhängig von der Größe (Formen und Konturen gelten in Schrifteinheiten).
- `groesse_px(size_pt)` — Schriftgröße in Bildpunkten, auf 1/64 genau.
- `laden(schnitt, size_pt, hb_flaechen)` — Die Schrift ``schnitt`` in der Größe ``size_pt``; ``hb_flaechen`` gibt die HarfBuzz-Flächen wieder frei (eine je Datei und Schnitt).

### `core/formatierung/schrift/silbenfarben_modell.py`

Silbenfarben modell: aus ``vcl.qt.schrift.silbenfarben`` herausgelöst.

- `konfig_speichern(settings, k)`
- `farben(k)`
- `verfuegbar(sprache)` — Die Regeln brauchen nichts außer Python; pyphen verbessert nur die Wortgrenzen in Zusammensetzungen.
- `silben_an(settings)` — Ist die Lesehilfe „Silben farbig“ eingeschaltet? (Nur dieser eine Schlüssel; alle Werte liest ``konfig_lesen`` in der Anzeige.)
- `silben(wort, sprache)` — Das Wort in deutsche Sprechsilben (ein Eintrag, wenn es sich nicht teilen lässt).

### `core/formatierung/schrift/zeichenzusatz.py`

Zeichenzusätze der Gruppe „Schriftart“ ▸ Groß-/Kleinschreibung: Eingeschlossene Zeichen und Phonetisches Leitzeichen.

- `umschlossen_text(form, vorlage)`
- `umschlossen_lesen(text)`
- `ruby_text(ruby, ausrichtung, abstand, groesse)`
- `ruby_lesen(text)`

## `core/formatvorlagen`

### `core/formatvorlagen/__init__.py`

Tür des Pakets ``core.formatvorlagen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/formatvorlagen/formatvorlagen.py`

Auflösen von Formatvorlagen (reine Funktionen über dem Dokumentmodell).

- `vorlagenkette(dokument, name)` — Die Vorlage und ihre Basisvorlagen, von der allgemeinsten zur genannten.
- `wirksames_absatzformat(dokument, absatz)` — Absatzformat mit allem, was die Formatvorlage des Absatzes vorgibt; eigene Angaben gewinnen.
- `wirksames_zeichenformat(dokument, absatz, zeichenformat)` — Zeichenformat eines Laufs: Absatzvorlage, dann Zeichenvorlage, dann die eigenen Angaben.
- `ueberschriftsebene(dokument, absatz)` — 1…9 für Überschriften, 0 für Fließtext.
- `eingebaute_vorlagen()` — Name → ``Formatvorlage`` für die eingebauten Stile; alle bauen auf „Standard“ auf, Überschriften folgt „Standard“.

### `core/formatvorlagen/katalog.py`

Formatvorlagen des Katalogs (``core.formatvorlagen.zeichen.stile``) und des Dokumentmodells ineinander umrechnen; eine Katalogvorlage im

- `katalog_zu_vorlage(name, d)` — Eine Formatvorlage des Katalogs (``editor/text/stile.py``) als Vorlage des Dokumentmodells.
- `vorlage_zu_katalog(v)` — Die Felder einer Katalogvorlage (``stile.VORLAGE``), soweit das Modell sie führt — für das Fenster „Formatvorlage“.
- `vorlage_abgleichen(s, name)` — Legt die Katalogvorlage ``name`` in der Bearbeitungssitzung ``s`` an oder aktualisiert sie, wenn sie dort anders steht. → 1 bei Änderung.
- `vorlage_anwenden(s, name)` — Wendet die Vorlage ``name`` auf die Auswahl an („Fließtext“ heißt im Dokument „Standard“); vorher aus dem Katalog angleichen.
- `werte_aus_auswahl(s)` — Die Werte des Absatzes an der Schreibmarke als Vorgabe für „Neue Formatvorlage“ (Felder des Katalogs; ohne Liste).

## `core/formatvorlagen/zeichen`

### `core/formatvorlagen/zeichen/__init__.py`

Tür des Pakets ``core.formatvorlagen.zeichen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/formatvorlagen/zeichen/designs.py`

Designs des Reiters Seitenlayout: Farbschemen, Schriftpaare, Effekte und die Designs, die alles drei bündeln. Keine Oberfläche.

- `ueberschrift_farbe(schema)` — Die Farbe der Überschriften eines Farbschemas: Akzent 1.
- `design(name)` — Was ein Design setzt: {"kopf", "text", "farbe", "farben"} (Schriften, Überschriftfarbe, das ganze Farbschema).

### `core/formatvorlagen/zeichen/stile.py`

Formatvorlagen des Katalogs (Start ▸ Stile) — Vorgaben und eigene Änderungen (Start ▸ Stile ▸ ↘ Formatvorlagen verwalten).

- `namen()`
- `ist_eigen(name)`
- `eigene_angaben(name)` — Die selbst gesetzten Felder einer eigenen Vorlage (leer bei eingebauten).
- `laden_neu(text)`
- `_meta(x)` — „basiert auf“, „folgender Absatz“ und die Abweichungen von der Basis (nur bei Vorlagen mit Basis).
- `als_json_neu()`
- `pruefe_name(name)` — Darf eine neue Vorlage so heißen? → None, sonst der Grund.
- `anlegen(name, *, basis, folge, **felder)` — Neue Vorlage anlegen. → None bei Erfolg, sonst der Grund (Name leer oder schon vergeben).
- `loeschen(name)`
- `laden(text)`
- `als_json()`
- `definition(name, _tiefe)`
- `aendern(name, **felder)`
- `zuruecksetzen(name)`
- `name_zu_key(name)`
- `key_zu_name(key)`

## `core/geometrie`

### `core/geometrie/__init__.py`

Eigene Geometrie ohne Qt: Maße in Bildpunkten (96 dpi), y wächst nach unten. Umrechnung zu und von Qt: ``adapter/qt/geometrie.py``.

- `__getattr__(name)`

### `core/geometrie/grundformen.py`

Grundformen als Vektorpfade ohne Qt: Dreieck, Raute, Vieleck, Stern, Herz, Parallelogramm, Trapez, Blockpfeile, Kreuz, Wolke und Zylinder.

- `_vieleck(punkte, r)`
- `_stern(zacken, r, innen)`
- `_blockpfeil(r, schaft, kopf)` — Blockpfeil nach rechts: ``schaft`` = Anteil der Höhe, ``kopf`` = Anteil der Breite für die Spitze.
- `_gedreht(ops, r, viertel)` — Die Pfadanweisungen um ``viertel`` Vierteldrehungen im Uhrzeigersinn um die Mitte von ``r`` drehen (für Pfeile nach unten, links, oben).
- `_herz(r)`
- `_wolke(r)` — Wolke als Kranz aus Bögen: ``n`` Ausbuchtungen auf einer Ellipse.
- `_zylinder(r)`
- `grundform_pfad(art, r, adj)` — Der Umriss der Grundform ``art`` in ``r`` als Anweisungsfolge für ``VectorPath``; ``None``, wenn die Art unbekannt ist.

### `core/geometrie/margins.py`

Ränder (links, oben, rechts, unten) in Bildpunkten (96 dpi).

- **class `Margins`**
  - `horizontal()`
  - `vertical()`

### `core/geometrie/point.py`

Punkt in Bildpunkten (96 dpi, wie ``modelle/seite.py``), y wächst nach unten.

- **class `Point`**
  - `translated(dx, dy)`

### `core/geometrie/rect.py`

Rechteck in Bildpunkten (96 dpi): Ursprung links oben, y wächst nach unten.

- **class `Rect`**
  - `from_edges(left, top, right, bottom)`
  - `from_point_size(point, size)`
  - `left()`
  - `top()`
  - `right()`
  - `bottom()`
  - `top_left()`
  - `size()`
  - `center()`
  - `is_empty()`
  - `contains(point)` — Liegt der Punkt im Rechteck? Links und oben gehören dazu, rechts und unten nicht.
  - `intersects(other)` — Überlappen sich beide Flächen? Rechtecke, die sich nur an der Kante berühren, überlappen nicht.
  - `intersected(other)` — Die gemeinsame Fläche, ``None`` ohne Überlappung.
  - `united(other)` — Das kleinste Rechteck, das beide enthält (ein leeres Rechteck zählt nicht mit).
  - `translated(dx, dy)`
  - `adjusted(left, top, right, bottom)` — Kanten verschieben (wie Qt): positive Werte rücken die Kante nach rechts bzw. unten.
  - `shrunk(margins)` — Das Rechteck innerhalb der Ränder (die Textfläche einer Seite).
  - `grown(margins)`

### `core/geometrie/size.py`

Größe in Bildpunkten (96 dpi).

- **class `Size`**
  - `is_empty()`
  - `scaled(factor)`

### `core/geometrie/units.py`

Einheiten der Qt-freien Geometrie: Seiteneinstellungen in Millimetern, Layoutkoordinaten in Bildpunkten bei 96 dpi.

- `mm_to_px(mm)`
- `px_to_mm(px)`
- `umbruchraster(px)` — Auf 1/64 Bildpunkt abschneiden, damit Qt-Zeilengrenzen seitenübergreifend stabil bleiben.

## `core/korrektur`

### `core/korrektur/__init__.py`

Tür des Pakets ``core.korrektur``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/korrektur/fund.py`

Herkunft und Sicherheit eines Fundes; Auflösung, wenn mehrere Quellen dieselbe Stelle melden.

- `klemmen(wert, vorgabe)`
- `markieren(funde, quelle, text_laenge)` — Funde gegen den Datenvertrag ``ProofingIssue`` prüfen (ungültige fallen weg; Wörterbücher von außen werden umgewandelt), dann Quelle und
- `_rang(f)`
- `loesen(funde)` — Überschneidende Funde auflösen: der beste bleibt, die unterlegenen werden nicht angezeigt, aber als `verdraengt` vermerkt.
- `_bestaetigen(f)` — Punkt a): Quellen mit gleichem Vorschlag bestätigen den Fund und heben seine Konfidenz.
- `_konsens(f)` — Punkte a) und b): Bestätigung durch andere Quellen, ein abweichender Vorschlag macht aus „fehler“ einen „tipp“.
- `_gegenprobe_faellig(f, geprueft)` — Punkt c): unbestätigter, unsicherer Fehler, den eine andere Quelle im ganzen Bereich geprüft und nicht beanstandet hat.
- `abstimmen(funde, geprueft, in_ruhe, selbst, gegenprobe)` — Konsens zwischen den Quellen nach ``loesen`` (reine Funktion, idempotent).

### `core/korrektur/inkrement.py`

Inkrementelle Prüfung: nur die geänderte Stelle (plus Sicherheitsbereich) neu prüfen, den Rest verschieben und behalten.

- `verschieben(funde, pos, entfernt, hinzu)` — Funde nach einer Änderung (pos, entfernt, hinzugefügt) umrechnen. Betroffene Funde entfallen.
- `schmutz_abbilden(bereich, pos, entfernt, hinzu)` — Den bisher ungeprüften Bereich in die neuen Positionen umrechnen und um die neue Änderung erweitern.
- `pruefbereich(text, a, b, absaetze)` — Den geänderten Bereich auf ganze Absätze samt Sicherheitsbereich erweitern.
- `lohnt(laenge, von, bis)`
- `einsetzen(alt, von, bis, neue_relativ)` — Funde im Bereich [von, bis) durch die neuen (Positionen relativ zum Bereich) ersetzen.

### `core/korrektur/korrektur.py`

Gemeinsames Datenmodell eines Fundes der Schreibhilfe (Rechtschreibung, Grammatik, Stil, LanguageTool, KI).

- **class `FundFehler`**(ValueError) — Ein Fund entspricht nicht dem Datenvertrag von ``ProofingIssue``.
- **class `Verdraengt`** — Ein Fund einer anderen Quelle, der von einem besseren überlagert wurde (nur zur Nachvollziehbarkeit).
- `zeige_leer(s)` — Leerzeichen und Zeilenumbrüche in Worten statt in Symbolen: „2 Leerzeichen“, „Zeilenumbruch“ (auch gut vorlesbar).
- **class `ProofingIssue`**
  - `_pruefe_bereich(text_laenge)`
  - `_pruefe_texte()`
  - `_pruefe_herkunft()`
  - `pruefen(text_laenge)` — Wirft ``FundFehler``, wenn der Fund nicht dem Vertrag entspricht. → self.
  - `laenge()`
  - `zeige_alt()`
  - `zeige_neu()`
  - `hat_vorschlag()`
  - `ersetzt(**felder)` — Eine Kopie mit geänderten Feldern (der Fund selbst ist unveränderlich).
  - `verschoben(delta)`
  - `stellenschluessel()` — Sortierung nach Stelle: früher zuerst, bei gleichem Anfang der längere.
  - `von_dict(f)`
  - `als_dict()` — Wörterbuch wie bisher; Schlüssel ohne Wert (quelle, konfidenz, verdraengt) fehlen, wie bei den ursprünglichen Funden.
- `bereinigen(funde, text_laenge)` — Prüft jeden Fund gegen den Vertrag (``ProofingIssue`` oder Wörterbuch von außen, etwa aus LanguageTool); gültige kommen als

## `core/korrektur/grammatik`

### `core/korrektur/grammatik/__init__.py`

Paket.


### `core/korrektur/grammatik/satzbau.py`

Satzbau: aus ``core.korrektur.rechtschreibung.pruefung`` herausgelöst.

- `pruefe_kongruenz(text, funde)`
- `pruefe_satzende(text, funde)`
- `mach_hinweis(von, bis, grund, stelle)`
- `pruefe_satzbau(text, hinweise)`

### `core/korrektur/grammatik/zusammenschreibung.py`

Zusammenschreibung: aus ``core.korrektur.rechtschreibung.pruefung`` herausgelöst.

- `trenne_zusammen(wort)`
- `pruefe_zusammengeschrieben(text, funde)`
- `verwechslungen(wort)` — Wörter, bei denen genau ein Buchstabe gegen sein Spiegelbild getauscht ist (b/d, p/q). Eigene Hilfe, die
- `_ist_zusammensetzung(w)` — Zwei bekannte Wörter (mindestens vier Buchstaben), auch mit Fugen-s: „Wortabstand“.

## `core/korrektur/rechtschreibung`

### `core/korrektur/rechtschreibung/__init__.py`

Tür des Pakets ``core.korrektur.rechtschreibung``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/korrektur/rechtschreibung/autokorrektur.py`

AutoKorrektur beim Tippen. Greift erst, wenn ein Wort abgeschlossen ist.

- `_ordnung(m)`
- `korrigiere(text, an)`
- `kleinste_aenderung(alt, neu)` — → (von, bis, ersatz): nur der Abschnitt, der sich wirklich ändert — Formatierung bleibt sonst unberührt.

### `core/korrektur/rechtschreibung/pruefung.py`

- `ist_abkuerzung(text, punkt)`
- `gross_dahinter(m, text)`
- `regel(muster, bau, grund, art, gruppe, pruefe, flags)`
- `wende_regeln_an(text, regeln, funde)`
- `nachbar_woerter(w)` — Alle Wörter, die genau einen Handgriff entfernt sind.
- `_tippfehler_treffer(w, woerter)`
- `tippfehler_vorschlag(wort)`
- `_tippfehler_berechnen(w, woerter)`
- `_tippfehler_fund(text, m, gelernt, schalter, klang_an)`
- `pruefe_tippfehler(text, funde, gelernt, schalter)`
- `ist_korrektur(falsch, richtig)` — Sieht die Verbesserung dem Wort überhaupt ähnlich? Ein Rechtschreib-
- `_wort_fund(wort, stelle, eigene)` — Fund für ein Wort aus der mitgelieferten Liste oder aus selbst Gelerntem, sonst None.
- `pruefe_woerter(text, funde, gelernt, schalter)`
- `ohne_ueberschneidung(funde)` — Zwei Funde an derselben Stelle gehen nicht — die erste Änderung ließe
- `pruefer_aktiv(name, schalter)` — Ist der Prüfer eingeschaltet? Ohne Angabe sind alle an.
- `finde_probleme(text, gelernt, schalter)` — Alle Stellen, die auffällig sind — in derselben Reihenfolge wie am Handy.

### `core/korrektur/rechtschreibung/pruefung_hilfen.py`

Pruefung hilfen: aus ``core.korrektur.rechtschreibung.pruefung`` herausgelöst.

- `daten_ordner()` — Wo regeln.json und woerter.txt liegen.
- `_lies_regeln()` — Holt den gemeinsamen Wortschatz aus regeln.json.
- `uebernimm_schreibweise(original, verbesserung)`
- `mach_fund(von, bis, alt, neu, grund, art, wort_ebene)`
- `wort_um(text, stelle)`
- `ist_adresse(text, stelle)`
- `lade_woerter(pfad)` — Liest die deutsche Wörterliste. Sie liegt neben dieser Datei; fehlt sie,
- `wort_abstand(a, b)` — Wie viele Handgriffe liegen zwischen zwei Wörtern? Zwei vertauschte
- `uebergehen(wort, text, stelle, schalter)`

## `core/korrektur/silbentrennung`

### `core/korrektur/silbentrennung/__init__.py`

Tür des Pakets ``core.korrektur.silbentrennung``: öffentliche Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/korrektur/silbentrennung/silben_de.py`

Deutsche Sprechsilben — für „Silben farbig“ (Lesehilfe für Legasthenie).

- `_einheiten(w)` — Zerlegt in Buchstabeneinheiten: Vokalkerne (V…), Konsonanteneinheiten (K…). → Liste von (art, text).
- `_wortende(w)` — Zusätzliche Grenzen am Wortende für getrennt gesprochene Vokale: Ide-en, Mu-se-um, Fami-li-en, Fa-mi-li-e.
- `_stueck(w)` — Silbengrenzen (Indizes in w) innerhalb eines Wortstücks nach den Regeln der Sprechsilben.
- `_pyphen()`
- `_hat_kern(s)`
- `_hinweis_ok(w, p)` — Ist die von pyphen vorgeschlagene Stelle p ein Wortbaustein-Rand und keine bloße Zeilenumbruch-Stelle?
- `silben(wort)` — Das Wort in Sprechsilben. Wörter mit Ziffern/Sonderzeichen und ganz in Großbuchstaben bleiben ungeteilt.

### `core/korrektur/silbentrennung/trennung.py`

Silbentrennung für den Zeilenumbruch, ohne Qt: Trennstellen langer Wörter aus den pyphen-Mustern. Die Stellen sind Zeichenstellen im Text des Absatzes;

- `_woerterbuch(sprache)` — pyphen-Wörterbuch (zwischengespeichert); ``None``, wenn pyphen oder die Sprache fehlt.
- `trenner_fuer(sprache)` — Funktion ``text → Trennstellen`` (Zeichenstellen, vor denen eine Zeile enden darf) für die Sprache; ``None``, wenn es keine Muster gibt.

## `core/korrektur/sprache`

### `core/korrektur/sprache/__init__.py`

Paket.


### `core/korrektur/sprache/klang.py`

Vorschläge für ein einzelnes Wort (Rechtsklick-Menü): Klangvergleich über die Kölner Phonetik und Rangfolge.

- `_pruefung()`
- `_klangtafel()`
- `_gewicht(w, k)`
- `klingt_wie(wort, hoechstens)`
- `_rang(w, k, eigen, klang_gleich)`
- `_treffer_sammeln(w, woerter, gelernt)` — Nachbarwörter, dann Klanggleiche, ein selbst Gelerntes zuvorderst. Liefert (Treffer, eigen).
- `vorschlaege_fuer(wort, hoechstens, gelernt)`

### `core/korrektur/sprache/klangpruefung.py`

Klangpruefung: aus ``core.korrektur.rechtschreibung.pruefung`` herausgelöst.

- `regel_varianten(wort)` — Wörter, die eine feste Hörregel ergibt: b/d, p/q, schp→sp, scht→st, verdoppelter oder einfacher Mitlaut.
- `_geruest(w)`
- `_klang_kandidaten(w)`
- `_regel_vorschlag(w)` — Feste Hörregeln: ein einziges Wort (Umlaut-Paare zählen als eins) ist die Antwort, sonst None.
- `_klang_bewertet(w)` — Kandidaten mit Abstand (höchstens 3) als [(d, k)]; None, wenn w selbst eine Zusammensetzung ist.
- `_klang_reihe(bewertet)` — Nach Umlaut-Paaren zusammengefasst und gewichtet sortiert: [(Gewicht, Wort)].
- `_klang_eindeutig(reihe)`
- `klang_vorschlag(wort)` — Das eine Wort, das gemeint sein muss, oder None. Nur kleingeschrieben, ohne Rücksicht auf Satzstellung.
- `_klang_ausgeschlossen(text, m, gelernt, schalter)` — Wörter, bei denen der Klang-Prüfer nicht rät (Name, Adresse, schon bekannt, zusammengeschrieben ...).
- `_am_satzanfang(text, stelle)` — Steht davor nur Leerraum oder ein Satzzeichen (. ! ? :) mit Leerraum? Schaut nur rückwärts bis zum ersten Zeichen, das kein Leerraum
- `_klang_fund_wort(text, m, gelernt, schalter)` — Die Verbesserung für das Wort, falls der Klang-Prüfer sicher genug ist, sonst None.
- `pruefe_klang(text, funde, gelernt, schalter)`

### `core/korrektur/sprache/phonetik.py`

Lautvergleich für die Rechtschreibprüfung: Kölner Phonetik, Editierabstand, Wortvergleichs-Helfer.

- `de_schluessel(wort)`
- `ist_teilfolge(kurz, lang)`
- `gleicher_anfang(a, b)`
- `abstand(a, b)`
- `_in(zeichen, menge)`
- `_code_c(i, vor, nach)`
- `_koeln_code(c, i, vor, nach)` — Code eines Buchstabens; abhängig von Vorgänger und Nachfolger bei P, D, T, C, X.
- `koelner_phonetik(wort)`

## `core/korrektur/woerterbuecher`

### `core/korrektur/woerterbuecher/__init__.py`

Tür des Pakets ``core.korrektur.woerterbuecher``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/korrektur/woerterbuecher/haeufig.py`

Häufige deutsche Wörter.


### `core/korrektur/woerterbuecher/vorhersage.py`

Wortvorhersage und Themenwörter (daten/themenwoerter.json).

- `themenwoerter()` — Liest daten/themenwoerter.json: je Empfänger eine Liste von Wörtern.
- `thema_woerter(name)`
- `thema_aufnehmen(woerter)` — Themenwörter sind richtig geschrieben und bekommen keine Wellenlinie.
- `_liste()`
- `faengt_an_mit(anfang, hoechstens, gelernt, thema)`

## `core/layout`

### `core/layout/__init__.py`

Layout ohne Qt: Absatzzeilen, Objektpositionen und Seitenumbruch des Dokumentenmodells.


## `core/layout/drucklayout`

### `core/layout/drucklayout/__init__.py`

Tür des Pakets ``core.layout.drucklayout``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/layout/drucklayout/absatzlayout.py`

Absatzsatz im Fluss: Läufe, Listenmarken, Objekte in der Zeile, Absatzregeln. Ohne Qt. Teil des Flusses in ``seitenlayout.py``.

- `_umbruch_art(satz, z)` — ``"seite"`` oder ``"spalte"``, wenn die Zeile mit einem Seiten- bzw. Spaltenumbruch endet (Zeilenwechsel-Zeichen mit dem Zeichenformat ``umbruch``), sonst ``None``.
- **class `AbsatzLayout`** — Absatzsatz im Fluss: Läufe, Listenmarken, Objekte in der Zeile, Absatzregeln.
  - `marken_von(a, art)` — [(Zeichenstelle, Noten-Id)] der Notenmarken im Absatz; ``art`` „f“ Fußnoten, „e“ Endnoten.
  - `regeln_an()` — Die Umbruchregeln gelten im Seitenfluss mit gleich breiten Spalten (nicht in Zellen und Rahmen).
  - `satz(a, af, breite, ausschluss)` — Den Absatz setzen: → (Absatzsatz, (Abstand davor, Abstand danach), Listenmarke, Abstand der Marke vom linken Rand).
  - `trenner()` — Die Trennfunktion der Silbentrennung (``textlayout.trennung``), wenn sie für den Abschnitt (``seite.silbentrennung``) oder die Ansicht
  - `silben_stuecke(text, stil)` — Der Text in Stücke je Silbe mit abwechselnden Farben (Lesehilfe „Silbenfarben“); ``opt["silben"]``: ``funktion`` (Wort → Silben), ``farben``
  - `lese_stil(stil, z)` — Der Stil eines Textstücks mit den Einstellungen der Lesehilfe (Buchstaben- und Wortabstand) und ohne ausgeblendeten Text.
  - `umbruch_stelle(hs, w, folge)`
  - `objekte_platzieren(a)` — Frei positionierte Objekte dieses Absatzes auf die Seite legen; Objekte mit Umfluss engen den folgenden Text ein.
  - `absatz(a, folge)`

### `core/layout/drucklayout/engine.py`

Die Layout-Engine: legt ein ``Dokument`` auf Seiten. Ohne Qt.

- **class `LayoutEngine`** — Berechnet das Layout eines ``Dokument``. ``engine`` liefert Schriftmaße und Vorschübe (Standard: ``HarfBuzzEngine``).
  - `__init__(engine, optionen)`
  - `berechnen(dok)` — Das Dokument auf Seiten legen.
  - `hoehe_von_bloecken(dok, bloecke, breite)` — Summe der Zeilenhöhen der Absätze in den Blöcken bei der festen Breite ``breite`` (ohne Absatzabstände).

### `core/layout/drucklayout/ergebnis.py`

Das Ergebnis der Layoutberechnung: Seiten mit ihren Plätzen (Zeilen, Zellen, Rahmen, Objekte, Noten) und die gesetzten Absätze. Ohne Qt.

- **class `AbsatzOrt`** — Wo ein Absatz steht: je Zeile Seite und Rechteck.
- **class `Platz`** — Ein Stück Seite: eine Absatzzeile, eine Tabellenzelle, ein Rahmen, ein freies Objekt, eine Note oder der Trennstrich über den Noten.
- **class `Seite`**
- **class `Ergebnis`**
  - `cursor(absatz_id, index)` — (Seite, Punkt) der oberen linken Ecke der Zeile, in der die Schreibmarke vor dem Zeichen ``index`` steht.
  - `zeilennummern(art)` — (Seitenindex, y auf der Seite, Zeilenhöhe, Nummer) für jede nummerierte Zeile in Lesereihenfolge; ``art`` „seite“: auf jeder Seite neu ab 1.
  - `treffer(seite, punkt)` — (Absatz-Id, Zeichenstelle) für einen Punkt auf der Seite (die nächste Textzeile); ``None``, wenn die Seite keinen Text hat.
  - `objekt_bei(seite, punkt)` — Id des obersten freien Objekts an dem Punkt der Seite, sonst ``None``.
  - `seite_von(absatz_id)` — Der Index der Seite, auf der der Absatz beginnt.

### `core/layout/drucklayout/formatwerte.py`

Fachliche Zugriffe auf die Formate des Dokumentmodells (``core/document/formate.py``) für Textsatz und Layout. Ohne Qt.

- `_zahl(v, standard)`
- `farbwert(text)` — ``#rrggbb`` oder ``#rrggbbaa`` als (r, g, b, a); sonst ``None``.
- `zeichenformat(dok, absatz, fmt)` — Das wirksame Zeichenformat eines Textstücks (Vorlagen aufgelöst); die Grundschrift des Dokuments steht darunter.
- `absatzformat(dok, absatz)`
- `schrift(z)` — Die Schrift eines Textstücks aus dem wirksamen Zeichenformat.
- `kapitaelchen(z)`
- `kapitaelchen_stuecke(text, font)` — Der Text als Kapitälchen: Kleinbuchstaben werden zu verkleinerten Großbuchstaben; → [(Text, Schrift)] mit gleicher Zeichenzahl.
- `schreibweise(text, z)` — Der Text in Großbuchstaben, wenn das Format es verlangt; die Zeichenzahl bleibt gleich (ein Zeichen, das dabei mehrere würde, bleibt stehen).
- `stil(z)` — Stil eines Textstücks für Satz und Zeichnen: Farbe, Unterstreichen, Überstreichen, Durchstreichen, Hervorheben, Versatz der Grundlinie,
- `ausrichtung(a)`
- `abstaende(a)`
- `einzuege(a)` — (links, rechts, erste Zeile zusätzlich).
- `zeilenabstand(a)`
- `richtung(a)` — „rtl“ oder „ltr“, wenn der Absatz die Schreibrichtung festlegt; sonst ``None`` (das erste starke Zeichen entscheidet).
- `umbruch_vor(a)`
- `umbruch_nach(a)`
- `spaltenumbruch_vor(a)`
- `regeln(a)` — Die Umbruchregeln eines Absatzes: ``kontrolle`` (Witwen/Waisen, Vorgabe an), ``nicht_trennen`` (mit dem nächsten zusammen),
- `option(a, name)`
- `tabstopps(a, dok)` — ((Position, Art, Trennzeichen), …) der Tabstopps des Absatzes, aufsteigend, und der Standardabstand.
- `tabfuellung(a)` — Position (Bildpunkte) → Füllzeichen der Tabstopps („Position:Schlüssel;…“).
- `hintergrund(a)`
- `absatzrahmen(a)`
- `listen_einzug(ebene)` — (Beginn der Nummer, Beginn des Textes) einer Listenebene in Bildpunkten vom linken Rand.

### `core/layout/drucklayout/fussnotenlayout.py`

Fußnoten am Seitenende und Endnoten am Dokumentende. Ohne Qt. Teil des Flusses in ``seitenlayout.py``.

- **class `FussnotenLayout`** — Fußnoten am Seitenende und Endnoten am Dokumentende.
  - `noten_hoehe(eintraege)`
  - `note_satz(nr, nid)`
  - `noten_satz(marke, text, breite)` — Eine Fuß- oder Endnote gesetzt: Marke, zwei Leerzeichen, Text in der kleineren Notenschrift.
  - `endnoten_setzen()` — Die Endnoten am Ende des Dokuments: Trennstrich, dann jede Note mit kleiner römischer Nummer in der Reihenfolge ihrer Marken.
  - `noten_platzieren()` — Die Fußnoten unten auf jede Seite mit Marken setzen (Rechtecke in Seitenkoordinaten).
  - `noten_hoehe_seite(eintraege, breite, hoehe)`

### `core/layout/drucklayout/geometrie.py`

Maße und Kleinteile des Seitenlayouts: Blattabstand, Zellenpolster, Notenmaße, Mindestgrößen; die Gitterstelle einer Tabellenzelle.

- **class `_Z`** — Eine sichtbare Tabellenzelle an ihrer Gitterstelle.

### `core/layout/drucklayout/kopf_fusslayout.py`

Kopf- und Fußzeilen der Seiten, ohne Qt: aus der Seiteneinrichtung des Abschnitts den gesetzten Text je Seite, mit Seitenzahl in der gewählten

- `_ausrichtung(align, nummer)` — links/mitte/rechts, oder aussen/innen: auf ungeraden Seiten steht „außen“ rechts, auf geraden links.
- `_kapitelnummern(dok, erg, ebene)` — Seitenindex → Nummer der letzten Überschrift der Ebene ``ebene``, die auf oder vor der Seite steht (0: noch keine).
- `kopf_fuss_objekte_setzen(dok, erg)` — Frei positionierte Objekte der Kopf- und Fußzeile (``FreiesObjekt.wiederholen``) auf jedes Blatt des Abschnitts ihres Ankers legen.
- `kopf_fuss_setzen(engine, dok, erg)` — Setzt Kopf- und Fußzeile jeder Seite und trägt sie als Plätze ein.

### `core/layout/drucklayout/navigation.py`

Bewegung der Schreibmarke auf dem gesetzten Dokument: Zeichen, Wort, Zeile, Zeilenanfang/-ende, Seite, Dokumentanfang/-ende; Wortgrenzen. Ohne Qt,

- `_zeile(erg, pos)` — (Seite, Zeilenindex im Satz, Rechteck) der Zeile, in der die Stelle steht.
- `_zeilen_der_seite(erg, seite)`
- `_stelle_in(erg, platz, x)`
- `_senkrecht(erg, seite, r, x, runter)` — Die Stelle in der nächsten Zeile unter (über) der Zeile ``r``: zuerst eine Zeile, über der x liegt (dieselbe Spalte oder Zelle), sonst die
- `_wortgrenze(text, i, vor)` — Die nächste Wortgrenze rechts (``vor``) oder links von ``i`` im Text eines Absatzes.
- `wort_bei(erg, pos)` — Anfang und Ende des Wortes an der Stelle (für den Doppelklick).
- `bewegen(erg, pos, art, x)` — Die Stelle nach der Bewegung ``art`` (siehe ``BEWEGUNGEN``) und der gemerkte x-Wert: bei „hoch“/„runter“ und Seitenwechsel bleibt die

### `core/layout/drucklayout/objekte.py`

Lage von Bildern und Formen auf dem Blatt, ohne Qt: aus Verankerung und Größe das Rechteck in Blattkoordinaten (Ursprung links oben, Bildpunkte).

- `objekt_rechteck(anker, b, h, blatt_b, blatt_h, ml, mt, inhalt_b, inhalt_h, absatz_y, spalte_x, seite)` — Das Rechteck des Objekts auf dem Blatt. ``absatz_y``: oberer Rand des Absatzes (Blattkoordinate), ``spalte_x``: linker Rand der Spalte,

### `core/layout/drucklayout/objektlayout.py`

Lage frei positionierter Objekte auf dem Blatt, ohne Qt: aus Verankerung und Größe das Rechteck in Blattkoordinaten (Ursprung links oben, Bildpunkte).

- `objekt_rechteck(o, blatt_b, blatt_h, ml, mt, inhalt_b, inhalt_h, absatz_y, spalte_x, seite, spalte_b)` — Das Rechteck des Objekts auf dem Blatt. ``absatz_y``: oberer Rand des Ankerabsatzes (Blattkoordinate), ``spalte_x`` und ``spalte_b``:

### `core/layout/drucklayout/regeln.py`

Umbruchregeln eines Absatzes (Witwen/Waisen, Absatz zusammenhalten, mit dem nächsten Absatz zusammen), ohne Qt: die eine Stelle, die der Qt-freie Seitenumbruch (``seitenumbruch.py``)

- `umbruch_stelle(hs, regeln, rest, ganz, oben, folge)` — Vor welcher Zeile (0 = vor dem ganzen Absatz) beginnt die nächste Spalte oder Seite, damit die Regeln gelten? ``None``: kein Umbruch nötig.

### `core/layout/drucklayout/schreibmarke.py`

Schreibmarke und Auswahl auf dem gesetzten Dokument, ohne Qt: wo die Schreibmarke steht, welche Flächen eine Auswahl bedeckt und wohin eine

- `cursor_rechteck(erg, pos)` — (Seitenindex, Rechteck der Schreibmarke in Seitenkoordinaten) oder ``None``, wenn der Absatz nicht gesetzt ist.
- `auswahl_rechtecke(erg, auswahl)` — Seitenindex → Flächen der Auswahl (je Zeile ein Rechteck; ein mitgewähltes Absatzende zeigt sich als schmales Stück hinter der letzten Zeile).

### `core/layout/drucklayout/seitenlayout.py`

Die Layout-Engine: berechnet aus dem Dokumentmodell Seiten, Zeilen, Tabellen, Rahmen, Objekte und Noten. Ohne Qt.

- **class `_Fluss`**(AbsatzLayout, TabellenLayout, FussnotenLayout, TextUmfluss)
  - `__init__(engine, dok, marken, frei_an, optionen)`
  - `neue_seite()`
  - `weiter()`
  - `breite()`
  - `links()`
  - `frei()` — Höhe der Spalte auf dieser Seite abzüglich des Platzes, den die Fußnoten unten brauchen.
  - `platz_fuer(h, extra)`
  - `abstand_vor(a)` — Abstand vor einem Block: fällt mit dem Abstand unter dem vorigen zusammen und entfällt am Anfang der Spalte.
  - `abschnitt_beginnt(nr, abschnitt)`
  - `blocks(bloecke)`
  - `teilfluss(bloecke, breite)` — Blöcke in einer festen Breite setzen (Zelle, Rahmen): → (Höhe, Plätze relativ zur oberen linken Ecke). Die Zeilenrechtecke der Absätze
  - `auf_seite_setzen(plaetze, dx, dy, seite, kopie)` — Plätze aus einem Teilfluss (Zeilen, Zellen und Rahmen darin) an ihren Ort auf der Seite verschieben und eintragen.

### `core/layout/drucklayout/tabellenlayout.py`

Tabellen im Fluss: Spaltenbreiten, verbundene Zellen, wiederholte Kopfzeilen, Teilung hoher Zeilen. Ohne Qt. Teil des Flusses in ``seitenlayout.py``.

- **class `TabellenLayout`** — Tabellen im Fluss: Spaltenbreiten, verbundene Zellen, wiederholte Kopfzeilen, Teilung hoher Zeilen.
  - `masz(wert, art, gesamt)` — Eine Maßangabe (Bildpunkte, Art fest/prozent/auto) in Bildpunkten; ``None`` bei automatischer Größe.
  - `spaltenbreiten(t, breite_tab, luecke)` — Spaltenbreiten aus den Vorgaben (größer 0 = fest, 0 = frei): freie Spalten teilen sich den Rest; passt die Summe nicht, wird auf die
  - `tabelle(t)` — Eine Tabelle setzen: Spaltenbreiten aus den Vorgaben, Zeilenhöhen aus dem Inhalt (und der Mindesthöhe), Zeilen untereinander. Passt eine
  - `tabelle_frei(t)` — Eine frei platzierte Tabelle (``frei_x``/``frei_y`` ab der oberen linken Ecke des Satzspiegels): sie steht auf der Seite, auf der ihr Anker im
  - `zeile_teilen(zellen, inhalt, innen, zelle_platz, rand, luecke)` — Eine Tabellenzeile, die höher ist als eine ganze Seite, über mehrere Seiten setzen: je Seite so viele Zeilen jeder Zelle, wie passen.

### `core/layout/drucklayout/textumfluss.py`

Rahmen im Fluss und Flächen, um die der Text läuft (schwebende Objekte). Ohne Qt. Teil des Flusses in ``seitenlayout.py``.

- **class `TextUmfluss`** — Rahmen im Fluss und Flächen, um die der Text läuft (schwebende Objekte).
  - `ausschluss_fuer()` — Funktion (y, h) → (Einengung links, Einengung rechts, Unterkante): wie weit Flächen den Text ab dem jetzigen Stand einengen.
  - `rahmen(fr)` — Ein Rahmen im Text. Schwebend (links oder rechts): am Rand der Spalte an der aktuellen Höhe, der folgende Text läuft darum herum.

## `core/layout/drucklayout/ausgabe`

### `core/layout/drucklayout/ausgabe/__init__.py`

Rendering-Schnittstelle ohne Qt (Phase 8 der Qt-Entkopplung). Die Layout-Schicht liefert Zeichenanweisungen, ein Backend setzt sie um.

- `__getattr__(name)`

### `core/layout/drucklayout/ausgabe/backend.py`

Die Schnittstelle des Zeichnens. Koordinaten in Bildpunkten (96 dpi), y nach unten. Jede Methode muss vom Backend umgesetzt werden.

- **class `LinearGradient`** — Linearer Farbverlauf von ``start`` nach ``end``; ``stops`` = ((Stelle 0…1, Farbe), …).
- **class `RadialGradient`** — Runder Farbverlauf um ``center`` mit ``radius``; ``stops`` wie beim linearen Verlauf.
- **class `PatternFill`** — Muster (``key`` wie in der Mustergalerie) in ``color`` über der Grundfarbe ``ground``.
- **class `TextureFill`** — Eine der mitgelieferten Texturen (``papier``, ``granit``, ``holz``, ``stoff``, ``marmor``, ``sand``).
- **class `ImageFill`** — Ein Bild (Bytes einer Bilddatei), auf die Fläche gestreckt.
- **class `Style`** — Linien- und Füllangaben: Farbe als (r, g, b, a), Strichstärke in Bildpunkten (0 = keine Linie), Füllung ja/nein, gestrichelt ja/nein.
- `rgba(text, alpha)` — Farbe aus ``#rrggbb`` oder ``#rrggbbaa`` (``#rgb`` auch); ``alpha`` gilt, wenn der Text keinen eigenen Alphawert hat.
- **class `RenderTarget`**(Protocol) — Struktureller Zeichenvertrag: ein Backend implementiert diese Operationen ohne Qt-Basisklasse.
  - `state(opacity, translate, rotate, clip, antialias, clip_ellipse, flip_h, flip_v)`
  - `draw_text(text, position, font, style)`
  - `draw_text_box(text, rect, font, style, align, wrap, valign)`
  - `text_bounds(text, rect, font, align, wrap)`
  - `draw_rect(rect, style)`
  - `push_state(opacity, translate, rotate, clip, antialias, clip_ellipse, flip_h, flip_v)`
  - `pop_state()`
  - `draw_image(data, rect, smooth, wash, source_rect)`
  - `apply_image_effects(data, rect, ellipse, effects)`
  - `draw_effects_behind(data, rect, ellipse, effects)`
  - `draw_text_effects(text, font, origin, color, effects, contour, highlight, width, line_height, ascent, underline)`
  - `draw_text_path(text, font, origin, style)`
  - `draw_shadow(ops, color, blur, dx, dy)`
  - `draw_path(ops, style, antialias, union)`
  - `draw_ellipse(center, rx, ry, style)`
  - `draw_line(start, end, style)`
- **class `RenderBackend`**
  - `state(opacity, translate, rotate, clip, antialias, clip_ellipse, flip_h, flip_v)` — Zeichenzustand begrenzt ändern und bei jedem Ausgang sicher wiederherstellen.
  - `draw_text(text, position, font, style)`
  - `draw_text_box(text, rect, font, style, align, wrap, valign)` — Text in einem Rechteck: vertikal nach ``valign`` ("top", "center"), horizontal nach ``align`` ("left", "center", "right"), mit Zeilenumbruch bei ``wrap``.
  - `text_bounds(text, rect, font, align, wrap)` — Die Fläche, die ``draw_text_box`` mit denselben Angaben belegen würde.
  - `draw_rect(rect, style)`
  - `push_state(opacity, translate, rotate, clip, antialias, clip_ellipse, flip_h, flip_v)` — Zeichenzustand sichern und ändern: Ausschnitt ``clip`` (Rechteck) oder ``clip_ellipse`` (Ellipse im Rechteck, im bisherigen Koordinatensystem), Kantenglättung, Deckkraft (mit der bisherigen multipliziert),
  - `pop_state()` — Den mit ``push_state`` gesicherten Zustand wiederherstellen.
  - `draw_image(data, rect, smooth, wash, source_rect)` — Bild aus Bytes zeichnen. ``source_rect`` wählt einen normalisierten Quellausschnitt (0…1), ohne Quelldaten zu verändern.
  - `apply_image_effects(data, rect, ellipse, effects)` — Effekte, die das Bild selbst verändern (weiche Kanten, 3D-Format, 3D-Drehung): → (neue Bilddaten als PNG, ob die Ellipsenform noch gilt).
  - `draw_effects_behind(data, rect, ellipse, effects)` — Leuchten, Schatten, Tiefe und Spiegelung hinter dem Bild.
  - `draw_text_effects(text, font, origin, color, effects, contour, highlight, width, line_height, ascent, underline)` — Eine Textzeile mit Texteffekten (Schatten, Spiegelung, Leuchten, 3D, Kontur, Füllarten …): ``origin`` = Anfang der Grundlinie, ``width`` = Breite der Zeile,
  - `draw_text_path(text, font, origin, style)` — Den Umriss der Buchstaben als Pfad füllen und/oder mit einer Kontur zeichnen (``origin`` = Anfang der Grundlinie; Füllung auch als Verlauf).
  - `draw_shadow(ops, color, blur, dx, dy)` — Schatten eines Pfades: die Fläche in ``color`` (mit ihrem Alphawert), um (dx, dy) versetzt und mit Radius ``blur`` weichgezeichnet.
  - `draw_path(ops, style, antialias, union)` — Linienzug oder Fläche aus Anweisungen: ``("M", x, y)``, ``("L", x, y)``, ``("Q", cx, cy, x, y)``, ``("C", x1, y1, x2, y2, x, y)``, ``("Z",)`` (Teilpfad schließen),
  - `draw_ellipse(center, rx, ry, style)`
  - `draw_line(start, end, style)`

### `core/layout/drucklayout/ausgabe/pdfziel.py`

PDF-Zeichenfläche des Kerns: ein ``RenderBackend``, das Seiten direkt als PDF schreibt, ohne Qt und ohne weitere Bibliothek.

- `_mal(m, a)` — Matrix ``m`` nach ``a`` angewendet (zuerst ``a``, dann ``m``).
- `_z(v)`
- `_hex_text(s)`
- **class `_Bild`**
  - `__init__(nr, breite, hoehe)`
- **class `_Schriftobjekt`**
  - `__init__(name, schrift, datei)`
- **class `PdfZiel`**(TextAusKern, RenderBackend)
  - `__init__(engine, titel, autor)`
  - `neue_seite(breite_px, hoehe_px)`
  - `_seite_abschliessen()`
  - `_neu(inhalt)`
  - `als_bytes()`
  - `speichern(pfad)`
  - `push_state(opacity, translate, rotate, clip, antialias, clip_ellipse, flip_h, flip_v)`
  - `pop_state()`
  - `_gs_name(ca, cs)`
  - `_farbe(c)`
  - `_paint(pfad, style)` — Pfad (PDF-Anweisungen) nach ``style`` füllen und/oder umranden.
  - `_schranken(pfad)`
  - `_verlauf(f)`
  - `_kachelmuster(fuellung)` — Ein Kachelmuster (PDF ``PatternType 1``) mit der Kachel der Füllung, verankert im Benutzerkoordinatensystem; → Name in den Seitenressourcen.
  - `_ellipse(cx, cy, rx, ry)`
  - `_ops(ops)`
  - `draw_path(ops, style, antialias, union)`
  - `draw_rect(rect, style)`
  - `draw_ellipse(center, rx, ry, style)`
  - `draw_line(start, end, style)`
  - `draw_shadow(ops, color, blur, dx, dy)` — Schatten: PDF kennt keinen Weichzeichner; die Kante wird aus mehreren, nach außen wachsenden und schwächer werdenden Schichten gestuft.
  - `_schriftobjekt(font)`
  - `draw_text(text, position, font, style)`
  - `_schrift_schreiben(f)`
  - `_xobjekt_rgba(w, h, puffer)` — Ein RGBA-Puffer als Bild-XObject (Farbe flach, Alpha als weiche Maske).
  - `_puffer_zeichnen(w, h, puffer, rect)`
  - `_bild_in_groesse(data, rect)`
  - `apply_image_effects(data, rect, ellipse, effects)`
  - `draw_effects_behind(data, rect, ellipse, effects)` — Leuchten, Schatten und Spiegelung hinter dem Bild: dieselben Puffer wie im Rasterer, als Bilder mit Alpha eingebettet.
  - `draw_image(data, rect, smooth, wash, source_rect)`
  - `_bild_lesen(daten)`
  - `_jpeg(d)`
  - `_png(d)`
- `_entfiltern(roh, w, bpp, h)` — PNG-Zeilenfilter rückgängig machen (8 Bit je Kanal).

### `core/layout/drucklayout/ausgabe/rasterziel.py`

Rasterzeichenfläche des Kerns: ein ``RenderBackend``, das Seiten ohne Qt und ohne weitere Bibliothek in ein RGBA-Bild zeichnet (Editor-Ansicht, Druck, Bildexport).

- `_pt(m, x, y)`
- `_mal(m, a)` — Matrix ``m`` nach ``a`` angewendet (zuerst ``a``, dann ``m``).
- `_invers(m)`
- `_flaeche(poly)`
- `_kreis(cx, cy, r, n)`
- `_ellipse(cx, cy, rx, ry, n)`
- **class `RasterZiel`**(TextAusKern, RenderBackend)
  - `__init__(engine, breite_px, hoehe_px, massstab, papier)`
  - `als_rgba()`
  - `push_state(opacity, translate, rotate, clip, antialias, clip_ellipse, flip_h, flip_v)`
  - `pop_state()`
  - `_ausschnitt(user_poly, ist_rechteck)`
  - `_abdecken(polys, gerade, grenze)`
  - `_zeile(y, x0, cov, farbe, shader)`
  - `_fuellen(polys, gerade, farbe, shader)`
  - `_flach(ops)`
  - `_paint(teile, style, rechteck, gerade)`
  - `draw_path(ops, style, antialias, union)`
  - `draw_rect(rect, style)`
  - `draw_ellipse(center, rx, ry, style)`
  - `draw_line(start, end, style)`
  - `draw_shadow(ops, color, blur, dx, dy)` — Schatten: die Abdeckung der Form, um (dx, dy) versetzt und mit Radius ``blur`` (Bildpunkte) weichgezeichnet (dreimal Kastenfilter ≈ Gauß).
  - `draw_text(text, position, font, style)` — Waagerechter Text wird in Gerätegröße gerastert (scharf, Grundlinie auf ganzer Pixelzeile); gedrehter oder gespiegelter Text füllt die Glyphenpfade.
  - `_strich(teile, breite, kappe, ecke, muster)`
  - `_gestrichelt(pts, muster, geschlossen)`
  - `_linie(pts, hw, kappe, ecke, geschlossen)`
  - `_kachel_shader(fuellung)` — Farbe je Ausgabepixel aus der Kachel; die Kachel liegt im Benutzerkoordinatensystem (sie folgt Drehung und Zoom der Zeichenfläche).
  - `_verlauf(f)`
  - `_bild(daten, ziel_breite)`
  - `draw_image(data, rect, smooth, wash, source_rect)`
  - `_bild_fuellen(data, rect, polys, gerade, smooth, wash, source_rect, fertig)`
  - `_massstab()`
  - `_bild_in_groesse(data, rect)`
  - `_puffer_zeichnen(w, h, puffer, rect)`
  - `apply_image_effects(data, rect, ellipse, effects)`
  - `draw_effects_behind(data, rect, ellipse, effects)` — Leuchten, Schatten und Spiegelung hinter dem Bild (in dieser Reihenfolge).

### `core/layout/drucklayout/ausgabe/renderer.py`

Der Dokument-Renderer: zeichnet Seiten des Layout-Ergebnisses über das Dokumentmodell auf ein ``RenderTarget``. Seitenaufbau in ``seitenrenderer.py``, Text in

- **class `DokumentRenderer`**(SeitenRenderer)
  - `zeichne_seiten(b, dok, erg, indizes, zeilennummern_schrift)` — Mehrere Seiten nacheinander auf dasselbe Ziel (der Ursprung liegt für jede Seite an ihrer linken oberen Ecke; das Ziel richtet das der Aufrufer ein).

## `core/layout/drucklayout/ausgabe/bild`

### `core/layout/drucklayout/ausgabe/bild/__init__.py`

Tür des Pakets ``core.layout.drucklayout.ausgabe.bild``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/layout/drucklayout/ausgabe/bild/bild3d.py`

3D-Format und 3D-Drehung von Bildern ohne Qt, als reine Pufferoperationen auf RGBA-Bytes (nicht vormultipliziert).

- `_rgb(text, standard)`
- `stufenfarbe(basis, material, licht, t)` — Farbe der Tiefe in Stufe ``t`` (0 = vorn, 1 = hinten) nach Material und Beleuchtung (wie bei den Texteffekten).
- `tiefe_richtung(dreh)` — Einheitsvektor, in dem die Tiefe nach hinten läuft: schräg nach rechts unten, bei gedrehtem Objekt (3D-Drehung X/Y) entsprechend verschoben.
- `dreht(dreh)`
- `hat_abschluss(fx)`
- `braucht_nachbearbeitung(fx)` — Ändert der Effekt das Bild selbst (oberer Abschluss oder Drehung im Raum)?
- `hat_extrusion(fx)`
- `_einbetten(alpha, w, h, pad)` — Die Alphaebene in die um ``pad`` Pixel größere Fläche setzen.
- `_verschoben_zeile(zeile, sx)`
- `_kombiniert(alpha, W, H, rad, funktion)` — Die Alphaebene mit sich selbst in acht um ``rad`` verschobenen Lagen kombiniert (Maximum: aufgeweitet, Minimum: verkleinert).
- `_laeufe(alpha, W, H)` — Die Form als Läufe voller Deckkraft ``(y, x0, x1)`` und Einzelpunkte ``(y, x, a)`` (Ränder): so lässt sich die Form schnell stempeln.
- `_stempeln(ziel, W, H, form, ox, oy, farbe)` — Die Form in ``farbe`` (r, g, b) um ``(ox, oy)`` verschoben „über“ den Puffer legen.
- `extrusion(daten, w, h, ellipse, d3, dreh, sc)` — Die Tiefe des 3D-Formats hinter dem Bild → ``(W, H, RGBA, pad)``; das Bild liegt in dem Puffer um ``pad`` Pixel eingerückt und wird danach vorn darübergezeichnet.
- `_gradient(stops, t)`
- `_licht(band, w, h, art, st, umgekehrt)` — Das Band mit Licht von links oben (``st`` = Stärke 0…1) als Überlagerung ``[(r, g, b, a)]`` je Pixel (nur dort gesetzt, wo das Band liegt).
- `_aufgelegt(puffer, ueber, w, h)` — Die Überlagerung auf den Puffer legen, ohne die Deckkraft des Puffers zu ändern (Quelle über Ziel, nur wo das Ziel liegt).
- `abschluss_oben(daten, w, h, ellipse, ab, sc)` — Oberer Abschluss: ein Rand der Breite ``breite`` rundum, von links oben beleuchtet; ``hoehe`` bestimmt die Stärke von Licht und Schatten.
- `_projektion(w, h, dreh)` — (Zielviereck, Breite, Höhe) der gedrehten Fläche: Drehung um X, Y, Z und Perspektive (Sichtwinkel ``persp``, 0 = parallel), eingepasst in ``w`` × ``h``.
- `_homographie(von, nach)` — Die 3×3-Abbildung, die die vier Punkte ``von`` auf ``nach`` legt (Gauß-Verfahren); ``None``, wenn entartet.
- `gedreht(daten, w, h, ellipse, dreh, gerade)` — Das Bild im Raum gedreht (``x``, ``y``, ``z`` Grad, ``persp``); gleiche Größe, die Fläche passt vollständig hinein. ``gerade``: der Inhalt bleibt aufrecht
- `nachbearbeitet(daten, w, h, ellipse, fx, sc)` — Das Bild für das Zeichnen vorbereiten: oberer Abschluss des 3D-Formats eingearbeitet, dann im Raum gedreht. Die Form ist danach schon ausgeschnitten

### `core/layout/drucklayout/ausgabe/bild/bilddecoder.py`

Bilder lesen ohne Qt: zuerst über Pillow (alle gängigen Formate, schnell, mit Verkleinerung und EXIF-Drehung); ohne Pillow oder bei einem Fehler über die eigenen Decoder

- `_pillow(daten, ziel_breite)` — Alle gängigen Formate (JPEG auch progressiv, GIF, BMP, WebP, TIFF, PNG mit Zeilensprung …) über Pillow, ohne Qt; ``None``, wenn Pillow fehlt oder das Bild unlesbar ist.
- `_entpackt(daten)` — gzip-gepackte Vektorbilder (EMZ, WMZ, SVGZ) entpacken; höchstens 64 MB (Schutz vor gepackten Bomben).
- `_vektor(daten, ziel_breite)` — EMF, WMF und SVG (auch gepackt) über die Interpreter des Kerns, gerastert; ``None``, wenn es kein solches Bild ist.
- `bild_dekodieren(daten, ziel_breite)`
- `_png(d)`
- `_bits_lesen(z, n, tiefe)`
- `_basis(n)` — Orthonormale DCT-Basis der Größe n: ``c[x][u]``.
- **class `_Huffman`**
  - `__init__(zaehler, symbole)`
- **class `_Bits`**
  - `__init__(daten)`
  - `lesen(n)`
  - `symbol(h)`
- `_erweitern(v, n)`
- `_jpeg(d, ziel_breite)`

### `core/layout/drucklayout/ausgabe/bild/bildeffekte.py`

Bildeffekte ohne Qt: Schatten, Leuchten, Spiegelung (Reflektion) und weiche Kanten als reine Pufferoperationen auf RGBA-Bytes (``bytearray``, Zeile für Zeile).

- `skaliert(bw, bh, daten, w, h)` — Das RGBA-Bild auf ``w`` × ``h`` (bilinear; beim Verkleinern über Mittel vorab gemittelter Taps); ``daten`` wird nicht verändert.
- `ellipse_alpha(w, h)` — Ellipse im Rechteck ``w`` × ``h`` als geglättete Alphaebene (0…255).
- `form_alpha(daten, w, h, ellipse)` — Die Form des Bildes (seine Alphaebene), bei ``ellipse`` zusätzlich in der Ellipse beschnitten.
- `weichgezeichnet(ebene, w, h, radius)` — Die Alphaebene weichgezeichnet (dreimal Kastenfilter ≈ Gauß); große Radien rechnen verkleinert und vergrößern bilinear zurück.
- `weiche_kanten(daten, w, h, ellipse, radius)` — Das Bild mit zum Rand hin auslaufendem Alpha: die Form, um ``radius`` verkleinert und weichgezeichnet, als Maske.
- `png_bytes(w, h, rgba)` — Ein RGBA-Puffer als PNG-Datei (für Bilder, die weiter durch ``draw_image`` laufen).
- `getoent(ebene, w, h, farbe, deckkraft)` — Die Alphaebene als RGBA-Puffer in ``farbe`` (r, g, b) mit der Deckkraft ``deckkraft`` (0…1).
- `schatten_bild(daten, w, h, ellipse, farbe, deckkraft, weich_px, faktor)` — Schatten oder Leuchten: die getönte Form, um ``faktor`` skaliert und weichgezeichnet → ``(W, H, RGBA, Rand)``; das Bild ist um ``Rand`` Pixel größer als ``w`` × ``h``.
- `reflektion_bild(daten, w, h, ellipse, hoehe, alpha0)` — Spiegelung: das Bild senkrecht gespiegelt, nur der obere Streifen der Höhe ``hoehe``, nach unten ausblendend → ``(w, hoehe, RGBA)``.

### `core/layout/drucklayout/ausgabe/bild/fuellmuster.py`

Kacheln für Muster- und Texturfüllungen, ohne Qt: dieselben Bilder wie bisher (8 × 8-Muster aus Bayer-Matrix und Linienrichtungen; Texturen aus festem Zufallssamen),

- `_farbe(text, standard)`
- `muster_an(schluessel, x, y)` — Ist das Bildelement (x, y) der 8 × 8-Kachel in der Musterfarbe?
- `muster_kachel(schluessel, farbe, grund)` — 8 × 8-Kachel des Musters → ``(8, 8, [(r, g, b, a)] zeilenweise)``; ohne Grundfarbe bleibt der Grund durchsichtig.
- `textur_kachel(name, groesse)` — Textur ``papier``, ``granit``, ``holz``, ``stoff``, ``marmor`` oder ``sand`` → ``(g, g, [(r, g, b, a)] zeilenweise)``.
- `kachel_von(fuellung)` — Die Kachel zu einer ``PatternFill`` oder ``TextureFill`` des Backends.

### `core/layout/drucklayout/ausgabe/bild/metafile.py`

Windows-Metafiles (EMF und WMF) ohne Qt: die Datensätze für Linien, Rechtecke, Ellipsen, Pfade, Schrift und Bitmaps werden auf eine ``RenderTarget`` des Kerns gezeichnet.

- `ist_emf(blob)`
- `ist_wmf(blob)`
- `_mal(m, a)` — Matrix ``m`` nach ``a`` angewendet (zuerst ``a``, dann ``m``).
- `_pt(m, x, y)`
- `_basis(ziel, grenzen, spiegel)` — Zielrechteck ← logische Grenzen (und gegebenenfalls Spiegelung der Achsen).
- `_farbe(c)`
- **class `_Stift`**
  - `__init__(farbe, breite, aus)`
- **class `_Pinsel`**
  - `__init__(farbe, aus)`
- **class `_Schrift`**
  - `__init__(name, px, fett, kursiv)`
- **class `_Zeichner`** — Der Zustand des Zeichnens (Stift, Pinsel, Schrift, Matrix) und die Zeichenvorgänge auf der Fläche ``b``.
  - `__init__(b, engine, basis)`
  - `m()`
  - `_ops(ops)`
  - `_stil(gefuellt, gestrichelt)`
  - `zeichne(ops, gefuellt, gestrichelt, oben)`
  - `ausschnitt(x0, y0, x1, y1)` — Rechteckiger Ausschnitt in logischen Koordinaten (im Rechteck der abgebildeten Eckpunkte).
  - `sichern(extra)`
  - `wiederherstellen()`
  - `abschliessen()`
  - `text(t, x, y, grundlinie_versatz)`
  - `bild(datei, x, y, breite, hoehe)`
- `_rechteck_ops(x, y, w, h)`
- `_ellipse_ops(x, y, w, h)`
- `_rund_ops(x, y, w, h, rx, ry)`
- `_poly_ops(punkte, geschlossen)`
- `_norm(l, t, r, u)`
- `_rechteck(b, off)`
- `_emf_kopf(blob)`
- `masse_px(blob)` — Die Größe, die das Metafile auf dem Blatt haben soll (96 dpi), aus Rahmen (EMF) bzw. Platzhalterkopf (WMF); sonst ``None``.
- `begrenzt(breite, hoehe)`
- `emf_zeichnen(blob, b, ziel, engine)` — Das EMF als Vektorzeichnung in ``ziel`` auf ``b`` zeichnen (nichts außerhalb). ``False``, wenn es kein lesbares EMF ist.
- `_emf(b, z)`
- `_wmf_fenster(b, off)`
- `_wmf_kopf(blob)` — (Logische Grenzen, Beginn der Datensätze, Größe in px bei 96 dpi, Spiegelung waagerecht/senkrecht).
- `wmf_zeichnen(blob, b, ziel, engine)` — Das WMF als Vektorzeichnung in ``ziel`` auf ``b`` zeichnen. ``False``, wenn es kein lesbares WMF ist.
- `_wmf(b, off, z)`
- `metafile_rgba(blob, breite_px, hoehe_px, engine)` — Das EMF oder WMF gerastert: ``(breite, hoehe, RGBA)`` (doppelt so fein wie 96 dpi, höchstens ``MAX_SEITE_PX``); ``None``, wenn es kein lesbares Metafile ist.

### `core/layout/drucklayout/ausgabe/bild/svg.py`

SVG ohne Qt: ein häufig gebrauchter Teil des Formats wird auf eine ``RenderTarget`` des Kerns gezeichnet.

- `_mal(m, a)`
- `_pt(m, x, y)`
- `_name(tag)`
- `_zahl(text, standard)`
- `_farbe(text, deckkraft)`
- `_transform(text)`
- `_stil_attribute(e)`
- `pfad_ops(d)` — Die Pfaddaten (``d``) als Anweisungen (M, L, C, Z; Bögen als Kubikkurven).
- `_bogen(x1, y1, rx, ry, winkel, gross, links, x2, y2)` — Elliptischer Bogen (SVG-Endpunktform) als Kubikkurven.
- **class `_Svg`**
  - `__init__(wurzel, b, engine)`
  - `verlauf(ref, bbox, m, deckkraft)`
  - `zeichne(e, m, erbe)`
  - `ops(e, tag, st)`
  - `malen(ops, m, st)`
  - `text(e, m, st)`
- `_parsen(daten)`
- `ist_svg(daten)`
- `svg_masse(daten)` — Die natürliche Größe in Bildpunkten (Breite, Höhe) aus ``width``/``height`` oder ``viewBox``; ``None``, wenn keine Größe gefunden wird.
- `svg_zeichnen(daten, b, ziel, engine)` — Das SVG in ``ziel`` auf ``b`` zeichnen (Seitenverhältnis bleibt, zentriert, nichts außerhalb). ``False``, wenn es kein lesbares SVG ist.
- `svg_rgba(daten, breite_px, engine)` — Das SVG gerastert: ``(breite, hoehe, RGBA)``; Größe aus ``width``/``height``/``viewBox`` (mindestens doppelt so fein wie 96 dpi, höchstens 3000 Pixel); sonst ``None``.

## `core/layout/drucklayout/ausgabe/diagramm`

### `core/layout/drucklayout/ausgabe/diagramm/__init__.py`

Tür des Pakets ``core.layout.drucklayout.ausgabe.diagramm``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/layout/drucklayout/ausgabe/diagramm/diagrammformat.py`

Formate der Diagrammteile ohne Qt (``daten["teil_format"][teil]``): Füllung, Linie, Effekte, Text, Pfeile. Gezeichnet über das Rendering-Backend.

- `_farbe(text, standard)`
- `_mit_deckkraft(c, transparenz)`
- `fuell_dict(f)`
- `ist_keine(f)`
- `hauptfarbe(f)`
- `fuell_style(f, rect)` — Der Stil der Füllung eines Teils in ``rect``; ``None`` bei keiner Füllung oder wenn nichts gesetzt ist.
- `linie_stile(linie, standard_farbe, standard_breite)` — Die Linienstile eines Teils (mehrere bei ``kombiniert``: doppelt, dick-dünn …); leer bei „keine Linie“.
- `_versatz(linie)`
- `rahmen_zeichnen(b, rect, linie, standard_farbe, standard_breite)`
- `effekt(fmt, name)`
- `hat_effekte(fmt)`
- `_rect_ops(r)`
- `effekte_hinter(b, rect, fmt, farbe)` — Was hinter einem Teil liegt: 3D-Tiefe, Schatten, Leuchten und Spiegelung.
- `teil_zeichnen(b, engine, rect, fmt, grund, standard_fuell, standard_linie, hinweise)` — Ein Teil als Fläche: Effekte dahinter, Füllung, Linie; ``weich`` rechnet das Teil in einem eigenen Bild und blendet den Rand aus.
- `textwinkel(text_fmt)` — Der Drehwinkel des Textes aus ``feld``: ``winkel`` plus die Richtung (dreh90 +90, dreh270 −90, senkrecht wie dreh90).
- `schrift(text_fmt, standard, standard_farbe)` — (FontSpec, Farbe, Effekt) aus dem Textformat eines Teils.
- `text_zeichnen(b, engine, text, rect, text_fmt, standard, standard_farbe, ausr, valign, raender_standard, box, objekt_dreh)` — Text in ``rect`` nach dem Textformat (Größe, Winkel, Ränder, Ausrichtung im Feld, Effekte). → das Feld um den Text (mit Rändern).
- `pfeil_zeichnen(b, spitze, von, art, groesse, farbe, breite)` — Pfeilspitze (``pfeil``, ``offen``, ``oval``, ``raute``) an ``spitze``, Richtung von ``von`` nach ``spitze``.

### `core/layout/drucklayout/ausgabe/diagramm/diagrammtypen.py`

Diagrammarten: Katalog der Untertypen (Gruppen der linken Liste im Fenster), Kombinationen, Vorlagen, Altnamen, Beispieldaten.

- `ist_kreis(u)` — Alle Kreisarten (Kreis, 3D-Kreis, Kreis/Balken von Kreis, Ring).
- `hat_linien(u)` — Arten mit Linienreihen (Pfeile, Linienformat).
- `beispiel(untertyp)` — Beispieldaten für die Vorschau im Fenster nach Art des Untertyps (wie die Vorlage): (Titel, Rubriken, Reihen).
- `kombi_vorgabe(untertyp, anzahl)` — Belegung der Kombinationstabelle für eine fertige Kombination (die letzte Reihe ist Linie bzw. Säule).
- `art(daten)`

### `core/layout/drucklayout/ausgabe/diagramm/diagrammzeichner.py`

- `namen_angewendet(kategorien, reihen, ausgeblendet, quelle)` — Namensquelle des Diagrammfilters anwenden, ohne die Daten zu ändern (``zeile1``, ``spalte_a``, ``keine``).
- `_vorbereiten(d)`
- `zeichne_diagramm(b, r, d, geo)` — Das Diagramm in ``r`` zeichnen. ``geo`` (optional) füllt sich mit den Rechtecken der Teile; → Hinweise zu dem, was nicht dargestellt wird.

### `core/layout/drucklayout/ausgabe/diagramm/diagrammzeichner_hilfen.py`

Diagrammzeichner hilfen: aus ``core.layout.drucklayout.ausgabe.diagramm.diagrammzeichner`` herausgelöst.

- `_hell(c, f)`
- `_dunkel(c, f)`
- `_farbe(text, standard)`
- `_reihenfarbe(v, i, nr)`
- **class `_Z`**
  - `__init__(b, v, r, geo)`
  - `textformat(schluessel)`
  - `tx(schluessel, t, rect, ausr, valign, box, raender)` — Text nach dem Textformat des Teils ``schluessel`` (Größe, Winkel, Ränder, Effekte); → das Feld um den Text.
  - `melden(text)`
  - `breite(t, f)`
  - `text_(t, rect, ausr, valign, f, farbe)`
  - `teil(schluessel, rect)`

## `core/layout/drucklayout/ausgabe/objekte`

### `core/layout/drucklayout/ausgabe/objekte/__init__.py`

Tür des Pakets ``core.layout.drucklayout.ausgabe.objekte``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/layout/drucklayout/ausgabe/objekte/auswahlrenderer.py`

Auswahl, Schreibmarke und Formatierungszeichen auf dem Blatt zeichnen, ohne Qt. Alle Maße kommen aus dem Layout (``core.layout.drucklayout.schreibmarke``).

- `zeichne_auswahl(b, rechtecke, farbe)` — Die Flächen einer Auswahl auf der Seite (``core.layout.drucklayout.navigation.auswahl_rechtecke``) in der Auswahlfarbe.
- `zeichne_cursor(b, rect, farbe)` — Die Schreibmarke (``core.layout.drucklayout.navigation.cursor_rechteck``).
- `zeichne_formatzeichen(b, erg, index, absatzmarken, leerzeichen)` — Formatierungszeichen auf der Seite: ¶ am Ende jedes Absatzes, ↵ am Zeilenwechsel, · für Leerzeichen und → für Tabulatoren.

### `core/layout/drucklayout/ausgabe/objekte/blasen.py`

Sprechblasen (Kommentarkarten im Seitenrand) ohne Qt: Messen und Zeichnen mit der Textsatz-Engine; Anzeige und Druck benutzen dieselben Funktionen.

- `schrift_von(font)` — Die Schrift als ``FontSpec``: eine fertige ``FontSpec`` bleibt, eine Beschreibung mit ``familie``, ``groesse_pt``, ``gewicht`` und ``kursiv``
- `zeilen(engine, text, font, breite)` — Der Text in Zeilen der Breite ``breite`` (Absätze bleiben, Wörter brechen um).
- `messen(engine, text, breite, font)` — Höhe der Blase bei gegebener Breite.
- `_rund(x, y, w, h, rad)`
- `zeichne_blase(b, engine, autor, datum, farbe, text, r, font, farben)` — Eine Blase zeichnen wie eine Karte: Kreis mit Initial, Name fett, Datum, Menüzeichen, darunter der Text.
- `verbindung(b, farbe, x_text, y_text, r, rechts)` — Linie vom Text zur Blase: waagerecht aus dem Seitenrand, dann zur Mitte der Kopfzeile.

### `core/layout/drucklayout/ausgabe/objekte/linien.py`

Linienarten ohne Qt: einfach, gepunktet, gestrichelt, Strich-Punkt, doppelt, dreifach, Dünn-Dick-Folgen und Wellenlinien, als Zeichenanweisungen für ein ``RenderTarget``.

- `_bauen()`
- `zeichne_linie(b, farbe, breite_pt, art, x1, y1, x2, y2, massstab)` — Eine einzelne Linie in ihrer Art; ``massstab`` rechnet pt in Bildpunkte um (96/72 am Bildschirm, mal Zoom).
- `zeichne_rahmen(b, farbe, breite_pt, art, seiten, r, massstab, innen_y)` — Die gemeinten Seiten (``t``, ``b``, ``l``, ``r``; ``h`` = Linien zwischen Absätzen bei ``innen_y``) eines Rechtecks in der Linienart.
- `rahmen_aus_text(text)` — Die Rahmenangabe eines Absatzes „Farbe\|Breite pt\|Art\|Seiten\|oben,unten,links,rechts“ → (Farbe, Breite pt, Art, Seiten, Abstände pt oder ``None``).
- `zeichne_absatzrahmen(b, text, flaeche, innen_y)` — Der Rahmen um die Fläche zusammenhängender Absätze (``flaeche`` = ihre Zeilen auf der Seite), mit dem Abstand der Angabe zum Text.

### `core/layout/drucklayout/ausgabe/objekte/objekte.py`

Bilder und Formen über das Rendering-Backend zeichnen (ohne Qt): Füllung, Bild, Ausschnitt (Ellipse), Kontur und Drehung eines Bildobjekts; Formen aus Grundformen und Pfaden.

- `dunkler(farbe, faktor)` — Abdunkeln wie ``QColor.darker``: der Hellwert (V) wird mit 100 / ``faktor`` multipliziert.
- `heller(farbe, faktor)` — Aufhellen wie ``QColor.lighter``: der Hellwert (V) wird mit ``faktor`` / 100 multipliziert; was über 255 hinausgeht, nimmt die Sättigung weg.
- `fuellstil(f, r, bild)` — Der Stil für die Füllung eines Rechtecks; ``None``, wenn es keine Füllung gibt (oder eine Bildfüllung ohne ``bild``). ``bild``: Bytes des Füllbildes.
- `kontur_stil(s)`
- `zeichne_bild(b, obj, rect, daten, fuellbild)` — Das Bildobjekt in ``rect`` zeichnen: Drehung um die Mitte, Effekte hinter dem Bild, Füllung, Bild (bei ``ellipse`` im Oval beschnitten), Kontur innerhalb des Rechtecks.
- `zeichne_platzhalter(b, r)` — Ersatz für ein fehlendes Bild: graue Fläche mit Rahmen und Kreuz.
- `_auf_flaeche(o, r)` — Eine Pfadanweisung mit Koordinaten von 0 bis 1 auf das Rechteck ``r`` abbilden.
- `_spitze(x0, y0, x1, y1, laenge)` — Pfeilspitze in (x1, y1) einer Linie von (x0, y0): zwei Striche.
- `_linie_pfad(s, r)`
- `form_pfad(s, r)` — Der Umriss der einfachen Grundformen in ``r``; ``None`` für Katalogformen, die das Backend nicht aus Grundformen baut.
- `zeichne_form(b, s, rect, fuellbild, nachher)` — Eine Form in ``rect`` zeichnen (Schatten, Füllung, Kontur, Drehung, Deckkraft). ``False``, wenn die Art nur das Qt-Zeichnen der Anwendung kennt.

### `core/layout/drucklayout/ausgabe/objekte/objektrenderer.py`

Objekte des Dokumentmodells (``InlineObjekt``, ``FreiesObjekt``) über das Rendering-Backend zeichnen, ohne Qt.

- `zeichne_objekt(b, dok, art, breite, hoehe, ressource, daten, rect, engine)` — Ein Objekt in ``rect`` zeichnen. ``engine``: die Textsatz-Engine für den Text in Formen, Textfeldern und WordArt (ohne sie setzt das Backend den Text).
- `_text_setzen(b, engine, text, font, farbe, ausr, rect, valign)` — Text in ``rect``: Zeilenumbruch und Ausrichtung über die Textsatz-Engine (die Zeilen zeichnet der Textrenderer wie im Fließtext); ohne Engine setzt ihn das Backend.
- `_absaetze_setzen(b, engine, absaetze, standard, farbe, rect)` — Die Absätze eines Textfelds mit ihren eigenen Schriften, Einzügen, Ausrichtungen und Zeilenabständen setzen und zeichnen.
- `_wordart_stil(d, breite, hoehe)`
- `_zeichne_verformt(b, engine, rect, text, font, d, warp)` — WordArt auf einem Bogen oder einer Welle: jedes Zeichen sitzt an seiner Stelle der Bahn und folgt ihrer Richtung; die Schrift wird so verkleinert, dass alles in ``rect`` passt.
- `zeichne_wordart(b, engine, rect, d)` — WordArt ohne Bild: der Text als Pfad mit Füllung (Farbe oder Verlauf), Kontur und Schatten, eingepasst in ``rect``. ``d``: ``text``, ``schrift``, ``pt``, ``fett``, ``kursiv``,
- `_form_text(b, rect, innen, form, engine)` — Der Text einer Form, mittig in ihr; ohne eigene Farbe weiß auf dunkler und schwarz auf heller Füllung.
- `zeichne_textfeld(b, obj, rect, daten, engine)` — Ein Klartextfeld mit einem Format nativ zeichnen; für Runs, Ketten und Effekte bleibt das Bild der Rückfall.

## `core/layout/drucklayout/ausgabe/seite`

### `core/layout/drucklayout/ausgabe/seite/__init__.py`

Tür des Pakets ``core.layout.drucklayout.ausgabe.seite``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/layout/drucklayout/ausgabe/seite/kopffuss.py`

Kopf- und Fußzeile einer Seite zeichnen, ohne Qt: Textstücke mit eigener Schrift, Farbe, Unterstreichen, Durchstreichen und Hervorheben, Zeile für Zeile ausgerichtet, vertikal in der

- `schrift(grund, fmt)` — Schrift einer Kopf-/Fußzeile aus ihrem Zeichenformat (``family``, ``size_pt``, ``bold``, ``italic``, ``script`` hoch/tief verkleinert).
- `_mit_effekt(hf)`
- `zeichne_zeile(b, engine, hf, rect, text_fn, ausrichtung, grund)` — Eine Kopf- oder Fußzeile in ``rect``. ``text_fn`` ersetzt Felder (Seitenzahl …) im Text. ``False``, wenn sie Texteffekte trägt und der Aufrufer sie anders zeichnen muss.

### `core/layout/drucklayout/ausgabe/seite/seitenrahmen.py`

Der Rahmen um die Seite („Rahmen und Schattierung“ ▸ Seitenrand) ohne Qt: Lage, Abstände, Kunstrahmen und Linienrahmen als Zeichenanweisungen für ein ``RenderTarget``.

- `abstaende_pt(b)` — (oben, unten, links, rechts) in pt.
- `rechteck(b, page, seite)` — Das Rechteck des Rahmens in Bildpunkten, auf einer Seite mit dem Rechteck ``seite``.
- `_vieleck(punkte)`
- `_figur(art, mitte, groesse)` — Umriss einer Figur als Pfadanweisungen (``core.layout.drucklayout.ausgabe.RenderTarget.draw_path``).
- `kunst_zeichnen(backend, rect, art, breite_px, farbe)` — Einen Kunstrahmen entlang der Kanten: Figuren in regelmäßigem Abstand (Zickzack als Linienzug).
- `zeichnen(backend, b, page, seite)` — Den Seitenrahmen auf eine Seite zeichnen (Linie in ihrer Art oder Kunstrahmen).

### `core/layout/drucklayout/ausgabe/seite/seitenrenderer.py`

Der Dokument-Renderer: zeichnet eine Seite des Layout-Ergebnisses (``core.layout.LayoutErgebnis``) über das Dokumentmodell auf ein ``RenderTarget``.

- **class `SeitenRenderer`**
  - `__init__(engine)`
  - `zeichne_seite(b, dok, erg, index, zeilennummern_schrift)` — Seite ``index`` zeichnen. Der Ursprung des Backends liegt an der linken oberen Ecke der Seite.
  - `_satz(b, satz, rect)` — Alle Zeilen eines gesetzten Textes (Note, Kopf-/Fußzeile) ab der Oberkante von ``rect``.
  - `_inline_objekte(dok, erg, seite)` — Id → ``InlineObjekt`` für die Absätze der Seite.
  - `_seitenbilder(b, dok, erg, seite, hinten)` — Bilder der Kopf- und Fußzeilen (``PageSettings.bilder``): Angaben mit ``ort`` kopf/fuss (kopf1/fuss1 auf dem ersten Blatt bei „Erste Seite anders“) und
  - `_freie_objekte(b, dok, seite, hinten, engine)` — Frei positionierte Objekte der Seite in Stapelreihenfolge, hinter oder vor dem Text.
  - `_absatzrahmen(b, erg, seite)` — Rahmen um Absätze: aufeinanderfolgende Absätze mit gleicher Angabe teilen sich einen Rahmen (mit Linien dazwischen, wenn die Angabe „h“ nennt).

### `core/layout/drucklayout/ausgabe/seite/seitenschmuck.py`

Seitenschmuck ohne Qt: Seitenfarbe, Seitenrahmen und Wasserzeichen einer Seite in der richtigen Reihenfolge und Schicht (hinter oder vor dem Text).

- `zeichne_seitenschmuck(b, engine, page, hintergrund, flaeche, rahmen, wasserzeichen)` — Seitenfarbe, Seitenrahmen und Wasserzeichen. Maße in 96-dpi-Bildpunkten, Ursprung links oben; ``flaeche`` überschreibt das Seitenrechteck.

### `core/layout/drucklayout/ausgabe/seite/seitenueberlagerung.py`

Alles, was über dem Seitenbild eines Blattes liegt und zum Dokument gehört — Auswahl, Suchtreffer, Rechtschreibwellen, Kommentar- und Änderungsmarken,

- **class `Ueberlagerung`** — Was auf dem Blatt über dem Text zu sehen ist (Flächen je Seite, in Dokument-Bildpunkten).
  - `schluessel()` — Wenn sich dieser Wert nicht ändert, bleibt das Überlagerungsbild gleich (die Schreibmarke zählt nicht dazu, sie hat ein eigenes Bild).
- `_hilfen(b, erg, i, u)` — Gitter, Textgrenzen, Lesefokus und Zeilenfokus über dem Blatt.
- `rendere_ueberlagerung(engine, erg, i, u, massstab)` — Die durchsichtige Ebene des Blattes ``i`` als ``(breite, hoehe, rgba)`` in Geräte-Pixeln (``massstab`` = Zoom mal Bildschirmfaktor).
- `rendere_cursor(engine, rect, farbe, massstab)` — Die Schreibmarke als kleines Bild: ``(x, y, breite, hoehe, rgba)`` mit der Lage in Geräte-Pixeln des Blattes.

### `core/layout/drucklayout/ausgabe/seite/wasserzeichen.py`

Wasserzeichen einer Seite ohne Qt: Text oder Bild mit Lage, Größe, Drehung und Deckkraft als Zeichenanweisungen für ein ``RenderTarget``.

- `da(w)` — Ob das Wasserzeichen etwas zeigt (Text oder Bild).
- `bild_bytes(text)` — Die Bilddatei aus dem Base64-Text; ``None``, wenn sie fehlt oder kein bekanntes Bildformat ist.
- `deckkraft(w)`
- `lage(w, r, b, h)` — Mittelpunkt des Wasserzeichens (Breite b, Höhe h) im Seitenrechteck r.
- `schrift(engine, w, r)` — Schrift des Textwasserzeichens; „automatisch“ füllt die Seite (waagerecht 80 % der Breite, schräg 78 % der Diagonale).
- `zeichne(b, engine, w, r)` — Das Wasserzeichen ``w`` auf die Seite ``r`` (96-dpi-Bildpunkte) zeichnen.

## `core/layout/drucklayout/ausgabe/tabelle`

### `core/layout/drucklayout/ausgabe/tabelle/__init__.py`


### `core/layout/drucklayout/ausgabe/tabelle/tabelle.py`

Füllung und Rahmen einer Tabellenzelle (und eines Rahmens im Text) als Zeichenanweisungen, ohne Qt: aus den Eigenschaften des Zellformats und des Tabellenformats (Namen wie im Modell, siehe ``core/document``)

- `_farbe(b)`
- `_kante(name, r)`
- `zelle_anweisungen(rect, zelle, tabelle, rand, zoom)` — ``rect``: die Zelle auf dem Blatt; ``rand``: Rahmenstärke der Tabelle (mit Zoom); ``zelle``/``tabelle``: Eigenschaften der Formate.
- `rahmen_anweisungen(rect, rahmen)` — Füllung und Rahmenstrich eines Rahmens im Text (``rahmen``: Eigenschaften des Rahmenformats).
- `ausfuehren(backend, anweisungen)`

### `core/layout/drucklayout/ausgabe/tabelle/tabellenrenderer.py`

Füllung und Rahmen von Tabellenzellen und Textrahmen des Dokumentmodells, ohne Qt: aus den Formaten (``core/document/formate.py``) entstehen

- `_fuellung(text)`
- `_kante(angabe)` — (Farbe, Breite in Bildpunkten, Art) einer Kantenangabe „Farbe\|Breite pt\|Art“; ``None`` ohne gültige Angabe.
- `_linie(b, k, r, farbe, breite, art)`
- `zeichne_zelle(b, rect, zelle, tabelle)` — Füllung und Rahmen einer Zelle auf dem Blatt (``rect``); ``zelle`` und ``tabelle`` sind die Formate.
- `zeichne_textrahmen(b, rect, rahmen)` — Füllung und Rahmenstrich eines Textrahmens im Text (``rahmen``: sein Format).

## `core/layout/drucklayout/ausgabe/text`

### `core/layout/drucklayout/ausgabe/text/__init__.py`

Tür des Pakets ``core.layout.drucklayout.ausgabe.text``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/layout/drucklayout/ausgabe/text/texteffekte.py`

Texteffekte im Kern, ohne Qt: Farbverlauf, Muster-/Textur-/Bildfüllung, Kontur, Schatten, Leuchten, Spiegelung und 3D-Tiefe über den Glyphenpfaden des Textes.

- `effekt_lesen(wert)` — Der Effekt aus dem Zeichenformat (Wörterbuch oder JSON-Text); sonst leer.
- `_farbe(text, standard, transparenz)`
- `_abbilden(ops, a, b, c, d, e, f)` — Die Pfadanweisungen affin abgebildet: x' = a·x + c·y + e, y' = b·x + d·y + f.
- `_schranken(ops)`
- `_verlauf(schranken, v)`
- `_pinsel(d, farbe)`
- `_warp_y(art, y, u, hoehe, mitte_y)` — Die Höhe eines Punktes nach der Textverformung ``art`` (``u``: Lage 0..1 in der Breite des Textes).
- `_drehen_3d(x, y, mx, my, rx, ry, rz, dist)` — Ein Punkt nach der Drehung um Z, X, Y (Bogenmaß) um die Mitte mit Perspektive (``dist``: Augenabstand, 0 = keine).
- `_linienzuege(ops)` — Die Pfadanweisungen als feine Linienzüge (Kurven unterteilt): Liste von Punktlisten.
- `pfad_verformen(ops, fx)` — Die Glyphenpfade nach ``warp`` (Transformieren) und ``text_3d`` (3D-Drehung um X, Y, Z mit Perspektive); ohne beides unverändert.
- `_zuege_geschlossen(ops)` — Die Pfadanweisungen als feine Linienzüge: Liste von ``(Punkte, geschlossen)``.
- `_normale(a, q, b)` — Die Einheitsnormale am Eckpunkt ``q`` zwischen Vorgänger ``a`` und Nachfolger ``b`` (fehlende Nachbarn zählen nicht).
- `_versetzt(ops, abstand)` — Der Pfad seitlich um ``abstand`` verschoben (Eckpunkte entlang ihrer Normalen).
- `_bahnen(ops, form, breite)` — Die Striche einer Konturlinie: ``[(Pfad, Strichbreite)]`` — einfach ein Strich, sonst die Bahnen der Mehrfachlinie.
- `_ebene(b, schranken, rand, zeichne)` — Das, was ``zeichne(ziel)`` zeichnet, als Alphaebene auf einer eigenen Fläche um die Schranken → ``(x0, y0, breite, hoehe, alpha, faktor)`` (Maße in Pixeln der Ebene).
- `_ebene_zeichnen(b, x0, y0, w, h, rgba_puffer, faktor)`
- `_schieben(daten, w, h, sx, sy, fuell)`
- `_innerer_schatten(b, ops, s, box)` — Innerer Schatten: der Schatten der Fläche außerhalb des Textes, versetzt und weichgezeichnet, nur innerhalb der Buchstaben.
- `_verlauf_kontur(b, bahnen, fx, box, breite)` — Konturlinie mit Farbverlauf: die Striche (auch Mehrfachlinien) als Maske, gefüllt mit dem Verlauf.
- `zeichne_text_mit_effekt(b, engine, text, position, font, farbe, fx, kontur)` — Das Textstück ``text`` mit Grundlinie bei ``position.y`` samt Effekten: erst, was hinter dem Text liegt (Spiegelung, 3D-Tiefe, Schatten, Leuchten), dann der Text, dann

### `core/layout/drucklayout/ausgabe/text/textpfad.py`

Dokumenttext zeichnen, ohne dass die Zeichenfläche Schriften kennt: Die Glyphenkonturen kommen aus der Textsatz-Engine des Kerns (FreeType, HarfBuzz) und gehen als

- `gemeinsame_engine()` — Die Engine, deren Schriftcache alle Zeichenvorgänge teilen.
- `zeichne_text(b, text, position, font, style, engine)` — ``text`` mit der Grundlinie bei ``position.y`` ab ``position.x`` als gefüllte Glyphenpfade zeichnen.
- `zeichne_text_kontur(b, text, font, origin, style, engine)` — Wie ``zeichne_text``, aber mit dem Stil des Aufrufers (Füllung und Kontur, zum Beispiel für WordArt).
- **class `TextAusKern`** — Textkasten, Textmaße und Texteffekte für Zeichenflächen des Kerns, allein aus der Engine (``self.engine``) und ``draw_text`` / ``draw_path`` der Fläche.
  - `_zeilen(text, font, breite, wrap)`
  - `draw_text_box(text, rect, font, style, align, wrap, valign)`
  - `text_bounds(text, rect, font, align, wrap)`
  - `draw_text_path(text, font, origin, style)`
  - `draw_text_effects(text, font, origin, color, effects, contour, highlight, width, line_height, ascent, underline)`

### `core/layout/drucklayout/ausgabe/text/textrenderer.py`

Text auf dem Blatt zeichnen, ohne Qt: Zeilen eines gesetzten Absatzes mit Läufen (Schrift, Farbe, Unterstreichen, Hervorheben, hoch-/tiefgestellt,

- `engine_fuer(b)` — Die Textsatz-Engine für Glyphenpfade der Effekte: die der Zeichenfläche, sonst die gemeinsame des Kerns.
- `zeichne_zeile(b, satz, zeile, rect, objekt_zeichner)` — Zeile ``zeile`` des gesetzten Absatzes; ``rect`` = ihr Rechteck auf der Seite (Oberkante der Zeile, linker Rand der Spalte).
- `_stuecke(satz, zeile)` — (Lauf, Anfang, Ende) der Stücke einer Zeile: je Lauf eines; bei Text mit Zeichen rechts nach links je Lauf und Richtungsebene.
- `zeichne_tabfuellung(b, satz, zeile, rect)` — Die Füllzeichen (Punkte, Striche, Linie) in den Strecken der Tabulatoren dieser Zeile, als Linie knapp unter der Grundlinie.
- `_woerter(text)` — Der Text in Wörter und Leerzeichen-Folgen (zusammen ergeben sie den Text).
- `zeichne_marke(b, engine, satz, marke, rect)` — Aufzählungszeichen oder Nummer links vor der ersten Zeile (wie bei Qt: Zeichen als Form, Nummer als Text).
- `zeichne_zeilennummern(b, erg, index, grund)` — Zeilennummern links neben dem Text der Seite (kleine graue Schrift, rechtsbündig), wenn die Seiteneinrichtung ``zeilennummern`` verlangt.
- `zeichne_listenmarke(b, engine, satz, marke, marke_x, rect)` — Aufzählungszeichen oder Nummer einer Liste an ihrer Stelle (``marke_x`` vom linken Rand der Spalte, wie das Layout sie liefert) in der ersten Zeile.

### `core/layout/drucklayout/ausgabe/text/wordart.py`

WordArt ohne Qt: Text mit Farbverlauf, Kontur und Schatten als Zeichenanweisungen für ein ``RenderTarget`` (die Galerie „Formatvorlage“ von WordArt).

- `masse(engine, text, schrift, pt)` — Größe des Bildes (Breite, Höhe) für den Text.
- `zeichne(b, engine, text, vorlage, schrift, pt)` — WordArt nach einer Vorlage ``(Name, Füllung oben, Füllung unten, Kontur oder None, Konturbreite, Schatten oder None)``: Schatten, dann Verlaufsfüllung mit Kontur.

### `core/layout/drucklayout/ausgabe/text/wordartobjekt.py`

WordArt-Objekte mit Text ohne Qt: mehrere Zeilen und Läufe mit eigenem Format (Fett, Kursiv, hoch/tief, Unterstreichung, Hervorhebung, Füllung, Kontur, Schrift, Größe), Listen,

- `nummer_text(stil, n)` — Die Zahl ``n`` in der Zahlenart ``stil`` (dezimal, klein, gross, roem_klein, roem_gross).
- `listenmarken(liste, anzahl)` — Die Marke jeder Zeile (mit Leerzeichen dahinter): Aufzählungszeichen oder Nummer; leer: keine Liste.
- `anzeige_laeufe(d)` — Die Läufe, die das Objekt zeigt: ``[{"t": Text, <Zeichenschlüssel>…}]`` (Schlüssel, die fehlen, gelten für das ganze Objekt).
- `laeufe_text(laeufe)`
- `zeilen_laeufe(laeufe)` — Läufe in Zeilen (Absätze) teilen.
- `_stil(d, pt, vorlagen)` — Füllung, Kontur, Konturbreite und Schatten aus Vorlage und Objektangaben.
- `_format(d, r)`
- `_schrift(e, pt)`
- **class `_Satz`**
  - `__init__(engine, d, laeufe, pt)`
- `_effekte(d)`
- `_verteilt(sg, marke, ausr, letzte)`
- `_rechteck(x, y, w, h)`
- `_zeile(s, i, ctx, aus)` — Fügt die Pfade einer Zeile zu (gesamt, gruppen, hervor, linien) hinzu.
- `_farbe(text, standard)`
- `_glut_schatten(z, gesamt, ef, stil, pt)`
- `_fuellen(z, gruppen, stil, h, pt)`
- `_spiegeln(rgba_, b, h, hoehe_gesamt)` — Spiegelbild unter das Bild setzen (Zeilen ``h``…``2h``), nach unten verblassend (Deckkraft 110/255 bis 0 bei 60 % der Höhe).
- `wordart_rgba(d, engine, vorlagen, ss)` — Das WordArt-Objekt ``d`` als Bild in ``ss``-facher Auflösung. → ``{"rgba", "w", "h", "b", "hoehe", "ys", "asz", "hoehen", "faktor", "zeilen"}``: ``w``/``h`` Pixel des Bildes,

### `core/layout/drucklayout/ausgabe/text/zeichenzusatz.py`

Zeichenzusätze am Text ohne Qt: Unterstreichungsarten, doppelt Durchgestrichenes, Betonungszeichen, umschlossene Zeichen und Leittext (Ruby), gezeichnet auf eine ``RenderTarget``.

- `unterstrich(b, strecken, art, grundlinie, groesse, farbe)` — Unterstreichungen: einfach, doppelt, dick, lang gestrichelt, gepunktet, Wellen in zwei Stärken; ``strecken`` = [(x0, x1)].
- `doppelt_durch(b, rect, grundlinie, groesse, farbe)` — Die zweite Durchstreichlinie: zwei Linien in Höhe der Kleinbuchstaben.
- `betonung(b, glyphen, art, grundlinie, groesse, farbe)` — Betonungszeichen: ein Punkt, Kreis oder Komma über (oder ein Punkt unter) jedem Buchstaben; ``glyphen`` = [(x, oben, unten)].
- `umschlossen(b, kasten, wie, farbe, groesse)` — Die Form um die Zeichen: „reduzieren“ legt sie eng an, „erweitern“ lässt dem Symbol Raum.
- `ruby(b, engine, x0, x1, grundlinie, groesse, ruby_, farbe, familie)` — Der Leittext über dem Basistext, in kleinerer Schrift, nach der gewählten Ausrichtung.

## `core/layout/seitenumbruch`

### `core/layout/seitenumbruch/__init__.py`

Die Layout-Schicht von Lunivo Writer (Seitenplan, später Layout-Baum, Seitenaufteilung, Display-Liste). Siehe dokumentation/architektur/layout-schicht.md.


### `core/layout/seitenumbruch/seitenplan.py`

Seitenplan: die eine Quelle dafür, wie ein Dokument in Bereiche (Abschnitte), Seiten und Spalten gegliedert ist.

- **class `Spalte`** — Eine Textspalte: ``x`` vom linken Textrand und ``breite`` in Bildpunkten.
- **class `Bereich`** — Ein Stück des Dokuments mit einheitlicher Seiteneinrichtung (ein oder mehrere aufeinanderfolgende Abschnitte gleicher Geometrie).
  - `blatt_px()`
  - `text_links_px()`
  - `text_oben_px()`
- `spalten(ps)`
- `gleiche_geometrie(a, b)` — Haben zwei Einrichtungen dieselbe Seitengeometrie (Blatt, Ränder, Spaltenraster)? Dann bilden sie bei „fortlaufend“ einen Bereich.
- **class `Seitenplan`** — Die Bereiche eines Dokuments, in Reihenfolge.
  - `__init__(bereiche, hinweise)`
  - `bereich_von_abschnitt(abschnitt)`

### `core/layout/seitenumbruch/seitenplatz.py`

Platz im Seitenfluss ohne Qt: Blätter, gesetzte Zellen, Stand und Ergebnis des Laufs sowie die Platzvergabe für Absätze, Tabellenzeilen und Zellen.

- **class `Blatt`** — Ein Blatt des Laufs (Maße mit Zoom).
  - `breite()`
  - `hoehe()`
  - `text_links()`
  - `text_oben()`
  - `text_hoehe()`
  - `fluss_hoehe()` — Höhe einer logischen Seite im Textfluss der Druckkopie (im Raster des Seitenumbruchs, wie ``PageSettings.content_height_px``).
  - `rechteck()`
- **class `Zelle`** — Eine gesetzte Tabellenzelle für das Zeichnen: Rechteck im Blattraum, ihr Format und das der Tabelle.
- **class `_Stand`**
- **class `_Ergebnis`**
- **class `_KoerperPlatz`** — Der Platz für Absätze und Tabellenzeilen im Seitenfluss: Spalten des Bereichs, Blätter, Seitenwechsel.
  - `__init__(lauf, bereich, stand, erg)`
  - `_spalte()`
  - `breite()`
  - `links()`
  - `_unten_y()` — y des oberen Randes der Spalte im Koordinatensystem des Laufs.
  - `_hoehe()`
  - `abstand(a, vor)`
  - `umbruch_vor()`
  - `_weiter()`
  - `vergeben(h)` — Platz für eine Zeile der Höhe ``h``; passt sie nicht mehr, beginnt die nächste Spalte oder Seite. → (linker Rand der Spalte, y, Breite).
  - `_ausschluss(y, h, w)` — Wie weit schwebende Rahmen die Zeile (y bis y + h) von links und rechts einengen; ``unter`` = Unterkante, falls zu wenig bleibt.
  - `zeile_vergeben(h)` — Platz für eine Tabellenzeile der Höhe ``h`` (eine zu hohe Zeile steht trotzdem). → y der Oberkante.
  - `stelle()`
  - `blatt_index()`
- **class `_FreiPlatz`** — Der Platz in einer Zelle: feste Breite, die Höhe wächst mit dem Inhalt.
  - `__init__(x, y, breite)`
  - `breite()`
  - `links()`
  - `abstand(a, vor)`
  - `umbruch_vor()`
  - `vergeben(h)`
  - `zeile_vergeben(h)`
  - `stelle()`
  - `blatt_index()`

## `core/listen`

### `core/listen/__init__.py`

Tür des Pakets ``core.listen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/listen/listen.py`

Listen und Nummerierung: Zahlenarten und die Marken (Nummer oder Aufzählungszeichen) aller Listenabsätze.

- `nummer_text(stil, n)` — Die Zahl ``n`` in der Zahlenart ``stil`` (dezimal, klein, gross, roem_klein, roem_gross).
- `listenmarken(dokument)` — Absatz-Id → Text der Nummer oder des Aufzählungszeichens, für alle Listenabsätze in Dokumentreihenfolge.

## `core/listen/aufzaehlungen`

### `core/listen/aufzaehlungen/__init__.py`

Tür des Pakets ``core.listen.aufzaehlungen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/listen/aufzaehlungen/listen.py`

Aufzählungen und Nummerierungen: die Arten, die Lunivo zeichnet und in DOCX schreibt, und ihre Beschreibung als kleines Wörterbuch.

- `zeichen_filtern(w)` — Aus den Werten eines Schriftart-Fensters nur das, was für Nummern gilt und gesetzt ist.
- `liste(stil, praefix, suffix, start, zeichen, pos)` — ``pos``: eigene Position der Nummer (``ausr``, ``ausr_art``, ``tab``, ``einzug`` in mm) — dann zeichnet Lunivo die Nummer selbst.
- `marke(spec)` — Zeichenfolge für ``liste_zeichner`` (Vorschaubild) dieser Liste.

## `core/listen/mehrstufig`

### `core/listen/mehrstufig/__init__.py`

Tür des Pakets ``core.listen.mehrstufig``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/listen/mehrstufig/mehrstufig.py`

Mehrstufige Nummerierung („Gliederung nummeriert“: 1. / 1.1. / 1.1.1.): Definitionen, Zählung und Nummerntexte. Qt-frei.

- `nummer_text(stil, n)` — Die Zahl ``n`` in der Zahlenart ``stil`` (dezimal, klein, gross, roem_klein, roem_gross).
- `ebene(stil, format, start, ausr, einzug, zeichen, **mehr)`
- `ebene_aus(x)` — Eine Ebene aus einem Wörterbuch (JSON, Dialog) mit allen bekannten Feldern neu aufbauen.
- `aufzaehlung(zeichen)` — Aufzählung mit einem Zeichen (◆ ✤ ➤ ✓ ✧ …), das Lunivo selbst zeichnet; Ebenen wie bei einer Gliederung eingerückt.
- `ist_aufzaehlung(defn)` — Gliederung ohne einen einzigen Platzhalter für Nummern: eine Aufzählung mit eigenem Zeichen.
- `als_mehrstufig(spec)` — Eine einfache Liste (``kern.funktionen.absatz.listen``) mit eigener Position als Gliederung: Ebene 1 ist die Liste, tiefere Ebenen zählen für sich.
- `gliederung(stile, formate)` — 9 Ebenen aus je einer Zahlenart und einem Zahlenformat; Ausrichtung und Einzug wachsen mit der Ebene.
- `_alle(zahlenart, formate)` — Ebene n zeigt die Nummern aller Ebenen davor (``①.②.``); ``formate`` bestimmt, ob Ebene 1, 2 und tiefer mit Punkt enden (``"."``) oder nicht (``""``).
- `als_text(defn)`
- `aus_text(text)`
- `liste_als_text(spec)` — Eine Liste (einfach oder mehrstufig) als Text für eine Formatvorlage; ein leerer Text heißt: keine Liste.
- `liste_aus_text(text)` — Die Liste (einfach oder mehrstufig) aus dem Text einer Formatvorlage.
- `block_wert(ebene_nr, defn)`
- `aus_block(text)`
- `nummer_der_ebene(defn, zaehler, ebene_nr)` — Die Nummer als Text für einen Absatz der Ebene ``ebene_nr`` (1…9) bei diesen Zählerständen.
- `zaehlen(zaehler, defn, ebene_nr)` — Zählerstand nach einem Absatz der Ebene ``ebene_nr``: diese Ebene weiter, tiefere neu.

## `core/objekte/anordnung`

### `core/objekte/anordnung/__init__.py`

Tür des Pakets ``core.objekte.anordnung``: öffentliche Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/objekte/anordnung/image_object.py`

Image object: aus ``core.objekte.anordnung.objekte`` herausgelöst.

- **class `ImageObject`** — Ein Bild als Objekt: Bilddaten (Originalbytes) oder Platzhalter (fehlende Datei), Größe, Lage, Umfluss, Zuschnitt, Maske, Füllung, Kontur, Drehung, Beschriftung.
  - `format()`
  - `placeholder()`
  - `pixel_size()`
  - `scaled_to_width(b)` — Auf Breite ``b`` skaliert, Seitenverhältnis bleibt.
  - `aus_angabe(a, data)` — Aus der Angabe eines frei positionierten Bildes (``freie_bilder``).
  - `zu_angabe()` — Die Angabe im Format von ``freie_bilder``; Schlüssel, die nicht gesetzt waren, bleiben weg.

### `core/objekte/anordnung/objekte.py`


### `core/objekte/anordnung/objekte_hilfen.py`

Objekte hilfen: aus ``core.objekte.anordnung.objekte`` herausgelöst.

- `_rest(d, bekannt)`
- **class `Transform`** — Drehung um die Mitte des Objekts und Spiegelung.
- **class `Anchor`** — Lage auf dem Blatt. Waagerecht: Bezug ``seite`` \| ``rand`` \| ``spalte``, Versatz ``x`` oder Ausrichtung ``left`` \| ``center`` \| ``right`` \| ``inside`` \| ``outside``.
- **class `WrapSettings`** — Textumfluss: ``behind`` = hinter dem Text (sonst davor), ``mode`` = ``none`` (frei, ohne Umfluss) oder die Umbruchart des Fensters „Layout“; Abstände zum Text.
- **class `FillStyle`** — Füllung: ``kind`` = ``farbe`` \| ``verlauf`` \| ``graduell`` \| ``muster`` \| ``textur`` \| ``bild``; die Angaben der Art stehen in ``params``.
  - `aus_dict(d)`
  - `zu_dict()`
- **class `StrokeStyle`** — Kontur: Farbe, Stärke, Linienart (``einfach``, ``gestrichelt`` …).
  - `aus_dict(d)`
  - `zu_dict()`
- **class `Shadow`**
- **class `VectorPath`** — Pfad aus Anweisungen wie bei ``RenderBackend.draw_path``: ``("M", x, y)``, ``("L", x, y)``, ``("Q", cx, cy, x, y)``, ``("C", …)``, ``("Z",)``, ``("E", mx, my, rx, ry)``, ``("R", x, y, b, h)``.
  - `polygon(punkte)`
  - `rounded_rect(x, y, b, h, r)`
  - `arrow(x0, y0, x1, y1, kopf)`
  - `zu_liste()`
  - `aus_liste(liste)`

### `core/objekte/anordnung/shape_object.py`

Shape object: aus ``core.objekte.anordnung.objekte`` herausgelöst.

- **class `ShapeObject`** — Eine Form: Art (``rechteck``, ``abgerundet``, ``ellipse``, ``linie``, ``pfeil``, ``vieleck``, ``freihand``, Katalogname), Größe, Füllung, Kontur, Text, Schatten, Pfad.
  - `aus_parametern(d)` — Aus den Formparametern (``formen.STANDARD``: ``fuell`` Farbe, ``linie`` Farbe, ``strich`` Stärke).
  - `zu_parametern()`

## `core/objekte/basis`

### `core/objekte/basis/__init__.py`


### `core/objekte/basis/objektbearbeitung.py`

Objektoperationen der Sitzung: Bilder, Formen, Textfelder und andere grafische Objekte — im Text oder frei positioniert —

- **class `ObjektTeil`**
  - `ressource_setzen(schluessel, daten)` — Legt Bilddaten unter einem Schlüssel ab; ``None`` entfernt sie.
  - `ressourcen_bereinigen()` — Entfernt Bilddaten, auf die kein Objekt mehr verweist. Gibt die Zahl der entfernten Einträge zurück.
  - `_pruefe_objekt(art, breite, hoehe, ressource)`
  - `_ablegen(objekt_id, bilddaten)`
  - `objekt_einfuegen(art, breite, hoehe, pos, *, ressource, bilddaten, daten, alt_text, format)` — Fügt ein Objekt wie ein Zeichen in den Text ein. ``bilddaten`` werden als Ressource abgelegt. Gibt die Objekt-Id zurück.
  - `objekt(objekt_id)` — Das Objekt mit dieser Id — ``InlineObjekt`` oder ``FreiesObjekt``; ``None``, wenn es keines gibt.
  - `objekt_position(objekt_id)` — Die Textstelle vor einem Objekt im Text; bei einem freien Objekt der Anfang seines Ankerabsatzes.
  - `_inline(objekt_id)`
  - `objekt_aendern(objekt_id, **felder)` — Ändert Eigenschaften eines Objekts (Größe, Daten, Alternativtext, bei freien Objekten auch Lage, Umbruch, Anker …).
  - `objekt_entfernen(objekt_id)`
  - `objekt_frei_einfuegen(art, breite, hoehe, anker, *, bilddaten, **felder)` — Legt ein frei positioniertes Objekt an, verankert am Absatz ``anker`` (sonst am Absatz der Schreibmarke).
  - `objekt_zu_frei(objekt_id, umbruch, **felder)` — Löst ein Objekt aus dem Text und positioniert es frei (Textumbruch). Die Id bleibt.
  - `objekt_zu_inline(objekt_id, pos)` — Setzt ein frei positioniertes Objekt wie ein Zeichen in den Text (an ``pos``, sonst an den Anfang seines Ankerabsatzes).
  - `objekt_ebene(objekt_id, wohin)` — Stapelreihenfolge: ``vorn``, ``hinten``, ``vor`` (eine Ebene nach vorn), ``zurueck``.
  - `objekte_an(absatz_id)` — Die frei positionierten Objekte, die an diesem Absatz verankert sind, in Stapelreihenfolge.
  - `_rahmen(rahmen_id)`
  - `rahmen_einfuegen(format, pos)` — Fügt einen leeren Textrahmen ein — am Absatzanfang vor dem Absatz, sonst wird der Absatz geteilt. Die Schreibmarke steht
  - `rahmen_loeschen(rahmen_id)` — Entfernt den Rahmen samt Inhalt.
  - `rahmenformat_anwenden(rahmen_id, aenderung, ersetzen)`

## `core/objekte/bilder/modell`

### `core/objekte/bilder/modell/__init__.py`

Tür des Pakets ``core.objekte.bilder.modell``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/objekte/bilder/modell/bildformat.py`

Bilddateien erkennen und vermessen, ohne Qt und ohne Bildbibliothek: Format am Dateikopf, Pixelgröße, Seitenverhältnis, gepackte Bilder (SVGZ, EMZ, WMZ).

- **class `BildFehler`**(ValueError) — Bilddatei nicht verwendbar; die Meldung ist für den Benutzer.
- `format_erkennen(blob)` — Das Bildformat am Dateikopf (nicht an der Endung); None, wenn es keines der bekannten ist.
- `entpacken(blob, grenze)` — gzip-gepackte Bilddaten (SVGZ, EMZ, WMZ) entpacken, höchstens ``grenze`` Bytes; andere Daten bleiben unverändert.
- `_jpeg(b)`
- `_tiff(b)`
- `_webp(b)`
- `_zahl(text)`
- `_svg(b)`
- `masse(blob)` — Pixelgröße (Vektorformate: Größe in Bildpunkten bei 96 dpi) aus dem Dateikopf; ``None``, wenn nicht lesbar.
- `seitenverhaeltnis(blob)` — Breite / Höhe des Bildes (aus dem Dateikopf).

## `core/objekte/formen`

### `core/objekte/formen/__init__.py`

Tür des Pakets ``core.objekte.formen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/objekte/formen/bildeffekte_daten.py`

Bildeffekte daten: aus ``vcl.qt.rendering.formen.bildeffekte`` herausgelöst.

- `tiefe_richtung(dreh)` — Einheitsvektor, in dem die Tiefe nach hinten läuft: schräg nach rechts unten, bei gedrehtem Objekt (3D-Drehung X/Y) entsprechend verschoben.
- `dreht(dreh)`
- `hat_drehung(fx)` — True, wenn ``fx["drehung"]`` das Bild dreht (``drehung_3d``).
- `hat_nachbearbeitung(fx)` — True, wenn das Bild vor dem Zeichnen mit ``bild_nachbearbeiten`` verändert werden muss (gedreht oder mit oberem Abschluss).
- `hat_abschluss(fx)`

### `core/objekte/formen/formen_daten.py`

Formen daten: aus ``vcl.qt.rendering.formen.formen`` herausgelöst.

- `form_daten(o, breite, hoehe)`

### `core/objekte/formen/formen_stile_daten.py`

Formen stile daten: aus ``vcl.qt.rendering.formen.formen_stile`` herausgelöst.


### `core/objekte/formen/frei_objekt_daten.py`

Frei objekt daten: aus ``vcl.qt.rendering.formen.frei_objekt`` herausgelöst.

- `form_daten_setzen(d, k, v)` — Bei einer Form: Farben der Form selbst, kein Kasten ums Bild.
- `nach_groesse(neu)` — Nach dem Ziehen der Griffe: Textfeld, Form und Diagramm werden in der neuen Größe frisch gezeichnet; SmartArt skaliert nur.
- `textfelder(dok)` — Alle freien Textfelder des Dokuments ``dok``: (Schlüssel, Angabe) in Dokumentreihenfolge — frisch aus dem Modell gelesen.
- `_kette_ohne(felder, da, verboten)` — Von ``da`` die Kette nach oben bis zum Kopf gehen. → False, wenn ein Vorgänger fehlt oder das Feld ``verboten`` darin steht (Kreis).
- `verknuepfbar(felder, von_key, nach_key)` — (Daten von ``von``, Daten von ``nach``) als Kopien mit Kennung, wenn die Verknüpfung erlaubt ist; sonst None.
- `ist_verknuepft(dok, key)`
- `hat_nachfolger(dok, key)` — Fließt der Text des Textfelds ``key`` in ein nächstes Feld weiter?
- `kette_glieder(k, a, nach_id)` — Alle Felder einer Kette ab ``(k, a)`` in Reihenfolge.

### `core/objekte/formen/freie_bilder_daten.py`

Freie bilder daten: aus ``vcl.qt.rendering.formen.freie_bilder`` herausgelöst.

- `emu_zu_px(emu)`
- `text_gerade(dreh, fx)` — „Text nicht drehen“: Form und Füllung gedreht, der Text bleibt aufrecht.
- `ohne_hilfsangaben(a)`
- `vorne_hinten(objekte, hinter)`

### `core/objekte/formen/linie_daten.py`

Linie daten: aus ``vcl.qt.rendering.formen.linie`` herausgelöst.


### `core/objekte/formen/muster_daten.py`

Muster daten: aus ``vcl.qt.rendering.formen.muster`` herausgelöst.

- `name_von(schluessel)`
- `ooxml_von(schluessel)`
- `schluessel_von_ooxml(wert)`
- `an(schluessel, x, y)` — Ist das Bildelement (x, y) der 8 × 8-Kachel in der Musterfarbe?
- `als_text(schluessel, muster, fuell)`
- `aus_text(text)`

### `core/objekte/formen/sprechblasen_modell.py`

Sprechblasen modell: aus ``vcl.qt.rendering.formen.sprechblasen`` herausgelöst.

- `konfig_lesen(settings)`
- `breite_mm(k)`
- `aktiv(k)`
- **class `Blase`**
- `autor_farbe(autor)`
- `_kuerzen(t, n)`
- `sammeln_modell(sitzung, verwenden)` — Alle Blasen des Dokuments in Textreihenfolge (Stellen im Rohtext) aus dem Dokumentmodell.
- `_kopf(bl)`
- `blasen_px(key)`
- `karten_pt(key)`
- `blasen_schrift(px)` — Die Schrift der Blasen als Beschreibung des Kerns: Grundschrift des Dokuments, Größe aus Bildpunkten (96 dpi) in Punkt. Keine Qt-Schrift.
- `messen(engine, bl, breite, font)` — Höhe der Blase bei gegebener Breite (alles in Bildpunkten des Zeichengeräts); gemessen vom Kern mit der Textsatz-Maschine ``engine`` des Aufrufers.
- `stapeln(anker_y, hoehen, unten, abstand)` — Obere Kanten der Blasen: so nah wie möglich an ihrem Anker, ohne sich zu überlappen (und nicht unter `unten`).
- `_ortszeit(iso)` — „2026-10-22 12:11“ in der Ortszeit (die Datei speichert UTC; die Karte links zeigt auch Ortszeit).

## `core/objekte/smartart`

### `core/objekte/smartart/__init__.py`

Tür des Pakets ``core.objekte.smartart``: öffentliche Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/objekte/smartart/smartart_daten.py`

Smartart daten: aus ``vcl.qt.rendering.smartart.smartart`` herausgelöst.

- `punkte(text)` — [(Ebene, Text)] — die Ebene ergibt sich aus der Einrückung (je zwei Leerzeichen oder ein Tabulator).
- `knoten_aus_text(text)` — Der Knotenbaum (flach, in Reihenfolge) aus dem eingerückten Text; Zeilen mit „• “ werden Aufzählungspunkte des Knotens davor.
- `_glatt(kn)` — Ebenen so begrenzen, dass kein Knoten mehr als eine Ebene unter seinem Vorgänger steht (der erste steht auf Ebene 0).
- `knoten_von(daten)` — Die Knoten des SmartArt als Kopie: aus ``daten["knoten"]``, sonst aus ``daten["text"]``.
- `text_aus_knoten(kn)` — Der eingerückte Text zu den Knoten (Aufzählungspunkte als „• “-Zeilen eine Ebene tiefer).
- `_knotentext(k)`
- `_neue_id(kn)`
- `_index(kn, ident)`
- `_ende(kn, i)` — Index hinter dem letzten Nachkommen von Knoten ``i`` (Ende seines Teilbaums).
- `_geschwister(kn, i, richtung)` — Beginn des vorigen (-1) bzw. nächsten (+1) Geschwisters von ``i`` (gleiche Ebene, gleicher Elternknoten) oder None.
- `form_einfuegen(kn, ident, wie, text)` — Neuen Knoten einfügen relativ zu ``ident`` (ohne gültige Auswahl: hinter den letzten obersten Knoten): ``nach`` (Geschwister dahinter), ``vor``
- `kann_level(kn, ident, richtung)` — Ob ``level(..., "erhoehen")`` bzw. ``"reduzieren"`` für den Knoten geht (der erste Knoten und Knoten, die schon Kind ihres Vorgängers sind,
- `level(kn, ident, richtung)` — Knoten samt Teilbaum eine Ebene tiefer (``erhoehen``) oder höher (``reduzieren``); None, wenn es nicht geht.
- `kann_verschieben(kn, ident, richtung)`
- `verschieben(kn, ident, richtung)` — Knoten samt Teilbaum vor das vorige (``vor``) bzw. hinter das nächste (``zurueck``) Geschwister; None, wenn keins da ist.
- `aufzaehlung(kn, ident, text)` — Einen Aufzählungspunkt an den Knoten hängen.
- `katalogeintrag(schluessel)`
- `neue_daten(eintrag, farben)` — Daten eines neuen SmartArt aus einem Katalogeintrag (oder dessen Schlüssel); ohne Angabe das Standard-Layout (Organigramm) mit Mustertext.
- `einfuegen_daten(daten)` — Die Daten, mit denen ein SmartArt als freies Objekt eingefügt wird. ``daten`` = Daten (``layout``, ``text`` …), ein Eintrag aus
- `text_gegen_knoten(d0, neu)` — Ein neuer ``text`` ohne neue Knoten: weicht er vom Text der vorhandenen Knoten (``d0`` = Daten des gewählten SmartArt) ab, ersetzt er sie;
- `knoten_gewaehlt(d)` — Id des gewählten Knotens im SmartArt mit den Daten ``d`` oder None.
- `knoten_waehlbar(d, ident)` — Ob der Knoten gewählt werden kann (``ident`` leer: die Auswahl aufheben geht immer, sofern es ein SmartArt gibt).
- `knoten_text(d, ident)` — Der Text des Knotens (ohne Aufzählungspunkte) oder None.
- `_format_mischen(fmt, kw)` — Angaben in ein Format einarbeiten: None/False entfernt, ``linie``/``text`` werden mit den vorhandenen Angaben zusammengeführt.
- `format_lesen(d)` — Werte für die Seitenleiste: ``{"format": …, "gewaehlt": Id \| None}`` — das Format des gewählten Knotens, ohne Auswahl das von allen Knoten.
- `kann(d, was, richtung)` — Ob ein Knotenbefehl gerade geht (zum Ausgrauen): ``level`` (erhoehen/reduzieren), ``verschieben`` (vor/zurueck), ``knoten`` (ein Knoten ist

### `core/objekte/smartart/smartart_zeichnen_daten.py`

Smartart zeichnen daten: aus ``vcl.qt.rendering.smartart.smartart_zeichnen`` herausgelöst.

- `beginnen(knoten, fmt, fmt_alle)` — Ein neues SmartArt wird gezeichnet: Knoten, ihre Formate und das Format aller Knoten merken, die Schrift zurücksetzen.
- `grundschrift_setzen(pt)` — Die Schrift des nächsten Textes: die Grundschrift in der Größe ``pt``.
- `schrift()` — Die aktuelle Schrift (ohne Angabe die Grundschrift in 11 pt).
- `format_von(nr)` — Das Format des Knotens Nummer ``nr`` (Format wie ``teil_format`` des Diagramms): das des Knotens über dem von allen Knoten (``daten["format"]``).
- `schrift_uebernehmen(t)` — Die Schrift des Kastens bekommt die Angaben des Textformats ``t`` (Name, Größe, fett, kursiv) über der aktuellen Schrift.
- `_grundschrift(pt)` — Grundschrift des Dokuments als Beschreibung des Kerns; gesetzt und gezeichnet wird der Text vom Kern, nicht von Qt.
- `gruppen(pts)` — Oberste Ebene als Überschrift, alles Eingerückte darunter als Unterpunkte: [(Nr. der Überschrift, Text, [(Nr., Unterpunkt)])].
- `baum(pts)` — Die Wurzeln des Knotenbaums; jeder Knoten {i (Nr.), t (Text), e (Ebene), k (Kinder), a (Assistent)}.

## `core/objekte/textfelder/modell`

### `core/objekte/textfelder/modell/__init__.py`

Tür des Pakets ``core.objekte.textfelder.modell``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/objekte/textfelder/modell/formular_daten.py`

Formular daten: aus ``vcl.qt.rendering.textfelder.formular`` herausgelöst.

- `meta(art, name, **kw)`
- `meta_text(m)`
- `meta_lesen(s)`
- `_anzeige(m, wert)` — (Text des Feldes, zeigt nur den Platzhalter) für ein neues Feld mit dem Wert ``wert``.
- `einfuegen(s, m, wert)` — Feld an der Schreibmarke (oder anstelle der Markierung) der Sitzung ``s`` einfügen.
- `_zeichenformat(m, leer)` — Das Zeichenformat eines Feldes im Dokumentmodell (``formular``: die Daten als Text).
- `bereiche(dok)` — [(von, bis, Feld-Daten)] aller Felder (Stellen im Rohtext); zusammenhängende Stücke mit gleichen Daten sind ein Feld.
- `feld_an(dok, pos)`
- `_auswahl(s, v, e)`
- `ersetzen(s, v, e, m, text, leer)` — Den Text des Feldes (Stellen ``v`` bis ``e``) in der Sitzung ``s`` ersetzen.
- `wert_von(s, v, e)`
- `kasten_umschalten(s, v, e, m)` — Das Kontrollkästchen wechselt zwischen leer und angekreuzt.
- `ist_leer(s, pos)`
- `alle_zuruecksetzen(s)` — Alle Felder der Sitzung ``s`` auf ihren Anfangswert (Platzhalter, leeres Kästchen) zurücksetzen. → Zahl der zurückgesetzten Felder.
- `daten(dok)` — [(Name, Wert)] aller Felder mit Wert (ohne Platzhalter und Schaltflächen).
- `nur_formulardaten(dok)` — „Nur Formulardaten drucken“ in der KOPIE ``dok``: Text außerhalb der Felder wird unsichtbar, Bilder entfallen. → Zahl der Felder.

### `core/objekte/textfelder/modell/frei_objekt_text_daten.py`

Frei objekt text daten: aus ``vcl.qt.rendering.textfelder.frei_objekt_text`` herausgelöst.

- `gedreht(richtung)`
- `laeufe_ab(laeufe, von, bis)` — Der Ausschnitt ``[von, bis)`` des Gesamttextes mit seinen Formaten.
- `laeufe_zusammen(laeufe)` — Benachbarte Läufe mit gleichem Format zu einem verbinden (leere fallen weg).
- `zeichen_dict(d, lauf, vorlage, farbe_ueber, standard_farbe)` — Das Zeichenformat eines Laufs im Dokumentenmodell: seine eigenen Angaben, sonst die des Objekts.
- `innen(d)` — Innenabstand links, oben, rechts, unten — aus ``d["innen"]`` (zum Beispiel aus bodyPr lIns/tIns/rIns/bIns einer DOCX), sonst ``TEXTRAND``.

### `core/objekte/textfelder/modell/wasserzeichen_daten.py`

Wasserzeichen daten: aus ``vcl.qt.rendering.textfelder.wasserzeichen`` herausgelöst.

- `da(w)` — Ob das Wasserzeichen etwas zeigt (Text oder Bild).

## `core/objekte/wordart`

### `core/objekte/wordart/__init__.py`

Tür des Pakets ``core.objekte.wordart``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/objekte/wordart/textfx_daten.py`

Textfx daten: aus ``vcl.qt.rendering.wordart.textfx`` herausgelöst.

- `hat_effekt(fx)`
- `als_text(fx)` — Nur die Teile, die Lunivo selbst zeichnet, als JSON für das Zeichenformat (leer = keiner).
- `aus_text(text)`
- `tiefe_faktor(mat, licht, t)` — Helligkeitsfaktor einer Tiefenschicht ``t`` (0..1) nach Material und Beleuchtung.

### `core/objekte/wordart/textfx_vorgaben_modell.py`

Textfx vorgaben modell: aus ``vcl.qt.rendering.wordart.textfx_vorgaben`` herausgelöst.

- `schatten_vorgaben()` — [(Abschnitt, Name, Schatten)] — Außen, Innen (je 9) und Perspektive (5).
- `reflektion_vorgaben()` — 9 Spiegelungen: drei Größen (eng, halb, voll) mal drei Abstände.
- `leuchten_vorgaben()` — 24 Leuchtvarianten: sechs Farben mal vier Größen.
- `wordart_vorgaben()` — Die 15 Formatvorlagen im Menü „Texteffekte ▸ WordArt“: Füllung, Kontur, Schatten (vollständige Effekte, ersetzen die bisherigen).

### `core/objekte/wordart/textfx_zeichen_daten.py`

Textfx zeichen daten: aus ``vcl.qt.rendering.wordart.textfx_zeichen`` herausgelöst.

- `_woerter(text)` — Die Wörter eines Textes als (Anfang, Ende); Leerzeichen bleiben frei („Nur Wörter“).

## `core/referenzen/literaturverzeichnis`

### `core/referenzen/literaturverzeichnis/__init__.py`


### `core/referenzen/literaturverzeichnis/literatur.py`

Quellen und Zitierweisen (APA, Harvard, IEEE, Chicago, DIN ISO 690).

- `_nachname(autor)`
- `_autoren(autor)`
- `zitat(q, weise, nr)`
- `eintrag(q, weise, nr)`
- `literaturverzeichnis(quellen, weise)`

### `core/referenzen/literaturverzeichnis/quelle_tag.py`

Eindeutiger Kurzname einer Quelle (Nachname + Jahr).

- `quelle_tag(quellen, q)` — Eindeutiger Kurzname (Nachname + Jahr).

### `core/referenzen/literaturverzeichnis/zitat.py`

Zitate im Text einfügen: der Zitattext je Zitierweise, die Quelle wird bei Bedarf im Dokument angelegt.

- `zitat_einfuegen(k, q)`

## `core/referenzen/querverweise`

### `core/referenzen/querverweise/__init__.py`


### `core/referenzen/querverweise/indexeintrag.py`

Indexeinträge wie das DOCX-Feld XE: Haupt- und Untereintrag, Lesung, „Siehe …“, Seitenbereich über eine Textmarke, fette oder

- **class `Eintrag`**
  - `text()`
  - `schalter()`
  - `sortierung()`
- `aus_text(text, schalter)` — Eintrag aus ``P_INDEX`` und ``P_INDEX_OPT``.
- `feld(e)`
- `aus_feld(anweisung)` — Eintrag aus einer Feldanweisung ``XE "…" …``; None, wenn es kein XE-Feld ist.

### `core/referenzen/querverweise/querverweis.py`

Querverweise: die möglichen Ziele (nummerierte Absätze, Überschriften, Textmarken, Noten, Beschriftungen), die Textmarke am Ziel und das Einfügen.

- `verweisen_auf(art)`
- `_ziele_absaetze(k)` — Überschriften und nummerierte Absätze.
- `_bezeichnung_nummer(a)` — „Abbildung 2“ — der Text der Beschriftung bis einschließlich der Nummer.
- `_beschriftungstext(a)` — Der Text hinter der Nummer, ohne Doppelpunkt.
- `_ziele_beschriftungen(k)`
- `_ziele_textmarken(k)`
- `_ziele_noten(k)` — Fußnoten (1, 2, …) und Endnoten (i, ii, …) in Textreihenfolge.
- `querverweis_ziele(k)` — Mögliche Ziele: nummerierte Absätze, Überschriften, Textmarken, Fuß- und Endnoten, Beschriftungen.
- `marke_sichern(k, ziel)` — Name der Textmarke am Ziel. Fehlt eine, bekommt der Bereich des Ziels eine verborgene Textmarke „_Ref…“.
- `querverweis_text(k, ziel, wie, oben_unten)`
- `querverweis_einfuegen(k, ziel, wie, *, link, oben_unten)` — Querverweis an der Schreibmarke (siehe ``querverweis_text``); ``link`` macht ihn zum internen Hyperlink (Strg+Klick).

### `core/referenzen/querverweise/querverweis_text.py`

Qt-freie Fachlogik für den Text eines Querverweises (Seitenzahl, Nummer, Text, oben/unten).

- `querverweis_text_bilden(ziel, wie, cursor_position, seitenzahl, oben_unten)`

### `core/referenzen/querverweise/stichwort.py`

Stichwörter (Indexeinträge) im Text markieren: an der Markierung, an allen gleichen Stellen oder als einfacher Begriff.

- `index_eintragen(k, e, alle)` — Indexeintrag ``e`` (``stichwoerter.indexeintrag.Eintrag``) an die Markierung setzen (ohne Markierung: das Wort an der
- `index_markieren(k, term)`

### `core/referenzen/querverweise/textmarke.py`

Textmarken (Lesezeichen): Liste, Namen prüfen, setzen, löschen, hinspringen und interne Sprünge (``#name``).

- `lesezeichen_liste(k, versteckte)` — [{name, von, bis}] — Textmarken mit ihren Stellen im Rohtext. ``versteckte=False`` lässt die Marken weg, die mit „_“ beginnen
- `lesezeichen_name_gueltig(name)`
- `lesezeichen_setzen(k, name)` — Setzt die Textmarke auf die Auswahl (ohne Auswahl: auf das Wort an der Schreibmarke); eine gleichnamige wird versetzt.
- `lesezeichen_loeschen(k, name)`
- `lesezeichen_gehe(k, name)`
- `intern_springen(k, href)`

## `core/suche/ersetzen`

### `core/suche/ersetzen/__init__.py`

Paket.


### `core/suche/ersetzen/ersatzbearbeitung.py`

Ersetzen ganzer Absatzfolgen und der Zusatzdaten als je ein Schritt (Übernahme von Ergebnissen, die außerhalb der Sitzung entstehen: Lesen einer

- **class `ErsatzTeil`**
  - `absatzfolge_ersetzen(erste_id, anzahl, neue, listen, ressourcen, tippen, anhaengen, objekte)` — Ersetzt ``anzahl`` aufeinanderfolgende Absätze ab ``erste_id`` (im selben Textfluss) durch ``neue``.
  - `zusatzdaten_ersetzen(kommentare, noten, quellen, eigenschaften, anhaengen)` — Setzt Kommentare, Noten, Quellen und Dokumenteigenschaften (so wie sie die Oberfläche in ihrem Meta-Wörterbuch führt).

## `core/suche/textsuche`

### `core/suche/textsuche/__init__.py`

Tür des Pakets ``core.suche.textsuche``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/suche/textsuche/suche.py`

Suchen und Ersetzen im Dokumentmodell, ohne Qt.

- **class `Suchauftrag`**
  - `hat_format()`
  - `leer()`
- `_besitzer(dok)` — Absatz-Id → Besitzer der Blockliste (Abschnitt, Zelle oder Rahmen), in dem er steht.
- `roh_text(dok)` — Der Text des Dokuments, eine Stelle je Position (Absätze durch ein Zeichen getrennt), mit Kennzeichen für Noten, Felder, Grafiken und Umbrüche.
- `offset_zu_position(dok, offset)` — Die Textstelle zu einer Stelle im Rohtext (hinter dem Ende: das Dokumentende).
- `position_zu_offset(dok, pos)`
- `_woertlich(text)` — Suchtext ohne Platzhalter → Liste von Regex-Stücken (ein Stück je Zeichen oder Sonderzeichen).
- `_klammer(text, i)` — ``{n,m}`` (Wiederholung) oder ``[abc]``/``[!x]`` (Zeichenklasse) ab Stelle ``i`` → (Regex-Stück, Stelle des letzten verbrauchten Zeichens).
- `_platzhalter(text)` — Platzhalter: ? ein Zeichen, * beliebig viele, [abc] [a-z] [!x] eines davon/keines, {n,m} Wiederholung, @ eins oder mehr,
- `_ignoriert(a)` — Die Zeichen, über die die Suche hinweggeht (Satzzeichen, Leerzeichen); mit Platzhaltern gilt das nicht.
- `muster(a)` — Der reguläre Ausdruck des Auftrags; ``None`` bei leerem Text (dann sucht nur die Formatierung) oder ungültigen Platzhaltern.
- `gueltig(a)`
- `ersatz_text(a, ersatz, gefunden, zwischenablage)` — Der Ersatztext mit seinen Sonderzeichen: ^p Absatz, ^t Tab, ^l Zeilenumbruch, ^m Seiten-, ^n Spaltenumbruch, ^& der gefundene Text,
- `_stuecke_im_bereich(dok, von, bis)` — (Absatz, Anfang im Absatz, Ende im Absatz) der Absätze, die der Bereich [von, bis) berührt.
- `_zeichen_passen(dok, von, bis, a)`
- `_nur_format(dok, a, von, bis)` — Ohne Suchtext: jede zusammenhängende Strecke mit der gesuchten Formatierung (je Absatz).
- `treffer(dok, a, von, bis, grenze)` — Alle Treffer im Bereich [von, bis) als (von, bis).
- `naechster(dok, a, ab, rueckwaerts, von, bis, umlauf)` — Der nächste Treffer hinter (oder vor) ``ab``; mit ``umlauf`` geht es am Ende vorn weiter (und umgekehrt).
- **class `SuchTeil`**
  - `ersetzen_durch(von, bis, neu, format, absatzformat)` — Ersetzt den Bereich [von, bis) des Rohtextes durch ``neu`` (Text mit Kennzeichen aus ``ersatz_text``). Die Formatierung des ersetzten Textes
  - `alle_ersetzen_auftrag(a, ersatz, von, bis, format, absatzformat, zwischenablage)` — Alle Treffer im Bereich ersetzen, als ein Schritt für Rückgängig. → Zahl der Ersetzungen.

## `core/tabellen/formatierung`

### `core/tabellen/formatierung/__init__.py`

Tür des Pakets ``core.tabellen.formatierung``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/tabellen/formatierung/tabellenstil.py`

Tabellenformatvorlagen und Formatoptionen (Kopfzeile, gebänderte Zeilen, erste Spalte).

- `zeilengrund(r, kopf, kopf_fill, streifen_fill)` — Hintergrundfarbe der Zeile ``r``: Kopfzeile, jede zweite Zeile darunter als Streifen, sonst keine (leer).

## `core/tabellen/modell`

### `core/tabellen/modell/__init__.py`

Tür des Pakets ``core.tabellen.modell``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/tabellen/modell/tabelle_einfuegen.py`

Tabelle einfuegen: aus ``vcl.qt.rendering.formen.einfuegen`` herausgelöst.

- `_tabelle(aendern, zeilen, kopf, breit)` — Fügt eine Tabelle mit Rahmen und dem Text je Zelle ein (erste Zeile als Kopfzeile, wenn ``kopf``).
- `schnelltabelle(aendern, name)`

### `core/tabellen/modell/tabelle_text.py`

Trenner und Zellenteilung für das Fenster „Text in Tabelle umwandeln“ (Einfügen ▸ Tabelle). Keine Oberfläche, kein Dokumentzugriff: die Umwandlung selbst

- `zellen(texte, trenner)` — Absätze in Zeilen und Zellen teilen. Bei „Absatzmarken“ wird jeder Absatz eine Zeile mit einer Zelle.

### `core/tabellen/modell/tabellenbearbeitung.py`

- `gedreht(gitter)` — Zeilen und Spalten vertauscht — so gilt jede Zeilenoperation auch für Spalten.
- `abgleichen(gitter, frisch)` — Bringt Platzhalter und Spannen in Ordnung: Spannen enden am Tabellenrand, jede bedeckte Stelle ist ein Platzhalter, jede
- **class `TabellenTeil`**
  - `_tabelle(tabellen_id)`
  - `_frische_zelle(vorbild)`
  - `_gitter_setzen(t, gitter, vorbild, weg_bloecke)` — Setzt das neue Gitter; räumt auf, was an weggefallenen Absätzen hing; rettet die Schreibmarke.
  - `tabelle_einfuegen(zeilen, spalten, pos, format, spaltenbreiten, zellformat)` — Fügt eine Tabelle ein — am Absatzanfang vor dem Absatz, sonst wird der Absatz geteilt. Die Schreibmarke steht danach in
  - `tabelle_loeschen(tabellen_id)`
  - `zeilen_einfuegen(tabellen_id, index, anzahl)` — Neue Zeilen vor der Zeile ``index`` (``index == Zeilenzahl``: am Ende). Sie übernehmen das Format der Nachbarzeile.
  - `spalten_einfuegen(tabellen_id, index, anzahl, breite)`
  - `tabelle_sortieren(tabellen_id, spalte, aufsteigend)` — Sortiert die Zeilen nach dem Text der Spalte (Zahlen vor Text, Text ohne Rücksicht auf Groß- und Kleinschreibung); Kopfzeilen bleiben stehen.
  - `zeilen_loeschen(tabellen_id, index, anzahl)` — Löscht Zeilen; fällt die letzte weg, verschwindet die Tabelle.
  - `spalten_loeschen(tabellen_id, index, anzahl)`
  - `zellen_verbinden(tabellen_id, zeile, spalte, zeilen, spalten)` — Verbindet das Rechteck ab (zeile, spalte). Der Inhalt aller Zellen bleibt, leere Zellen bringen nichts mit.
  - `zelle_teilen(tabellen_id, zeile, spalte, zeilen, spalten)` — Teilt die Zelle in ``zeilen`` × ``spalten`` Zellen. Eine verbundene Zelle zerfällt zuerst entlang ihrer Gitterlinien;
  - `zellen_leeren(tabellen_id, zellen)` — Löscht den Inhalt der genannten Zellen (``[(zeile, spalte)]``; ohne Angabe: aller Zellen), der Aufbau bleibt.
  - `_zellen(t, zellen)`
  - `zellformat_anwenden(tabellen_id, aenderung, zellen, ersetzen)`
  - `tabellenformat_anwenden(tabellen_id, aenderung, ersetzen)`
  - `spaltenbreiten_setzen(tabellen_id, breiten)` — Setzt alle Spaltenbreiten (Liste) oder einzelne (``{Spalte: Breite}``); 0 = automatisch.
  - `zeilenhoehen_setzen(tabellen_id, hoehen)` — Setzt die Mindesthöhen aller Zeilen (Liste) oder einzelner (``{Zeile: Höhe}``); 0 = automatisch.
  - `spalten_gleich(tabellen_id, von, bis)` — Die Spalten ``von`` bis ``bis`` (einschließlich) bekommen dieselbe Breite; ihre Gesamtbreite bleibt.
  - `zeilen_gleich(tabellen_id, hoehe, von, bis)` — Die Zeilen bekommen dieselbe Mindesthöhe (die gemessene Höhe liefert das Layout).
  - `tabelle_skalieren(tabellen_id, faktor_breite, faktor_hoehe, breiten, hoehen)` — Skaliert Spaltenbreiten und Zeilenhöhen. ``breiten``/``hoehen``: die vom Layout gemessenen Maße je Spalte bzw. Zeile; sie gelten als Ausgangswert,
  - `tabelle_frei_setzen(tabellen_id, x, y, vor_absatz_id)` — Platziert die Tabelle frei: obere linke Ecke bei (``x``, ``y``) ab der oberen linken Ecke des Satzspiegels ihrer Seite; der Text läuft darum
  - `tabelle_zu_text(tabellen_id, trenner, geschachtelt)` — Ersetzt die Tabelle durch Textabsätze, ohne Läufe oder Objekte in Klartext umzuwandeln.
  - `text_zu_tabelle(auswahl, trenner, spalten)` — Macht aus den markierten Absätzen eines Textflusses eine Tabelle: je Absatz eine Zeile, Zellen an ``trenner`` getrennt.
  - `zelle_anfang(tabellen_id, zeile, spalte)` — Die erste Textstelle der Zelle.
  - `zellen_im_bereich(auswahl)` — (Tabellen-Id, [(zeile, spalte)]) der Zellen, die die Auswahl in einer Tabelle überstreicht (das Rechteck zwischen

### `core/tabellen/modell/tabelleneigenschaften.py`

Vorgabewerte des Fensters „Tabelleneigenschaften“ (Maße in Millimetern). Keine Oberfläche, kein Dokumentzugriff: Lesen und Setzen der Eigenschaften


### `core/tabellen/modell/tabellenzustand.py`

Der Zustand der Schreibmarke gegenüber einer Tabelle - an einer Stelle festgelegt (keine Oberfläche).

- `_zelle_ganz(sitzung, tabelle, zeile, spalte)` — Deckt die Auswahl den ganzen Inhalt der Zelle ab?
- `zustand(sitzung, nur_lesen)`
- `tabellenmodus(sitzung, nur_lesen, rechtsklick, per_griff)` — ``True``, wenn Tabellenfunktionen (Einfügen/Löschen, Rahmen, Schattierung …) angeboten werden.

## `core/tabellen/zeilen`

### `core/tabellen/zeilen/__init__.py`

Paket.


### `core/tabellen/zeilen/zeilenbearbeitung.py`

Zeilenbearbeitung: aus ``core.tabellen.modell.tabellenbearbeitung`` herausgelöst.

- `zeilen_einfuegen(gitter, index, anzahl)`
- `zeilen_loeschen(gitter, index, anzahl)`
- `zeilen_dehnen(gitter, index, anzahl)` — Fügt Zeilen ein, die keine neuen Zellen bringen: Jede Zelle, die bis zur Zeile ``index - 1`` reicht, wird höher.

## `core/tabellen/zellen`

### `core/tabellen/zellen/__init__.py`

Paket.


### `core/tabellen/zellen/zellenverbund.py`

Zellenverbund: aus ``core.tabellen.modell.tabellenbearbeitung`` herausgelöst.

- `_anker(gitter)`
- `verbinden(gitter, zeile, spalte, zeilen, spalten)` — Verbindet das Rechteck zu einer Zelle. Gibt (Gitter, weggefallene leere Absätze) zurück.
- `ist_leer(zelle)`
- `_aufteilung(gesamt, teile_)`

## `core/text`

### `core/text/__init__.py`

Tür des Pakets ``core.text``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/text/ki_markdown.py`

KI-Antworten als Markdown: die eine Stelle, die Chat-Anzeige, Vorschau und Übernahme ins Dokument gemeinsam nutzen. Qt-frei.

- `normalisieren(text)` — Einheitliche Vorbereitung: einzelne Zeilenumbrüche werden harte Umbrüche (außer vor Listen, Tabellen, Überschriften, Codeblöcken);
- `_inline(zeile)` — Fett (**…**), kursiv (*…*), Code (`…`) aus einer Zeile: (reiner Text, [(von, bis, Zeichenformat)]).
- `markdown_bloecke(text)` — Einfaches Markdown (Überschriften, Aufzählungen, Nummerierungen, Fett, Kursiv, Code) als Absatzliste:
- `hat_struktur(text)` — Wahr, wenn der Text Überschriften, Listen, Tabellen oder Hervorhebungen enthält. Sonst bleibt er einfacher Text (auch ohne Markdown-Deutung).
- `klartext(text)` — Der sichtbare Text ohne Markdown-Zeichen (z. B. für Zähler und Vergleiche).

### `core/text/statistik.py`

Wörter zählen wie das Fenster der Vorlage: Seiten, Wörter, Zeichen mit und ohne Leerzeichen, Absätze, nicht-asiatische Wörter,

- `texte_des_dokuments(doc)`
- `zaehlen(texte, seiten)` — ``texte``: ein Eintrag je Absatz (auch Noten und Textfelder, wenn sie mitzählen sollen).

### `core/text/wortextras.py`

Wort-Extras: Absätze aufräumen — über die Markierung, ohne Markierung über das ganze Dokument. Jede Handlung ist ein Schritt für Rückgängig.

- `_bloecke(s)` — Die Absätze der Markierung (ohne Markierung: alle) außerhalb von Tabellen, in Dokumentreihenfolge.
- `_leer(a)` — Ein Absatz ohne Zeichen und ohne Bild.
- `_nachbar(s, a, schritt)` — Der Absatz davor oder dahinter im selben Textfluss (``None``, wenn dort keiner steht).
- `_schritt(s, arbeit)` — Führt ``arbeit(sitzung, absaetze)`` als einen Rückgängig-Schritt aus. → Zahl der Änderungen.
- `_auswahl(a, von, bis)`
- `leere_loeschen(s)`
- `leere_einfuegen(s)`
- `zeilenumbruch_in_return(s)`
- `absaetze_neu_anordnen(s)` — Absätze, die mitten im Satz enden (hartes Return in einem Satz, etwa aus PDF-Text), werden zu einem Absatz.
- `leerzeichen_bereinigen(s)` — Doppelte Leerzeichen und Leerzeichen am Anfang und Ende der Absätze entfernen.
- `_punkte(s, a)`
- `einzug_zwei_zeichen(s)` — Erstzeileneinzug um zwei Zeichen der Schriftgröße des Absatzes.
- `smart_anordnen(s)` — Leerzeichen bereinigen, leere Absätze löschen, Erstzeileneinzug um zwei Zeichen (zusammen ein Schritt für Rückgängig).
- `fuehrende_leerzeichen_loeschen(s)` — Leerzeichen und Tabs am Anfang der Absätze entfernen.
- `zeilenumbrueche_loeschen(s)` — Manuelle Zeilenumbrüche (Umschalt+Enter) entfernen; die Zeilen laufen zusammen, zwischen zwei Wörtern bleibt ein Leerzeichen.
- `leerabsatz_modus_wechseln(s)` — Trennung durch leere Absätze umschalten: Stehen zwischen den Absätzen leere Absätze, verschwinden sie; sonst kommt zwischen
- `einzug_in_leerzeichen(s)` — Den Erstzeileneinzug eines Absatzes in Leerzeichen am Absatzanfang umwandeln (gleich breit), der Einzug selbst wird 0.

### `core/text/zahlformat.py`

Zahlen in anderer Schreibweise (Einfügen ▸ Zahl): 1,2,3 · A,B,C · I,II,III · eingekreist · Zahlwort. Keine Oberfläche.

- `_buchstaben(n)` — 1 → A, 26 → Z, 27 → AA .
- `_unter_tausend(n)`
- `zahlwort(n)` — Deutsches Zahlwort bis 999 999 („einundzwanzig“, „eintausend“).
- `grenzen(typ)` — Kleinste und größte Zahl, die der Typ darstellen kann.
- `zahl_text(n, typ)` — Die Zahl im gewählten Typ; liegt sie außerhalb der Grenzen, ``ValueError``.

## `core/textsatz`

### `core/textsatz/__init__.py`

Textsatz-Schnittstelle ohne Qt (Phase 6 der Qt-Entkopplung, siehe ``dokumentation/architektur/qt-entkopplung.md``).


### `core/textsatz/bidi.py`

Bidirektionaler Text (Unicode-Algorithmus UAX #9, ohne Qt und ohne fremde Bibliothek): Ebenen der Zeichen eines Absatzes und die Anzeigereihenfolge

- `klassen(text)`
- `hat_rechts_nach_links(text)`
- `basis_ebene(text, richtung)` — 0 (links nach rechts) oder 1 (rechts nach links): ausdrücklich nach ``richtung`` („ltr“/„rtl“), sonst nach dem ersten starken Zeichen.
- `ebenen(text, richtung)` — (Ebene je Zeichen, Basisebene) des Absatzes — ``None``, wenn weder der Text noch die Richtung rechts nach links verlangt.
- `zeilen_reihenfolge(text, e, basis, start, ende)` — Die Zeichenstellen ``start`` bis ``ende`` (ausschließlich) einer Zeile in Anzeigereihenfolge von links nach rechts (L1, L2).

### `core/textsatz/engine.py`

Die Schnittstelle des Textsatzes. Maße in Bildpunkten (96 dpi), y wächst nach unten.

- **class `FontSpec`** — Eine Schrift: Familie, Größe in Punkt, Gewicht (Qt-Skala: 400 normal, 700 fett) und Kursiv.
- **class `FontMetrics`**
- **class `GlyphPosition`** — Stelle eines Zeichens in einer Zeile: ``index`` ist die Zeichenstelle im Text, ``x`` der Abstand vom Zeilenanfang, ``advance`` die Breite.
- **class `LineBox`** — Eine umgebrochene Zeile: Zeichenbereich im Absatz, Breite, Höhe und Ausrichtung ihrer Glyphen.
- **class `TextLayoutEngine`** — Schnittstelle. Umsetzungen überschreiben alle Methoden; die Basisklasse meldet das fehlende Stück, statt zu raten.
  - `font_metrics(font)`
  - `measure_text(text, font)` — Breite eines Textes in einer Zeile (ohne Umbruch).
  - `shape_text(text, font)` — Glyphen-Positionen eines Textes in einer Zeile (ohne Umbruch).
  - `layout_paragraph(text, font, width)` — Zeilen eines Absatzes bei der Breite ``width``, mit Wortumbruch (lange Wörter an der Zeichengrenze).

### `core/textsatz/paragraph.py`

Absatzsatz über eine beliebige ``TextLayoutEngine``: Läufe in verschiedenen Schriften und Bilder in der Zeile, Zeilen mit Einzug und Ausrichtung

- **class `Objekt`** — Ein Bild (oder anderes Stück fester Größe) in der Zeile; steht im Text als U+FFFC. Es steht auf der Grundlinie.
- **class `SatzZeile`** — Eine gesetzte Zeile: ``box`` (Zeichenbereich, Breite, Höhe), Versatz ``x`` vom linken Rand der Spalte, ``y`` vom Absatzanfang, Zeilenhöhe ``hoehe`` (nach Zeilenabstand)
  - `ende()`
- **class `Lauf`** — Ein Stück des Absatztextes in einer Schrift (oder ein Objekt) mit seinem Stil (Farbe, Unterstreichen … für das Zeichnen).
- **class `Absatzsatz`**(TextPositionen)
  - `hoehe()`
- `_lauf_maße(engine, laeufe, richtung)` — Text, Vorschub je Zeichen, (Oberlänge, Zeilenhöhe) je Zeichen, die Läufe aus ``(text, FontSpec \| Objekt[, Stil])``, die bidirektionalen Ebenen
- `absatz_setzen(engine, laeufe, breite, ausrichtung, einzug_erste, einzug_links, einzug_rechts, zeilen_art, zeilen_wert, leer_schrift, ausschluss, tabs, tab_abstand, tab_fuell, richtung, trennstellen)` — Den Absatz in Zeilen setzen. ``laeufe`` = [(Text, FontSpec)] (ein Bild: (U+FFFC, Objekt)). ``einzug_erste`` gilt zusätzlich in der ersten Zeile

### `core/textsatz/tabstopps.py`

Tabstopps: Breite jedes Tabulators (links, rechts, zentriert, Dezimalstopp, Standardabstand, hängender Einzug). Ohne Qt.

- `naechster_stopp(x, tabs, abstand, haengend)` — Der nächste Tabstopp rechts von ``x`` (vom linken Rand der Spalte): ein gesetzter Stopp, der linke Einzug bei hängendem Einzug, sonst das nächste Vielfache des Standardabstands.
- `tab_vorschuebe(text, adv, plan, tabs, abstand, einzug_links, einzug_erste)` — (Breite, Stopp) jedes Tabulators bei diesem Zeilenplan: bis zum nächsten Stopp; bei rechtsbündigem oder zentriertem Stopp rückt das folgende Stück an bzw. um den Stopp,

### `core/textsatz/textmessung.py`

Zeilenmaße: Zeilenhöhe nach Zeilenabstand, Oberlänge und Unterlänge einer Schrift. Ohne Qt.

- `zeilenhoehe(natuerlich, art, wert)` — Zeilenhöhe nach Zeilenabstand: ``single`` (wert ignoriert), ``proportional`` (Prozent), ``fixed`` (Bildpunkte), ``min`` (mindestens Bildpunkte).
- `zeilenmasse(engine, font)` — (Oberlänge, Unterlänge) einer Zeile in dieser Schrift in Bildpunkten, auf 1/64 Bildpunkt genau: Word und die Referenzdarstellung runden die Zeilenhöhe nicht

### `core/textsatz/textpositionen.py`

Stellen im gesetzten Absatz: Zeile eines Zeichens, Zeichenpositionen, Auswahlstreifen, Schreibmarkenstelle und Treffertest (Punkt → Zeichen). Ohne Qt.

- **class `TextPositionen`** — Abfragen auf den Zeilen eines gesetzten Absatzes; setzt ``zeilen``, ``text``, ``vorschuebe``, ``ebenen``, ``basis`` und ``_zeilenpos`` voraus.
  - `zeile_von(index)`
  - `zeichenpositionen(zeile)` — Bei Text mit Zeichen rechts nach links: (Zeichenstelle → (linke, rechte Kante vom linken Rand der Spalte), Zeichenstelle → Ebene nach
  - `segment(von, bis, zeile)` — Linke und rechte Kante der Zeichen ``von`` bis ``bis`` (ausschließlich) in der Zeile, vom linken Rand der Spalte.
  - `auswahl_x(von, bis, zeile)` — Die Streifen (links, rechts) der Zeichen ``von`` bis ``bis`` in der Zeile; bei gemischter Schreibrichtung können es mehrere sein.
  - `cursor_x(index, zeile)` — Stelle des Cursors vor dem Zeichen ``index`` vom linken Rand der Spalte (in der Zeile, die ``index`` enthält, oder in ``zeile``).
  - `zeile_bei_y(y)`
  - `treffer(x, y)` — Zeichenstelle des Cursors für den Punkt (x, y) im Absatz: die Zeile nach y, darin die nächste Zeichengrenze.

### `core/textsatz/wortumbruch.py`

Wortgrenzen: wo eine Zeile enden darf (Leerzeichen, Bindestriche, weiche Trennstellen). Ohne Qt, ohne Schrift.

- `umbruch_stellen(text)` — Stellen, an denen eine Zeile enden darf: der Index des ersten Zeichens der nächsten Zeile (nach Leerzeichen, Bindestrich usw.; Zeilenumbruch erzwingt).

### `core/textsatz/zeilenumbruch.py`

Zeilenumbruch aus den Vorschüben der Zeichen: Wortumbruch, zu lange Wörter brechen an der Zeichengrenze. Ohne Qt.

- `zeilen_umbrechen(text, vorschuebe, breite, hoehe, steig, silben, strich)` — Zeilen aus den Vorschüben: Wortumbruch, ein zu langes Wort bricht an der Zeichengrenze. Leerzeichen am Zeilenende zählen nicht zur Breite.

## `core/verzeichnisse/abbildungsverzeichnis`

### `core/verzeichnisse/abbildungsverzeichnis/__init__.py`


### `core/verzeichnisse/abbildungsverzeichnis/beschriftung.py`

Beschriftungen („Abbildung 1: Text“): Nummern, Liste der Beschriftungen und Einfügen. Alles wirkt über die Bearbeitungssitzung auf das Dokumentmodell; Stellen im

- `seq_format(anweisung)` — Zahlschreibweise aus einer Feldanweisung ``SEQ Abbildung \* ROMAN`` (Vorgabe arabisch).
- `seq_lauf(a)` — (Versatz, Lauf) des SEQ-Feldes eines Absatzes, sonst ``None``.
- `beschriftungen_liste(k)` — [{label, text, pos, block}] — die Beschriftungsabsätze in Dokumentreihenfolge (``pos``: Stelle im Rohtext, ``block``: Id des Absatzes).
- `naechste_nummer(k, label, zahl)` — Nummer, die eine neue Beschriftung ``label`` an der Schreibmarke bekäme (für die Anzeige im Fenster).
- `beschriftung_einfuegen(k, label, text, oben, *, nach, ohne_bezeichnung, zahl)` — Beschriftung „Abbildung 1: Text“ unter (``oben``: über) dem Objekt oder Absatz. ``nach`` ersetzt „: Text“ durch genau diesen
- `beschriftungen_nummerieren(k)`

## `core/verzeichnisse/inhaltsverzeichnis`

### `core/verzeichnisse/inhaltsverzeichnis/__init__.py`

Tür des Pakets ``core.verzeichnisse.inhaltsverzeichnis``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `core/verzeichnisse/inhaltsverzeichnis/verzeichnis.py`

Verzeichnisse: Inhalt, Abbildungen, Tabellen, Stichwörter, Literatur.

- `toc_opt_text(opt)`
- `toc_opt_lesen(text)`
- `_koepfe(dok)` — Die Kopfabsätze aller Verzeichnisse in Dokumentreihenfolge.
- `toc_optionen(doc)` — Einstellungen des ersten Inhaltsverzeichnisses im Dokument (None, wenn es keines gibt).
- `vorhanden(doc, art)`
- `_stellen(dok)` — Absatz-Id → Stelle des Absatzanfangs im Rohtext.
- `_ueberschriften(dok, ebenen)` — (Ebene, Text, Absatz-Id, Stelle) der Überschriften außerhalb von Verzeichnissen.
- `_beschriftungen(dok, label)`
- `_toc_marken(k, ueberschriften)` — Absatz-Id → Name der verborgenen Textmarke „_Toc…“ an der Überschrift; fehlende werden gesetzt (in einem Schritt mit dem Verzeichnis).
- `_stichwoerter(k)` — [(Eintrag, Stelle)] aus den markierten Textstellen (eine Stelle je zusammenhängender Markierung).
- `_index_zeilen(k)` — Zeilen des Stichwortverzeichnisses: Haupteinträge, darunter eingerückt die Untereinträge; „Siehe …“ statt Seitenzahl,
- `zeilen_fuer(k, art, opt)` — → [(Ebene, Text, Seitenangabe)]; beim Inhaltsverzeichnis mit Verknüpfungen (``opt["links"]``) als viertes die Textmarke.
- `_seite_text(seite)` — Die Seitenangabe als Text: ein Text oder Stücke (Text, fett, kursiv), wie sie das Stichwortverzeichnis liefert.
- `_schreiben(k, s, art, zeilen, opt)` — Schreibt das Verzeichnis (ersetzt ein vorhandenes der Art) im Rahmen eines laufenden Schrittes.
- `verzeichnis_einfuegen(k, art, opt)` — Verzeichnis an der Schreibmarke einfügen. Gibt es schon eines der Art, wird es mit ``opt`` neu geschrieben.
- `verzeichnis_aktualisieren(k, nur)` — Alle Verzeichnisse (oder nur die der Art ``nur``) neu schreiben; gibt die Zahl der Zeilen zurück.

### `core/verzeichnisse/inhaltsverzeichnis/verzeichnis_kern.py`

Qt-freie Indexverarbeitung.

- `index_zeilen_bilden(eintraege, seiten, marken)`

## `filter/docx`

### `filter/docx/__init__.py`


### `filter/docx/docx_bildeffekte.py`

Bildeffekte (Schatten, Leuchten, Spiegelung, weiche Kanten) als DrawingML ``a:effectLst`` — lesen und schreiben, ohne Qt.

- `_farbe(hexwert, transparenz)`
- `effekte_zu_xml(fx)` — Das ``a:effectLst``-Element (als XML-Text mit Namensraum) für die Effekte; ``None``, wenn es keine gibt. Die Reihenfolge folgt dem Schema (glow, outerShdw, reflection, softEdge).
- `_alpha_prozent(elem)`
- `_wert(elem, name, vorgabe)`
- `effekte_aus_element(liste)` — Die Effekte eines ``a:effectLst``-Elements als ``fx`` (nur, was darin steht).

### `filter/docx/docx_diagramm.py`

Native Word-Diagramme (``c:chart`` in ``word/charts/``) lesen und als Bild darstellen.

- `_texte(el)`
- `_zahlen(el)`
- `_untertyp(plot)`
- `diagramm_daten(xml)` — Die Zeichendaten (wie ``bild_aus_daten`` sie nimmt) aus dem Diagrammteil; ``None``, wenn die Art nicht unterstützt wird.
- `_schritt(spanne)` — Hauptintervall wie Word: etwa acht Teilstriche , auf 1, 2 oder 5 mal Zehnerpotenz gerundet.
- `_wertbereich(untertyp, plot, reihen, wertachse)` — Wertachse (Minimum, Maximum, Hauptintervall): aus der Datei, sonst wie Word; nur für nicht gestapelte Diagramme mit positiven Werten.
- `_zahlenstellen(numfmt)` — Nachkommastellen aus dem Excel-Formatcode der Wertachse (``0`` → 0, ``0.00`` → 2); ``None`` bei anderem (Prozent, Datum …).
- `ohne_datenquelle(xml)` — Diagrammteil als Text ohne den Verweis auf die eingebettete Arbeitsmappe (sie wird nicht mitgeführt).

### `filter/docx/docx_dokument_leser.py`

DOCX direkt in das Dokumentmodell (``core.document.Dokument``) lesen — ohne ``QTextDocument`` und ohne das bisherige Modell als Zwischenschritt.

- **class `_Nicht`**(Exception) — Etwas, das dieser Leser nicht abbildet: der Aufrufer nimmt den bisherigen Weg.
- `_name(e)`
- `_val(e, attr)`
- `_an(e, attr)` — Ein- und Ausschalter wie ``w:b``: vorhanden und nicht ausdrücklich aus.
- `_zahl(wert, standard)`
- `_farbe(wert)`
- **class `_Stile`** — Docdefaults und Formatvorlagen (mit ``basedOn``-Kette) aus ``styles.xml``.
  - `__init__(wurzel)`
  - `kette(stil_id)`
- `_rpr_dict(rpr)`
- `_ppr_dict(ppr)`
- `_bereinigt(f)`
- **class `_Leser`**
  - `__init__(pfad)`
  - `_teil(endung)` — Der Dokumentteil zu einer Beziehung (``footnotes``, ``endnotes``, ``comments``) als XML-Wurzel, sonst ``None``.
  - `_noten_lesen(endung)`
  - `_kommentare_lesen()`
  - `_kommentare_erledigt()` — Die ``paraId``s der als erledigt markierten Kommentare (``word/commentsExtended.xml``, ``w15:done``).
  - `_kommentar_id(nummer)`
  - `_note(kind, art, f, aus)`
  - `_zeichenformat(stil_id, run_stil, rpr)`
  - `_roh(eltern, art, extra, ausser)` — Die Kinder von ``eltern``, die der Leser nicht abbildet, als XML-Texte (siehe ``docx_erhalt``).
  - `_stilkette_xml(stil_id)` — Der Stil und seine Basisstile (der allgemeinste zuerst) als XML-Texte.
  - `_zeichenvorlage(stil_id)` — Ein Zeichenstil der Datei als ``Formatvorlage`` der Art ``zeichen`` (einmal je Stil); ``None`` für den Standard-Absatzstil und unbekannte Stile.
  - `_tabellenvorlage(stil_id)` — Ein Tabellenstil der Datei als ``Formatvorlage`` der Art ``tabelle`` (einmal je Stil); der Standardtabellenstil gilt als keiner.
  - `_absatzformat(stil_id, ppr)` — Wirksames Absatzformat (Docdefaults, Stilkette, direkte Angaben) und die direkten Angaben allein. Tabulatoren der Stufen werden vereinigt, ``clear`` entfernt einen.
  - `_nummerierung()`
  - `_liste(num_id)`
  - `_bild(drawing, inline)`
  - `_diagramm(daten, inline)` — Natives Word-Diagramm als Objekt der Art „diagramm“: Rubriken, Reihen und Werte im Modell, gezeichnet vom Kern; der Diagrammteil bleibt zum Zurückschreiben erhalten.
  - `_vml_textfeld(pict)` — Textfeld in VML, das in der Zeile steht, als Objekt der Art „textfeld“ (wie ein Textfeld in DrawingML); Schrift, Größe und Fettdruck aus der Absatzvorlage,
  - `_zeichnung(drawing, aus)` — Eine Zeichnung im Lauf: im Text (``wp:inline``) oder frei verankert (``wp:anchor``).
  - `_objekt(drawing, huelle)` — Bild, Form oder Textfeld der Zeichnung als Objekt des Modells (``huelle``: ``wp:inline`` oder ``wp:anchor``).
  - `_frei_objekt(drawing, anker)` — Ein am Absatz oder an der Seite verankertes Bild als ``FreiesObjekt`` (Lage, Größe, Textumbruch).
  - `_laeufe(absatz_el, stil_id, aus)`
  - `_sdt_laeufe(sdt, stil_id, aus)` — Ein Inhaltssteuerelement im Text: die Läufe darin tragen ``docx_sdt`` (Gruppe und ``w:sdtPr``); der Schreiber fasst gleiche Gruppen wieder zusammen.
  - `_sdt_bloecke(sdt)` — Ein Inhaltssteuerelement zwischen Absätzen (Block): die Absätze darin, jeder mit ``docx_sdt`` (Gruppe, ``w:sdtPr``, ``w:sdtEndPr``).
  - `_lauf(r, stil_id, aus, link, marke)`
  - `_alternativinhalt(kind, aus)`
  - `_oder_roh(element, aus, versuch)` — Das Objekt abbilden; gelingt das nicht (Gruppen, SmartArt, VML außerhalb der Zeile, Formen mit besonderer Lage …), bleibt es als ``roh``-Objekt erhalten.
  - `_thema()` — Die Farben des Dokumentdesigns (für Farben aus dem Farbschema); ohne Designdatei die Standardwerte von Office.
  - `_gruppenbild(rid)` — Das Bild einer Gruppe als Ressource des Dokuments (Schlüssel), ``None`` wenn es fehlt oder kein bekanntes Rasterformat ist.
  - `_gruppe(drawing, huelle)` — Eine Gruppe (``wpg:wgp``): ihre Teile (Formen, Textfelder, Bilder) zum Zeichnen; das Original bleibt für das Speichern erhalten.
  - `_roh_objekt(element, grund, melden)` — Ein Objekt, das das Modell nicht abbildet, unverändert aufbewahren: der Quelltext (XML) und die Datenteile, auf die er verweist (Bilder, SmartArt-Daten …).
  - `_laenge(aus)`
  - `_text(text, f, aus)`
  - `_vorlage(stil_id)` — Eine eigene Formatvorlage der Datei als ``Formatvorlage`` des Modells (einmal je Stil); ``None`` bei Zeichen- und Tabellenstilen.
  - `absatz(p, ende_ok)`
  - `_rahmen(tblpr, stil_id)`
  - `_sechs_gleich(bd)` — Ob ``w:tblBorders`` alle sechs Kanten mit derselben Linie nennt (nur dann fasst das Modell sie vollständig).
  - `tabelle(tbl)`
  - `_zelle(tc)`
  - `_textmarke_auf_blockebene(kind, n)` — Textmarke zwischen Absätzen (Anfang vor, Ende nach einem Absatz): wie im Absatz verfolgt; sie umschließt dann den Absatzinhalt. Versteckte (``_…``) bleiben außen vor.
  - `bloecke(eltern)`
  - `_tabelle_sicher(tbl)` — Die Tabelle als Block; lässt sie sich nicht abbilden, bleibt ihr Text (eine Zeile je Tabellenzeile, Zellen durch Tabulatoren getrennt).
  - `_fremder_block(kind, n)` — Blockelemente ohne eigene Behandlung: Hüllen (Änderungen, Smarttags, eigenes XML) geben ihren Inhalt weiter, alles andere entfällt mit einer Meldung.
  - `_text_hf(teil, vorher, ort)`
  - `_text_hf_lesen(teil, ort)`
  - `_verknuepft(s, ort)` — Gilt der Kopf-/Fußteil ``ort`` des Abschnitts als verknüpft (dann gelten die Bilder des Abschnitts davor)?
  - `_hf_bild(drawing, ort, ausrichtung)` — Ein Bild in einer Kopf- oder Fußzeile als Seitenbild (``PageSettings.bilder``): im Text steht es oben bzw. unten am Rand der Zeile, verankert mit seiner Lage.
  - `_raise(grund)`
  - `seite(index, vorher)` — Seiteneinrichtung und Beginn des Abschnitts ``index`` (``w:sectPr`` in Dokumentreihenfolge).
  - `_ordnen(bloecke)` — Vor jeder Tabelle und am Ende eines Abschnitts steht ein Absatz.
  - `lesen()`
- `lese_docx_dokument(path)` — → ``(Dokument, PageSettings, meta, IOReport)``. Wirft ``DocumentIOError``, auch wenn die Datei etwas enthält, das dieser Leser noch nicht abbildet

### `filter/docx/docx_effekte.py`

Texteffekte in DOCX (Erweiterung ``w14``: ``textOutline``, ``textFill``, ``glow``, ``shadow``, ``reflection``, ``props3d``), Qt-frei.

- `_q(name)`
- `_farbelement(eltern, hexwert, alpha_pct)`
- `_verlauf_element(eltern, v)`
- `_rpr_leuchten(rpr, g)`
- `_rpr_schatten(rpr, s)`
- `_rpr_reflektion(rpr, r)`
- `_rpr_kontur(rpr, w)`
- `_rpr_fuellung(rpr, w)` — Textfüllung: keine, Verlauf oder (bei Transparenz) einfarbig mit Deckkraft.
- `_rpr_3d(rpr, d)`
- `in_rpr(rpr, w)` — Die Texteffekte ``w`` (siehe ``aus_zeichen``) als w14-Elemente an ``w:rPr`` schreiben, in der Reihenfolge des Schemas (nichts, wenn es keinen Effekt gibt).
- `_wert(e, name, vorgabe)`
- `_farbe_aus(e)` — (Farbe, Transparenz in %) eines Elements mit w14:srgbClr darunter.
- `_verlauf_aus(g)`
- `_kontur_aus(rpr, w)`
- `_fuellung_aus(rpr, w)`
- `_leuchten_schatten_aus(rpr, w)`
- `_reflektion_3d_aus(rpr, w)`
- `aus_rpr(rpr)` — Das Gegenstück zu ``in_rpr``: die w14-Elemente von ``w:rPr`` als Effekt lesen; ``None``, wenn es keinen Effekt gibt.

### `filter/docx/docx_erhalt.py`

Unbekannte DOCX-Eigenschaften im Modell erhalten (ohne Qt).

- **class `Beziehung`**(ValueError) — Das Element verweist auf einen anderen Teil der Datei und lässt sich deshalb nicht allein erhalten.
- `_name(e)`
- `als_text(element)` — Ein Element mit seinen Namensraumangaben als eigenständigen XML-Text.
- `hat_beziehung(element)` — Ob das Element oder ein Nachfahre ein Attribut aus dem Namensraum der Beziehungen (``r:``) trägt.
- `sammeln(eltern, art, extra_bekannt, ausser)` — Die Kinder von ``eltern`` (``w:rPr`` …), die der Leser nicht abbildet, als XML-Texte. ``extra_bekannt``: weitere Namen, die der Aufrufer selbst übernimmt; ``ausser``:
- `ordnen(eltern, art)` — Die Kinder von ``eltern`` stabil in die Reihenfolge des Schemas bringen (Unbekanntes bleibt am Ende in seiner Reihenfolge).
- `einsetzen(eltern, texte, art)` — Erhaltene Elemente (XML-Texte) in ``eltern`` setzen und die Reihenfolge nach dem Schema herstellen. Ein Element, das es dort schon gibt, bleibt unverändert.
- `in_format(format, texte)` — ``format`` mit den erhaltenen Elementen (wenn es welche gibt).

### `filter/docx/docx_formen.py`

DOCX: Formen, Textfelder, Seitenrahmen, Absatzrahmen und Wasserzeichen zwischen XML und Dokumentmodell (ohne Qt).

- `_x(el, pfad)`
- `absatzrahmen_aus_xml(bdr)` — ``w:pBdr`` → Rahmenangabe des Absatzes („Farbe\|Breite pt\|Art\|Seiten\|oben,unten,links,rechts“). ``None``, wenn nichts sichtbar ist oder die Seiten verschiedene
- `absatzrahmen_zu_xml(text)` — Rahmenangabe des Absatzes → ``w:pBdr``; ``None``, wenn die Angabe nicht lesbar ist.
- `_name(e)`
- `seitenrahmen_aus_xml(pb, einstellungen)` — ``w:pgBorders`` (und die Angaben dazu in ``settings.xml``) → ``PageSettings.border``. Haben die Seiten verschiedene Linien, steht das Element zusätzlich als ``docx_roh`` im
- `seitenrahmen_zu_xml(b)` — ``PageSettings.border`` → ``w:pgBorders``.
- `seitenrahmen_einstellungen(b)` — Welche Elemente in ``settings.xml`` zum Seitenrahmen gehören: Name → an/aus.
- `ist_wasserzeichen(pict)`
- `wasserzeichen_aus_xml(pict)` — ``w:pict`` mit einer Textform „PowerPlusWaterMarkObject“ → ``PageSettings.watermark``; ``None`` für Bild-Wasserzeichen und andere Formen.
- `wasserzeichen_zu_xml(w, nummer)` — ``PageSettings.watermark`` (Text) → ``w:r`` mit ``w:pict`` für die Kopfzeile; ``None`` ohne Text.
- `ist_form(drawing)`
- `_farbe_von(fill)` — Farbe einer ``a:solidFill`` als „#rrggbb“; leer, wenn es keine einfache RGB-Farbe ist.
- `_absaetze_reich(txbx, fmt, stile)` — Die Absätze eines Textfelds mit ihrem Format: ``[{"laeufe": [(Text, {schrift, pt, fett, kursiv, farbe})], "ausr", "links", "rechts", "erste", "vor", "nach", "zeile": (Art, Wert)}]``
- `_absaetze_text(txbx)` — Text eines Textfelds (``w:txbxContent``) mit Schrift, Größe, Farbe und Fettdruck des ersten Laufs.
- `_fremde_beziehung(drawing, blip_erlaubt)` — Verweist die Zeichnung auf andere Dateiteile? Bildfüllungen (``a:blip``) zählen nicht, wenn ``blip_erlaubt``.
- `form_aus_zeichnung(drawing, huelle, thema, bild_holen, stile)` — Form oder Textfeld (``w:drawing`` mit ``wps:wsp``) → {"art", "breite", "hoehe", "alt", "daten"}; ``Beziehung`` bei Verweisen auf andere Teile (Bildfüllung …),
- `_vml_stil(el)` — Das Attribut ``style`` eines VML-Elements als Verzeichnis.
- `_vml_px(wert)` — Maß wie ``380pt`` oder ``2in`` in Bildpunkten (96 dpi); ``None`` ohne gültige Angabe.
- `textfeld_aus_vml(pict, stile)` — Textfeld in VML (``w:pict`` mit ``v:rect``/``v:shape`` und ``v:textbox``), das in der Zeile steht → wie ``form_aus_zeichnung``
- `_emu(px)`
- `_absatz_xml(zeile, innen)`
- `_fuellung_xml(fuell)`
- `_linie_xml(linie, strich)`
- `zeichnung_neu(art, breite, hoehe, daten, nummer, hinter, bild_rid)` — XML-Text einer neuen ``w:drawing`` (Form oder Textfeld) ohne Verankerung: das Ergebnis enthält ``wp:inline``; ``zu_anker`` macht daraus die Verankerung.
- `groesse_setzen(drawing, breite, hoehe, nummer)` — Größe (``wp:extent`` und ``a:ext``) und Kennung (``wp:docPr/@id``) einer erhaltenen Zeichnung auf die Werte des Modells setzen.
- `ist_gruppe(drawing)`
- `_xfrm(el)` — (off x, off y, ext cx, ext cy, chOff x, chOff y, chExt cx, chExt cy) in EMU; fehlende Angaben als ``None``.
- `gruppe_elemente(drawing, bild_holen, thema, stile)` — Die Teile einer Gruppe (Formen, Textfelder, Bilder, verschachtelte Gruppen) als flache Liste in Zeichenreihenfolge: je Teil
- `_gruppe_lesen(gruppe, affin, aus, bild_holen, thema, stile)`
- `_teil_zeichnung(wsp, cx, cy)` — Eine Form aus der Gruppe als eigenständige Zeichnung verpacken, damit ``form_aus_zeichnung`` sie lesen kann.

### `filter/docx/docx_fuellung.py`

Füllungen und Linien von DrawingML-Formen (``a:spPr``): Farbe, Verlauf, Muster und Bild — Qt-frei, für Lesen und Schreiben von DOCX.

- `thema_lesen(wurzel)` — Die Farben des Farbschemas (``a:clrScheme``) einer Designdatei (``theme1.xml``) als ``{"accent1": "4472C4", …}``; fehlt etwas, gelten die Office-Standardwerte.
- `_anpassen(hexfarbe, kind)` — Farbänderungen (``lumMod``, ``lumOff``, ``tint``, ``shade``) auf eine Farbe anwenden.
- `farbe_aus(el, thema)` — Die Farbe eines Farbelements (``a:srgbClr``, ``a:schemeClr``, ``a:sysClr``, ``a:prstClr``) als „#rrggbb“; leer, wenn sie sich nicht bestimmen lässt.
- `fuellung_lesen(sp, thema, bild_holen)` — Die Füllung von ``a:spPr`` als Wörterbuch; ``None`` ohne Füllungsangabe, ``{}`` bei ausdrücklich keiner Füllung. ``bild_holen(rId)`` → Name der Ressource oder ``None``.
- `linie_lesen(sp, thema)` — Die Kontur von ``a:spPr`` als ``{"farbe", "b" (Bildpunkte), "art"}``; ``None``, wenn keine Kontur angegeben ist oder sie fehlt.
- `_hex(farbe)`
- `_clr(farbe)` — Das Farbelement für „#rrggbb“ oder „#rrggbbaa“ (mit ``a:alpha``); leer bei ungültiger Farbe.
- `fuellung_xml(fuell, bild_rid)` — Das Füllungselement (``a:solidFill`` …) für ``a:spPr``; ``fuell`` = Wörterbuch oder „#rrggbb“; ``bild_rid(name)`` → ``rId`` des Bildes im Dokument oder ``None``.
- `linie_xml(linie, strich, art, pfeil)`
- `pfeil_lesen(sp)` — Pfeilspitzen an den Enden der Linie: ``"anfang"``, ``"ende"``, ``"beide"`` oder leer.
- `schatten_lesen(sp, thema)` — Der äußere Schatten von ``a:effectLst`` als ``{"farbe", "blur", "dx", "dy", "deckkraft"}`` (Bildpunkte); ``None`` ohne Schatten.
- `schatten_xml(s)`
- `custgeom_lesen(sp)` — Freie Geometrie (``a:custGeom``) als normalisierte Pfadanweisungen (0…1 der Zeichnungsgröße): ``{"ops": [...], "offen": bool}``; ``None``, wenn keine vorhanden ist.
- `custgeom_xml(ops)` — Normalisierte Pfadanweisungen als ``a:custGeom`` (Pfad im 100000er-Raster).

### `filter/docx/docx_modell_schreiber.py`

DOCX direkt aus dem Dokumentmodell (``core.document.Dokument``) schreiben — ohne ``QTextDocument`` und ohne Umwandlung ins bisherige Modell.

- `_markenname(name)` — Textmarken in Word: Buchstaben, Ziffern und Unterstrich, höchstens 40 Zeichen, nicht mit einer Ziffer beginnend.
- **class `_StilHuelle`** — Ein Stil als Ziel für ``_absatzformat`` (das ``paragraph_format`` und das Element, an dem ``w:pPr`` hängt).
  - `__init__(stil)`
- **class `_Nicht`**(Exception) — Etwas, das dieser Schreiber nicht abbildet: der Aufrufer nimmt den bisherigen Weg.
- `_pruefen(dok, page, meta)`
- `_einfuegen(eltern, element, nachfolger)` — ``element`` vor das erste vorhandene Nachfolgerelement setzen (Reihenfolge nach dem Schema), sonst ans Ende.
- `_themenschrift_entfernen(stil)` — Die Schriftart eines Stils gilt nur, wenn keine Themenschrift (``asciiTheme`` …) darüber steht.
- `_farbe(wert)`
- **class `_Schreiber`**
  - `__init__(dok, page, meta)`
  - `_zeichen(run, f)`
  - `_zeichen_erweitert(run, f)` — Unterstreichungsart und -farbe, doppelt Durchgestrichen, Zeichenabstand, Skalierung, Position, Unterschneidung, Verstecktes, Raster, asiatische und komplexe
  - `_stil_xml_einsetzen(v)` — Die Stile (Basisstile zuerst), die der Leser als XML erhalten hat, in ``styles.xml`` setzen, soweit es ihre Kennung dort noch nicht gibt.
  - `_zeichenstil(name)` — Eine Zeichenvorlage des Modells als Zeichenstil der Datei anlegen (einmal).
  - `_tabellenstil(name)` — Eine Tabellenvorlage des Modells als Tabellenstil der Datei anlegen (einmal); ``True``, wenn es sie jetzt gibt.
  - `_schattierung(eltern, fuell)` — ``w:shd`` an die schemagerechte Stelle von ``w:rPr``, ``w:pPr`` oder ``w:tcPr`` setzen.
  - `_absatzformat(para, f)`
  - `_numbering_teil()`
  - `_abstrakte_liste(lid)`
  - `_num(lid, neu_bei)`
  - `_umschlossen(para, text, f)` — Umschlossene Zeichen (``umschlossen``: „Form\|Vorlage“) als Feld ``EQ \o\ac(Form,Zeichen)``, wie Word sie schreibt; das Feldergebnis ist das Zeichen.
  - `_ruby(run, f)` — Phonetisches Leitzeichen (``ruby``: „Leittext\|Ausrichtung\|Abstand\|Größe“) als ``w:ruby``: der Text des Laufs ist der Grundtext, der Leittext steht darüber.
  - `_lauf(para, x, a)`
  - `_frei(para, o)` — Ein frei verankertes Bild als ``wp:anchor`` (Lage, Größe, Textumbruch) im Absatz.
  - `_form_lauf(para, art, breite, hoehe, daten, lage)` — Form oder Textfeld als Lauf mit ``w:drawing``: das erhaltene Original (mit Größe aus dem Modell) oder, ohne Original, eine neu erzeugte Zeichnung.
  - `_fuellbild_rid(name)` — Die Beziehung (``rId``) zu einem Füllbild der Form; das Bild kommt aus den Ressourcen des Dokuments. ``None``, wenn es fehlt oder kein Rasterbild ist.
  - `_form_frei(para, o)`
  - `_verankern(zeichnung, o)` — Die Verankerung der Zeichnung (``wp:anchor``) mit Lage und Umbruch des Modells: Ein erhaltenes ``wp:anchor`` bekommt nur die Lage, ein ``wp:inline`` wird zum Anker.
  - `_marken(para, namen)` — Textmarken öffnen und schließen, damit genau die Läufe von ``namen`` in ihnen stehen.
  - `_marke_ende(para, name)`
  - `_feld(para, anweisung, laeufe, a)` — Ein Feld: Anfang, Anweisung, Trenner, das Ergebnis (die Läufe des Modells) und Ende.
  - `_notenreferenz(para, marke, f)` — Das Notenzeichen im Text als Verweis auf die Fuß- oder Endnote (Text der Note steht in ``footnotes.xml`` bzw. ``endnotes.xml``).
  - `_noten_teile()` — ``footnotes.xml`` und ``endnotes.xml`` mit den Texten der Noten; Trennlinien haben die Nummern −1 und 0, die Noten zählen ab 1.
  - `_kommentare()`
  - `_kommentare_erweitert(kommentare)` — Gelöste Kommentare als ``word/commentsExtended.xml`` (``w15:done``), verknüpft über die ``w14:paraId`` des letzten Absatzes des Kommentars.
  - `_bildbytes(roh, breite)` — Die Bytes eines Rasterbildes für python-docx (JPEG, PNG, GIF, BMP, TIFF im Original). Andere Formate (SVG, WebP, Metafile) schreibt ``_bild_roh`` im
  - `_bild_roh(para, roh, x)` — Ein Bild, das python-docx nicht kennt (EMF, WMF, SVG, WebP), unverändert als Bildteil schreiben — nichts geht verloren, nichts wird umgerechnet.
  - `_diagramm_lauf(para, x)` — Ein beim Lesen erkanntes Word-Diagramm wieder als echtes Diagramm schreiben (Diagrammteil in ``word/charts``); ohne Erfolg bleibt es ein Bild.
  - `_bildeffekte(huelle, daten)` — Schatten, Leuchten, Spiegelung und weiche Kanten des Bildes als ``a:effectLst`` in ``pic:spPr``.
  - `_ohne_effekte(daten)` — Angaben eines Bildes, die DOCX hier nicht trägt (Effekte wie Schatten, Leuchten, Spiegelung, Zuschnitt), nicht still verwerfen: Der Bericht nennt sie.
  - `_roh_lauf(para, x, lage)` — Ein beim Lesen aufbewahrtes Objekt (``roh``: Gruppe, SmartArt, VML …) mit seinen Datenteilen unverändert zurückschreiben.
  - `_bild(para, x)`
  - `absatz(container, a)`
  - `_sdt_gruppe(x)` — Die Gruppe des Inhaltssteuerelements, in dem der Lauf oder das Objekt steht (``None``: in keinem).
  - `_inhalte_schreiben(para, inhalte, a)` — Läufe, Objekte und Felder eines Stücks des Absatzes.
  - `_sdt_umhuellen(eltern, vorher, marke)` — Alles, was seit ``vorher`` in ``eltern`` hinzugekommen ist, in ein ``w:sdt`` mit den erhaltenen Angaben (``w:sdtPr``, ggf. ``w:sdtEndPr``) setzen.
  - `_kante(angabe)`
  - `tabelle(container, t)`
  - `_block_sdt(b)`
  - `_block(container, b)`
  - `bloecke(container, bloecke, erste_leer)` — Blöcke schreiben; in Zellen gehört der vorhandene leere Absatz dem ersten Block.
  - `seite_einrichten(s, p, beginn, k, vorher)` — Seiteneinrichtung des Abschnitts ``k`` (``s``: ``Section``); Kopf- und Fußzeilen, die denen des Abschnitts davor gleichen, bleiben mit ihnen verknüpft.
  - `_seitenbilder(s, p, k, vorher)` — Bilder der Kopf- und Fußzeilen (``PageSettings.bilder``) als verankerte Bilder in den Kopf- und Fußteilen des Abschnitts; gleichen sie denen des
  - `_seitenschmuck(s, p)` — Seitenrahmen (``w:pgBorders`` samt Einstellungen des Dokuments) und die erhaltenen Eigenschaften des Abschnitts.
  - `_seitenzaehlung(s, p)` — Zeilennummern (``w:lnNumType``) und Seitenzahlformat (``w:pgNumType``) des Abschnitts; die Kapitelnummer vor der Seitenzahl kennt DOCX hier nicht.
  - `_dokumentweit(p)` — Einstellungen, die in DOCX für das ganze Dokument gelten (Seitenfarbe, Silbentrennung, gerade/ungerade Kopfzeilen); sie kommen vom ersten Abschnitt.
  - `_wasserzeichen(s, p, k)` — Wasserzeichen mit Text als VML-Textform in der Kopfzeile (und der Kopfzeile der ersten Seite); Bild-Wasserzeichen bleiben außen vor und werden gemeldet.
  - `_spalten(s, p)` — Textspalten als ``w:cols`` (gleich breit oder mit eigenen Breiten).
  - `_abschnittsende(ab, k, vorher)` — Der Abschnitt ``k`` endet: seine Einrichtung kommt als ``w:sectPr`` in den letzten Absatz.
  - `kopf_fuss(teil, hf, davor)`
  - `_kopf_format(run, fmt)`
  - `stile()` — Die Eigenschaften der benutzten eingebauten Vorlagen aus dem Modell auf die Word-Stile übertragen.
  - `_eigener_stil(name)` — Eine eigene Absatzvorlage des Modells als Word-Stil anlegen (einmal) und ihren Namen geben.
  - `schreiben()`
- `_xml(s)`
- `docx_dokument_daten(dok, page, meta)` — Baut die DOCX-Datei im Speicher. Wirft ``DocumentIOError``, wenn das Dokument etwas enthält, das dieser Schreiber nicht abbildet (kein Rückfallweg).

## `filter/odt`

### `filter/odt/__init__.py`


### `filter/odt/odt_basis.py`

Gemeinsame Bausteine zum Schreiben von ODT aus dem Dokumentmodell — ohne Qt: Namensräume, Maße, Textmaskierung, Vorlagen, Manifest, Metadaten, Bilder und

- `_mm(wert)`
- `_laenge(px)`
- `_odf(element, attr, inhalt)` — Ein Element des ODF-Tabellenmodells (Namensraum ``table:``) als XML-Text.
- `manifest(namen)`
- `meta_xml(meta)`
- `_text_zeichen(ch)` — Ein Zeichen des Dokumenttexts als ODF-Text (Sonderzeichen → Elemente, Steuerzeichen entfallen).
- `_leerzeichen_lauf(s, i)` — Mehrere Leerzeichen ab ``i`` → (ODF-Text, Länge des Laufs): ein echtes Leerzeichen plus ``text:s`` für den Rest.
- `text_xml(s)`
- `text_eigenschaften(name, groesse, fett, kursiv, unter, durch, lage, farbe, hg)` — Die Attribute einer Textvorlage; nur gesetzte Eigenschaften erscheinen.
- `absatz_vorlage_xml(name, schl)` — Eine Absatz- oder Spaltenvorlage (``schl`` wie in ``InhaltBasis`` bzw. ``("spalte", Prozent)``).
- `_dekorativ(a_oder_bool)` — Das Attribut „Als dekorativ markiert“ für ``style:graphic-properties`` (so schreibt es LibreOffice: ``loext:decorative="true"``).
- `bild_stil(name)` — Rahmenvorlage eines dekorativen Bildes im Text (sonst hat der Rahmen keine eigene).
- `frei_stil(name, a)` — Rahmenvorlage (Familie „graphic“) für ein frei positioniertes Bild: ohne Textumfluss, vor oder hinter dem Text.
- `bild_elemente(roh, stamm, bilder)` — Das ``draw:image``-Element eines Bildes im Original; die Bilddaten kommen nach ``bilder`` (Pictures/…). ``None``, wenn das Format nicht
- `frei_rahmen(a, roh, nr, stil, bilder)` — Ein frei positioniertes Bild als draw:frame am Absatz; die Bilddaten kommen nach ``bilder``. Leer, wenn das Format nicht geschrieben werden kann.
- `frei_form(a, nr, stil)` — Einfache freie ODT-Form (Rechteck/Ellipse) ohne Rasterbild.
- **class `InhaltBasis`** — Zustand von ``content.xml``: Vorlagen (Absatz, Text, Liste), Schriften, Bilder, Rahmenvorlagen; baut den Vorlagen- und Schriftenteil.
  - `__init__(rep)`
  - `_vorlagen_xml()`
  - `_schriften_xml()`

### `filter/odt/odt_dokument_leser.py`

ODT/FODT direkt in das Dokumentmodell (``core.document.Dokument``) lesen — ohne das bisherige Modell und ohne ``QTextDocument`` als Zwischenschritt.

- `_zeichen(p, stile)`
- `_absatz(p)`
- **class `_DokLeser`**(_Leser)
  - `__init__(*args, **kwargs)`
  - `_bytes(element)`
  - `ressource_neu(daten)` — Bilddaten als Ressource des Dokuments ablegen → Schlüssel.
  - `_ressource(frame)` — Der Bildschlüssel im Dokument; bei SVG mit PNG-Ersatz zählt das SVG (wie bei LibreOffice).
  - `_frei_lage(frame, form)`
  - `_rahmen(frame, aus)`
  - `_form(node, aus)` — Eine Form, Linie, ein Textrahmen oder eine Gruppe: im Text (``as-char``) oder frei verankert (Absatz, Seite).
  - `_lauf(text, props, aus, extra)`
  - `_note(node, props, aus)`
  - `_kommentar(node)` — Kommentar (``office:annotation``): Text, Autor und Datum ins Modell; er reicht bis zum passenden ``office:annotation-end``
  - `_laeufe(node, props, aus, extra)`
  - `_liste_id(name)`
  - `_seitenvorlage(stil)` — Die Seitenvorlage, die der Absatzstil (oder ein Elternstil) wählt (``style:master-page-name``): ein Wechsel der Seitenvorlage beginnt eine neue Seite.
  - `_paragraph(node, listen)`
  - `_inhalte(nodes)`
  - `_liste(node, aus, stil, ebene)`
  - `_tabelle(node)`
  - `dokument()`
- `lese_odt_dokument(path, flach)` — → ``(Dokument, PageSettings, meta, IOReport)``.

### `filter/odt/odt_formen.py`

Formen, Linien, Textrahmen und Gruppen aus ODT/FODT (``draw:custom-shape``, ``draw:rect``, ``draw:ellipse``, ``draw:line``, ``draw:frame`` mit Textfeld, ``draw:g``) in

- `ist_form(node)`
- `_werte(leser, node, familie)` — Die Zeicheneigenschaften des Elements: Werte seines Stils (mit Eltern), darüber die Angaben am Element selbst.
- `_grad(winkel)`
- `_hex(wert)`
- `_benannt(leser, art, name)`
- `_verlauf(leser, name)`
- `_muster(leser, name, grund, deckend)`
- `_bild(leser, name)`
- `fuellung(leser, w)` — Die Füllung aus den Eigenschaften; ``None`` = nicht angegeben, ``{}`` = keine Füllung.
- `kontur(leser, w, standard_sichtbar)`
- `_rand_fo(w)` — Der Rand eines Rahmens (``fo:border`` „0.5pt solid #000000“) als Kontur.
- `_zahlen_pfad(d)` — Pfaddaten (``svg:d``) in Anweisungen ``["M", x, y] …`` mit absoluten Koordinaten (M, L, H, V, C, Q, Z, auch klein geschrieben als relativ).
- `_pfad_aus_odt(node)` — Vieleck, Linienzug oder Pfad als normalisierte Anweisungen (Koordinaten 0…1 der ``svg:viewBox``) und Kennzeichen „offen“.
- `_text(node)`
- `_textformat(leser, node)` — Schrift, Größe, Farbe und Fettdruck des ersten Textstücks (Zeichenstil oder Absatzstil).
- `_geometrie(leser, node)`
- `_einfach(leser, node, art_form)` — Eine einzelne Form (Rechteck, Ellipse, Standardform, Linie) oder ein Textrahmen als Wörterbuch des Modells; ``None``, wenn sie sich nicht abbilden lässt.
- `_sammeln(leser, knoten, aus)` — Die Teile einer Gruppe (flach, auch aus verschachtelten Gruppen) mit Lage und Größe in Bildpunkten, wie sie im Dokument stehen.
- `objekt_aus_odt(leser, node)` — Das Zeichenobjekt als ``{"art", "breite", "hoehe", "alt", "daten"[, "x", "y"]}``. Gruppen werden zur Art ``gruppe`` mit ihren Teilen (``elemente``); ``x``/``y`` ist dann die

### `filter/odt/odt_formen_schreiben.py`

Formen, Linien, Textrahmen und Gruppen nach ODT schreiben (Gegenstück zu ``odt_formen``), Qt-frei.

- `_a(wert)`
- `_mischen(vorn, hinten, anteil)` — Mischfarbe aus Muster- und Grundfarbe (Prozentmuster, die ODT nicht kennt).
- **class `FormenSchreiber`** — Schreibt die Zeichenobjekte eines Dokuments; hält die dafür nötigen Vorlagen (Grafikstile in ``stile``, benannte Zeichenvorlagen in ``zeichen_vorlagen``).
  - `__init__(stile, bilder, bericht, ressourcen)`
  - `_melden(text)`
  - `_fuell_eigenschaften(voll)`
  - `_pfeilmarke(pfeil)` — Pfeilspitzen als Linienenden (``draw:marker-start``/``-end``); die Markenvorlage steht einmal in ``styles.xml``.
  - `_kontur_eigenschaften(rand, linie, strich, pfeil)`
  - `_grafikstil(voll, rand, linie, strich, lage, hinter, extra, pfeil)`
  - `_absaetze(text, innen, mitte)`
  - `element(art, breite, hoehe, daten, alt, lage, nr, x, y, hinter)` — Das Zeichenobjekt als XML-Text; ``lage`` = ``{"ah", "av", "bh", "bv"}`` bei freier Verankerung (sonst im Text), ``x``/``y`` = Versatz (Bildpunkte).
  - `_gruppe(breite, hoehe, daten, alt, lage, nr, x, y, hinter)`

### `filter/odt/odt_modell_leser.py`

Gemeinsame Hilfen der ODT-Leser, ohne Qt: Stile (``_Stile``), Seiteneinrichtung samt Kopf-/Fußzeile (``_Leser._seite``), Farbwerte und sicheres XML.

- **class `NichtImModell`**(Exception) — ODT-Inhalt, der noch nicht ohne Qt vollständig übernommen wird.
- **class `_Stile`**
  - `__init__()`
  - `lesen(wurzel)`
  - `eigenschaften(familie, name, art)`
  - `liste_von(absatzstil)`
- `_farbe(wert)`
- **class `_Leser`**
  - `__init__(inhalt, stilelement, metaelement, bild_laden)`
  - `_repeat(node, key)`
  - `_seite()`
- `_xml(data)`

### `filter/odt/odt_modell_schreiber.py`

ODT direkt aus dem Dokumentmodell (``core.document.Dokument``) schreiben — ohne ``QTextDocument`` und ohne Umwandlung ins bisherige Modell.

- **class `_InhaltModell`**(_Inhalt) — ``content.xml`` aus dem Modell: überschreibt die Teile von ``_Inhalt``, die am QTextDocument hängen.
  - `__init__(dok, rep)`
  - `_absatz_stil_modell(f)`
  - `_text_stil_modell(f)`
  - `_listen_stil_modell(lid)`
  - `_bild_modell(x)`
  - `_freie_objekte(a)`
  - `_note_modell(text, marke, f)`
  - `_kommentar_modell(k)`
  - `absatz_modell(a)`
  - `tabelle_modell(t)`
  - `bloecke_modell(bloecke)`
  - `xml_modell()`
- `odt_modell_daten(dok, page, meta)` — Baut die ODT-Datei im Speicher. → (Inhalt, Bericht über nicht Übernommenes).

### `filter/odt/odt_seite_schreiben.py`

ODT schreiben: ``styles.xml`` — Standardschrift, Seitenvorlage (Größe, Ränder, Hintergrund), Kopf- und Fußzeile samt Bildern.

- `_absatz(hf, stil, rahmen)` — Kopf-/Fußzeilentext als ODF-Absätze; {PAGE} und {PAGES} werden zu Feldern. ``rahmen`` (frei positionierte Bilder) hängt am
- `_standard(schrift, groesse)` — Standardschrift des Dokuments als Vorgabe für alle Absätze, dazu die Vorlage „Standard“.
- `_bilder_rahmen(page, bilder)` — Bilder in Kopf-/Fußzeile → (Rahmen-XML je Ort, Rahmenvorlagen); die Bilddaten kommen nach ``bilder``.
- `_hat_inhalt(hf, ort, rahmen)`
- `_aktiv(page, rahmen, art)` — Gibt es irgendwo (normal, erste Seite, gerade Seiten) einen Kopf bzw. Fuß?
- `_bereich_stil(page, art, aktiv, rand, seitenrand)` — ``style:header-style`` bzw. ``style:footer-style``: Mindesthöhe = Rest zwischen Rand und Text.
- `_ausrichtungs_stile(page)` — Absatzvorlagen der Kopf-/Fußzeilen. „außen“/„innen“: rechte (ungerade) Seiten in style:header, linke (gerade) in
- `_gespiegelt(hf)`
- `_master_teile(page, rahmen, art, aktiv)` — Die Elemente ``header``/``header-left``/``header-first`` (bzw. ``footer…``) der Seitenvorlage.
- `_seitenlayout(page, rand_oben, rand_unten, kopf_stil, fuss_stil)`
- `_styles_xml(page, schrift, groesse, bilder, zeichen_vorlagen)`

### `filter/odt/odt_xml.py`

Gemeinsame XML-Namensräume und Hilfsfunktionen für ODT/FODT.

- `_kurz(attr)`
- `_q(name)`
- `_px(wert, standard)`
- `_pt(wert)`
- `_text_von(el)` — Reiner Text eines Elements samt Kindern (für Kopf- und Fußzeilen); Seitenzahl-Felder werden zu {PAGE}/{PAGES}.

## `filter/pdf`

### `filter/pdf/__init__.py`

Tür des Pakets ``filter.pdf``: öffentliche Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `filter/pdf/pdf_ausgabe.py`

PDF-Ausgabe des Dokuments ohne Qt: dieselbe Layoutberechnung und derselbe Renderer des Kerns wie die Zeichenfläche, geschrieben von ``core.layout.drucklayout.ausgabe.pdfziel``.

- `dokument_als_pdf(dokument, ziel, titel, autor, engine, erste, letzte, struktur, hinweise, seiten, layout_optionen)` — Das Dokument als PDF schreiben, ein Blatt je Seite. ``erste`` und ``letzte``: Seitenbereich (1-basiert, einschließlich). ``struktur``: Lesezeichen, Kommentarnotizen,

### `filter/pdf/pdf_export.py`

PDF exportieren nach der Wahl im Fenster „PDF-Datei exportieren“: Seitenbereich, Exportoptionen, Berechtigungen und Kennwörter.

- **class `PdfWahl`**
- `seiten(wahl, aktuelle)` — (erste, letzte) Seite für ``export_pdf``; ``None`` = bis zum Ende.
- `lesezeichen(wahl)`
- `nur_markierung(dokument, auswahl)` — Eine Kopie des ``Dokument``s, in der nur der markierte Teil steht (erster Abschnitt mit seiner Seiteneinrichtung, Vorlagen, Listen, Noten und
- `berechtigungen(wahl)` — Die Rechte als PDF-Bits (ISO 32000, Tabelle 22).
- `kennwort_fehler(wahl, bestaetigt_rechte, bestaetigt_oeffnen)` — Leer, wenn die Kennwörter passen; sonst der Hinweis für das Fenster.
- `verschluesseln(pfad, wahl)` — Die fertige PDF an Ort und Stelle verschlüsseln. Ohne Kennwort für die Berechtigungen gilt das Kennwort zum Öffnen auch dafür.

### `filter/pdf/pdf_struktur.py`

Struktur der PDF-Ausgabe, Qt-frei: Lesezeichen (Gliederung), Kommentar-Notizen, Hyperlinks und Sprungverweise zu Fuß- und Endnoten.

- **class `PdfStruktur`** — Die gesammelten Stellen, alle Seitenangaben 0-basiert in der geschriebenen PDF, y und x in Bildpunkten auf dem Blatt.
  - `__init__()`
  - `leer()`
- `_laeufe(absatz)` — (Anfang, Ende, Lauf) der Textläufe mit Zeichenformat; Objekte zählen als ein Zeichen.
- `_zeilen_rechtecke(ort, von, bis)` — Je Zeile, die den Bereich [von, bis) berührt: (Seite, x, y, Breite, Höhe) auf dem Blatt.
- `struktur_sammeln(dokument, erg, optionen, erste, letzte)` — Sammelt, was ``optionen`` verlangt: ``lesezeichen`` (``{"ueberschriften", "textmarken", "andere", "eigene"}`` oder ``None``), ``kommentare``,
- `_gliederung_anfuegen(w, eintraege)`
- `_verweise_anfuegen(w, verweise)`
- `_notizen_anfuegen(w, notizen)`
- `struktur_schreiben(pfad, st)` — Schreibt Lesezeichen, Notizen und Verweise in die fertige PDF (mit pypdf, an Ort und Stelle).

## `filter/rtf`

### `filter/rtf/__init__.py`

RTF direkt lesen — ohne Umwandlungsprogramm (Microsoft RTF 1.9), Qt-frei.


### `filter/rtf/bilder.py`

RTF-Bilder: Steuerwörter einer ``\pict``-Gruppe sammeln; die Bildbytes bleiben im Original (Qt-frei).

- `neues_bild()`
- `bild_wort(b, w, z)`
- `_bilddaten(b)`
- `bilddaten(b)` — Die Bytes einer ``\pict``-Gruppe (Hexdaten oder ``\bin``); leer, wenn die Gruppe keine enthält.
- `dib_zu_png(daten)` — Ein Windows-DIB (``\dibitmap``: BITMAPINFOHEADER, Palette, Bildpunkte) als PNG; ``None``, wenn das Format nicht unterstützt wird (nur unkomprimiert, 1/4/8/24/32 Bit).
- `bild_lauf_modell(b)` — Qt-freier Bildlauf: Originalbytes und Zielgröße; die Rasterung gehört zum Renderadapter. ``\dibitmap`` wird verlustfrei nach PNG umgesetzt.

### `filter/rtf/formen.py`

RTF-Formen (``\shp`` mit ``\shpinst`` und den Eigenschaften ``\sp{\sn Name}{\sv Wert}``): in das Wörterbuch des Modells übersetzen, Qt-frei.

- `_farbe(wert)` — BGR-Ganzzahl (Word) → „#rrggbb“; leer bei ungültigem oder Systemfarbwert.
- `_zahl(wert, standard)`
- `_text_von(z, ziel)` — Text und Zeichenformat des ersten Laufs aus dem gesammelten Ziel der Form (``\shptxt``).
- `form_aus_shp(z, shp)` — Die gesammelten Angaben einer ``\shp``-Gruppe als Objekt des Modells; ``None``, wenn die Form nichts Darstellbares enthält.

### `filter/rtf/formen_schreiben.py`

RTF-Formen schreiben (Gegenstück zu ``rtf/formen``): ``{\shp{\*\shpinst … {\sp{\sn Name}{\sv Wert}} {\shptxt …}}}``, Qt-frei.

- `_bgr(farbe)`
- `_sp(name, wert)`
- `_text_gruppe(text, innen)`
- `shape_rtf(art, breite, hoehe, daten, lage, melden, ebene, bild_pict, roh_pict)` — Die Form als RTF-Gruppe. ``lage``: ``bezug_h``, ``bezug_v``, ``x``, ``y``, ``umbruch`` (Bildpunkte); ``bild_pict``: fertige ``\pict``-Gruppe für Bildrahmen.

### `filter/rtf/gruppen.py`

RTF-Gruppenziele: was eine ``{\wort …}``-Gruppe bedeutet (Tabellen, Info, Kopf-/Fußzeile, Bild, Feld) und wie sie endet.

- `ziel_beginnen(z, g, w, zahl)` — Wahr, wenn das Steuerwort am Gruppenanfang die Gruppe zu einem Ziel macht (es wird dann nicht weiter angewendet).
- `_tabellen_ziel(z, g, w)`
- `_info_ziel(z, g, w)`
- `_kopf_fuss_ziel(z, g, w)`
- `_inhalts_ziel(z, g, w)` — Bild und Listentext: die Gruppe sammelt Daten bzw. Text.
- `_feld_ziel(z, g, w)`
- `_notiz_ziel(z, g, w, zahl)` — Nur im Modellweg: Fuß-/Endnoten und Kommentare (mit Textbereich) werden gelesen; sonst fallen sie unter die verworfenen Ziele.
- `_verworfenes_ziel(z, g, w)`
- `gruppe_ende(z, g)`
- `gruppentext(z, g, s)` — Text innerhalb einer Gruppe: in den Haupttext, in einen Puffer, in die Farbtabelle oder in die Feldanweisung.

### `filter/rtf/modell.py`

RTF-Zwischenmodell: Absätze, Tabellen und das Sammelziel (Haupttext, Kopf- oder Fußzeile).

- `daten_lesen(path)` — Die Bytes einer RTF-Datei; wirft ``DocumentIOError`` bei unlesbarer, zu großer oder gar nicht RTF-Datei.
- **class `NichtImModell`**(Exception) — RTF-Konstrukt, das noch nicht verlustfrei ins Kernmodell überführt wird.
- **class `Abschnittswechsel`** — Ende eines Abschnitts im Haupttext (\sect), nur im Modellweg.
- **class `Absatz`**
  - `__init__(props, laeufe, liste)`
- **class `Tabelle`**
  - `__init__()`
- **class `Ziel`** — Sammelt Absätze und Tabellen — für den Haupttext und je Kopf-/Fußzeile.
  - `__init__(haupt)`
  - `text(s, zeichen)`
  - `absatz(absatz)`
  - `zelle_ende(absatz)`
  - `reihe_ende(cellx, merken, hintergruende)`
  - `abschliessen(absatz)`

### `filter/rtf/rtf_basis.py`

Gemeinsame Bausteine zum Schreiben von RTF aus dem Dokumentmodell — ohne Qt: Maße, Textmaskierung, Schrift- und Farbtabelle, Seite, Kopf- und Fußzeile.

- `_mm(wert)`
- `_px(wert)`
- `_text(s)` — Text RTF-sicher: Steuerzeichen maskiert, alles außerhalb von ASCII als \uN? (UTF-16, mit Ersatzpaaren).
- `_ausrichtung_seite(align, n)` — „außen“: ungerade (rechte) Seiten rechts, gerade links; „innen“ umgekehrt. Andere Werte bleiben.
- `verluste_melden(rep, page, fmt)` — Was das Schreiben nach ``fmt`` (RTF, ODT) nicht mitnimmt — damit nichts still verloren geht.
- **class `RtfBasis`** — Zustand und Tabellen eines RTF-Schreibers (Schriften, Farben, Bericht) sowie Seite, Kopf- und Fußzeile.
  - `_warn(text)`
  - `schrift(name)`
  - `kopf_fuss(art, hf, seite)` — ``seite`` 2 für die Kopf-/Fußzeile linker (gerader) Seiten: „außen“/„innen“ werden dort gespiegelt.
  - `_seite_rtf()` — Seitengröße, Ränder, Nummernformat und Startnummer.
  - `_kopf_rtf(seite)` — → (Seitenangaben, Kopf- und Fußzeilen); bei „außen/innen“ rechte (ungerade) und linke (gerade) Seiten getrennt.
  - `_tabellen_rtf()` — → (Schriftentabelle, Farbtabelle, Überschriftenstile).

### `filter/rtf/rtf_dokument_leser.py`

RTF direkt in das Dokumentmodell (``core.document.Dokument``) lesen — ohne das bisherige Modell als Zwischenschritt.

- `_hex(wert)`
- `_zeichenformat(z, roh)`
- `_absatzformat(roh, z)`
- **class `_Aufbau`**
  - `__init__(z)`
  - `liste(art)`
  - `_liste_ls(ls)` — Die Liste zu ``\lsN`` aus ``\listtable``/``\listoverridetable`` (Zahlenart je Ebene) als Liste des Modells; ``None`` ohne Definition.
  - `_kommentar_id(nr)`
  - `_bild_schluessel(lauf)` — Die Bilddaten eines ``b_raw``-Laufs als Ressource des Dokuments → Schlüssel.
  - `_roh_schluessel(roh)` — Bilddaten, die kein Decoder kennt, als Ressource des Dokuments ablegen → Schlüssel (für das unveränderte Zurückschreiben).
  - `_roh_bild(roh)` — Ein Bild im Text in unbekanntem Format: ein erhaltenes Objekt (``roh``), das beim Speichern als RTF unverändert zurückkommt.
  - `_form(d, inhalte)` — Eine Form (``\shp``): als Objekt im Text (Ergebnis eines ``SHAPE``-Feldes) oder als frei verankertes Objekt des Absatzes, der gerade entsteht.
  - `absatz(a)`
  - `tabelle(t)`
  - `_verbunden(zeilen, merken)` — Verbundene Zellen (\clmgf/\clmrg waagerecht, \clvmgf/\clvmrg senkrecht): die erste Zelle spannt, die übrigen sind verdeckt.
  - `abschnitte(ziel)` — Blöcke je Abschnitt: der Haupttext wird an jedem ``\sect`` geteilt; ein leerer Rest am Ende zählt nicht als eigener Abschnitt.
  - `bloecke(ziel)`
  - `bloecke_aus(teile)`
- `_kopf_fuss_bilder(ziel, key, page, report)` — Bilder in Kopf- und Fußzeilen als Seitenbilder (``PageSettings.bilder``, wie bei DOCX und ODT); Formen und andere Objekte dort stehen im Bericht.
- `_kopf_fuss(ziel)`
- `lese_rtf_dokument(path)` — RTF → ``(Dokument, PageSettings, meta, IOReport)``; ``None``, wenn der Zerleger etwas nicht ohne Qt auflösen kann.

### `filter/rtf/rtf_modell_schreiber.py`

RTF direkt aus dem Dokumentmodell (``core.document.Dokument``) schreiben, ohne ``QTextDocument`` und ohne Umwandlung ins bisherige Modell.

- **class `_RtfModell`**(RtfBasis)
  - `__init__(dok, page)`
  - `farbe_hex(hexwert)`
  - `zeichen_modell(f)`
  - `_roh_pict(r)` — Ein beim Lesen aufbewahrtes Bild in unbekanntem RTF-Format unverändert als ``\pict`` zurückschreiben.
  - `bild_modell(x)`
  - `_form_schreiben(art, breite, hoehe, daten, lage, ressource, ebene)` — Eine Form, ein Textfeld, WordArt-Text, einen Bildrahmen oder eine Gruppe (in ihren Teilen) als RTF-Form.
  - `_listen_praefix_modell(a)`
  - `absatz_modell(a, in_tabelle)`
  - `_note_modell(marke)` — Fuß-/Endnote: Verweiszeichen mit der Note als Unterziel; leer, wenn die Note im Modell fehlt.
  - `_kommentar_ende(kid)`
  - `_zeilenkopf_modell(t, r, breite)`
  - `_zelle_modell(z)`
  - `tabelle_modell(t)`
  - `run_modell()`
- `_absaetze(block)`
- `rtf_modell_daten(dok, page, meta)` — Baut die RTF-Datei im Speicher. → (Inhalt, Bericht über nicht Übernommenes).

### `filter/rtf/steuerwoerter.py`

RTF-Steuerwörter im Haupttext: Zeichen, Absatz, Zeichenformat, Seite und Farbtabelle (je eine kleine Stufe).

- `sek_fertig(sek)` — Die Eigenschaften eines Abschnitts für das Modell: einzelne Spaltenbreiten (``\colw``, ``\colsr``) werden zu ``spalten_raster_mm``, wenn sie ungleich sind.
- `steuerwort(z, g, w, zahl)` — Ein Steuerwort im aktuellen Gruppenzustand ``g`` anwenden; ``z`` ist der Zerleger (Seite, Stile, Codepage).
- `_text_wort(z, g, w, zahl, an)`
- `_seite_umbruch(ab, ziel, w)` — \par, \page und \pard: Absatz abschließen bzw. das Format leeren; ein Seitenumbruch vor dem Absatz merkt sich der Absatz.
- `_absatz_format(z, ab, w, zahl, an)` — Ausrichtung, Abstände, Tabellenzeile, Seitenumbruch, Gliederungsebene und Absatzformatvorlage. → False, wenn ``w`` keiner davon ist.
- `_absatz_wort(z, g, w, zahl, an)`
- `_zeichen_wort(z, g, w, zahl, an)`
- `_dokument_wort(z, g, w, zahl, an)`

### `filter/rtf/zerleger.py`

RTF-Zerleger: zerlegt den Bytestrom in Tokens und führt Gruppenstapel, Textzeichen und Tabellenzeilen nach.

- `_ersatzpaar(g, wert)` — Hälften eines UTF-16-Ersatzpaars (\u-Paar für Zeichen außerhalb der BMP) zusammensetzen.
- `_unicode_zeichen(g, zahl)`
- **class `Zerleger`**
  - `__init__(daten, modell)`
  - `run()`
  - `_token(wort, zahl, hexwert, symbol, klammer, text)` — Ein Token verarbeiten; wahr, wenn die äußerste Gruppe geschlossen wurde (Ende des Dokuments).
  - `_gruppe_auf()`
  - `_gruppe_zu()`
  - `_bild_fertig(b)` — Ein ``\pict`` ist zu Ende: Bild im Text, Bild einer Form (Bildrahmen, Füllung) oder — wenn kein Decoder es kennt — unverändert aufbewahrt.
  - `_textzeichen(hexwert, text)`
  - `_codepage_fuer(g)` — Die Codepage für Bytes im Text: die des Zeichensatzes der aktuellen Schrift (``\fcharset``), sonst die des Dokuments.
  - `_symbol(sym)`
  - `_wort(w, z)`
  - `_unicode_wort(g, w, z)`
  - `_tabellen_wort(g, w, z)`

## `filter/txt`

### `filter/txt/__init__.py`


### `filter/txt/txt_modell.py`

Qt-freie Ein- und Ausgabe einfacher Textdateien über das Dokumentmodell (``core.document.Dokument``).

- `textdatei_lesen(path)` — UTF-8 (mit BOM), Windows-1252 oder Latin-1 wie der bisherige Textleser dekodieren.
- `dokument_laden(path)` — Eine Textdatei als ``Dokument`` (ein Abschnitt, ein Absatz je Zeile) laden → (Dokument, Seiteneinrichtung).
- `dokument_als_text(dok, seite)` — Das Dokument als UTF-8-Text (ein Absatz je Zeile) und die Hinweise, was dabei verloren geht.

## `filter/xlsx`

### `filter/xlsx/__init__.py`

Filter XLSX: ein einfaches Tabellenblatt schreiben und lesen (Austausch kleiner Datentabellen mit einem Tabellenprogramm).

- `__getattr__(name)`
- `__dir__()`

### `filter/xlsx/tabellenblatt.py`

Ein einfaches Tabellenblatt als XLSX-Datei schreiben und lesen: Zeilen aus Texten und Zahlen, sonst nichts.

- **class `XlsxFehler`**(Exception) — Die Datei lässt sich nicht als Tabellenblatt lesen oder schreiben – der Text ist für Anwender gedacht.
- `_spaltenname(nummer)` — Spalte 0 → ``A``, 25 → ``Z``, 26 → ``AA``.
- `_zelle_xml(bezug, wert)`
- `tabelle_schreiben(pfad, zeilen, blattname)` — ``zeilen`` als einziges Blatt einer neuen Arbeitsmappe nach ``pfad`` schreiben: Zahlen als Zahlen, alles andere als Text, leere Zellen fehlen.
- `_spaltennummer(name)`
- `_teil(z, name)`
- `_erstes_blatt(z)` — Der Name des ersten Blatts im Archiv, gefunden über Arbeitsmappe und ihre Bezüge.
- `_zeichenketten(z)` — Die gemeinsamen Zeichenketten der Arbeitsmappe (ein Text darf aus mehreren formatierten Stücken bestehen).
- `_zellwert(zelle, zeichenketten)`
- `tabelle_lesen(pfad)` — Das erste Blatt der Arbeitsmappe ``pfad`` als Zeilen: Zahlen als ``float``, Texte als ``str``, leere Zellen als ``None``.

## `framework`

### `framework/__init__.py`

Anwendungskern: Befehle (commands), Pfade — ohne Oberflächenlogik.


## `framework/anbindung`

### `framework/anbindung/__init__.py`

Tür des Pakets ``framework.anbindung``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/festwerte.py`

Unveränderliche Kopien reiner Daten des Kerns: Was das Framework an die Oberfläche weitergibt, ist nie ein Objekt des Kerns.

- **class `FesteListe`**(tuple) — Unveränderliche Kopie einer Liste des Kerns.
- **class `FesteMenge`**(frozenset) — Unveränderliche Kopie einer Menge des Kerns.
- `fest(wert)` — Tiefe, unveränderliche Kopie: Wörterbuch → schreibgeschützte Sicht, Liste → ``FesteListe``, Menge → ``FesteMenge``.

## `framework/anbindung/absatzoptionen`

### `framework/anbindung/absatzoptionen/__init__.py`

Tür des Pakets ``framework.anbindung.absatzoptionen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/absatzoptionen/anbindung.py`

Anbindung an ``core.formatierung.absatz.absatzoptionen``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `vorgabe()`
- `aus_text(text)` — Die Absatzoptionen aus ihrer Textform (leerer Text: keine).
- `als_text(optionen)` — Die Absatzoptionen als Text für das Absatzformat (leer, wenn alle der Vorgabe entsprechen).

## `framework/anbindung/autokorrektur`

### `framework/anbindung/autokorrektur/__init__.py`

Tür des Pakets ``framework.anbindung.autokorrektur``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/autokorrektur/anbindung.py`

Anbindung an ``core.korrektur.rechtschreibung.autokorrektur``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `schalter()`

## `framework/anbindung/bildeffekte_daten`

### `framework/anbindung/bildeffekte_daten/__init__.py`

Tür des Pakets ``framework.anbindung.bildeffekte_daten``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/bildeffekte_daten/anbindung.py`

Anbindung an ``core.objekte.formen.bildeffekte_daten``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `px_pt()`
- `hat_abschluss(fx)`
- `tiefe_richtung(dreh)` — Einheitsvektor, in dem die Tiefe nach hinten läuft: schräg nach rechts unten, bei gedrehtem Objekt (3D-Drehung X/Y) entsprechend verschoben.
- `dreht(dreh)` — Dreht die 3D-Drehung das Bild tatsächlich (ein Winkel ungleich 0)?

## `framework/anbindung/bildformat`

### `framework/anbindung/bildformat/__init__.py`

Tür des Pakets ``framework.anbindung.bildformat``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/bildformat/anbindung.py`

Anbindung an ``core.objekte.bilder.modell.bildformat``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `formate()`
- `max_entpackt_bytes()`
- `entpacken(blob, grenze)` — gzip-gepackte Bilddaten (SVGZ, EMZ, WMZ) entpacken, höchstens ``grenze`` Bytes; andere Daten bleiben unverändert.
- `format_erkennen(blob)` — Das Bildformat am Dateikopf (nicht an der Endung); None, wenn es keines der bekannten ist.
- `svg_masse(daten)` — Breite und Höhe eines SVG-Bildes (liest der Kern aus den Daten).

## `framework/anbindung/diagramm_format_daten`

### `framework/anbindung/diagramm_format_daten/__init__.py`

Tür des Pakets ``framework.anbindung.diagramm_format_daten``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/diagramm_format_daten/anbindung.py`

Anbindung an ``core.diagramme.formatierung.diagramm_format_daten``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `fx_nur_hinter()`
- `fx_schluessel()`
- `px_pt()`
- `effekt_von(t)`
- `feld_von(t, teil)` — Das Textfeld eines Teils mit Vorgaben; ``teil="titel"`` belegt die Ränder vor (``RAENDER_TITEL``), alle anderen Teile bleiben bei 0.
- `fuell_dict(f)` — Die Füllung als Wörterbuch (dasselbe Wörterbuch, wenn schon eines übergeben ist); None bei Automatisch und bei „Keine Füllung“.
- `linie_keine(linie)`

## `framework/anbindung/diagramm_stile_modell`

### `framework/anbindung/diagramm_stile_modell/__init__.py`

Tür des Pakets ``framework.anbindung.diagramm_stile_modell``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/diagramm_stile_modell/anbindung.py`

Anbindung an ``core.diagramme.formatierung.diagramm_stile_modell``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `stile()`
- `stil_extra()`
- `stile_liste()` — Alle Formatvorlagen (Diagrammstile) für die Galerie: {nr, name, grund, schrift, raster, **Zusätze}.

## `framework/anbindung/diagramm_zusatz`

### `framework/anbindung/diagramm_zusatz/__init__.py`

Tür des Pakets ``framework.anbindung.diagramm_zusatz``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/diagramm_zusatz/anbindung.py`

Anbindung an ``core.diagramme.daten.diagramm_zusatz``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `elemente()`
- `element_namen()`
- `legenden_lagen()`
- `standard_elemente()`
- `element_menue()` — Das Menü „Diagrammelement hinzufügen“: je Element (Schlüssel, Name, ((Schlüssel der Wahl, Name), …)).
- `element_schalter()` — Elemente, deren Untermenü aus einzelnen Schaltern besteht.
- `element_stand(d, element)` — Was für ``element`` gilt: bei Schalter-Elementen {Schlüssel: an}, sonst der Schlüssel der geltenden Wahl.
- `element_waehlen(d, element, wahl)` — Die Daten des Diagramms, die eine Wahl im Menü ändert.
- `elemente_aufgeloest(el, waagrecht)` — Die Varianten der Elemente mit ihren Vorgaben: jede Achse, jeder Achsentitel und jedes Gitter einzeln, dazu Arten und Lagen.
- `elemente_wirksam(d)` — Alle neun Elemente mit ihrem Wert: Wahrheitswerte, bei ``legende`` die Lage (``oben`` … ``rechts``) oder ``aus``.

## `framework/anbindung/diagrammtypen`

### `framework/anbindung/diagrammtypen/__init__.py`

Tür des Pakets ``framework.anbindung.diagrammtypen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/diagrammtypen/anbindung.py`

Anbindung an ``core.layout.drucklayout.ausgabe.diagramm.diagrammtypen``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `alt()`
- `beispiel_kategorien()`
- `beispiel_reihen()`
- `farben()`
- `kombi_typen()`
- `namen()`
- `typen()`
- `vorlagen()`
- `art(daten)` — Der Untertyp des Diagramms (feste Vorlagen und alte Namen aufgelöst).
- `beispiel(untertyp)` — Beispieldaten für die Vorschau nach Art des Untertyps: (Titel, Rubriken, Reihen).
- `hat_linien(u)` — Arten mit Linienreihen (Pfeile, Linienformat).
- `ist_kreis(u)` — Alle Kreisarten (Kreis, 3D-Kreis, Kreis/Balken von Kreis, Ring).
- `kombi_vorgabe(untertyp, anzahl)` — Belegung der Kombinationstabelle für eine fertige Kombination (die letzte Reihe ist Linie bzw. Säule).

## `framework/anbindung/dokument`

### `framework/anbindung/dokument/__init__.py`

Tür des Pakets ``framework.anbindung.dokument``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/dokument/anbindung.py`

Anbindung an ``core.dokument.dokument``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `aufzaehlungen()`
- `listen_ebenen()`

## `framework/anbindung/einfuegen_hilfen`

### `framework/anbindung/einfuegen_hilfen/__init__.py`

Tür des Pakets ``framework.anbindung.einfuegen_hilfen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/einfuegen_hilfen/anbindung.py`

Anbindung an ``core.bearbeitung.einfuegen_hilfen``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `wordart_vorlagen()`

## `framework/anbindung/felder_text_kern`

### `framework/anbindung/felder_text_kern/__init__.py`

Tür des Pakets ``framework.anbindung.felder_text_kern``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/felder_text_kern/anbindung.py`

Anbindung an ``core.dokument.felder_text_kern``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `ohne_schalter(anweisung)`

## `framework/anbindung/formatwerte`

### `framework/anbindung/formatwerte/__init__.py`

Tür des Pakets ``framework.anbindung.formatwerte``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/formatwerte/anbindung.py`

Anbindung an ``core.layout.drucklayout.formatwerte``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `standard_familie()`
- `abstaende(a)`
- `einzuege(a)` — (links, rechts, erste Zeile zusätzlich).
- `richtung(a)` — „rtl“ oder „ltr“, wenn der Absatz die Schreibrichtung festlegt; sonst ``None`` (das erste starke Zeichen entscheidet).
- `tabfuellung(a)` — Position (Bildpunkte) → Füllzeichen der Tabstopps („Position:Schlüssel;…“).
- `zeilenabstand(a)`
- `schrift(z)` — Die Schrift eines Textstücks aus dem wirksamen Zeichenformat: (Familie, Größe in pt, Gewicht, kursiv).
- `tabstopps(a)` — ((Position, Art, Trennzeichen), …) der Tabstopps des Absatzformats, aufsteigend.

## `framework/anbindung/formen_daten`

### `framework/anbindung/formen_daten/__init__.py`

Tür des Pakets ``framework.anbindung.formen_daten``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/formen_daten/anbindung.py`

Anbindung an ``core.objekte.formen.formen_daten``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `gruppen_abstand()`
- `standard()`
- `vorlagen()`
- `form_daten(o, breite, hoehe)`
- `fo_schluessel()` — Felder der Formbefehle → Schlüssel der Angabe des Objekts.
- `muster_an(schluessel, x, y)` — Ist das Bildelement (x, y) der 8 × 8-Kachel des Musters in der Musterfarbe?
- `form_daten_setzen(k, v)` — Bei einer Form: welcher Schlüssel der Formdaten mit welchem Wert zu setzen ist (Farben der Form selbst, kein Kasten ums Bild).
- `kette_glieder(k, a, nach_id)` — Alle Felder einer Kette verknüpfter Textfelder ab ``(k, a)`` in Reihenfolge (dieselben Einträge, keine Kopien).
- `verknuepfbar(felder, von_key, nach_key)` — (Daten von ``von``, Daten von ``nach``) als Kopien mit Kennung, wenn die Verknüpfung erlaubt ist; sonst None.

## `framework/anbindung/formen_stile_daten`

### `framework/anbindung/formen_stile_daten/__init__.py`

Tür des Pakets ``framework.anbindung.formen_stile_daten``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/formen_stile_daten/anbindung.py`

Anbindung an ``core.objekte.formen.formen_stile_daten``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `spalten()`
- `zeilen()`

## `framework/anbindung/frei_objekt_text_daten`

### `framework/anbindung/frei_objekt_text_daten/__init__.py`

Tür des Pakets ``framework.anbindung.frei_objekt_text_daten``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/frei_objekt_text_daten/anbindung.py`

Anbindung an ``core.objekte.textfelder.modell.frei_objekt_text_daten``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `arten()`
- `form_standard()`
- `standard_mass()`
- `textfeld_fuell()`
- `textfeld_rand()`
- `text_arten()`
- `laeufe_ab(laeufe, von, bis)` — Der Ausschnitt ``[von, bis)`` des Gesamttextes mit seinen Formaten.
- `laeufe_zusammen(laeufe)` — Benachbarte Läufe mit gleichem Format zu einem verbinden (leere fallen weg).
- `ss()` — Faktor, in dem Objekte gezeichnet werden (doppelte Auflösung: scharf auch bei Zoom).
- `gedreht(richtung)` — Läuft der Text nicht waagerecht?

## `framework/anbindung/freie_bilder_daten`

### `framework/anbindung/freie_bilder_daten/__init__.py`

Tür des Pakets ``framework.anbindung.freie_bilder_daten``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/freie_bilder_daten/anbindung.py`

Anbindung an ``core.objekte.formen.freie_bilder_daten``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `max_bildpunkte()`
- `schema()`
- `text_gerade(dreh, fx)` — „Text nicht drehen“: Form und Füllung gedreht, der Text bleibt aufrecht.
- `rechteck(anker, b, h, blatt_b, blatt_h, ml, mt, inhalt_b, inhalt_h, absatz_y, spalte_x, seite)` — Das Rechteck eines Objekts auf dem Blatt als ``(x, y, Breite, Höhe)``; ``anker``: (Bezug waagerecht, x, Ausrichtung, Bezug senkrecht, y, Ausrichtung).

## `framework/anbindung/fund`

### `framework/anbindung/fund/__init__.py`

Tür des Pakets ``framework.anbindung.fund``: öffentliche Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/fund/anbindung.py`

Funde der Schreibhilfe für die Oberfläche: ein eigener, unveränderlicher Fund-Typ des Frameworks (Spiegel des Fundes im Kern) und die Funktionen

- **class `Verdraengter`** — Ein Fund einer anderen Quelle, der von einem besseren überlagert wurde (nur zur Nachvollziehbarkeit).
- **class `Fund`**
  - `laenge()`
  - `zeige_alt()`
  - `zeige_neu()`
  - `hat_vorschlag()`
  - `ersetzt(**felder)` — Eine Kopie mit geänderten Feldern (der Fund selbst ist unveränderlich).
  - `verschoben(delta)`
  - `stellenschluessel()` — Sortierung nach Stelle: früher zuerst, bei gleichem Anfang der längere.
- `_aus_kern(f)`
- `_in_kern(f)` — Ein ``Fund`` als Fund des Kerns; alles andere (Wörterbücher von außen) bleibt, wie es ist.
- `_hinaus(funde)`
- `_hinein(funde)`
- `finde_probleme(text, gelernt, schalter)` — Alle Stellen des Textes, die auffällig sind (eigene Regeln der Rechtschreib- und Stilprüfung).
- `verschieben(funde, pos, entfernt, hinzu)` — Die Funde nach einer Textänderung an ``pos`` (so viele Zeichen entfernt und hinzugefügt) an ihre neuen Stellen schieben.
- `einsetzen(alt, von, bis, neue_relativ)` — Die Funde des neu geprüften Bereichs ``von``–``bis`` an die Stelle der alten Funde dieses Bereichs setzen.
- `markieren(funde, quelle, text_laenge)` — Funde gegen den Datenvertrag prüfen (ungültige fallen weg; Wörterbücher von außen werden umgewandelt), dann Quelle und Standard-Konfidenz eintragen.
- `loesen(funde)` — Überlappende Funde verschiedener Quellen auflösen: der bessere bleibt, die anderen stehen in ``verdraengt``.
- `abstimmen(funde, geprueft, in_ruhe, selbst, gegenprobe)` — Konsens zwischen den Quellen nach ``loesen``.
- `uebernimm_schreibweise(original, verbesserung)` — Die Verbesserung in der Schreibweise (groß/klein) des Originals.
- `wort_muster()` — Das Muster (regulärer Ausdruck), nach dem die Prüfung Wörter im Text findet.
- `wort_bekannt(wort)` — Steht das Wort (klein geschrieben) in der Wörterliste?
- `autokorrigiere(text, schalter)` — Die Autokorrektur auf den Text vor der Schreibmarke anwenden; ``schalter``: Name der Regelgruppe → an?
- `thema_aufnehmen(woerter)` — Themenwörter sind richtig geschrieben und bekommen keine Wellenlinie.

## `framework/anbindung/geometrie`

### `framework/anbindung/geometrie/__init__.py`

Tür des Pakets ``framework.anbindung.geometrie``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/geometrie/anbindung.py`

Anbindung an ``core.layout.drucklayout.geometrie``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `blatt_abstand_px()`

## `framework/anbindung/grundformen`

### `framework/anbindung/grundformen/__init__.py`

Tür des Pakets ``framework.anbindung.grundformen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/grundformen/anbindung.py`

Anbindung an ``core.geometrie.grundformen``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `formen()`

## `framework/anbindung/inkrement`

### `framework/anbindung/inkrement/__init__.py`

Tür des Pakets ``framework.anbindung.inkrement``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/inkrement/anbindung.py`

Anbindung an ``core.korrektur.inkrement``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `lohnt(laenge, von, bis)`
- `pruefbereich(text, a, b, absaetze)` — Den geänderten Bereich auf ganze Absätze samt Sicherheitsbereich erweitern.
- `schmutz_abbilden(bereich, pos, entfernt, hinzu)` — Den bisher ungeprüften Bereich in die neuen Positionen umrechnen und um die neue Änderung erweitern.

## `framework/anbindung/ki_markdown`

### `framework/anbindung/ki_markdown/__init__.py`

Tür des Pakets ``framework.anbindung.ki_markdown``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/ki_markdown/anbindung.py`

Anbindung an ``core.text.ki_markdown``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `hat_struktur(text)` — Wahr, wenn der Text Überschriften, Listen, Tabellen oder Hervorhebungen enthält. Sonst bleibt er einfacher Text (auch ohne Markdown-Deutung).
- `markdown_bloecke(text)` — Einfaches Markdown (Überschriften, Aufzählungen, Nummerierungen, Fett, Kursiv, Code) als Absatzliste:
- `normalisieren(text)` — Einheitliche Vorbereitung: einzelne Zeilenumbrüche werden harte Umbrüche (außer vor Listen, Tabellen, Überschriften, Codeblöcken);

## `framework/anbindung/linie_daten`

### `framework/anbindung/linie_daten/__init__.py`

Tür des Pakets ``framework.anbindung.linie_daten``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/linie_daten/anbindung.py`

Anbindung an ``core.objekte.formen.linie_daten``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `alle_seiten()`
- `linienbreiten()`
- `objekt_striche()`

## `framework/anbindung/linien`

### `framework/anbindung/linien/__init__.py`

Tür des Pakets ``framework.anbindung.linien``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/linien/anbindung.py`

Anbindung an ``core.layout.drucklayout.ausgabe.objekte.linien``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `stile()`

## `framework/anbindung/listen`

### `framework/anbindung/listen/__init__.py`

Tür des Pakets ``framework.anbindung.listen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/listen/anbindung.py`

Anbindung an ``core.listen.aufzaehlungen.listen``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `nummerierungen()`
- `stile()`
- `liste(stil, praefix, suffix, start, zeichen, pos)` — ``pos``: eigene Position der Nummer (``ausr``, ``ausr_art``, ``tab``, ``einzug`` in mm) — dann zeichnet Lunivo die Nummer selbst.
- `marke(spec)` — Zeichenfolge für ``liste_zeichner`` (Vorschaubild) dieser Liste.
- `zeichen_filtern(w)` — Aus den Werten eines Schriftart-Fensters nur das, was für Nummern gilt und gesetzt ist.

## `framework/anbindung/listen_listen`

### `framework/anbindung/listen_listen/__init__.py`

Tür des Pakets ``framework.anbindung.listen_listen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/listen_listen/anbindung.py`

Anbindung an ``core.listen.listen``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `platzhalter()`
- `zeichen_der_aufzaehlung()`

## `framework/anbindung/mehrstufig`

### `framework/anbindung/mehrstufig/__init__.py`

Tür des Pakets ``framework.anbindung.mehrstufig``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/mehrstufig/anbindung.py`

Anbindung an ``core.listen.mehrstufig.mehrstufig``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `ebenen()`
- `glyphen()`
- `platzhalter()`
- `vorlagen()`
- `aufzaehlung(zeichen)` — Aufzählung mit einem Zeichen (◆ ✤ ➤ ✓ ✧ …), das Lunivo selbst zeichnet; Ebenen wie bei einer Gliederung eingerückt.
- `ebene_aus(x)` — Eine Ebene aus einem Wörterbuch (JSON, Dialog) mit allen bekannten Feldern neu aufbauen.
- `ist_aufzaehlung(defn)` — Gliederung ohne einen einzigen Platzhalter für Nummern: eine Aufzählung mit eigenem Zeichen.
- `liste_als_text(spec)` — Eine Liste (einfach oder mehrstufig) als Text für eine Formatvorlage; ein leerer Text heißt: keine Liste.
- `liste_aus_text(text)` — Die Liste (einfach oder mehrstufig) aus dem Text einer Formatvorlage.
- `nummer_der_ebene(defn, zaehler, ebene_nr)` — Die Nummer als Text für einen Absatz der Ebene ``ebene_nr`` (1…9) bei diesen Zählerständen.
- `zaehlen(zaehler, defn, ebene_nr)` — Zählerstand nach einem Absatz der Ebene ``ebene_nr``: diese Ebene weiter, tiefere neu. → der neue Stand.

## `framework/anbindung/objekte`

### `framework/anbindung/objekte/__init__.py`

Tür des Pakets ``framework.anbindung.objekte``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/objekte/anbindung.py`

Anbindung an ``core.layout.drucklayout.ausgabe.objekte.objekte``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `dunkler(farbe, faktor)` — Abdunkeln wie ``QColor.darker``: der Hellwert (V) wird mit 100 / ``faktor`` multipliziert.
- `heller(farbe, faktor)` — Aufhellen wie ``QColor.lighter``: der Hellwert (V) wird mit ``faktor`` / 100 multipliziert; was über 255 hinausgeht, nimmt die Sättigung weg.

## `framework/anbindung/pruefung`

### `framework/anbindung/pruefung/__init__.py`

Tür des Pakets ``framework.anbindung.pruefung``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/pruefung/anbindung.py`

Anbindung an ``core.korrektur.rechtschreibung.pruefung``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `pruefer_namen()`

## `framework/anbindung/schriften`

### `framework/anbindung/schriften/__init__.py`

Tür des Pakets ``framework.anbindung.schriften``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/schriften/anbindung.py`

Anbindung an die Schriftdatenbank des Kerns (``core.formatierung.schrift``): welche Schriftfamilien es gibt.

- `familien()` — Die Namen aller Schriftfamilien, die der Kern setzen kann.
- `hat_familie(familie)`

## `framework/anbindung/seite`

### `framework/anbindung/seite/__init__.py`

Tür des Pakets ``framework.anbindung.seite``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/seite/anbindung.py`

Anbindung an ``core.dokument.abschnitte.seite``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `paper_mm()`
- **class `Seitenmasse`** — Blattgröße und Ränder einer Seiteneinrichtung in mm.
- `standardmasse()` — Blattgröße und Ränder der Seiteneinrichtung eines neuen Dokuments.
- `papier_name(width_mm, height_mm)` — Der Name des Papierformats mit diesen Maßen (hoch oder quer) oder „Benutzerdefiniert“.
- `inhalt_px(width_mm, height_mm, margin_top_mm, margin_bottom_mm, margin_left_mm, margin_right_mm)` — (Breite, Höhe) der Textfläche einer Seite in Bildpunkten; die Höhe im Raster des Seitenumbruchs.

## `framework/anbindung/seitenrahmen`

### `framework/anbindung/seitenrahmen/__init__.py`

Tür des Pakets ``framework.anbindung.seitenrahmen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/seitenrahmen/anbindung.py`

Anbindung an ``core.layout.drucklayout.ausgabe.seite.seitenrahmen``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `abstaende_pt(b)` — (oben, unten, links, rechts) in pt.

## `framework/anbindung/seitenzahl`

### `framework/anbindung/seitenzahl/__init__.py`

Tür des Pakets ``framework.anbindung.seitenzahl``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/seitenzahl/anbindung.py`

Anbindung an ``core.dokument.kopf_fusszeilen.seitenzahl``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `muster()`
- `positionen()`
- `trenner()`
- `vorgaben()`

## `framework/anbindung/statistik`

### `framework/anbindung/statistik/__init__.py`

Tür des Pakets ``framework.anbindung.statistik``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/statistik/anbindung.py`

Anbindung an ``core.text.statistik``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `zaehlen(texte, seiten)` — ``texte``: ein Eintrag je Absatz (auch Noten und Textfelder, wenn sie mitzählen sollen).

## `framework/anbindung/suche`

### `framework/anbindung/suche/__init__.py`

Tür des Pakets ``framework.anbindung.suche``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/suche/anbindung.py`

Anbindung an ``core.suche.textsuche.suche``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `spezial()`
- `spezial_ersetzen()`

## `framework/anbindung/tabelle_text`

### `framework/anbindung/tabelle_text/__init__.py`

Tür des Pakets ``framework.anbindung.tabelle_text``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/tabelle_text/anbindung.py`

Anbindung an ``core.tabellen.modell.tabelle_text``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `trenner()`
- `zellen(texte, trenner)` — Absätze in Zeilen und Zellen teilen. Bei „Absatzmarken“ wird jeder Absatz eine Zeile mit einer Zelle.

## `framework/anbindung/tabelleneigenschaften`

### `framework/anbindung/tabelleneigenschaften/__init__.py`

Tür des Pakets ``framework.anbindung.tabelleneigenschaften``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/tabelleneigenschaften/anbindung.py`

Anbindung an ``core.tabellen.modell.tabelleneigenschaften``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `vorgabe()`

## `framework/anbindung/tabellenstil`

### `framework/anbindung/tabellenstil/__init__.py`

Tür des Pakets ``framework.anbindung.tabellenstil``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/tabellenstil/anbindung.py`

Anbindung an ``core.tabellen.formatierung.tabellenstil``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `vorlagen()`
- `zeilengrund(r, kopf, kopf_fill, streifen_fill)` — Hintergrundfarbe der Zeile ``r``: Kopfzeile, jede zweite Zeile darunter als Streifen, sonst keine (leer).

## `framework/anbindung/tabfuell`

### `framework/anbindung/tabfuell/__init__.py`

Tür des Pakets ``framework.anbindung.tabfuell``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/tabfuell/anbindung.py`

Anbindung an ``core.formatierung.absatz.tabfuell``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `fuell()`

## `framework/anbindung/texteffekte`

### `framework/anbindung/texteffekte/__init__.py`

Tür des Pakets ``framework.anbindung.texteffekte``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/texteffekte/anbindung.py`

Anbindung an ``core.layout.drucklayout.ausgabe.text.texteffekte``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `pfad_verformen(ops, fx)` — Die Glyphenpfade nach ``warp`` (Transformieren) und ``text_3d`` (3D-Drehung um X, Y, Z mit Perspektive); ohne beides unverändert.

## `framework/anbindung/textfx_daten`

### `framework/anbindung/textfx_daten/__init__.py`

Tür des Pakets ``framework.anbindung.textfx_daten``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/textfx_daten/anbindung.py`

Anbindung an ``core.objekte.wordart.textfx_daten``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `warp_formen()`
- `bahnen()` — Bahnen der Mehrfachlinien: (Abstand von der Mitte, Dicke) in Linienbreiten.
- `tiefe_faktor(mat, licht, t)` — Helligkeitsfaktor einer Tiefenschicht ``t`` (0..1) nach Material und Beleuchtung.

## `framework/anbindung/verzeichnis`

### `framework/anbindung/verzeichnis/__init__.py`

Tür des Pakets ``framework.anbindung.verzeichnis``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/verzeichnis/anbindung.py`

Anbindung an ``core.verzeichnisse.inhaltsverzeichnis.verzeichnis``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `toc_vorgabe()`

## `framework/anbindung/vorhersage`

### `framework/anbindung/vorhersage/__init__.py`

Tür des Pakets ``framework.anbindung.vorhersage``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/vorhersage/anbindung.py`

Anbindung an ``core.korrektur.woerterbuecher.vorhersage``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `empfaenger()`
- `faengt_an_mit(anfang, hoechstens, gelernt, thema)`
- `thema_woerter(name)`

## `framework/anbindung/vorlagen`

### `framework/anbindung/vorlagen/__init__.py`

Tür des Pakets ``framework.anbindung.vorlagen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/vorlagen/anbindung.py`

Anbindung an ``core.dokument.vorlagen``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `muster()`
- `rubriken(ordner)` — Der Vorlagenordner nach Rubriken: jeder Unterordner ist eine Rubrik (Name → Dateien); lose Dateien liegen im Ordner selbst.

## `framework/anbindung/wordartobjekt`

### `framework/anbindung/wordartobjekt/__init__.py`

Tür des Pakets ``framework.anbindung.wordartobjekt``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/wordartobjekt/anbindung.py`

Anbindung an ``core.layout.drucklayout.ausgabe.text.wordartobjekt``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `zeichen_schluessel()`
- `anzeige_laeufe(d)` — Die Läufe, die das Objekt zeigt: ``[{"t": Text, <Zeichenschlüssel>…}]`` (Schlüssel, die fehlen, gelten für das ganze Objekt).
- `laeufe_text(laeufe)`
- `zeilen_laeufe(laeufe)` — Läufe in Zeilen (Absätze) teilen.

## `framework/anbindung/zahlformat`

### `framework/anbindung/zahlformat/__init__.py`

Tür des Pakets ``framework.anbindung.zahlformat``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/zahlformat/anbindung.py`

Anbindung an ``core.text.zahlformat``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `typen()`
- `zahl_text(n, typ)` — Die Zahl im gewählten Typ; liegt sie außerhalb der Grenzen, ``ValueError``.

## `framework/anbindung/zeichenzusatz`

### `framework/anbindung/zeichenzusatz/__init__.py`

Tür des Pakets ``framework.anbindung.zeichenzusatz``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/zeichenzusatz/anbindung.py`

Anbindung an ``core.formatierung.schrift.zeichenzusatz``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `ausrichtungen()`
- `formen()`
- `vorlagen()`
- `ruby_text(ruby, ausrichtung, abstand, groesse)`
- `umschlossen_text(form, vorlage)`

## `framework/anbindung/zusatz`

### `framework/anbindung/zusatz/__init__.py`

Tür des Pakets ``framework.anbindung.zusatz``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/anbindung/zusatz/anbindung.py`

Anbindung an ``core.dokument.zusatz``: reine Daten und Rechenfunktionen des Kerns, Ergebnisse als feste Kopie.

- `ki_autor()`
- `kommentar_farbe(geloest)`
- `roemisch(n)`

## `framework/befehle`

### `framework/befehle/__init__.py`

Tür des Pakets ``framework.befehle``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/befehle/aenderung.py`

Änderungsrahmen: Jede Dokumentänderung, die das Framework ausführt, läuft hier durch.

- `ausfuehren(kennung, arbeit)` — Führt ``arbeit(sitzung)`` für das Dokument ``kennung`` aus. → Ergebnis der Arbeit; ``None``, wenn das Dokument fehlt, schreibgeschützt ist
- `lesen(kennung, abfrage)` — ``abfrage(sitzung)`` ohne Änderung des Dokuments; ``None``, wenn es das Dokument nicht gibt.
- `bewegen(kennung, arbeit)` — ``arbeit(sitzung)`` setzt nur die Auswahl (Sprung); danach ``auswahl_geaendert`` melden. Auch bei Schreibschutz erlaubt.
- `im_kontext_lesen(kennung, abfrage)` — ``abfrage(kontext)`` mit dem Kontext des Dokuments (Layout mit den Optionen der Ansicht); ``None``, wenn es das Dokument nicht gibt.
- `im_kontext_bewegen(kennung, arbeit)` — ``arbeit(kontext)`` setzt nur die Auswahl; hat sie das getan, ``auswahl_geaendert`` melden. Auch bei Schreibschutz erlaubt.

### `framework/befehle/befehlssteuerung.py`

Verteiler: ordnet den Namen eines Befehls seiner Ausführung zu. Jede Funktion (``framework/funktionen/<name>/befehle.py``) meldet ihre Befehle an.

- **class `Verteiler`**
  - `__init__()`
  - `anmelden(name, ausfuehrung)`
  - `ausfuehren(befehl)`

## `framework/befehle/ansicht`

### `framework/befehle/ansicht/__init__.py`

Tür des Pakets ``framework.befehle.ansicht``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/befehle/ansicht/ausgabe.py`

Ausgabe eines Dokuments für Druck, Druckvorschau und Bildexport: einmal gesetzt, jede Seite lässt sich in beliebiger Auflösung rastern oder

- **class `_Ausgabe`**
  - `__init__(dokument, versteckt, blasen)`
  - `_blasen_sammeln(k)` — Seite (0-basiert) → [(Blase, y der Textstelle auf dem Blatt)] der Kommentare und Änderungen, die als Sprechblasen neben der Seite stehen.
- `_anlegen(dokument, versteckt, blasen)`
- `ausgabe_oeffnen(kennung, nur_formular, versteckt, blasen)` — Das Dokument ``kennung`` für die Ausgabe setzen; → Nummer der Ausgabe. ``nur_formular``: in einer Kopie bleibt nur der Inhalt der Felder sichtbar;
- `ausgabe_aus_geruest(zeilen, benutzer, heute)` — Die Ausgabe eines neuen Dokuments mit dem Gerüst einer Dokumentvorlage (für das Vorschaubild der Vorlage); → Nummer der Ausgabe.
- `ausgabe_aus_datei(pfad)` — Die Ausgabe einer Datei (für das Vorschaubild einer Vorlage); → Nummer der Ausgabe. Eine Datei, die sich nicht lesen lässt, löst den Fehler des Ladens aus.
- `ausgabe_schliessen(nummer)`
- `ausgabe_anzahl(nummer)`
- `ausgabe_seite_mm(nummer, index)` — Breite und Höhe der Seite ``index`` (ab 0) in Millimetern.
- `ausgabe_blasen(nummer, index)` — (Blase, y der Textstelle auf dem Blatt) der Sprechblasen neben der Seite ``index``.
- `ausgabe_seitenbild(nummer, index, faktor, wasserzeichen, wasserzeichen_farbe)` — Die Seite ``index`` in der Auflösung ``faktor``; ``wasserzeichen``: Text, der schräg und blass über der Seite steht (Bildexport).
- `ausgabe_als_pdf(nummer, ziel, seiten)` — Die Seiten ``seiten`` (ab 1, in dieser Reihenfolge) als Vektor-PDF nach ``ziel`` schreiben; → Zahl der geschriebenen Seiten.

### `framework/befehle/ansicht/befehle.py`

Befehle der Funktion „Ansicht“, die den Editor betreffen: Zoom, ausgeblendeter Text, Marken und Gliederung. Der Editor kommt über den ``EditorPort``

- **class `AnsichtBefehle`**
  - `__init__(editor, melder)`
  - `zoom()`
  - `zoom_um(faktor)`
  - `zoom_setzen(wert)`
  - `ausblenden_umschalten()` — Markierten Text als „ausgeblendet“ formatieren (Strg+Umschalt+H).
  - `ausgeblendet()`
  - `marken_an()`
  - `gliederung_an()`
  - `gliederung_umschalten()`

### `framework/befehle/ansicht/einstellungen.py`

Einstellungen der Funktion „Ansicht“: Schlüssel, Vorgaben, Lesen und Ändern (Lineal, versteckter Text, Oberflächenart, Thema).

- `augenschutz_an(e)` — Augenschutzmodus: das Blatt wird in sanftem Grün angezeigt (reine Anzeige, das Dokument bleibt unverändert).
- `augenschutz_umschalten(e)`
- `lineal_zeigen(e)`
- `lineal_umschalten(e)`
- `lineal_hoch_zeigen(e)`
- `lineal_hoch_umschalten(e)`
- `verstecktes_zeigen(e)`
- `verstecktes_umschalten(e)`
- `symbolleisten_statt_register(e)`
- `oberflaeche_umschalten(e)`
- `oberflaeche_zuruecksetzen(e)` — Register, Schnellzugriff, ausgetauschte Symbole und Oberflächenart auf die Vorgabe zurücksetzen.
- `thema(e)`
- `weich(e)`

### `framework/befehle/ansicht/layout.py`

Das gesetzte Dokument der Ansicht: Das Framework rechnet und hält das Layout je Dokument; die Oberfläche fragt nur nach Seiten, Plätzen,

- **class `Blattangabe`** — Maße des Blattes einer Seite (aus der Seiteneinrichtung des Abschnitts).
- **class `Platzangabe`** — Ein Stück Seite: Absatzzeile, Tabellenzelle, Rahmen, freies Objekt, Note oder der Trennstrich über den Noten.
- **class `Seitenangabe`**
- **class `_Layout`** — Layoutrechner, Optionen und Ergebnis eines Dokuments; ``stand`` zählt die Berechnungen.
  - `__init__()`
- `_layout(kennung)`
- `_sitzung(kennung)`
- `_ergebnis(kennung)`
- `_kasten(r)`
- `_position(stelle)`
- `berechnen(kennung)` — Das Layout zum jetzigen Stand des Dokuments (nur nach ``verwerfen`` neu gerechnet); → Nummer des Standes.
- `verwerfen(kennung)` — Das Dokument oder eine Option hat sich geändert: beim nächsten Zugriff wird neu gesetzt.
- `option_setzen(kennung, name, wert)` — Eine Option des Layouts der Ansicht (``buchstaben``, ``wort``, ``zeilenluft``, ``versteckt``, ``web``, ``gliederung`` …); → ob sie sich geändert hat.
- `silben_setzen(kennung, einstellung)` — Lesehilfe „Silbenfarben“ für das Layout der Ansicht (reine Anzeige, das Dokument bleibt unverändert); → ob sich die Option geändert hat.
- `seitenzahl(kennung)`
- `blattmasse(kennung)` — Je Seite (Breite und Höhe in Bildpunkten im Weblayout, sonst 0; Blattbreite und -höhe in mm oder ``None``; y der Blattoberkante im Blattraum).
- `seite(kennung, index)` — Die Seite ``index`` mit ihren Plätzen.
- `objekte(kennung)` — Id eines freien Objekts → (Seitenindex, Rechteck).
- `cursor(kennung, stelle)` — (Seite, Punkt) der oberen linken Ecke der Zeile, in der die Schreibmarke vor der Stelle steht.
- `cursor_rechteck(kennung, stelle)` — (Seitenindex, Rechteck der Schreibmarke) an der Stelle oder ``None``, wenn der Absatz nicht gesetzt ist.
- `treffer(kennung, seite_nr, x, y)` — Die Textstelle für einen Punkt auf der Seite (die nächste Textzeile); ``None``, wenn die Seite keinen Text hat.
- `objekt_bei(kennung, seite_nr, x, y)` — Id des obersten freien Objekts an dem Punkt der Seite, sonst ``None``.
- `seite_von(kennung, absatz_id)` — Der Index der Seite, auf der der Absatz beginnt.
- `reihenfolge(kennung)` — Ids der gesetzten Absätze in Lesereihenfolge.
- `bewegen(kennung, stelle, art, x)` — Die Stelle nach der Bewegung ``art`` und der gemerkte x-Wert (Spalte bei „hoch“/„runter“).
- `wort_bei(kennung, stelle)` — Anfang und Ende des Wortes an der Stelle (für den Doppelklick).

### `framework/befehle/ansicht/lesehilfe.py`

Lesehilfe: farbige Silben. Liest und ändert den Schalter in den Einstellungen; die Farben selbst berechnet der Programmkern.

- `silben_an(e)`
- `silben_umschalten(e)` — Schaltet die Silbenfarben um und gibt den neuen Zustand zurück.

### `framework/befehle/ansicht/seitenbilder.py`

Die Bilder der Ansicht: Blatt, durchsichtige Ebene darüber (Auswahl, Markup, Wellenlinien, Suchtreffer, Hilfen) und Schreibmarke.

- **class `Anzeige`** — Was die Ansicht über dem Text zeigt.
- `seitenbild(kennung, index, faktor, papier)` — Das Blatt ``index`` in der Auflösung ``faktor`` (Zoom mal Bildschirmfaktor) auf der Papierfarbe ``papier``.
- `_markup_flaechen(kennung, markup, autor_farben)` — Seitenindex → [(Art, Rechteck, Farbe)] für Kommentare (Hintergrund) und nachverfolgte Änderungen (unterstrichen/durchgestrichen), je Layout einmal.
- `ueberlagerung_setzen(kennung, anzeige, wellen, treffer)` — Vor dem Zeichnen: was über dem Text liegt. ``wellen``: (von, bis, Farbe) der Funde der Schreibhilfe, ``treffer``: (von, bis) der Suchtreffer,
- `_ueberlagerung(kennung, index)`
- `ueberlagerung_stand(kennung, index, faktor)` — (Nummer, leer?) der durchsichtigen Ebene des Blattes ``index``: Die Nummer bleibt gleich, solange sich Inhalt, Maßstab und Layout nicht ändern.
- `ueberlagerungsbild(kennung, index, faktor)` — Die durchsichtige Ebene des Blattes ``index`` in Geräte-Pixeln (``faktor`` = Zoom mal Bildschirmfaktor).
- `cursorbild(kennung, faktor, farbe)` — Die Schreibmarke als kleines Bild: (x, y, Bild) mit der Lage in Geräte-Pixeln des Blattes; ``None`` ohne Schreibmarke.

### `framework/befehle/ansicht/silbenfarben.py`

Silbenfarben (Lesehilfe): Abfragen und Befehle. Die Einstellungen liegen im JSON-Speicher, die Silben und Farben berechnet der Kern.

- `_einstellung(k)`
- `katalog()` — Paletten, Darstellungen, Beispieltext, Wortmuster und Standardwerte.
- `einstellung_lesen(e)` — Die Einstellungen als eine Beschreibung mit allen Feldern (fehlende oder ungültige Werte bekommen den Standard).
- `einstellung_speichern(e, k)`
- `neue_einstellung(**felder)` — Eine Einstellung aus den Standardwerten, mit den angegebenen Feldern überschrieben.
- `farben(k)` — Die Farben der Silben (Palette oder eigene) als Farbtexte.
- `silben(wort, sprache)` — Das Wort in deutsche Sprechsilben (ein Eintrag, wenn es sich nicht teilen lässt).
- `fuer_den_druck(k)` — Die Einstellung für Druck und PDF (immer im ganzen Text) oder ``None``, wenn die Silbenfarben dort nicht erscheinen sollen.

### `framework/befehle/ansicht/sprechblasen.py`

Sprechblasen (Kommentare und Änderungen im Seitenrand): Abfragen. Einstellungen, Blasen, Maße und Stapelung berechnet der Kern; die Oberfläche

- `_einstellung(k)`
- `katalog()` — Auswahlmöglichkeiten, Standardwerte und Maße.
- `konfig_lesen(e)` — Die Einstellungen der Sprechblasen (fehlende oder ungültige Werte bekommen den Standard).
- `breite_mm(konfig)`
- `aktiv(konfig)`
- `blasen_px(schluessel)` — Schriftgröße der Blasen im Editor (Bildpunkte bei 100 % Zoom) zu „klein“, „mittel“, „gross“.
- `karten_pt(schluessel)` — Schriftgröße der Kommentarkarten in Punkt zu „klein“, „mittel“, „gross“.
- `blasen_schrift(px)` — Die Schrift der Blasen: Grundschrift des Dokuments, Größe aus Bildpunkten (96 dpi) in Punkt.
- `_sitzung(kennung)`
- `sammeln(kennung, verwenden)` — Alle Blasen des Dokuments in Textreihenfolge als unveränderliche Beschreibungen.
- `_blasen(dokument, verwenden)` — Wie ``sammeln`` für ein Dokument ohne Kennung (Druckausgabe): gelesen auf einer eigenen Sitzung über dasselbe Dokument.
- `_beschreibungen(gefunden)`
- `messen(blase, breite, schrift)` — Höhe der Blase bei gegebener Breite (Bildpunkte des Zeichengeräts).
- `stapeln(anker_y, hoehen, unten, abstand)` — Obere Kanten der Blasen: so nah wie möglich am Anker, ohne Überlappung.
- `ortszeit(iso)` — Zeitangabe der Blase in der Ortszeit.

### `framework/befehle/ansicht/vorlagen.py`

Vorlagenordner: der Ordner eigener Vorlagen (aus den Einstellungen oder der Vorgabe), bei Bedarf angelegt.

- `vorlagen_ordner_pfad(e)` — Der Vorlagenordner laut Einstellungen (ohne ihn anzulegen).
- `vorlagen_ordner(e)`

### `framework/befehle/ansicht/vorschau.py`

Vorschau im Dokumentfenster: abgeleitete Fassungen eines Dokuments als Nebendokument. Die Oberfläche bekommt nur die Kennung.

- `vorschau_kopie(kennung)` — Eine unabhängige Kopie des Dokuments als Nebendokument; → dessen Kennung.
- `vorschau_brief(kennung, satz)` — Der Serienbrief des Dokuments für einen Datensatz (oder die Sätze eines Blattes) als Nebendokument; → dessen Kennung.
- `vorschau_schliessen(kennung)` — Das Nebendokument einer Vorschau wieder freigeben.

## `framework/befehle/bearbeiten`

### `framework/befehle/bearbeiten/__init__.py`

Tür des Pakets ``framework.befehle.bearbeiten``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/befehle/bearbeiten/abbilder.py`

Abbilder des Dokuments für die Bedienung: unveränderliche Beschreibungen von Absatz, Tabelle, Zelle, Objekt und Liste sowie Abfragen über das

- **class `Absatzabbild`**
  - `text()`
- **class `Zellabbild`**
- **class `Tabellenabbild`**
  - `zeilen()`
  - `spalten()`
  - `anker(zeile, spalte)` — Die Gitterstelle der sichtbaren Zelle, zu der (zeile, spalte) gehört.
  - `zelle(zeile, spalte)` — Die sichtbare Zelle, zu der (zeile, spalte) gehört.
- **class `Objektabbild`** — Ein Objekt des Dokuments: frei positioniert (``frei``) oder im Text. Felder, die es nur bei der einen Art gibt, sind bei der anderen leer.
- **class `Ebenenabbild`**
- **class `Listenabbild`**
- `_sitzung(kennung)`
- `_absatz(a)`
- `_tabelle(t)`
- `_frei(o)`
- `_inline(o)`
- `absatz(kennung, absatz_id)`
- `absatz_an_marke(kennung)`
- `absatzlaengen(kennung)` — (Id, Länge) aller Absätze in Dokumentreihenfolge.
- `letzter_absatz(kennung)` — Die Id des letzten Absatzes des Dokuments.
- `verwendete_vorlagen(kennung)` — Die Namen der Formatvorlagen, die Absätze des Dokuments tragen.
- `sortierbare_absaetze(kennung)` — (Id, Text) der Absätze, die „Sortieren“ umstellt: die der Auswahl, ohne Auswahl alle des ersten Textflusses; leer, wenn Tabellen
- `dokumenttext(kennung)` — Der Text des Dokuments, Absätze durch Zeilenwechsel getrennt.
- `standardformat(kennung)` — Das Grundformat des Dokuments (Schrift, Größe …).
- `vorlage_vorhanden(kennung, name)`
- `bereiche_mit(kennung, schluessel)` — Zusammenhängende Bereiche (je Absatz), deren Zeichenformat ``schluessel`` trägt; ein Bereich endet, wo sich dessen Wert ändert.
- `aenderungsbereiche(kennung)` — Bereiche nachverfolgter Änderungen; ein Bereich endet, wo Art, Bearbeiter oder Zeit wechseln.
- `notenbereiche(kennung)` — Die Stellen der Notenzeichen im Text.
- `tabelle(kennung, tabellen_id)`
- `tabelle_von(kennung, absatz_id)` — (Tabelle, Zeile, Spalte) der innersten Zelle, in der der Absatz steht – ``None`` im Fließtext.
- `zellen_im_bereich(kennung)` — (Tabellen-Id, Zellen) der Zellen, die die Auswahl in einer Tabelle überstreicht – ``None`` außerhalb.
- `objekt(kennung, objekt_id)` — Das frei positionierte Objekt mit der Id oder ``None``.
- `objekte(kennung)` — Alle frei positionierten Objekte des Dokuments.
- `inline(kennung, objekt_id)` — Das Objekt im Text mit der Id oder ``None``.
- `objekt_position(kennung, objekt_id)` — Die Textstelle vor einem Objekt im Text; bei einem freien Objekt der Anfang seines Ankerabsatzes.
- `ressource(kennung, name)` — Die Bilddaten einer Ressource des Dokuments.
- `liste(kennung, liste_id)`
- `noten(kennung)` — Art der Note → (Id → Text).
- `kommentare(kennung)` — Id des Kommentars → Bearbeiter, Initialen, Zeit, Text und ob er erledigt ist.
- `quellen(kennung)`
- `eigenschaft(kennung, name)` — Eine Eigenschaft des Dokuments (zum Beispiel ``zitierweise``) oder ``None``.
- `abschnitt_index(kennung, block_id)` — Der Abschnitt (Index), in dem der Absatz oder die Tabelle steht.
- `abschnitte_anzahl(kennung)`
- `abschnitt_beginn(kennung, index)`
- `abschnitt_erster_absatz(kennung, index)` — Die Id des ersten Absatzes des Abschnitts; ``None``, wenn es den Abschnitt nicht gibt oder er keinen Absatz hat.
- `seite_felder(kennung, index)` — Die Seiteneinrichtung des Abschnitts ``index`` (höchstens der letzte) als Wörterbuch ihrer Felder; Kopf- und Fußzeilen ebenfalls als
- `metadaten(kennung)` — Die Metadaten des Dokuments (Titel, Bearbeiter, Sprache …), wie sie beim Öffnen gelesen wurden.
- `metadatum_setzen(kennung, name, wert)` — Einen Eintrag der Metadaten des Dokuments setzen.
- `metadatum_entfernen(kennung, name)` — Einen Eintrag der Metadaten des Dokuments entfernen (fehlt er, geschieht nichts).

### `framework/befehle/bearbeiten/abfragen.py`

Abfragen und Befehle des Editors über das ganze Dokument (Rohtext, Stellen von Tabellen und Objekten, gleiche Formatierung, Seitenzahl)

- `rohtext(kennung)` — Der Text des Dokuments mit U+2029 zwischen den Absätzen.
- `tab_abstand(kennung)` — Der Standardabstand der Tabulatoren des Dokuments in Bildpunkten.
- `ueberschriftsebene_an_marke(kennung)` — Die Gliederungsebene des Absatzes an der Schreibmarke (0 = Fließtext).
- `tabellen_ohne_rahmen(kennung)` — (Stelle des Tabellenanfangs, Tabellen-Id) aller Tabellen ohne Rahmen, nach der Stelle geordnet.
- `aehnlich_formatiert(kennung)` — Alle Strecken (von, bis) mit derselben Zeichenformatierung wie das Zeichen an der Schreibmarke.
- `objekte_nach_stelle(kennung)` — (Stelle, Art, Id) aller Objekte – ``text`` (im Text) oder ``frei`` (frei positioniert, Stelle des Ankerabsatzes) – nach der Stelle geordnet.
- `seitenzahl_setzen(kennung, bereich, erster_absatz, abschnitt, ort, ausrichtung, muster, zahlformat, start, kapitel, mit_start)` — Seitenzahl in Kopf- oder Fußzeile: ``bereich`` „dokument“ (alle Abschnitte), „seite“ (neuer Abschnitt ab dem Absatz ``erster_absatz``, ohne Angabe
- `objektliste(kennung)` — (Stelle, ``text`` \| ``frei``, Id, Objektart) aller Objekte: erst die Objekte im Text in Dokumentreihenfolge, dann die frei positionierten
- `tabellenstellen(kennung)` — Die Stellen der Tabellenanfänge aller Tabellen (auch geschachtelter), aufsteigend.
- **class `Barrierebefund`** — Was die Prüfung der Barrierefreiheit im Dokument gezählt hat.
- `_bild_ohne_alt(o)` — Ein Objekt (``InlineObjekt`` oder ``FreiesObjekt``) ohne Alternativtext; dekorative brauchen keinen.
- `_tabellen(dok)` — Alle Tabellen des Dokuments (auch geschachtelte) in Dokumentreihenfolge.
- `barrierefreiheit_befund(kennung)` — Durchläuft das Dokument für die Prüfung der Barrierefreiheit (Bilder ohne Beschreibung, Überschriften, Textfarben, Verweise, Tabellenköpfe).
- `vorlesetext(kennung, von, bis)` — Der Text des Dokuments von ``von`` bis ``bis`` (Stellen im Rohtext) zum Vorlesen; Bilder mit Beschreibung werden angesagt.
- `ueberschriften(kennung)` — (Stelle des Absatzanfangs im Rohtext, Gliederungsebene, Text) aller Überschriften mit Text, in Dokumentreihenfolge.
- `_abschnitt_an_marke(s)`
- `seitenzahl_vorgabe_setzen(kennung, ort, ausrichtung)` — Seitenzahl nach einer Vorgabe der Galerie in Kopf- oder Fußzeile des Abschnitts an der Schreibmarke; ``False``, wenn der Kern ablehnt.
- `seitenzahlen_entfernen(kennung)` — Die Seitenzahlen aus Kopf- und Fußzeile des Abschnitts an der Schreibmarke nehmen; ``None``, wenn dort keine steht, ``False``, wenn der Kern ablehnt.
- `toc_optionen(kennung)` — Einstellungen des ersten Inhaltsverzeichnisses im Dokument (None, wenn es keines gibt).
- `silbentrennung_verfuegbar(sprache)` — Gibt es für die Sprache eine Silbentrennung (das Paket „pyphen“ mit dieser Sprache)?

### `framework/befehle/bearbeiten/aenderungen.py`

Änderungen am Dokument als Befehle anhand der Kennung: Text, Format, Listen, Tabellen, Objekte, Kommentare, Noten, Abschnitte.

- `_sitzung(kennung)`
- `_tun(kennung, tat)`
- `_wert(kennung, tat)`
- `_d(m)`
- `_l(folge)`
- `_auswahl(b)`
- `_stelle(st)`
- `_seite(felder)`
- `text_einfuegen(kennung, text, format)` — Text an der Auswahl einfügen (ersetzt sie); ``format``: Zeichenformat des Textes.
- `loeschen(kennung, bereich)` — Die Auswahl (oder den Bereich) löschen.
- `loeschen_bis(kennung, ziel)` — Von der Schreibmarke bis ``ziel`` löschen.
- `loeschen_von(kennung, anfang)` — Von ``anfang`` bis zur Schreibmarke löschen.
- `zeichen_loeschen(kennung, vorwaerts)`
- `ersetzen(kennung, text)` — Die Auswahl durch ``text`` ersetzen.
- `fundstelle_ersetzen(kennung, von, bis, neu, zeichen, absatz, vorlage)` — Den Rohtext-Bereich durch ``neu`` ersetzen (mit Zeichen-/Absatzformat) und dem Absatz danach die Formatvorlage geben.
- `ersetzen_verfolgt(kennung, von, bis, neu, autor)` — Den Rohtext-Bereich als nachverfolgte Änderung des Bearbeiters ``autor`` ersetzen.
- `markdown_ersetzen(kennung, von, bis, bloecke, anfang)` — Den Rohtext-Bereich durch die Blöcke eines Markdown-Textes ersetzen (je Block Text, Vorlage, Liste, formatierte Läufe).
- `feld_einfuegen(kennung, anweisung, ergebnis, format)`
- `link_setzen(kennung, ziel, text, tipp)` — Verknüpfung auf die Auswahl; ohne Auswahl und mit ``text`` wird der Text eingefügt, sonst gilt sie für das Wort an der Schreibmarke.
- `leittext_setzen(kennung, teile)` — Phonetisches Leitzeichen: die Auswahl durch die Textstücke mit ihrem Leittext ersetzen; je Stück (Basis, Leittext, Ausrichtung/Abstand/Größe).
- `zeichenformat_anwenden(kennung, aenderung, bereich, ersetzen)`
- `absatzformat_anwenden(kennung, aenderung, absatz_ids, ersetzen)`
- `format_uebertragen(kennung, zeichen, absatz)` — Das aufgenommene Format auf die Auswahl legen (Zeichen) – bei leerer Auswahl auch auf den Absatz.
- `design_anwenden(kennung, text_schrift, kopf_schrift, farbe)` — Dokumentdesign: Schrift des Fließtextes, Schrift und Farbe der Überschriften – über die Formatvorlagen des Dokuments.
- `vorlage_loeschen(kennung, name)`
- `umbruch_einfuegen(kennung, art)` — Den Absatz an der Schreibmarke teilen und davor umbrechen; ``art``: ``seite`` oder ``spalte``.
- `absaetze_umstellen(kennung, absatz_ids, ordnung)`
- `eigenschaft_setzen(kennung, name, wert)` — Eine Eigenschaft des Dokuments (zum Beispiel ``tab_abstand``, ``zitierweise``).
- `liste_entfernen(kennung)`
- `liste_anlegen_anwenden(kennung, ebenen)` — Eine neue Liste anlegen und auf die Auswahl legen.
- `liste_neu_beginnen(kennung, absatz_id, start)`
- `listenebene_aendern(kennung, schritte)`
- `tabelle_einfuegen(kennung, zeilen, spalten, format, stelle)` — Eine Tabelle einfügen; mit ``stelle`` steht die Schreibmarke vorher dort (Tabelle zeichnen).
- `textfeld_einfuegen(kennung, text, format)` — Ein Textfeld als einzellige Tabelle mit dem Tabellenformat ``format`` und dem Text darin.
- `text_zu_tabelle(kennung, trenner, spalten)`
- `tabelle_zu_text(kennung, tabellen_id, trenner, geschachtelt)`
- `tabelle_loeschen(kennung, tabellen_id)`
- `tabelle_sortieren(kennung, tabellen_id, spalte, aufsteigend)`
- `tabelle_frei_setzen(kennung, tabellen_id, x, y, vor_absatz_id)` — Die Tabelle frei platzieren: obere linke Ecke bei (``x``, ``y``) ab der oberen linken Ecke des Satzspiegels; mit ``vor_absatz_id`` wandert ihr Anker
- `tabelle_skalieren(kennung, tabellen_id, faktor_breite, faktor_hoehe, breiten, hoehen)` — ``breiten``/``hoehen``: die vom Layout gemessenen Maße je Spalte bzw. Zeile (Ausgangswert für automatische Spalten und Zeilen).
- `tabellenformat_anwenden(kennung, tabellen_id, aenderung)`
- `zellformat_anwenden(kennung, tabellen_id, aenderung, zellen)`
- `zell_richtung(kennung, tabellen_id, zellen, absatz_ids, richtung)` — Textrichtung der Zellen und ihrer Absätze.
- `spaltenbreiten_setzen(kennung, tabellen_id, breiten)`
- `zeilenhoehen_setzen(kennung, tabellen_id, hoehen)` — Zeilenhöhen: Zeilenindex → Höhe.
- `zeilen_gleich(kennung, tabellen_id, hoehe)`
- `tabelle_an_inhalt(kennung, tabellen_id, spalten, zeilen)` — „An Inhalt anpassen“: Spaltenbreiten und Zeilenhöhen frei, Tabellenbreite automatisch.
- `tabelle_an_fenster(kennung, tabellen_id, spalten, breite)` — „An Fenster anpassen“: gleich breite Spalten über die ganze Satzbreite ``breite``.
- `zeilen_einfuegen(kennung, tabellen_id, index, anzahl)`
- `spalten_einfuegen(kennung, tabellen_id, index)`
- `zeilen_loeschen(kennung, tabellen_id, index)`
- `spalten_loeschen(kennung, tabellen_id, index)`
- `zellen_verbinden(kennung, tabellen_id, zeile, spalte, zeilen, spalten)`
- `zelle_teilen(kennung, tabellen_id, zeile, spalte, zeilen, spalten)`
- `tabellenvorlage_anwenden(kennung, tabellen_id, name, kopf, streifen, spalte, rahmenfarbe)` — Eine Tabellenvorlage (Füllungen, Fettdruck, Rahmen) auf die Zellen anwenden; die Optionen bleiben an der Tabelle gespeichert.
- `objekt_einfuegen(kennung, art, breite, hoehe, bilddaten, daten, alt_text)` — Ein Objekt im Text an der Schreibmarke einfügen.
- `objekt_frei_einfuegen(kennung, art, breite, hoehe, bilddaten, daten, alt_text)` — Ein frei positioniertes Objekt am Absatz der Schreibmarke anlegen; → seine Id.
- `objekt_aendern(kennung, objekt_id, **felder)`
- `inline_aendern(kennung, objekt_id, ressourcen, felder)` — Ein Objekt im Text ändern; neue Bilder (``ressourcen``) kommen im selben Schritt ins Dokument.
- `objekt_entfernen(kennung, objekt_id)`
- `objekt_ebene(kennung, objekt_id, wohin)`
- `objekt_zu_inline(kennung, objekt_id)`
- `objekt_zu_frei(kennung, objekt_id, umbruch)`
- `kommentar_einfuegen(kennung, text, autor, initialen)`
- `kommentar_aendern(kennung, kommentar_id, text, geloest)`
- `kommentar_loeschen(kennung, kommentar_id)`
- `aenderungen_entscheiden(kennung, annehmen, bereich)` — Nachverfolgte Änderungen im Bereich (ohne Angabe: alle) annehmen oder ablehnen.
- `note_einfuegen(kennung, text, art)`
- `note_aendern(kennung, art, note_id, text)`
- `note_loeschen(kennung, art, note_id)`
- `beschriftungen_nummerieren(kennung)`
- `quelle_setzen(kennung, quelle)`
- `quelle_loeschen(kennung, tag)`
- `abschnitt_einfuegen(kennung, beginn)` — Einen Abschnittswechsel an der Schreibmarke einfügen; → Nummer des neuen Abschnitts.
- `abschnitt_entfernen(kennung, index, behalte)`
- `abschnitt_beginn_setzen(kennung, index, beginn)`
- `seite_ersetzen(kennung, index, einrichtung)` — Die Seiteneinrichtung des Abschnitts ganz ersetzen; ``einrichtung``: ihre Felder als Wörterbuch (Kopf- und Fußzeilen ebenfalls als Wörterbuch).
- `seite_setzen(kennung, index, **felder)` — Einzelne Felder der Seiteneinrichtung des Abschnitts setzen.
- `leere_seite(kennung, letzter_absatz, blatt, einrichtung)` — Ein leeres Blatt hinter dem Absatz ``letzter_absatz``; mit ``blatt`` (eigene Seiteneinrichtung) bekommt es einen eigenen Abschnitt, und
- `titelblatt_einfuegen(kennung, teile)` — Ein einfaches Deckblatt an den Anfang setzen: je Zeile (Text, Absatzformat, Zeichenformat); danach beginnt der Text auf einer neuen Seite.
- `deckblatt_einfuegen(kennung, felder, deck, rest)` — Ein Deckblatt als ersten Abschnitt an den Anfang setzen: je Feld (Text, Absatzformat, Zeichenformat), die Seiteneinrichtung ``deck``

### `framework/befehle/bearbeiten/bausteine.py`

Textbausteine (AutoText) am Dokument: die Markierung als Baustein merken und einen Baustein an der Schreibmarke einfügen – anhand der Kennung.

- `bausteine_eigene()` — Die eigenen Textbausteine (unveränderliche Kopien).
- `bausteine_standard()` — Die mitgelieferten Textbausteine (unveränderliche Kopien).
- `baustein_fuer_kuerzel(kuerzel)`
- `baustein_merken(kennung, name, kuerzel)` — Die Auswahl des Dokuments als eigenen Baustein ``name`` speichern.
- `baustein_entfernen(name)`
- `baustein_einfuegen(kennung, baustein)` — Fügt den Baustein mit seiner Formatierung an der Schreibmarke ein; ein Eintrag ohne Blockdaten kommt als einfacher Text.

### `framework/befehle/bearbeiten/befehle.py`

Befehle der Funktion „Bearbeiten“: Zwischenablage (einfügen, ausschneiden, kopieren) und Auswahl (alles, Tabelle ohne Rahmen, ähnliche Formatierung).

- **class `BearbeitenBefehle`**
  - `__init__(editor, melder)`
  - `_melden(text, dauer_ms)`
  - `einfuegen()`
  - `einfuegen_formatiert()` — Mit der Formatierung der Zwischenablage einfügen (Fenster „Inhalte einfügen“).
  - `ausschneiden()`
  - `kopieren()`
  - `alles_markieren()`
  - `tabelle_ohne_rahmen_waehlen()` — Die nächste Tabelle ohne sichtbaren Rahmen (im Text nur gestrichelt angedeutet) ganz markieren.
  - `aehnliche_formatierung()` — Alle Stellen mit derselben Zeichenformatierung wie an der Schreibmarke farbig hinterlegen; die erste wird markiert.

### `framework/befehle/bearbeiten/ergebnisse.py`

Abgeleitete Dokumente (Vergleich, Zusammenführung, Serienbrief): Das Framework erzeugt sie aus dem Dokument einer Kennung und hält sie unter

- `_sitzung(kennung)`
- `_merken(dokument)`
- `fassung_laden(pfad)` — Eine Datei als Fassung zum Vergleichen oder Zusammenführen laden; → ihre Nummer. Eine unlesbare Datei löst den Fehler des Ladens aus.
- `ergebnis_verwerfen(nummer)`
- `ergebnis_einsetzen(kennung, nummer)` — Das bereitgehaltene Dokument ``nummer`` als Inhalt des Dokuments ``kennung`` einsetzen; ``False``, wenn der Kern ablehnt.
- `vergleichen(kennung, fassung, autor)` — Das Dokument mit der geladenen Fassung vergleichen: → (Nummer des Ergebnisses mit nachverfolgten Änderungen, Statistik).
- `zusammenfuehren(kennung, fassungen)` — Überarbeitete Fassungen ((Autor, Nummer der geladenen Fassung) …) mit dem Dokument zusammenführen: → (Nummer des Ergebnisses, Statistik, Konflikte).
- `serienbrief_gruppen(kennung, saetze)` — Die Datensätze je Brief (mehrere, wenn „Nächster Datensatz“ im Text steht).
- `serienbrief_erzeugen(kennung, saetze)` — Alle Briefe in EIN Dokument, durch Seitenumbrüche getrennt: → (Nummer des Ergebnisses, Zahl der Briefe).
- `serienbriefe_speichern(kennung, ordner, name, saetze, meta)` — Jeden Brief als eigene DOCX-Datei ``<name> 001.docx`` … in ``ordner`` schreiben (Seiteneinrichtung des Abschnitts an der Schreibmarke); → Zahl der Briefe.
- `texte_des_dokuments(kennung)` — Die Texte der Absätze des Dokuments (samt denen in Tabellen) für die Wortstatistik.

### `framework/befehle/bearbeiten/formatvorlagen.py`

Formatvorlagen anwenden (Start ▸ Formatvorlagen, Tastenkürzel, Gliederungsebene): Die Vorlage kommt aus dem Katalog ins Dokument und wird

- `formatvorlage_anwenden(kennung, name)` — → ``False``, wenn es die Vorlage nicht gibt oder das Dokument schreibgeschützt ist.
- `formatvorlage_abgleichen(kennung, name)` — Nach dem Ändern einer Vorlage im Katalog übernimmt das Dokument die neue Definition. → ``True``, wenn sich etwas geändert hat.
- `tabs_als_text(stopps)` — Tabstopps in der Textform des Katalogs (``30.0:rechts:punkt;80.0:mitte:``).
- `tabs_aus_text(text)`
- `formatvorlage_aus_auswahl(kennung)` — Die Felder einer Katalogvorlage aus dem Absatz an der Schreibmarke (Vorgabe für „Neue Formatvorlage“; ohne Liste). Leer ohne Dokument.

### `framework/befehle/bearbeiten/fremdtext.py`

Text aus einer Datei in ein Dokument einfügen: Die Datei wird geladen und bereitgehalten, dann fügt ein Befehl ihren Haupttext an der Schreibmarke ein.

- `_fremde_bloecke(s, fremd)` — Die Blöcke des Haupttextes eines geladenen Dokuments für die Sitzung ``s``: Listen werden angelegt, Bilddaten unter neuen Namen abgelegt.
- `datei_laden(pfad)` — Eine Datei (DOCX, ODT, RTF, TXT …) zum Einfügen laden; → (Nummer, Hinweise über Nicht-Übernommenes). Eine Datei, die sich nicht lesen lässt,
- `datei_verwerfen(nummer)`
- `datei_einfuegen(kennung, nummer)` — Den Haupttext der geladenen Datei ``nummer`` an der Schreibmarke einfügen (ein Schritt); ``False``, wenn der Kern ablehnt.

### `framework/befehle/bearbeiten/gehe_zu.py`

„Gehe zu“ (Reiter im Feld „Suchen und ersetzen“): Sprungziele des Dokuments über das Framework.

- `eingabe_titel(element)` — Beschriftung des Eingabefelds für die Elementart ``element``.
- `hat_elemente(kennung, element)` — Enthält das Dokument mindestens ein Element dieser Art?
- `gehe_zu_element(kennung, element, eingabe, richtung)` — Springt zum Element (``richtung`` 1 = weiter, -1 = zurück; ``eingabe`` wie im Kern). → ``False``, wenn es kein solches Ziel gibt.

### `framework/befehle/bearbeiten/listen.py`

Listen an der Schreibmarke: die Beschreibung der Listenfenster (einfache Liste oder Gliederung) in die Ebenen des Modells umsetzen und zurück,

- `_sitzung(kennung)`
- `_spec_zu_ebenen(spec)` — Die 9 Ebenen einer Liste des Modells für die Beschreibung, die die Listenfenster liefern (einfache Liste oder Gliederung).
- `_ebenen_zu_spec(ebenen)` — Das Gegenstück: die Beschreibung der Liste für die Listenfenster (einfach, wenn sie genau so entstanden sein kann, sonst Gliederung).
- `liste_spec(kennung)` — Beschreibung der Liste am Absatz der Schreibmarke (für die Listenfenster), ``None`` ohne Liste.
- `liste_setzen(kennung, spec)` — Wendet die Liste auf die Absätze der Auswahl an. Folgt sie unmittelbar auf eine gleiche Liste, zählt sie weiter. ``False``, wenn der Kern ablehnt.

### `framework/befehle/bearbeiten/stellen.py`

Textstellen und Auswahl eines Dokuments für die Ansicht: Abfragen und Sprünge anhand der Kennung. Eine Stelle ist ``(Absatz-Id, Zeichenstelle)``.

- `_sitzung(kennung)`
- `_stelle(pos)`
- `auswahl(kennung)` — (Anker, Kopf) der Auswahl; beide gleich: nur die Schreibmarke.
- `bereich(kennung)` — (Anfang, Ende) der Auswahl in Dokumentreihenfolge.
- `auswahl_setzen(kennung, anker, kopf)`
- `gehen(kennung, ziel, auswaehlen)` — Die Schreibmarke an ``ziel`` setzen; mit ``auswaehlen`` bleibt der Anker stehen.
- `alles_auswaehlen(kennung)`
- `zeichenformat_bei(kennung, stelle)` — Das Zeichenformat an der Stelle (unveränderliche Kopie).
- `lauf_format_bei(kennung, stelle)` — Das eigene Format des Textstücks, das an der Stelle beginnt bzw. sie enthält (leer am Absatzende).
- `_zeichen_an_marke(s)`
- `wirksames_zeichenformat(kennung)` — Das wirksame Zeichenformat an der Schreibmarke (am Anfang einer Auswahl: das erste Zeichen), Vorlagen aufgelöst.
- `wirksames_absatzformat(kennung)` — Das wirksame Absatzformat des Absatzes an der Schreibmarke, Vorlagen aufgelöst.
- `absatzformat_von(kennung, absatz_id)` — Das wirksame Absatzformat des Absatzes ``absatz_id``, Vorlagen aufgelöst.
- `absatz_formatwert(kennung, name)` — Ein Zahlenwert des wirksamen Absatzformats an der Schreibmarke (0, wenn er fehlt oder keine Zahl ist).
- `absatz_schriftgroesse(kennung)` — Die Schriftgröße (pt) des Absatzes an der Schreibmarke ohne eigenes Zeichenformat (Vorlagen aufgelöst; 11, wenn keine gesetzt ist).
- `absatz_laenge(kennung, absatz_id)`
- `stelle_im_text(kennung, stelle)` — Die Stelle als Zeichenstelle im Rohtext (Absätze durch ein Zeichen getrennt).
- `stelle_von(kennung, im_text)` — Die Zeichenstelle im Rohtext als ``(Absatz-Id, Zeichenstelle)``.
- `objekt_vorhanden(kennung, objekt_id)` — Gibt es das frei positionierte Objekt (noch)?
- `tabellenzellen(kennung, absatz_id)` — Die Tabelle, in deren Zelle der Absatz steht: (Tabellen-Id, Zeilenzahl, sichtbare Zellen in Lesereihenfolge, Zelle des Absatzes);
- `sichtbare_zellen(kennung, tabellen_id)` — Die sichtbaren Zellen der Tabelle (ohne verbundene, verdeckte) in Lesereihenfolge.
- `zelle_anfang(kennung, tabellen_id, zeile, spalte)` — Die erste Textstelle der Zelle.
- `tabellenmasse(kennung, tabellen_id)` — (Zeilen, Spalten, (Zeile, Spalte) → (Zeilenspanne, Spaltenspanne)) der Tabelle.
- `ausschnitt_kopieren(kennung)` — Die Auswahl für die Zwischenablage: (reiner Text, Ausschnitt mit Formaten und Bildern als JSON-Text); ``None`` ohne Auswahl.
- `_ausschnitt_lesen(inhalt)`
- `ausschnitt_gueltig(inhalt)` — Enthält der JSON-Text aus der Zwischenablage einen lesbaren Ausschnitt mit Inhalt?
- `ausschnitt_einsetzen(kennung, inhalt)` — Den Ausschnitt (JSON-Text aus ``ausschnitt_kopieren``) an der Auswahl einfügen, als ein Schritt; ``False``, wenn der Kern ablehnt.
- `geruest_schreiben(kennung, zeilen, benutzer, heute)` — Schreibt das Gerüst einer Dokumentvorlage in das (leere) Dokument: Absätze, Auszeichnungen und die Lücken « … » zum Ausfüllen.
- `tabelle_teilen(kennung, tabellen_id, ab_zeile)` — Teilt die Tabelle oberhalb der Zeile ``ab_zeile``: Die Zeilen ab dort bilden eine neue Tabelle darunter (ein Schritt).

### `framework/befehle/bearbeiten/suche.py`

Suchen und Ersetzen im Dokument anhand der Kennung. Der Suchauftrag der Oberfläche ist eine unveränderliche Angabe; Bedingungen an die

- **class `Suchangabe`**
  - `hat_format()`
  - `leer()`
- `_schluessel(format)`
- `_auftrag(a)`
- `zeichenformate(kennung)` — Die verschiedenen Zeichenformate der Textstücke des Dokuments als (Schlüssel, Format).
- `absaetze(kennung)` — Die Absätze des Dokuments als (Id, Name der Formatvorlage).
- `gueltig(angabe)` — Lässt sich der Suchtext (mit Platzhaltern) auswerten?
- `treffer(kennung, angabe, von, bis)` — Alle Treffer im Bereich [von, bis) als (von, bis), Stellen im Rohtext.
- `naechster(kennung, angabe, ab, rueckwaerts, von, bis, umlauf)` — Der nächste Treffer ab der Stelle ``ab`` oder ``None``.
- `ersatz_text(angabe, ersatz, gefunden, zwischenablage)` — Der Text, der für die Fundstelle ``gefunden`` eingesetzt wird (Sonderzeichen und Platzhalter des Ersatztextes aufgelöst).
- `alle_ersetzen(kennung, angabe, ersatz, von, bis, zeichen, absatz, zwischenablage)` — Alle Treffer im Bereich ersetzen, als ein Schritt für Rückgängig. → Zahl der Ersetzungen; -1, wenn der Kern ablehnt.

### `framework/befehle/bearbeiten/verlauf.py`

Verlauf eines Dokuments anhand der Kennung: mehrere Befehle zu einem Schritt zusammenfassen, Rückgängig und Wiederholen, der Stand für eine

- **class `_Abbruch`**(Exception) — Bricht eine offene Schrittgruppe ab: der Kern nimmt ihre Änderungen zurück.
- `_sitzung(kennung)`
- `schritt_beginnen(kennung, name)` — Alle folgenden Befehle bis ``schritt_beenden`` zählen als ein Schritt für Rückgängig.
- `schritt_beenden(kennung)` — Die zuletzt begonnene Schrittgruppe abschließen.
- `schritt_abbrechen(kennung)` — Die zuletzt begonnene Schrittgruppe verwerfen: ihre Änderungen werden zurückgenommen.
- `rueckgaengig(kennung)`
- `wiederholen(kennung)`
- `vorschau_beginnen(kennung)` — Den Stand vor einer Live-Vorschau merken (Länge des Verlaufs und Format am Zeiger).
- `vorschau_schritte(kennung)` — Wie viele Schritte seit ``vorschau_beginnen`` dazugekommen sind.
- `vorschau_beenden(kennung, schritte)` — Die Live-Vorschau zurücknehmen: mit Schritten der Stand davor, sonst nur das Format am Zeiger.
- `nachverfolgen(kennung)`
- `nachverfolgen_setzen(kennung, an)`
- `geaendert(kennung)` — Ob das Dokument seit dem letzten Merken geändert wurde.
- `als_gespeichert_merken(kennung)`
- `auswahl_text(kennung)` — Der Text der Auswahl.
- `textmarke_anspringen(kennung, name)` — Die Textmarke ``name`` auswählen; ``False``, wenn es sie nicht gibt.
- `stempeln(kennung, autor)` — Vor einer Änderung: Bearbeiter und Zeit für nachverfolgte Änderungen und Kommentare setzen.
- `beobachten(kennung)` — Ab jetzt meldet das Framework jede Änderung des Dokuments als Ereignis ``GEAENDERT`` mit der Kennung in den Daten.

### `framework/befehle/bearbeiten/vorlagenkatalog.py`

Der Katalog der Formatvorlagen (eingebaute und eigene) und die Designs (Farbschemen, Schriftpaare, Effekte) für die Oberfläche.

- `_kopie(d)`
- `namen()` — Alle Vorlagen (eingebaute und eigene) in der Reihenfolge des Katalogs.
- `eingebaute_namen()`
- `vorlage()` — Die Felder einer Vorlage mit ihren Vorgaben (``stile.VORLAGE``).
- `definition(name)` — Die wirksamen Felder der Vorlage ``name`` (mit Basis aufgelöst).
- `ist_eigen(name)`
- `eigene_angaben(name)` — Die selbst gesetzten Felder einer eigenen Vorlage (leer bei eingebauten).
- `pruefe_name(name)`
- `anlegen(name, basis, folge, felder)`
- `aendern(name, felder)`
- `loeschen(name)`
- `laden(text)`
- `laden_neu(text)`
- `als_json()`
- `als_json_neu()`
- `design_namen()` — Design → (Farbschema, Schriftpaar).
- `farbschemen()`
- `schriftpaare()`
- `effekte()`
- `ueberschrift_farbe(schema)`
- `design(name)` — Was ein Design setzt: Schriften, Überschriftfarbe, das ganze Farbschema.

### `framework/befehle/bearbeiten/wortextras.py`

Wort-Extras (Start ▸ Wort-Extras): Absätze aufräumen – über die Markierung, sonst über das ganze Dokument.

- `_eintrag(z)`
- `wortextra_ausfuehren(kennung, befehl)` — Führt den Wort-Extra-Befehl ``befehl`` für das Dokument aus. → Zahl der geänderten Stellen; ``None``, wenn nichts ausgeführt wurde.

## `framework/befehle/datei`

### `framework/befehle/datei/__init__.py`

Tür des Pakets ``framework.befehle.datei``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/befehle/datei/einstellungen.py`

Einstellungen der Funktion „Datei“: Schlüssel, Vorgaben, Lesen und Ändern (Speichern, Sicherung, Verfasser, Kompatibilität, zuletzt benutzt).

- `bilder_komprimieren(e)`
- `kompatibilitaet(e)`
- `verfasser(e)` — ``""`` = Verfasser löschen, ein Name = diesen eintragen, ``None`` = das Dokument behält seinen Verfasser.
- `sicherung_aktiv(e)`
- `staende_sichern(e)`
- `aufbewahrung_tage(e)`
- `letzten_ordner_merken(e, ordner)`
- `letztes_dokument_oeffnen(e)`

### `framework/befehle/datei/orte.py`

Orte (Ordner) für die Oberfläche: Programmdaten und nachgeladene Schriften. Die Oberfläche fragt Pfade nur hier und nie bei der Infrastruktur.

- `data_dir()` — Programmdaten des Benutzers; wird bei Bedarf angelegt.
- `schriften_dir()` — Ordner der nachgeladenen Lese-Schriften.

### `framework/befehle/datei/pdf.py`

PDF-Export eines Dokuments: Exportwahl anlegen und prüfen, die PDF-Datei sicher schreiben. Die Oberfläche gibt nur Kennung, Pfad und die Wahl.

- **class `Pdfangabe`** — Die Exportwahl für eine PDF als unveränderliche Angabe (Felder und Vorgaben wie die Exportwahl des PDF-Filters).
- `_filterwahl(wahl)`
- `pdf_wahl(**felder)` — Eine Exportwahl mit den angegebenen Feldern (alle übrigen mit ihren Vorgaben).
- `pdf_wahl_mit(wahl, **felder)` — Die Exportwahl mit geänderten Feldern (die Angabe selbst ist unveränderlich).
- `pdf_druckrechte()` — (Beschriftung, Wert) der Druckrechte einer geschützten PDF.
- `pdf_kennwort_fehler(wahl, bestaetigt_rechte, bestaetigt_oeffnen)` — Was an den Kennwörtern der Wahl nicht stimmt (leer: alles in Ordnung).
- `pdf_schreiben(kennung, pfad, wahl, titel, autor, aktuelle_seite)` — Das Dokument ``kennung`` nach der Wahl als PDF nach ``pfad`` schreiben (sicher: erst vollständig, dann ersetzen); → Zahl der Seiten.

## `framework/befehle/diagramm`

### `framework/befehle/diagramm/__init__.py`

Tür des Pakets ``framework.befehle.diagramm``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/befehle/diagramm/befehle.py`

Befehle der Funktion „Diagramm“ (Kontext-Reiter „Diagrammtools“): annehmen, prüfen, den Kern rechnen lassen, Ergebnis oder Ereignis melden.

- **class `DiagrammBefehle`**
  - `__init__(anzeige, melder)`
  - `_melden(text)`
  - `_oeffnen(was, **daten)`
  - `_aendern(aenderung)`
  - `diagramm_gewaehlt()`
  - `untertyp()` — Der Untertyp des gewählten Diagramms (leer ohne Diagramm).
  - `menue_elemente()` — Das Menü „Diagrammelement hinzufügen“ mit den Haken des gewählten Diagramms.
  - `typgruppen(symbol)` — Die Galerie des Typ-Knopfes ``symbol``; die Kachel des geltenden Untertyps ist gewählt.
  - `sinnbild_daten(symbol)` — Die Angaben eines Beispieldiagramms für das Sinnbild eines Menüeintrags: ``<Element>`` (das Element eingeschaltet) oder
  - `ausfuehren(aktion)` — Führt die Aktion eines Menüeintrags oder einer Kachel aus (``element:legende:rechts``, ``typ:linie``, ``optionen:gitter``).
  - `element_waehlen(element, wahl)` — Eine Variante eines Diagrammelements wählen oder einen seiner Einzelschalter umschalten.
  - `typ_setzen(untertyp)` — Die Diagrammart direkt setzen; eine eigene Kombination der Reihen gilt nur beim Untertyp ``kombi_eigen`` weiter.
  - `daten_extern_bearbeiten()` — Rubriken und Datenreihen des gewählten Diagramms als Tabelle ablegen; die Oberfläche soll sie im Tabellenprogramm des Rechners
  - `daten_tabelle_uebernehmen(pfad)` — Die im Tabellenprogramm gespeicherte Tabelle ``pfad`` als Rubriken und Datenreihen ins gewählte Diagramm übernehmen.
  - `optionen_oeffnen(element)` — „Weitere Optionen …“: die Oberfläche soll die Seitenleiste „Formatierung“ für den Diagrammteil des Elements öffnen.

### `framework/befehle/diagramm/datentabelle.py`

Die Daten eines Diagramms als Tabelle für ein Tabellenprogramm: Zeilen bilden, Zeilen zurücklesen, Arbeitsdatei anlegen und aufräumen.

- **class `TabellenFehler`**(Exception) — Die Tabelle lässt sich nicht schreiben, nicht lesen oder nicht als Diagrammdaten deuten – der Text ist für Anwender gedacht.
- `_zeilen_aus_daten(daten)` — Rubriken und Datenreihen des Diagramms als Tabellenzeilen.
- `_zahl(wert)` — Der Wert einer Zelle als Zahl; leere Zellen und Texte zählen als 0 (Texte mit Dezimalkomma werden gelesen).
- `_text(wert)`
- `_daten_aus_zeilen(zeilen)` — Die Tabellenzeilen als ``{"kategorien": […], "reihen": {Name: [Werte]}}``. Leere Zeilen und Spalten ohne Namen und Werte entfallen;
- `arbeitsdatei()` — Ein neuer, leerer Platz für die Tabelle eines Diagramms: eigener Ordner im Zwischenspeicher, darin der feste Dateiname. → Pfad der Datei.
- `schreiben(pfad, daten)` — Rubriken und Datenreihen des Diagramms als Tabelle nach ``pfad`` schreiben.
- `lesen(pfad)` — Die Tabelle ``pfad`` als Diagrammdaten: ``{"kategorien": (…), "reihen": {Name: (Werte)}}``, unveränderlich.
- `aufraeumen(pfad)` — Die Arbeitsdatei samt ihrem Ordner entfernen (nur Ordner, die ``arbeitsdatei`` angelegt hat).

### `framework/befehle/diagramm/menues.py`

Klappen des Kontext-Reiters „Diagrammtools“ als Datenbeschreibung. Die Oberfläche baut daraus die Menüs und Galerien.

- `elemente(daten)` — Das Menü „Diagrammelement hinzufügen“ für das Diagramm mit den Daten ``daten``. Das Symbol eines Eintrags nennt sein Sinnbild
- `typgruppen(symbol, art)` — Die Galerie des Typ-Knopfes ``symbol`` (z. B. ``saeule``): Abschnitte in der Reihenfolge des Katalogs; ``art`` ist der geltende Untertyp.

### `framework/befehle/diagramm/typen.py`

Eigene, unveränderliche Datentypen der Funktion „Diagramm“ für die Oberfläche.

- **class `Typkachel`** — Ein Untertyp in der Galerie eines Typ-Knopfes: ``aktion`` ist ein Name für ``DiagrammBefehle.ausfuehren``, ``untertyp`` nennt das Bild.
- **class `Typgruppe`** — Ein Abschnitt der Galerie mit Überschrift (z. B. „2D-Säule“) und seinen Kacheln.

## `framework/befehle/felder`

### `framework/befehle/felder/__init__.py`

Tür des Pakets ``framework.befehle.felder``: öffentliche Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/befehle/felder/befehle.py`

Befehle der Funktion „Felder“ (Formularfelder im Text): Textfeld, Kontrollkästchen, Schaltfläche und das Umschalten eines Kästchens per Klick.

- `form_textfeld(kennung, text)`
- `form_kasten(kennung, beschriftung)`
- `form_knopf(kennung, aufschrift)`
- `kasten_umschalten(kennung, pos)` — Klick auf ein Kontrollkästchen ☐/☒ wechselt den Zustand; ``False``, wenn an der Stelle keines steht.

### `framework/befehle/felder/formular.py`

Formularfelder (Text, Auswahl, Datum, Kontrollkästchen, Schaltfläche): Beschreibung der Felder und ihre Änderungen am Dokument.

- `_aus_kern(m)` — Kopie der Felddaten des Kerns als unveränderliche Beschreibung.
- `_zum_kern(f)` — Die Felddaten im Format des Kerns (leere Angaben entfallen).
- `meta(art, name, platzhalter, beschriftung, optionen, aufschrift, aktion)` — Die Beschreibung eines Feldes (Art, Name, Platzhalter, Optionen …); leere Angaben bleiben leer.
- `_sitzung(kennung)`
- `_geschuetzt(aenderung)` — Die Änderung für den Anschluss des Editors: ``True``, wenn sie ausgeführt ist; ``False``, wenn der Kern sie ablehnt.
- `einfuegen(kennung, m, wert)` — Das Feld an der Schreibmarke (oder anstelle der Markierung) einfügen.
- `feld_an(kennung, pos)` — Das Feld (Stellen im Rohtext und Beschreibung) an der Stelle ``pos`` oder ``None``.
- `ist_leer(kennung, pos)` — Ob das Feld an ``pos`` nur seinen Platzhalter zeigt.
- `wert_von(kennung, v, e)` — Der Text des Feldes zwischen den Stellen ``v`` und ``e``.
- `ersetzen(kennung, v, e, m, text, leer)` — Den Text des Feldes ersetzen (``leer``: er zeigt dann nur den Platzhalter).
- `kasten_umschalten(kennung, v, e, m)` — Das Kontrollkästchen zwischen leer und angekreuzt wechseln.
- `alle_zuruecksetzen(kennung)` — Alle Felder auf ihren Anfangswert zurücksetzen. → Zahl der zurückgesetzten Felder.
- `nur_formulardaten(kennung)` — „Nur Formulardaten drucken“ in der KOPIE eines Dokuments: Text außerhalb der Felder wird unsichtbar, Bilder entfallen. → Zahl der Felder.

## `framework/befehle/ki`

### `framework/befehle/ki/__init__.py`

Funktion „KI“ im Framework.


### `framework/befehle/ki/zettel.py`

Der Zettel für die KI (was sie über den Schreibenden wissen soll): seine Grenze. Die Oberfläche erhält einen unveränderlichen Wert.


## `framework/befehle/kopffuss`

### `framework/befehle/kopffuss/__init__.py`

Tür des Pakets ``framework.befehle.kopffuss``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/befehle/kopffuss/befehle.py`

Befehle der Funktion „Kopf- und Fußzeile“: annehmen, prüfen, den Kern aufrufen, Ergebnis oder Ereignis melden.

- **class `KopfFussBefehle`**
  - `__init__(editor, melder)`
  - `_bearbeiter()`
  - `bearbeitung_aktiv()`
  - `_melden(text)`
  - `_oeffnen(was, **daten)`
  - `menue_gruppe()`
  - `menue_zone(zone)`
  - `menue_linie()`
  - `menue_einstellungen()`
  - `ausfuehren(aktion)` — Führt eine Aktion aus einem Menüeintrag aus (``bearbeiten:kopf``, ``ausrichten:fuss:left``, ``leeren:header,footer`` …).
  - `bearbeiten_starten(zone)`
  - `ausrichten(zone, ausrichtung)`
  - `leeren(felder)`
  - `schliessen()`
  - `wechseln()`
  - `springen(richtung)`
  - `tabstopp_einfuegen()`
  - `optionen()`
  - `erste_seite_anders()`
  - `gerade_ungerade()`
  - `erste_seite_anders_umschalten()`
  - `gerade_ungerade_umschalten()`
  - `optionen_setzen(erste_seite_anders, gerade_ungerade)` — Übernimmt die Werte des Optionenfensters: nur was sich ändert, wird umgeschaltet; danach lädt ein aktiver Bearbeiter neu.
  - `abstand_setzen(zone, mm)`
  - `verknuepfung_moeglich()` — Grau im ersten Abschnitt: dort gibt es keinen Vorgänger.
  - `verknuepft(was)`
  - `verknuepfung_umschalten(was)` — Schaltet die Verknüpfung von ``kopf`` oder ``fuss`` um; ohne Vorgänger gibt es eine Meldung (Rückgabe ``False``).
  - `bearbeiter_verknuepfen()` — Schalter „Mit vorheriger verknüpfen“ im Reiter: wirkt auf die Zone des aktiven Bearbeiters.
  - `bearbeiter_verknuepft()`

### `framework/befehle/kopffuss/bilder.py`

Bilder in Kopf- und Fußzeile: ein frei platziertes Bild, das zur Kopf- oder Fußzeile eines Abschnitts gehört und auf jedem seiner Blätter steht.

- `bild_einfuegen(kennung, abschnitt, zone, breite, hoehe, bilddaten)` — Ein Bild (Größe in Bildpunkten) in die Kopf- (``kopf``) oder Fußzeile (``fuss``) des Abschnitts legen; → die Id des Objekts,
- `bilder_der_zeile(kennung, abschnitt, zone)` — Die Ids der Bilder und Objekte in der Kopf- bzw. Fußzeile des Abschnitts, in Stapelreihenfolge.

### `framework/befehle/kopffuss/menues.py`

Klappen (Pfeilmenüs) des Kontext-Reiters „Kopf- und Fußzeile“ als Datenbeschreibung. Die Oberfläche baut daraus die Menüs.

- `gruppe(bearbeitung_aktiv)`
- `zone(zone_name)`
- `linie()`
- `einstellungen()`

### `framework/befehle/kopffuss/typen.py`

Eigene, unveränderliche Datentypen der Funktion „Kopf- und Fußzeile“ für die Oberfläche.

- **class `KopfFussOptionen`**
- **class `BlattZeilen`** — Welche Kopf- und Fußzeile ein Blatt trägt: die Feldnamen der Seiteneinrichtung (``header``, ``first_footer``, ``even_header`` …),
- **class `MenueEintrag`** — Ein Eintrag einer Klappe als Daten: ``aktion`` ist ein Name für ``KopfFussBefehle.ausfuehren``; ohne ``text`` ist es ein Trenner.
  - `ist_trenner()`

### `framework/befehle/kopffuss/zeilen.py`

Kopf- und Fußzeile eines Abschnitts als Text mit Ausrichtung setzen (Fenster „Kopf- und Fußzeile“) und die Seitenzahl in die Fußzeile

- `_sitzung(kennung)`
- `_ersetzen(s, abschnitt, seite)`
- `zeile_setzen(kennung, abschnitt, zeile, text, ausrichtung)` — Die Zeile (einer der Namen aus ``ZEILEN``) des Abschnitts durch Text mit Ausrichtung ersetzen; ``False``, wenn der Kern ablehnt.
- `blatt_zeilen(kennung, abschnitt, blatt)` — Die Kopf- und Fußzeile, die das Blatt ``blatt`` (ab 0) mit der Einrichtung des Abschnitts trägt (erste Seite anders, gerade Seiten anders),
- `seitenzahl_loeschen(kennung, abschnitt, art, blatt)` — Seitenzahl entfernen: ``art`` „dokument“ (alle Abschnitte), „abschnitt“, „aktuelle“ (nur Blatt ``blatt``, ab 0), „auf“ (bis einschließlich)
- `seitenzahl_einfuegen(kennung, abschnitt)` — Die Seitenzahl in die Fußzeile des Abschnitts setzen: eine leere Fußzeile bekommt sie mittig, sonst wird sie angehängt.

## `framework/befehle/korrektur`

### `framework/befehle/korrektur/__init__.py`

Tür des Pakets ``framework.befehle.korrektur``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/befehle/korrektur/anbieter.py`

Einstellungs-Anbieter für den Korrekturdienst: das Farmwork meldet ihn beim Dienst an, der Dienst fragt nur ihn (und kennt das Farmwork nicht).

- **class `KorrekturEinstellungenAnbieter`**
  - `__init__(einstellungen)`
  - `thema()`
  - `thema_setzen(name)`
  - `schalter(name, vorgabe)`
  - `schalter_setzen(name, wert)`
  - `pruefer_aktiv(name)`
  - `konsens_gegenprobe()`
  - `vorschlaege_anzeigen()`
  - `get_bool(schluessel, vorgabe)`

### `framework/befehle/korrektur/einstellungen.py`

Einstellungen der Funktion „Korrektur“ (Schreibhilfe): Schlüssel, Vorgaben, Lesen und Ändern.

- `schalter(e, name, vorgabe)`
- `schalter_setzen(e, name, wert)`
- `pruefer_aktiv(e, name)`
- `vorschlaege_anzeigen(e)`
- `konsens_gegenprobe(e)`
- `thema(e)`
- `thema_setzen(e, name)`
- `pruefsprache(e)`
- `pruefsprache_setzen(e, kennung)`

### `framework/befehle/korrektur/vorschlaege.py`

Vorschläge für ein unbekanntes Wort (Wörterbuch und Klang). Gesucht wird im Kern; die Oberfläche erhält eine unveränderliche Folge.

- `vorschlaege_fuer(wort, hoechstens, eigenes)` — Bis zu ``hoechstens`` Vorschläge für ``wort``; ``eigenes``: das selbst gelernte Wort zu dieser Schreibweise (leer: keines), es steht dann vorn.

## `framework/befehle/objekte`

### `framework/befehle/objekte/__init__.py`

Tür des Pakets ``framework.befehle.objekte``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/befehle/objekte/bildeffekte.py`

Bildeffekte (Schatten, Spiegelung, Leuchten, weiche Kanten, 3D-Format, 3D-Drehung): Vorgabewerte und Auswahllisten. Die Fachdaten liegen im Kern; die

- `_wert_aus_kern(w)`
- `_aus_kern(fx)` — Entkoppelte, unveränderliche Kopie der Effektdaten des Kerns.
- `vorgabe()` — Die Vorgabewerte je Effekt (``schatten``, ``reflektion``, ``leuchten``, ``weich``, ``d3``, ``drehung``).

### `framework/befehle/objekte/deckblatt.py`

Deckblätter: die Namen der Gestaltungen in der Reihenfolge der Galerie. Die Fachdaten liegen im Kern; die Oberfläche erhält unveränderliche Werte.

- `entfernen(kennung)` — Nimmt das Deckblatt des Dokuments heraus (ein Rückgängig-Schritt). → ``False``, wenn es keines gab oder das Dokument schreibgeschützt ist.
- `felder_formate(name, blatt_b, blatt_h, quer, oben_px, links_px, rechts_px)` — Die Textfelder der Gestaltung ``name`` für ein Blatt ``blatt_b`` × ``blatt_h`` (Bildpunkte): je Feld (Text, Absatzformat, Zeichenformat), so dass
- `gruppe(name)` — Die Gruppe der Galerie, zu der die Gestaltung ``name`` gehört.

### `framework/befehle/objekte/diagrammformat.py`

Format der Diagrammteile und Textfelder: Auswahllisten (Strichtypen, Pfeile, vertikale Ausrichtung). Die Fachdaten liegen im Kern; die Oberfläche

- `strich_schluessel(art)` — Der Schlüssel der Auswahl ``STRICHTYPEN`` zu einer gespeicherten Strichart (ältere Dokumente: ``gepunktet`` …).

### `framework/befehle/objekte/freie_objekte.py`

Freie Objekte (Textfeld, WordArt, Form, Bild): Vorgaben neuer Objekte, Verknüpfung von Textfeldern und die Angaben, die gespeichert werden. Die

- `ist_verknuepft(kennung, schluessel)` — Gehört das Textfeld ``schluessel`` zu einer Kette verknüpfter Textfelder (hat es einen Vorgänger oder einen Nachfolger)?
- `hat_nachfolger(kennung, schluessel)` — Fließt der Text des Textfelds ``schluessel`` in ein nächstes Feld weiter?
- `ohne_hilfsangaben(schluessel)` — Von den Schlüsseln der Angabe eines freien Objekts die, die gespeichert werden (Hilfsangaben der Anzeige entfallen).

### `framework/befehle/objekte/muster.py`

Muster der Schattierung und der Musterfüllung: Auswahlliste und Anzeigenamen. Die Fachdaten liegen im Kern; die Oberfläche erhält unveränderliche Werte.

- `name_von(schluessel)` — Der Anzeigename eines Musters (unbekannte Schlüssel bleiben, wie sie sind).

### `framework/befehle/objekte/objektangaben.py`

Angaben der Objekte eines Dokuments für die Bedienung: die „Angabe“ eines frei positionierten Objekts (Wörterbuch mit Lage, Größe und Gestaltung)

- `_sitzung(kennung)`
- `angabe(kennung, objekt_id)` — Die Angabe des frei positionierten Objekts (unveränderliche Kopie); ``None``, wenn es das Objekt nicht gibt.
- `angabe_speichern(kennung, objekt_id, neue_angabe, bilder)` — Schreibt die Angabe eines freien Objekts zurück, mit den dafür bereitgelegten Bildern (Name → Daten), in einem Schritt.
- `inline_gewaehlt(kennung)` — Id des Objekts im Text, das die Auswahl genau umfasst (ein Zeichen), sonst ``None``.
- `inline_der_auswahl(kennung)` — Ids der Objekte im Text, wenn die Auswahl nur aus Objekten (und Leerraum) besteht; sonst ``None``.
- `inline_an(kennung, absatz_id, stellen)` — Ids der Objekte im Text des Absatzes, die an einer der Zeichenstellen ``stellen`` stehen, in Textreihenfolge.
- `textfelder(kennung)` — Alle freien Textfelder des Dokuments: (Schlüssel ``("o", Id)``, Angabe) in Dokumentreihenfolge — frisch aus dem Modell gelesen.

### `framework/befehle/objekte/schnelltabelle.py`

Schnelltabellen (Einfügen ▸ Tabelle ▸ Schnelltabellen): Die Tabelle entsteht im Kern, im Dokument der Kennung.

- `einfuegen(kennung, name)` — Fügt die Schnelltabelle ``name`` an der Schreibmarke ein; ``False``, wenn der Kern ablehnt.

### `framework/befehle/objekte/smartart.py`

SmartArt: Abfragen und Befehle auf den Daten eines SmartArt. Die Fachlogik (Knotenbaum, Katalog) liegt im Kern. Die Daten gehen als schreibgeschützte

- `katalog()` — Layouts, Farbschemata, Mustertexte, Hierarchien und Formenstile.
- `einfuegen_daten(daten)` — Die Daten, mit denen ein SmartArt eingefügt wird (``daten`` = Daten oder der Schlüssel eines Katalogeintrags).
- `knoten_von(daten)`
- `text_aus_knoten(knoten)`
- `knotentext(knoten)` — Text eines Knotens mit seinen Aufzählungspunkten.
- `knoten_index(knoten, ident)`
- `knoten_gewaehlt(daten)`
- `knoten_waehlbar(daten, ident)`
- `knoten_text(daten, ident)`
- `text_gegen_knoten(daten, neu)` — Ein neuer ``text`` ohne Knoten ersetzt die Knoten nur, wenn er vom Text der vorhandenen abweicht; → die angepassten neuen Angaben.
- `format_mischen(fmt, angaben)`
- `format_lesen(daten)`
- `kann(daten, was, richtung)`
- `form_einfuegen(knoten, ident, wie)`
- `level(knoten, ident, richtung)`
- `verschieben(knoten, ident, richtung)`
- `aufzaehlung(knoten, ident)`

### `framework/befehle/objekte/tabellenzustand.py`

Zustand der Schreibmarke gegenüber einer Tabelle: entscheidet, ob die Minileiste Tabellen- oder Textfunktionen anbietet.

- `tabellen_zustand(kennung)` — ``aussen``, ``text_in_zelle``, ``mehrere_zellen``, ``ganze_tabelle``, ``einzelzelle_ganz`` oder ``nur_lesen``.
- `ganze_tabelle_gewaehlt(kennung)` — ``True``, wenn die Auswahl alle Zellen der Tabelle an der Schreibmarke umfasst.
- `tabellenmodus(kennung, rechtsklick, per_griff)` — ``True``, wenn Tabellenfunktionen (Einfügen/Löschen, Rahmen, Schattierung …) angeboten werden.

### `framework/befehle/objekte/wasserzeichen.py`

Wasserzeichen: Auswahllisten und Standardwerte des Einfügen-Fensters. Gezeichnet wird vom Kern; die Oberfläche erhält unveränderliche Werte.

- `da(w)` — Ob das Wasserzeichen etwas zeigt (Text oder Bild).

### `framework/befehle/objekte/wordart.py`

WordArt und Texteffekte: Vorgaben, Auswahllisten und die Umwandlung der Effekte in den Text des Zeichenformats. Die Fachdaten liegen im Kern; die

- `_wert_aus_kern(w)`
- `_aus_kern(fx)` — Entkoppelte, unveränderliche Kopie eines Effekts des Kerns.
- `_wert_zum_kern(w)`
- `_zum_kern(e)` — Der Effekt im Format des Kerns (neue Kopie).
- `schatten_vorgaben()` — Außen, Innen und Perspektive: Name, Schatten und Abschnitt.
- `reflektion_vorgaben()` — Name und Spiegelung.
- `leuchten_vorgaben()` — Name und Leuchteffekt.
- `wordart_vorgaben()` — Name und vollständiger Effekt — die Formatvorlagen des WordArt-Menüs.
- `hat_effekt(fx)`
- `als_text(fx)` — Die Effekte, die der Kern zeichnet, als Text für das Zeichenformat (leer: keine).
- `aus_text(text)` — Die Effekte aus dem Text des Zeichenformats.

## `framework/befehle/ueberpruefen`

### `framework/befehle/ueberpruefen/__init__.py`

Tür des Pakets ``framework.befehle.ueberpruefen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/befehle/ueberpruefen/aenderungen.py`

Befehle der nachverfolgten Änderungen: verfolgen, Markup, durchgehen, annehmen und ablehnen – für das Dokument mit der Kennung.

- `_verfolgen_setzen(s, an)`
- **class `AenderungenBefehle`**
  - `__init__(kennung, melder)`
  - `_melden(text, dauer_ms)`
  - `_frei(schutz, *arten)`
  - `verfolgen_umschalten(schutz)`
  - `verfolgt()`
  - `markup_umschalten()`
  - `markup_an()`
  - `_springe(delta)`
  - `springen(delta)`
  - `entscheiden(von, bis, annehmen)` — Die Änderung zwischen den Stellen ``von`` und ``bis`` annehmen oder ablehnen.
  - `am_zeiger_entscheiden(annehmen, schutz)`
  - `alle_entscheiden(annehmen, schutz)`
- `_abschliessen(s, von, bis, annehmen)`

### `framework/befehle/ueberpruefen/anzeige.py`

Anzeige zur Überprüfung: mit oder ohne Markup, oder das Original ohne die verfolgten Änderungen (schreibgeschützt).

- **class `AnzeigeBefehle`**
  - `__init__(kennung, vorschau)`
  - `index()` — Welche Anzeige gerade gilt (Index in ``ANZEIGEN``).
  - `setzen(index)` — Was das Dokumentfenster zeigt: mit oder ohne Markup, oder das Original ohne die verfolgten Änderungen.

### `framework/befehle/ueberpruefen/einstellungen.py`

Einstellungen der Funktion „Überprüfen“: Darstellung des Markups in Sprechblasen.

- `ballons(e)`
- `ballons_setzen(e, wert)`

### `framework/befehle/ueberpruefen/kommentare.py`

Befehle der Kommentare: durchgehen, am Zeiger löschen, alle löschen – für das Dokument mit der Kennung, über den Änderungsrahmen.

- **class `KommentareBefehle`**
  - `__init__(kennung, melder)`
  - `_melden(text, dauer_ms)`
  - `neu_erlaubt(schutz)` — Ein neuer Kommentar ist nur ohne Schreibschutz erlaubt; sonst Hinweis in der Statusleiste.
  - `springen(delta)`
  - `am_zeiger_loeschen()`
  - `vorhanden()`
  - `alle_loeschen()`

### `framework/befehle/ueberpruefen/markup.py`

Befehle des Markups: Filter (Kommentare, Einfügungen, Bearbeiter, Zeiten), Zustände der Klappen und das Entscheiden über angezeigte Änderungen.

- **class `MarkupBefehle`**
  - `__init__(kennung, einstellungen, melder)`
  - `_melden(text, dauer_ms)`
  - `_aenderungen()`
  - `hat_kommentare()`
  - `hat_aenderungen()`
  - `kommentar_am_zeiger()`
  - `markup_an()`
  - `filter()`
  - `filter_setzen(**werte)`
  - `bearbeiter_namen()`
  - `zeiten()`
  - `bearbeiter_umschalten(name)`
  - `ballons()`
  - `ballons_setzen(wert)`
  - `entscheiden_zustand(schutz)`
  - `angezeigte_entscheiden(annehmen, schutz)`

### `framework/befehle/ueberpruefen/noten.py`

Befehle der Fuß- und Endnoten: neue Note anlegen und Noten durchgehen – für das Dokument mit der Kennung.

- **class `NotenBefehle`**
  - `__init__(kennung)`
  - `neu(art)` — Setzt das Zeichen der Note in den Text; gibt die Nummer der Note zurück (die Oberfläche öffnet damit das Notenfeld), 0 wenn es nicht geht.
  - `springen(delta, art)`

### `framework/befehle/ueberpruefen/schutz.py`

Dokumentschutz (Überprüfen ▸ Bearbeitung einschränken): Arten und Prüfung, ob ein Befehl bei einem Schutz erlaubt ist.

- `ist_geschuetzt(schutz, *arten)` — Steht ein Dokumentschutz einer dieser Arten?

### `framework/befehle/ueberpruefen/typen.py`

Eigene, unveränderliche Datentypen der Funktion „Überprüfen“ für die Oberfläche.

- **class `MarkupFilter`** — Was das Markup zeigt: Kommentare, Einfügungen und Löschungen, ausgewählte Bearbeiter (``None`` = alle), ein Tag (``None`` = alle).
- **class `EntscheidenZustand`** — Welche Einträge der Klappen „Annehmen“ und „Ablehnen“ gerade gehen.

## `framework/befehle/verweise`

### `framework/befehle/verweise/__init__.py`

Tür des Pakets ``framework.befehle.verweise``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/befehle/verweise/befehle.py`

Befehle der Funktion „Verweise“: Beschriftungen, Verzeichnisse, Textmarken, Querverweise, Index, Fuß-/Endnoten, Quellen und Zitate.

- `_frei(d)`
- **class `VerweiseBefehle`**
  - `__init__(kennung, einstellungen, melder)`
  - `_melden(text, dauer_ms)`
  - `_lesen(arbeit)`
  - `_aendern(arbeit)`
  - `_bewegen(arbeit)`
  - `beschriftung_vorbereiten()`
  - `naechste_nummer(label, zahl)`
  - `eigene_beschriftungen_speichern(eigene)`
  - `beschriftung_einfuegen(label, oben, nach, ohne, zahl)`
  - `beschriftungen_liste()`
  - `verzeichnis_einfuegen(art, opt)` — Fügt ein Verzeichnis ein (``abb``, ``index``, ``lit``, ``toc``); gibt die Zahl der Einträge zurück (0: es gab nichts aufzunehmen).
  - `verzeichnis_aktualisieren(art, fehlt_meldung)`
  - `verzeichnis_alle_aktualisieren()` — Alle Verzeichnisse des Dokuments neu schreiben; → Zahl der Zeilen.
  - `textmarken_liste(versteckte)`
  - `lesezeichen_namen(versteckte)`
  - `lesezeichen_name_gueltig(name)`
  - `lesezeichen_setzen(name)`
  - `lesezeichen_loeschen(name)`
  - `lesezeichen_gehe(name)`
  - `querverweis_ziele()`
  - `marke_sichern(ziel)` — Name der Textmarke am Ziel (legt bei Bedarf eine verborgene an).
  - `querverweis_einfuegen(ziel, wie, link, oben_unten)`
  - `index_vorbereiten()`
  - `index_markieren(eintrag, alle)`
  - `gliederungsebene()`
  - `note_springen(delta, art, titel)`
  - `quellen()`
  - `quelle_beschreibung(quelle)`
  - `zitierweise()`
  - `zitierweise_setzen(name)`
  - `quelle_neu(quelle)`
  - `quelle_aendern(tag, werte)`
  - `quelle_entfernen(tag)`
  - `zitat_einfuegen(tag)`

### `framework/befehle/verweise/einstellungen.py`

Einstellungen der Funktion „Verweise“: eigene Beschriftungsbezeichnungen.

- `eigene_beschriftungen(e)`
- `eigene_beschriftungen_setzen(e, eigene)`

### `framework/befehle/verweise/konstanten.py`

Auswahlwerte der Verweise-Fenster (Quellentypen, Zitierweisen, Inhaltsverzeichnis, Füllzeichen, Beschriftungen, Verweistypen), aus dem Programmkern

- `verweisen_auf(art)` — Die Möglichkeiten „Verweisen auf“ zu einem Verweistyp als (Schlüssel, Text).

### `framework/befehle/verweise/typen.py`

Eigene, unveränderliche Datentypen der Funktion „Verweise“ für die Oberfläche.

- **class `BeschriftungsStart`** — Ausgangswerte des Fensters „Beschriftung“.
- **class `IndexStart`** — Ausgangswerte des Fensters „Indexeintrag festlegen“.
- **class `IndexEintrag`** — Ein Indexeintrag wie im DOCX-Feld XE (Haupt- und Untereintrag, Lesung, „Siehe …“, Seitenbereich, fett/kursiv).

## `framework/dokumentverwaltung/ausgabe`

### `framework/dokumentverwaltung/ausgabe/__init__.py`

Tür des Pakets ``framework.dokumentverwaltung.ausgabe``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/dokumentverwaltung/ausgabe/textsatz.py`

Die Textsatz-Maschine der Anwendung: eine Stelle, die sagt, welche ``TextLayoutEngine`` Schriftmaße und Umbruch liefert.

- `standard_engine()` — Die Qt-freie HarfBuzz/FreeType-Engine für Kernlayout und Modellrendering.
- `engine_setzen(engine)` — Andere Engine einsetzen (Tests, Qt-freie Umsetzung); ``None`` = Standard.

### `framework/dokumentverwaltung/ausgabe/vektor_bilder.py`

Vektorbilder aus Textprogrammen (EMF und WMF, Windows-Metafiles): erkennen, Größe bestimmen und vom Kern rastern lassen – ohne Qt.

- `ist_emf(blob)`
- `ist_wmf(blob)`
- `masse_px(blob)` — Die Größe, die das Metafile auf dem Blatt haben soll (96 dpi); ``None``, wenn sie sich nicht bestimmen lässt.
- `metafile_rgba(blob, breite_px, hoehe_px)` — Das EMF oder WMF gerastert: ``(breite, hoehe, RGBA)`` – in der angegebenen Größe oder aus dem Rahmen (doppelt so fein wie 96 dpi,

## `framework/dokumentverwaltung/dateizugriff`

### `framework/dokumentverwaltung/dateizugriff/__init__.py`

Tür des Pakets ``framework.dokumentverwaltung.dateizugriff``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/dokumentverwaltung/dateizugriff/dateiformate.py`

Dateiformat-Hilfen ohne Qt: Filtertexte, Kopfprüfung, Kennwort (Ent-/Verschlüsselung), DOTX/DOCM als DOCX, sicheres Schreiben fertiger DOCX-Bytes.

- `endung_zum_filter(filter_text)` — Filtertext aus dem Speichern-Fenster → Endung (z. B. „OpenDocument-Text (*.odt)“ → „.odt“).
- `ext(path)`
- `_verschluesselt(path)`
- `_entschluesseln(path, kennwort, ziel)`
- `_kopf_pruefen(path, e)` — Ein falsch benanntes oder kaputtes Dokument wird als solches gemeldet, nicht „irgendwie“ geöffnet.
- `save_docx_daten(path, data, report, meta, sicherung, erwartet)` — Schreibt bereits gebaute DOCX-Bytes mit demselben Kennwort- und sicheren Austauschweg wie ``save``.
- `_als_docx(path, ziel)` — DOTX (Vorlage) und DOCM (mit Makros) sind DOCX-Pakete mit anderem Inhaltstyp des Hauptteils; für den DOCX-Leser wird nur
- `_verschluesseln(data, kennwort)`

### `framework/dokumentverwaltung/dateizugriff/formate.py`

Verzeichnis der Dateiformate: was Lunivo öffnen und speichern kann, was dabei unterstützt wird und was nicht.

- **class `FormatInfo`**
- `finde(endung)`
- `lesbar()`
- `speicherbar()`
- `als_markdown()` — Tabelle für Handbuch und Dokumentation (Markdown, kein HTML).

### `framework/dokumentverwaltung/dateizugriff/import_grenzen.py`

Grenzen für fremde Dokumente: werden geprüft, bevor ein Leser (DOCX, ODT, RTF) das Dokument verarbeitet.

- **class `Grenzen`**
- `_mb(n)`
- `pruefe_dateigroesse(pfad, art, grenze)` — Größe der Datei gegen die Grenze prüfen. → Größe in Byte.
- `_zu_gross(art, was)`
- `pruefe_paket(pfad, art)` — Prüft ein ZIP-Paket, bevor irgendetwas daraus gelesen wird. Wirft DocumentIOError, sonst Rückkehr ohne Wert.
- `_entpacken_zaehlen(z, info, art, grenze, rest, dtd_pruefen)` — Entpackt einen Eintrag nur zum Zählen. Prüft Größe, Gesamtgröße, Verhältnis und (bei XML) DTD/Entitäten.
- `_tiefe_pruefen(daten)`
- `sicheres_xml(daten)` — XML lesen wie ``ET.fromstring``, aber ohne DTD und Entitäten und mit Tiefengrenze. Wirft DocumentIOError.
- `lxml_parser()` — lxml-Parser für selbst gelesene Teile: keine Entitäten, kein Netz, keine DTD, keine Riesenknoten.

### `framework/dokumentverwaltung/dateizugriff/modell_laden.py`

Dateien als ``core.document.Dokument`` laden — ausschließlich über die Qt-freien Leser (DOCX, ODT, RTF, TXT).

- **class `ModellGeladen`**
- `lade_modell(path, kennwort)` — Datei laden und als Dokument liefern. Wirft ``DocumentIOError``.
- `_docx(path, endung, kennwort)` — DOCX (auch DOTX, DOCM und kennwortgeschützt) mit dem Qt-freien Leser; ohne Rückfall.

### `framework/dokumentverwaltung/dateizugriff/modell_speichern.py`

Das ``core.document.Dokument`` als Datei speichern (DOCX, ODT, RTF, TXT) über die Qt-freien Schreiber. Es gibt keinen Rückfallweg.

- `meta_aus_dokument(neu, meta)` — Das Meta-Wörterbuch der Schreiber aus den Zusatzdaten des Dokuments; Einträge, die das Dokument nicht kennt, bleiben aus ``meta`` erhalten.
- `speichere_modell(path, modell, page, meta, sicherung, erwartet)` — Wirft ``DocumentIOError``; liefert den ``IOReport`` des Schreibens.

### `framework/dokumentverwaltung/dateizugriff/sicher_schreiben.py`

Ein sicherer Schreibweg für alle Dokumentdateien (DOCX, ODT, DOC, RTF, TXT, PDF).

- `ziel(path)` — Tatsächliche Zieldatei: Verknüpfungen werden aufgelöst, damit die Verknüpfung erhalten bleibt.
- **class `SchreibKonflikt`**(DocumentIOError) — Die Zieldatei hat sich zwischen Öffnen (oder letztem Speichern) und jetzt verändert; es wurde nichts überschrieben.
- `stand(path)` — (Änderungszeit in ns, Größe) der Datei oder None — zum Erkennen fremder Änderungen.
- `fremd_geoeffnet(path)` — Beschreibung des Programms, das die Datei laut Sperrdatei offen hat (andere Programme legen „.~lock.<name>#“ an), sonst None.
- `fehlertext(e, path, vorhanden)` — Verständliche Meldung für einen Fehler beim Schreiben.
- `_umask()`
- `_fsync_datei(path)`
- `_fsync_ordner(ordner)`
- `_rest_muster(real)`
- `_reste_aufraeumen(real)` — Entfernt eigene Temp-Reste früherer, abgebrochener Speichervorgänge derselben Datei.
- `sperre(path)` — Verhindert, dass dieselbe Datei gleichzeitig zweimal gespeichert wird (im Programm und zwischen Lunivo-Fenstern).
- `sicherungs_ordner()`
- `_dokument_ordner(real)`
- `sicherungskopie(real)` — Kopiert die bisherige Fassung in den Sicherungsordner und räumt alte Kopien weg. → Pfad der Kopie.
- `sicherungen(path)` — Sicherungskopien einer Datei, neueste zuerst.
- `_ordner_aufraeumen(ordner, grenze)` — Zu viele oder zu alte Kopien eines Dokument-Ordners entfernen; ein leerer Ordner verschwindet.
- `sicherungen_aufraeumen(nur_ordner)` — Hält je Dokument höchstens SICHERUNGEN_JE_DOKUMENT Kopien und entfernt Kopien älter als SICHERUNG_TAGE.
- `_defekt(grund)`
- `_zip_pruefen(path, pflicht)`
- `_txt_pruefen(path)`
- `_odt_pruefen(path)`
- `_rtf_pruefen(path)`
- `_pdf_pruefen(kopf, ende)`
- `_docx_pruefen(path, kopf)`
- `_kopf_ende_lesen(path)` — (Größe, erste 8 Bytes, letztes KiB) der Datei.
- `pruefe_format(path, endung)` — Strukturprüfung der geschriebenen Datei. Wirft DocumentIOError, wenn sie nicht vollständig oder nicht gültig ist.
- `_ziel_pruefen(path)` — Vor dem Schreiben: (Zieldatei, Ordner, Endung-Vorgabe, vorhanden); wirft DocumentIOError bei ungültigem Ziel.
- `_stand_pruefen(real, erwartet)` — Zustand der Zieldatei in der Sperre; weicht er vom erwarteten Stand ab: SchreibKonflikt.
- `_tmp_entfernen(tmp)`
- `schreiben(path, erzeugen, *, endung, sicherung, erwartet)` — Schreibt eine Datei sicher: `erzeugen(temp_pfad)` legt die neue Fassung an, der Rest geschieht hier.
- `bytes_schreiben(path, daten, *, endung, sicherung, erwartet)`

## `framework/dokumentverwaltung/dokumentpflege`

### `framework/dokumentverwaltung/dokumentpflege/__init__.py`

Tür des Pakets ``framework.dokumentverwaltung.dokumentpflege``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/dokumentverwaltung/dokumentpflege/bausteine.py`

Textbausteine: markierter Text mit Formatierung unter einem Namen merken und später einfügen.

- `_pfad()`
- `laden()`
- `speichern(liste)`
- `standard()` — Die mitgelieferten Bausteine (Briefe, Bewerbungen …); sie lassen sich einfügen, aber nicht ändern.
- `alle()` — Mitgelieferte und eigene Bausteine (Eigene zuletzt).
- `finde_kuerzel(kuerzel)` — Der Baustein zu einem Kürzel (Eigene gehen vor den mitgelieferten).
- `hinzufuegen(name, bloecke, kuerzel)` — Merkt den Ausschnitt (``Bearbeitungssitzung.ausschnitt``: Blöcke des Dokumentmodells) unter ``name``.
- `entfernen(name)`
- `_alte_bloecke(absaetze)` — Bausteine im älteren Format (``absaetze``: Textstücke mit ``fett``, ``kursiv`` … je Absatz) als Absätze des Dokumentmodells.
- `bloecke_von(baustein)` — Die Blöcke des Bausteins mit seiner Formatierung; ``None`` für einen Eintrag ohne Blockdaten (einfacher Text).

### `framework/dokumentverwaltung/dokumentpflege/gelernt.py`

Das Gedächtnis der Prüfung: was dieser Mensch korrigiert oder stehen gelassen hat.

- **class `Gelernt`**
  - `__init__(pfad)`
  - `laden()`
  - `speichern()`
  - `wort_ebene(fund)`
  - `gewaehlt(fund)`
  - `merke_gezeigt(funde)` — Beim ausdrücklichen Prüfen: wer denselben Fund fünfmal stehen lässt, meint es so (Wort kommt in Ruhe).
  - `ki_vermerken(vorschlag, angenommen)` — Die Sicherheit (konfidenz) eines KI-Vorschlags und ob er angenommen wurde — für die Trefferquote je Sicherheitsstufe.
  - `ki_trefferquote(stufe)`
  - `vergessen()`

### `framework/dokumentverwaltung/dokumentpflege/vorlesen.py`

Vorlesen: Piper (offline, gute Stimme) wenn eingerichtet, sonst der Sprachdienst des Systems (``plattform/sprachausgabe.py``).

- **class `VorlesenFehler`**(Exception)
- `piper_programm()`
- `piper_stimmen()`
- `_abspieler()`
- `piper_da()`
- `spd_da()`
- `verfuegbar()`
- `tempo_begrenzen(tempo)`
- `tempo_piper(tempo)`
- `stimmen()` — Alle wählbaren Stimmen: zuerst Piper, dann die deutschen des Sprachdienstes.
- `beenden()`
- `vorlesetext(dok, von, bis)` — Der Text des Dokuments (``Dokument``) von ``von`` bis ``bis`` (Stellen im Rohtext) zum Vorlesen. Bilder mit Beschreibung werden angesagt
- `lies_vor(text, stimme, tempo)`

### `framework/dokumentverwaltung/dokumentpflege/wiederherstellung.py`

Automatische Wiederherstellung.

- `recovery_dir()`
- **class `RecoveryEntry`**
  - `meta_path()`
- `new_token()`
- `paths(token)`
- `write_meta(token, original, title)`
- `discard(token)`
- `pending(exclude)`
- `zwischenstand(token, title, tage)` — Legt eine Kopie der Sicherung unter staende/ ab und löscht Kopien, die älter als `tage` sind.

## `framework/dokumentverwaltung/integrationen`

### `framework/dokumentverwaltung/integrationen/__init__.py`

Tür des Pakets ``framework.dokumentverwaltung.integrationen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/dokumentverwaltung/integrationen/languagetool.py`

LanguageTool als zweite Meinung (eigener Java-Prozess, nur auf diesem Rechner, 127.0.0.1).

- **class `LanguageToolFehler`**(Exception)
- `ordner()`
- `laeuft(port)`
- `jar_finden()`
- `fremd_erlauben(port)` — Erlaubt (``port``) oder verbietet (None) die Nutzung eines bereits laufenden lokalen LanguageTool-Dienstes auf diesem Port.
- `eigener_prozess_laeuft()`
- `status()` — Wer bedient die Prüfung? Für Anzeige und Datenschutzhinweis: ``art`` ist „eigen“, „fremd“ oder „keiner“.
- `verfuegbar(port)` — Gibt es einen Weg, zu prüfen: eigener Prozess startbar (Jar und Java) oder ausdrücklich erlaubter lokaler Dienst?
- `_freier_port()`
- `starten(port, warte_s)` — Stellt sicher, dass ein vertrauenswürdiger Dienst läuft. → Portnummer. Ohne ``port`` wählt das System einen freien.
- `pruefe(text, sprache, port)` — → Funde im selben Format wie die eigene Prüfung (von, bis, alt, neu, grund, art).
- `beenden()` — Beendet den selbst gestarteten Prozess (nie einen fremden Dienst).

### `framework/dokumentverwaltung/integrationen/verzeichnis.py`

Verzeichnis der Anbindungen an andere Programme und Dienste — eine Stelle, die für jede sagt, was sie ist, wohin Daten gehen und was erst

- **class `Integration`**
- `_languagetool(_k)`
- `_vorlesen(_k)`
- `_argos(_k)`
- `_ki(k)`
- `_mcp(k)`
- `uebersicht(kontext)` — Für die Datenschutzanzeige: je Integration Name, Art, Zustand, Datenweg und Zustimmung.

## `framework/dokumentverwaltung`

### `framework/dokumentverwaltung/kernorte.py`

Meldet dem Kern die Orte an, die er braucht (Programmdaten, Vorlagenordner, Schriftordner); der Kern liest nicht aus ``system``.

- `anmelden()`

## `framework/ereignisse`

### `framework/ereignisse/__init__.py`

Tür des Pakets ``framework.ereignisse``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/ereignisse/ereignissteuerung.py`

Melder: Die Oberfläche abonniert Ereignisse ausschließlich hier; das Framework meldet sie. Rückrufe sind einfache Python-Funktionen.

- **class `Melder`**
  - `__init__()`
  - `abonnieren(art, empfaenger)` — Meldet ``empfaenger`` für eine Art an; → Nummer des Abonnements (zum Abmelden mit ``abmelden``).
  - `abmelden(nummer)` — Beendet das Abonnement mit der Nummer; ein unbekanntes oder schon beendetes wird übergangen.
  - `melden(ereignis)`

## `framework/ki`

### `framework/ki/__init__.py`

KI-Ebene: Anbieter, Aufgaben, Dienst.


## `framework/ki/anbieter`

### `framework/ki/anbieter/__init__.py`

Tür des Pakets ``framework.ki.anbieter``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/ki/anbieter/argos.py`

Lokale Offline-Übersetzung mit argostranslate. Der Text verlässt den Rechner nie.

- `code_fuer(sprache)`
- `erkenne_sprache(text)` — Einfache Erkennung (Schrift, dann Stoppwörter). Bei Unklarheit Deutsch.
- `_fehler(text)`
- `_bibliothek()` — (package, translate) oder None, wenn argostranslate fehlt. Speicherort der Pakete vorher auf einen beschreibbaren Ordner legen.
- `_mitgelieferte_installieren(package)` — Beim ersten Bedarf einmalig alle .argosmodel-Dateien aus den Suchorten installieren (bereits Installierte überspringt Argos nicht,
- `_suche(translate, von, nach)` — Übersetzer von→nach, direkt oder über Englisch; sonst None.
- `uebersetze(text, sprache, quelle)` — {"text": …, "methode": "Lokal"} oder {"fehler": …}. ``sprache`` ist der deutsche Name (oder ISO-Code) der Zielsprache.
- `_name(code)`
- `installierte_richtungen()` — Bereits installierte Richtungen: [{"von", "nach", "name"}]. Leer, wenn Argos fehlt. Kein Netz.
- `verfuegbare_richtungen()` — Noch nicht installierte Richtungen aus dem Argos-Paketindex: {"richtungen": [{"von","nach","name","groesse_mb"}]} oder {"fehler"}.
- `richtung_installieren(von, nach)` — Lädt das Paket von→nach herunter und installiert es. Nur auf ausdrücklichen Wunsch, im Hintergrund; nie automatisch.
- `_netzfehler(e)`

### `framework/ki/anbieter/ki_bildgenerierung.py`

Bild aus Text: nur eigene Anbieter mit „Bilder“, OpenAI-Schnittstelle POST <URL>/images/generations.

- `anbieter_pruefen(konfig, modell)` — (Anbieter, None) oder (None, Fehler).
- `_bild_aus(a, daten)`
- `_http_fehler(a, e)`
- `erzeugen(a, beschreibung)`

### `framework/ki/anbieter/ki_claude.py`

Claude (Anthropic-API): Anfrage bauen, senden, Antwort und Fehler lesen. Die Adresse kommt vom Aufrufer (``ki.CLAUDE_URL``).

- `cent_fuer(modell, verbrauch)`
- `_ausgabe_einstellungen(modell, bauplan, optionen)`
- `bitte_bauen(anweisung, text, bauplan, modell, optionen)`
- `_meldung(e)`
- `fehler_http(e)`
- `antwort_lesen(daten, modell)`
- `anfrage(url, schluessel, anweisung, text, bauplan, modell, optionen)`

### `framework/ki/anbieter/ki_eigen.py`

Eigener Anbieter (OpenAI-kompatible Schnittstelle): Anfrage bauen, senden, Antwort lesen.

- `_optionen_uebernehmen(bitte, o)`
- `bitte_bauen(a, anweisung, text, bauplan, optionen)`
- `antwort_lesen(daten)`
- `_senden(a, bitte)`
- `anfrage(a, anweisung, text, bauplan, optionen)`

### `framework/ki/anbieter/ki_ollama.py`

Ollama (läuft auf diesem Rechner): Tempo-Einstellungen, Anfrage bauen, senden, Antwort und Strom (NDJSON) lesen.

- `_leer()`
- `keep_alive_begrenzen(wert)`
- `num_thread_begrenzen(wert)` — 0 = automatisch; sonst 1 bis zur Zahl der logischen Kerne dieses Rechners.
- `num_ctx_begrenzen(wert)`
- `num_predict_fuer(eingang_zeichen, chat, denkt, gesetzt)` — Antwortgrenze: ausdrücklich gesetzt (Chat-Einstellung) gilt immer; sonst Chat 1024, Überarbeitung nach Länge des Eingangs
- `num_ctx_fuer(eingestellt, zeichen, vorhersage)` — Eingestellte Größe, aber nie kleiner als Gespräch plus Antwort brauchen — der Verlauf wird nie abgeschnitten.
- `_optionen_bauen(o, einst, zeichen, denkt)`
- `bitte_bauen(modell, anweisung, text, bauplan, o, einst, strom)`
- `_http_fehler(e, bitte, modell)` — Fehlertext als Wörterbuch; None = „think“ wurde entfernt, noch einmal senden.
- `antwort_lesen(daten)`
- `_senden(url, bitte, strom, abbruch, modell)`
- `anfrage(url, einst, anweisung, text, bauplan, modell, optionen)` — ``einst``: Chat-Einstellungen (keepAlive/numCtx/numThread/streaming gelten für alle Ollama-Aufgaben).
- `_abgebrochen(abbruch)`
- `_json_teil(zeile)` — Eine Zeile des Stroms als Wörterbuch; leere, kaputte und fremde Zeilen sind None.
- **class `_Strom`** — Sammelt den Text des Stroms; ``strom(text)`` bekommt den bisherigen Text (ohne Grübeln), gedrosselt.
  - `__init__(strom)`
  - `zeile(zeile)` — Fehler als Wörterbuch, sonst None.
  - `_inhalt(teil)`
  - `ergebnis()`
- `strom_lesen(r, strom, abbruch)` — Liest die Antwortzeilen (NDJSON) von Ollama; ``abbruch`` (threading.Event) beendet die Verbindung sofort.

### `framework/ki/anbieter/ki_transport.py`

Gemeinsames der Anbieter-Anfragen: HTTP-Aufruf, Antwort als Wörterbuch, Nachrichten- und Bildformat, Denkstufe, Stoppwörter.

- `json_dict(r)` — Antwort eines Anbieters als Wörterbuch. Alles andere (kein JSON, keine Zeichenfolge, Liste statt Objekt) ist ein ValueError und wird als
- `post(url, kopf, body, timeout)` — Sendet über ``ki._post`` (so bleibt der Transport für Tests und Anbindungen austauschbar).
- `post_roh(url, kopf, body, timeout)`
- `bearer_kopf(schluessel)` — Kopfzeile für OpenAI-kompatible Anbieter (leer, wenn kein Schlüssel eingetragen ist).
- `stufe(optionen)`
- `stopp_liste(optionen)`
- `erste_nachricht(daten)` — ``choices[0].message`` einer OpenAI-kompatiblen Antwort, sonst ein leeres Wörterbuch.
- `json_nach_marken(roh)` — JSON aus einer Modellantwort, auch wenn sie in ```-Marken steht.
- `ohne_gruebeln(roh)`
- `bild_block(b, anbieter)` — Ein Bildanhang im Format des Anbieters: „claude“, „ollama“ oder „openai“ (eigene Anbieter). ``b["b64"]`` ist beim Senden schon gelesen.
- `_bild_inhalt(text, bilder, anbieter)`
- `nachricht(z, anbieter, letzte)`
- `nachrichten(text, anbieter)`
- `bilder_lesen(verlauf)` — Liest und kodiert (Base64) nur die Bilder der LETZTEN Nachricht, erst beim Senden. Liefert (Kopie des Verlaufs, Fehlertext).

### `framework/ki/anbieter/mcp.py`

MCP-Server (Model Context Protocol) über die Standard-Ein-/Ausgabe: Werkzeuge auflisten und aufrufen.

- **class `McpFehler`**(Exception)
- **class `McpClient`**
  - `__init__(befehl)`
  - `_starten()`
  - `_neu()`
  - `_lesen()`
  - `_senden(nachricht)`
  - `_antwort(nr)`
  - `werkzeuge()` — [{name, description, inputSchema}] des Servers.
  - `aufrufen(name, argumente)`
  - `schliessen()`
- `pruefen(befehl)` — Verbindung testen: die Werkzeuge des Servers (für „Testen“ im Fenster KI-Einstellungen).
- `art_des_werkzeugs(werkzeug)` — Grobe Einstufung eines Werkzeugs für die Rückfrage: „lesen“, „schreiben“, „löschen“, „netzwerk“ oder „unbekannt“.

### `framework/ki/anbieter/modellfaehigkeit.py`

Was ein KI-Modell kann und was erlaubt ist — reine Logik ohne Qt. Schicht 1: kennt weder Dienst noch Oberfläche.

- `denkstufe(schluessel)`
- `claude_faehig(modell)` — (denken, bild) für ein Claude-Modell.
- `bildtyp_aus_inhalt(kopf)` — Medientyp nach den ersten Bytes der Datei (nicht nach der Endung).
- `bild_pruefen(pfad)` — Prüft einen Bildanhang. Liefert {pfad, typ, bytes} oder {fehler}.
- `werkzeug_erlaubt(modus, art)` — Darf ein Werkzeug dieser Art ohne Rückfrage laufen? Nur im Modus „automatisch“ und nur für Lesen und Schreiben.

## `framework/ki/chat`

### `framework/ki/chat/__init__.py`

Tür des Pakets ``framework.ki.chat``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/ki/chat/chat_antwort.py`

Chat-Antwort der KI in Einleitung, Kern (der eigentliche Text) und Erklärung teilen. Reine Logik, ohne Qt.

- `_ohne_marke(text)`
- `teilen(text)` — (einleitung, kern, erklaerung); alle drei zusammen ergeben bis auf Marker und Leerraum den Text.
- `strom_text(teil)` — Zwischentext einer laufenden Antwort ohne Marker, auch ohne halb eingetroffene Marker am Ende.
- `felder(text)` — Die Felder ``einleitung``, ``kern``, ``erklaerung`` für eine Nachricht.
- `kern_von(nachricht)` — Kern einer Nachricht; ältere Nachrichten ohne Felder: der ganze Text.

### `framework/ki/chat/chat_bezug.py`

Woran sich eine Chat-Antwort bezieht (Markierung/Schreibmarke zum Sendezeitpunkt) und ob sie noch passt. Reine Logik, ohne Qt.

- `bezug_bauen(von, bis, markiert, revision, alt, kennung, ganz)` — Die Stelle im Text zum Sendezeitpunkt. ``kennung``: das Dokument (Kennung des Frameworks) – keine Objekte der Oberfläche.
- `bezug_angewendet()` — Marke für Aktionen, die ihr Ergebnis selbst schon ins Dokument geschrieben haben (Wirkung „ersetzen“/„anhängen“).
- `bezug_pruefen(bezug, revision_jetzt, kennung_jetzt)` — (ok, Grund). Dasselbe Dokument (Kennung) und dieselbe Revision wie beim Senden.
- `vorschau_stuecke(alt, neu)` — Alt → neu als Stücke (art, text); art: „gleich“, „entfernt“, „neu“. Ohne Farben und Markup.
- `_aehnlichkeit(alt, neu)` — Wortähnlichkeit 0..1 (Wörter und Zwischenräume wie in ``ki_diff``).
- `ersetz_schritte(alt, neu)` — Ersetzen als Wortänderungen [(von, bis, text)] in „alt“-Zeichenstellen, von hinten nach vorn — so bleibt die Formatierung des Dokuments
- `vorher_der_nachricht(nachricht, bezug)` — Text der Stelle zum Fragezeitpunkt, mit dem die Antwort verglichen wird: die Markierung (``alt``); ohne Markierung der ganze Dokumenttext (``ganz``),
- `vorschau_der_nachricht(nachricht, bezug)` — Stücke Kern gegen die Stelle aus ``vorher_der_nachricht``; None, wenn es keine gibt. Prüft nicht, ob der Bezug noch passt.
- `vorschau_einfuegen(neu)` — Einfache Vorschau fürs Einfügen: nur der neue Text.

### `framework/ki/chat/chat_modell.py`

Zustand des KI-Chats ohne Oberfläche: Nachrichten, Phase, Anfragekennung, Gesprächsliste. Schicht 1 — kennt weder Dienst noch Qt.

- `fehler_objekt(text)` — Aus einer Fehlermeldung des Dienstes {titel, art, text}; ``art`` steuert die Darstellung.
- `gespraechstitel(text)`
- **class `ChatModell`**
  - `__init__()`
  - `phase()`
  - `titel()`
  - `verlauf()` — Was an die KI geht: ohne Fehler, im Format des Dienstes.
  - `_neu(rolle, text, cent, fehler, bilder, bezug)`
  - `anfrage(text, bilder, bezug)` — Nutzernachricht (mit geprüften Bildanhängen {pfad, typ, bytes}) aufnehmen und eine Anfrage beginnen; liefert deren Kennung.
  - `beginnen(bezug)`
  - `teil_setzen(kennung, text)` — Zwischenstand der Antwort; veraltete Anfragen werden verworfen.
  - `antwort(kennung, text, cent, zusatz)`
  - `fehler(kennung, text)`
  - `aktion(name, text, cent, bezug)` — Ergebnis einer Schnellen KI-Aktion: Verlauf und Anzeige führen dieselben zwei Nachrichten.
  - `bezug_von(index)` — Bezug der KI-Nachricht ``index`` (None, wenn es keinen gibt).
  - `index_von_nr(nr)` — Aktueller Platz der Nachricht mit Kennung ``nr`` (None, wenn sie nicht mehr im Gespräch ist; Nachrichten ohne Feld haben keine).
  - `abbrechen()` — Die Antwort der laufenden Anfrage wird nicht mehr angenommen.
  - `wiederholen()` — Letzte Nutzernachricht erneut senden: davor liegende Antwort/Fehler fällt weg. Liefert den Text oder None; danach ``beginnen()``.
  - `neues_gespraech()`
  - `gespraech_laden(index)`

### `framework/ki/chat/chat_vorschlaege.py`

Welche Aufgaben der Chat vorschlägt — je Zustand (Markierung / Dokument / leeres Dokument). Schicht 1: nur Daten aus ``ki``, kein Qt.

- `_eintrag(id_, konfig)`
- `chat_vorschlaege(auswahl, leer, konfig)` — Immer die zehn Chips der Vorlage. Jeder Eintrag: {id, titel, anweisung, aktiv, hinweis}; ``aktiv`` ist False, wenn der Chip Text braucht und das Dokument leer

### `framework/ki/chat/ki_chat_kontext.py`

Was dem Chat vor dem Senden mitgegeben wird: Systemtext mit Dokument, Websuche, Dokumentensuche, Bildanhänge; und die Nachbearbeitung der Antwort.

- `system_text(ki, dokumenttext)`
- `sperre(ki, modell, verlauf, dokumenttext, markiert)` — Fehlende Zustimmung (Text, dann Bildinhalt) als Wörterbuch, sonst None. ``markiert``: nur die Markierung geht raus.
- `bilder(ki, modell, verlauf)` — (Verlauf mit gelesenen Bildern, Fehler oder None). Lesen und Base64 erst hier, im Arbeitsfaden.
- `websuche(ki, verlauf)` — (Zusatz für den Systemtext, Notiz für den Benutzer).
- `dokumentensuche(ki, verlauf, modell)` — (Zusatz für den Systemtext, Notiz, Fundstellen).
- `abschliessen(r, quellen, notiz)` — Kürzungshinweis, Fundstellen und Notiz als eigene Felder (``kuerzung``, ``fundstellen``, ``notiz``) neben ``text`` legen.

## `framework/ki/dienst`

### `framework/ki/dienst/__init__.py`

Tür des Pakets ``framework.ki.dienst``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/ki/dienst/assistent_lauf.py`

Fortlaufende KI-Assistenten: reine Regeln ohne Qt — wann ein Absatz neu geschickt wird, wie gedrosselt wird, was ein Ergebnis wert ist.

- `verzoegerung_begrenzen(wert)`
- `absatz_geaendert(zuletzt, jetzt)` — Lohnt eine Anfrage? Nur wenn der Absatz lang genug ist und sich gegenüber dem zuletzt gesendeten Stand wirklich geändert hat.
- `eingabe_kuerzen(text)`
- `ergebnis_wirkt(alt, neu)` — Leer oder (bis auf Leerraum) gleich dem Eingang: keine Wirkung.
- `trenne_begruendung(text)` — (geänderter Text, Begründung); ohne Trenner ist die Begründung leer.
- **class `Drossel`** — Mindestabstand und Höchstzahl je Stunde; die Uhr ist austauschbar (Tests).
  - `__init__(abstand, je_stunde, uhr)`
  - `warten_noch()` — Sekunden bis zur nächsten erlaubten Anfrage (0 = jetzt); ``float('inf')`` heißt: Stundengrenze erreicht.
  - `erlaubt()`
  - `gesendet()`
  - `stundengrenze()`

### `framework/ki/dienst/ki.py`

Die KI-Ebene: Korrigieren, Vorschläge, Übersetzen, Zusammenfassen, Text bearbeiten, Chat.

- `als_geld(cent)`
- **class `KI`**
  - `__init__(konfig, gelernt)`
  - `modell(aufgabe)`
  - `verfuegbar()`
  - `verfuegbar_fuer(aufgabe)` — Wie ``verfuegbar``, aber für das Modell der Aufgabe: argos: und auto: gehen auch ohne Standardmodell (lokal).
  - `schickt_nach_aussen(modell)` — Name des Empfängers, wenn der Text das Gerät verlässt — sonst None.
  - `_ollama_faehigkeiten(name, warten)` — Fähigkeiten laut Ollama (/api/show → capabilities), mit Zwischenspeicher. ``warten=False``: nur aus dem Speicher, sonst im
  - `_ollama_faehigkeiten_holen(name)`
  - `faehigkeit(modell, warten)` — (denken, bild) für die Modellkennung (claude-…, ollama:…, eigen:…). Mit ``warten=False`` nie blockierend.
  - `kann_bild(modell)` — Für die Oberfläche: nie blockierend; während die Abfrage bei Ollama läuft (oder scheitert) False.
  - `kann_denken(modell)`
  - `websuche_ziel()` — Wohin die Frage der Websuche geht, wenn das nicht dieser Rechner ist (Brave oder eine nicht lokale Adresse), sonst None.
  - `zustimmung_fehlt(modell, umfang)` — Sperre an der Sendestelle: Geht der Text an einen Dienst außerhalb dieses Rechners und liegt dafür keine Einwilligung vor, kommt eine
  - `anfrage(anweisung, text, bauplan, modell, optionen)`
  - `_claude(anweisung, text, bauplan, modell, optionen)`
  - `_ollama(anweisung, text, bauplan, modell, optionen)`
  - `_eigen(a, anweisung, text, bauplan, optionen)`
  - `_text(anweisung, text, aufgabe, optionen)`
  - `_kosten(cent)`
  - `korrigieren(text)`
  - `uebersetzen(text, sprache)` — Je nach Modell der Aufgabe: Argos (lokal), KI oder Automatisch (KI wenn eingeschaltet, erlaubt und erreichbar, sonst lokal;
  - `_uebersetzen_ki(text, sprache, modell)`
  - `zusammenfassen(text)`
  - `text_analyse(text)`
  - `eigener_assistent(text, prompt, kommentar, modell, nur_kommentar, optionen)` — ``kommentar``: die KI begründet ihre Änderung nach ``KOMMENTAR_ZUSATZ``; ``nur_kommentar``: sie antwortet nur mit einem Kommentar;
  - `satz_umschreiben(satz, grund)` — Ein zu langer oder verschachtelter Satz in kürzere Sätze — der Sinn bleibt, nichts kommt dazu.
  - `text_aktion(text, aktion)`
  - `chat(verlauf, dokumenttext, markiert, strom, abbruch)` — ``markiert``: ``dokumenttext`` ist nur die Markierung (Umfang „auszug“ genügt), sonst das ganze Dokument („dokument“).
  - `_chat_optionen(strom, abbruch)`
  - `_chat_ziel(modell)` — (Adresse, Modellname beim Anbieter, Kopfzeilen) für den Chat mit Werkzeugen; None, wenn der eigene Anbieter fehlt.
  - `_chat_werkzeuge(system, verlauf, server, modell, optionen)` — Chat mit MCP-Werkzeugen über die OpenAI-kompatible Schnittstelle (Ollama und eigene Anbieter), siehe ``ki_werkzeugschleife``.
  - `vorschlaege(text)`
  - `synonyme(wort, umgebung)` — Wörter, die statt `wort` an dieser Stelle stehen könnten (Thesaurus — geht nur mit KI).
  - `bild_erzeugen(beschreibung)` — Bild aus Text: nur eigene Anbieter mit „Bilder“, siehe ``ki_bildgenerierung``.
  - `ollama_modelle()`
- `anbieter_modelle(url, schluessel)` — GET <URL>/models — so fragen OpenAI und die meisten OpenAI-kompatiblen Dienste (auch Ollama unter /v1).

### `framework/ki/dienst/ki_anweisungen.py`

Prompt-Vorlagen und Anweisungen für KI-Textaufgaben.

- `_zettel(z)`
- `steckbrief(gelernt)`
- `anweisung_korrektur(k, gelernt)`
- `anweisung_uebersetzung(sprache)`
- `anweisung_vorschlaege(k)`
- `anweisung_text_aktion(k, aktion)`

### `framework/ki/dienst/ki_diff.py`

Wortgenaue Änderungen zwischen KI-Ergebnis und Ausgangstext.

- `aenderungen(alt, neu)` — Welche Wörter haben sich geändert? → [{von, bis, text}] in „alt"-Zeichenstellen; None, wenn zu groß.
- `ersetze_ergebnis(alt, neu)` — → (liste_von_ersetzungen (von, bis, text) von hinten nach vorn, ganz: bool, absaetze).

### `framework/ki/dienst/ki_konfiguration.py`

Konstanten, Assistentenvorlagen und persistente KI-Konfiguration.

- `assistent_normiert(a)` — Ein Assistenteneintrag mit allen Feldern und gültigen Werten; fehlende Felder (ältere Einträge) bekommen ihre Vorgabe.
- **class `KIKonfig`**
  - `__init__(pfad)`
  - `speichern()`
  - `__getitem__(k)`
  - `setze(k, v)`
  - `einwilligungen()` — [{anbieter, umfang, seit}]; ältere Einträge (nur der Name) gelten als Umfang „dokument“, wie damals gefragt wurde.
  - `hat_einwilligung(anbieter, umfang)` — „dokument“ schließt „auszug“ ein, nicht umgekehrt; „bild“ wird von keinem anderen Umfang abgedeckt.
  - `einwilligung_geben(anbieter, umfang)`
  - `einwilligung_widerrufen(anbieter, umfang)` — Ohne Angaben: alle. Mit ``anbieter`` (und ``umfang``): nur diese.
  - `anbieter_holen(id_)`
  - `anbieter_hinzufuegen(name, url, schluessel, modell, verwendung)`
  - `anbieter_aktualisieren(id_, name, url, schluessel, modell, verwendung)`
  - `chat_optionen()` — Die erweiterten Einstellungen des KI-Chats (Länge, Temperatur, Top P, Stoppfolgen, Antwort direkt einfügen) mit ihren Vorgaben.
  - `websuche_optionen()`
  - `dokumentsuche_optionen()` — Lokale Dokumentensuche: ``an``, freigegebene ``ordner`` (nur existierende, absolut), ``anzahl`` der Abschnitte je Frage.
  - `dokumentsuche_setzen(**teile)`
  - `dokumentindex_pfad()`
  - `websuche_setzen(**teile)`
  - `mcp_speichern(id_, name, befehl, an)` — MCP-Server anlegen (``id_`` None) oder ändern.
  - `suchdienst_eintragen()` — Die Dokumentensuche als KI-Werkzeug (MCP-Server ``ki/suchdienst.py``) eintragen oder aktualisieren — mit den jetzt freigegebenen Ordnern.
  - `mcp_entfernen(id_)`
  - `chat_setzen(**teile)`
  - `aufgabe_setzen(aufgabe, modell)`
  - `assistent_hinzufuegen(name, prompt, modus, zugriff, **mehr)` — Eine „Schnelle KI-Aktion“ (art „aktion“): ``modus`` = ersetzen \| anhaengen \| hinweis; ``zugriff`` = kontext (Rechtsklick-Menü) \| schnell
  - `assistent_holen(id_)`
  - `assistent_aendern(id_, **teile)` — Felder eines Assistenten ändern (der Eintrag bleibt dasselbe Objekt, Werte werden geprüft).
  - `assistenten(art)` — Alle Assistenten (``art`` None) oder nur die einer Art; ältere Einträge ohne Art gelten als „aktion“.
  - `assistent_entfernen(id_)`
  - `anbieter_entfernen(id_)`
  - `alle_modelle()` — Eine Liste für alle Felder „welches Modell?“: Claude, eigene Anbieter (mit Fähigkeiten und ‚lokal‘).
- `ist_lokale_url(url)` — Nur der Rechner selbst: der Rechnername wird aus der Adresse gelesen (nicht per Muster), damit „http://127.0.0.1:80@fremd.de“ nicht durchgeht.

### `framework/ki/dienst/ki_textaktionen.py`

Auswertung der KI-Antworten für Vorschläge und Synonyme (Thesaurus): Antwort lesen, prüfen, bereinigen. Die Anfrage selbst stellt ``KI``.

- `anweisung_synonyme(wort)`
- `liste_lesen(roh, schluessel)` — Die Liste unter ``schluessel`` aus der Antwort, oder None, wenn die Form nicht stimmt.
- `_vorschlag_gueltig(v, text)` — Nur, was sich zeichengenau im Text wiederfindet, lässt sich einsetzen.
- `vorschlaege_bereinigen(lst, text)`
- `synonyme_bereinigen(lst, wort)`

### `framework/ki/dienst/ki_werkzeugschleife.py`

Chat mit MCP-Werkzeugen über die OpenAI-kompatible Schnittstelle (Ollama und eigene Anbieter): Das Modell darf Werkzeuge verlangen; jeder

- **class `_Sitzung`** — Die gestarteten Werkzeug-Server und ihre Werkzeuge (``wo``: Name -> (Client, Werkzeugname, Servername, Art)).
  - `__init__()`
  - `starten(ki, server)` — Startet jeden erlaubten Server. Fehler als Wörterbuch, sonst None.
  - `_erlaubnis(ki, sv)`
  - `_werkzeuge_aufnehmen(c, servername)`
  - `schliessen()`
- `_bitte(name, nachrichten, tools, optionen, effort)`
- `_senden(url, kopf, bitte, effort)` — (Antwort, Denktiefe). Kennt das Modell keine Denktiefe (400), geht es ohne sie noch einmal — dauerhaft für dieses Gespräch.
- `_aufrufe(msg)`
- `_argumente(f)`
- `_ausfuehren(ki, ziel, arg, modus)`
- `_tool_antwort(ki, wo, aufruf, modus)`
- `_runden(ki, sitzung, system, verlauf, ziel, optionen)`
- `_fehler_http(e, verlauf)`
- `chat(ki, system, verlauf, server, ziel, optionen)` — ``ziel``: (Adresse der Chat-Schnittstelle, Modellname beim Anbieter, Kopfzeilen).

## `framework/ki/suche`

### `framework/ki/suche/__init__.py`

Tür des Pakets ``framework.ki.suche``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/ki/suche/dokument_abschnitte.py`

Dateien für die Dokumentensuche in Abschnitte zerlegen: ``lesen(pfad) → [(ort, titel, text)]``.

- `_aus_modell(dokument)` — Abschnitte aus dem Dokumentmodell (Qt-frei): Überschriftenebene und Text je Absatz.
- `_aus_pdf(pfad)`
- `_aus_txt(pfad)`
- `lesen(pfad)`

### `framework/ki/suche/dokumentensuche.py`

Lokale Dokumentensuche: Dateien aus vom Benutzer freigegebenen Ordnern in Abschnitte zerlegen, mit SQLite FTS5 durchsuchbar machen

- `abschnitte_bilden(zeilen)` — Aus ``(ebene, text)`` je Absatz (ebene > 0 = Überschrift) die Abschnitte ``(titel, text)``: ein neuer Abschnitt beginnt bei jeder Überschrift
- `frage_zu_fts(frage)` — FTS5-Abfrage aus einer Frage in ganzen Sätzen: Füllwörter fallen weg, die übrigen Wörter gelten als Anfang (Wortstamm) und werden mit ODER
- `_ohne_versteckte(namen)`
- `dateien_in(ordner)` — (Pfad, Änderungszeit, Größe) aller lesbaren Dokumente unter ``ordner``; Links werden nicht verfolgt.
- `_bestand(ordner)` — {Pfad: (Änderungszeit, Größe)} aller lesbaren Dateien in den freigegebenen Ordnern.
- `_datei_aufnehmen(db, pfad, stand, lesen)` — Die Abschnitte einer Datei neu in den Index schreiben. → False, wenn sie nicht zu lesen war (sie steht dann ohne Abschnitte im Index:
- **class `Index`** — SQLite-Datei mit der Tabelle ``dateien`` (Stand je Datei) und der FTS5-Tabelle ``abschnitte``. Jede Methode öffnet die Verbindung selbst:
  - `__init__(pfad)`
  - `_db()`
  - `aktualisieren(ordner, lesen, zeitgrenze, abbruch)` — Neue und geänderte Dateien lesen, entfernte (und nicht mehr freigegebene) vergessen. ``lesen(pfad)`` liefert ``[(ort, titel, text)]``
  - `suchen(frage, ordner, anzahl)` — [{datei, pfad, ort, titel, text}] der besten Abschnitte, nur aus Dateien unterhalb der freigegebenen ``ordner``.
  - `anzahl()` — (Dateien, Abschnitte) im Index.
- `fundstelle(t)`
- `als_text(treffer)` — Die Auszüge als nummerierte Quellenliste für die Anweisung an die KI.
- `fundstellen_zeilen(treffer)` — Kurzliste für die Anzeige unter der Antwort.

### `framework/ki/suche/suchdienst.py`

Die lokale Dokumentensuche als MCP-Server (Standard-Ein-/Ausgabe, JSON-RPC 2.0, eine Nachricht je Zeile).

- `_text(t, fehler)`
- `aufrufen(name, argumente, index, ordner)`
- `behandle(nachricht, index, ordner)` — Antwort auf eine Nachricht; ``None`` für Benachrichtigungen (ohne ``id``).
- `main(argv)`

### `framework/ki/suche/websuche.py`

Websuche für den KI-Chat: Treffer holen und als Quellenliste an die Frage hängen.

- `suche(einst, frage, zeit)` — [{titel, url, text}] zur Frage; Fehler werden als Ausnahme gemeldet (OSError, ValueError).
- `als_text(treffer)` — Die Treffer als Quellenliste für die Anweisung an die KI.

## `framework/pruefung`

### `framework/pruefung/__init__.py`

Schichtensperre: Richtungsregeln, Übergangsliste und Startwächter.


### `framework/pruefung/architektur.py`

Richtungsregeln der Architektur – eine einzige Quelle für den Importwächter und die Architekturtests.

- `_beginnt(modul, vorsatz)`
- `schicht_von(modul)` — Schicht eines Moduls (``vcl.qt``, ``vcl``, ``writer``, ``framework``, ``core``, ``system`` oder ``uebergang``); ``None`` für Fremdmodule.
- `ist_qt(modul)`
- `qt_erlaubt(importeur)` — Qt gibt es ausschließlich unter ``vcl/qt``.
- `verstoss(importeur, ziel)` — Beschreibung des Verstoßes, wenn ``importeur`` ``ziel`` nicht importieren darf, sonst ``None``.

### `framework/pruefung/ausgangspruefung.py`

Ausgang des Frameworks: Prüfung aller Objekte, die an die Oberfläche gehen (Befehlsergebnisse, Ereignisdaten).

- **class `KernObjektAmAusgang`**(TypeError) — Ein Objekt aus ``lunivo_writer.kern`` sollte an die Oberfläche gehen.
- `pruefe(objekt, pfad)` — Gibt ``objekt`` unverändert zurück oder wirft ``KernObjektAmAusgang``. Prüft Behälter und Datenklassen rekursiv.

### `framework/pruefung/importe.py`

Startwächter der Schichtensperre: ein ``sys.meta_path``-Finder, der bei jedem erstmaligen Import prüft, ob der importierende Modulname die

- **class `SchichtenVerstoss`**(ImportError) — Ein Import verletzt die Richtungsregeln der Schichten.
- `_importeur()` — Modulname des Codes, der gerade importiert (erster Aufrufer außerhalb des Importsystems und dieses Wächters).
- **class `Schichtenwaechter`** — Meta-Pfad-Finder, der nie Module lädt, sondern nur prüft und ``None`` zurückgibt.
  - `find_spec(fullname, path, target)`
- `einhaengen()`

### `framework/pruefung/uebergang.py`

Übergangsliste: Module, die noch gegen die Richtungstabelle (``architektur.py``) verstoßen und noch nicht umgestellt sind.


## `framework/schnittstellen`

### `framework/schnittstellen/__init__.py`

Tür des Pakets ``framework.schnittstellen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/schnittstellen/diagramm_port.py`

Anzeige-Port für Befehle am gewählten Diagramm: Was die Oberfläche dem Framework dafür zur Verfügung stellt.

- **class `DiagrammPort`**(Protocol)
  - `diagramm_daten()` — Kopie der Daten des gewählten Diagramms; ``None``, wenn kein Diagramm gewählt ist.
  - `diagramm_aendern(aenderung)` — Die genannten Angaben des gewählten Diagramms setzen (``None`` entfernt eine Angabe) und es neu zeichnen. → ob es ein Diagramm gab.

### `framework/schnittstellen/dokument.py`

Anzeige-Port für Befehle, die am Dokument im Editor arbeiten: der Editor, wie ihn die Programmkern-Funktionen unter ``editor/`` erwarten.

- **class `EditorPort`**(Protocol)
  - `quelle_hinzufuegen(quelle)`
  - `quelle_entfernen(tag)`
  - `document()` — Das Dokument des Editors (Änderungsstatus ``setModified``).
  - `textCursor()` — Die Schreibmarke (Auswahl, Tabelle an der Marke).
  - `apply_style(name)`
  - `absatzformat()`
  - `note_springen(delta, art)`
  - `note_neu(art, text)`
  - `kommentar_springen(delta)`
  - `kommentar_am_cursor()`
  - `kommentar_loeschen(kid)`
  - `kommentare_alle_loeschen()`
  - `set_verfolgen(an)`
  - `set_markup(an)`
  - `aenderung_springen(delta)`
  - `aenderung_am_cursor()`
  - `aenderung_annehmen(aenderung, annehmen)`
  - `alle_aenderungen(annehmen)`
  - `angezeigte_aenderungen(annehmen)`
  - `aenderungen()`
  - `aenderung_sichtbar(aenderung)`
  - `kommentar_bereiche()`
  - `markup_filter_setzen(**werte)`
  - `paste()`
  - `cut()`
  - `copy()`
  - `selectAll()`
  - `_kf()` — Das Eingabefeld der Kopf- und Fußzeile, wenn dort gerade bearbeitet wird, sonst ``None``.
  - `tabelle_ohne_rahmen_waehlen()`
  - `aehnlich_formatiert()`
  - `set_suchtreffer(treffer)`
  - `select_range(von, bis)`
  - `set_zoom(wert)`
  - `set_gliederung(an)`
  - `set_versteckt(an)`
  - `ist_versteckt()`

### `framework/schnittstellen/einheiten.py`

Maßeinheiten für die Oberfläche: Millimeter und Bildpunkte (96 dpi) – dieselbe Umrechnung wie im Kern, als Werte.

- `px_je_mm()` — Bildpunkte je Millimeter (96 dpi).
- `mm_zu_px(mm)`
- `px_zu_mm(px)`

### `framework/schnittstellen/einstellungen.py`

Einstellungen für Oberfläche und Funktionen: dünne Hülle um den JSON-Speicher mit festen Lese- und Schreibfunktionen.

- **class `Einstellungen`**
  - `__init__(speicher)`
  - `datei()` — Pfad der Einstellungsdatei (zur Anzeige in den Optionen).
  - `get(key, default)`
  - `set(key, value)`
  - `remove(key)`
  - `get_bool(key, default)`
  - `get_int(key, default)`
  - `recent()`
  - `add_recent(path)`
  - `remove_recent(path)`
  - `clear_recent()`
  - `qsettings_uebernommen()`
  - `uebernehmen(werte)` — Übernimmt die alten Werte, ohne vorhandene neue Werte zu überschreiben, und setzt die Marke (danach wird QSettings nie mehr gelesen).

### `framework/schnittstellen/fehler.py`

Fehler, die das Framework an seinen Schnittstellen meldet: Fehler des Kerns werden hier gefangen und als eigene Typen weitergegeben.

- **class `Dateifehler`**(Exception) — Datei nicht lesbar oder nicht schreibbar — der Text ist für Anwender gedacht.
- **class `Bildfehler`**(ValueError) — Bilddatei nicht verwendbar; die Meldung ist für den Benutzer.
- **class `KennwortNoetig`**(Dateifehler) — Das Dokument ist verschlüsselt; ohne (richtiges) Kennwort lässt es sich nicht öffnen. ``falsch``: ein Kennwort war angegeben, stimmt aber nicht.
  - `__init__(falsch)`

### `framework/schnittstellen/seiten_port.py`

Anzeige-Port für Befehle, die Seiteneinrichtungen ändern: Was die Qt-Ansicht des Editors dem Framework zur Verfügung stellt.

- **class `SeitenPort`**(Protocol)
  - `abschnitt_nr()` — Nummer des Abschnitts an der Schreibmarke (ab 0).
  - `abschnitt_seite(nr)` — Kopie der Seiteneinrichtung des Abschnitts (ohne Angabe: an der Schreibmarke) zum Ändern.
  - `page_settings_changed(seite)` — Übernimmt die geänderte Seiteneinrichtung des Abschnitts an der Schreibmarke.
  - `kopffuss()` — Bearbeiter der Kopf- und Fußzeile (Zustand ``aktiv``, Zone, Navigation); ``None``, wenn es keinen gibt.

### `framework/schnittstellen/silbenfarben.py`

Silbenfarben (Lesehilfe): unveränderliche Datentypen, die das Framework der Oberfläche übergibt.

- **class `SilbenEinstellung`** — Alle Einstellungen der Lesehilfe „Silben farbig“.
- **class `SilbenKatalog`** — Was das Einstellungsfenster zur Auswahl zeigt, dazu die Standardwerte.

### `framework/schnittstellen/smartart.py`

SmartArt: unveränderliche Katalogdaten, die das Framework der Oberfläche übergibt.

- **class `SmartArtLayout`** — Ein Eintrag der Layout-Galerie.
- **class `SmartArtKatalog`** — Layouts, Farbschemata, Mustertexte und Formenstile des SmartArt.

### `framework/schnittstellen/sprechblasen.py`

Sprechblasen (Kommentare und Änderungen im Seitenrand): unveränderliche Datentypen, die das Framework der Oberfläche übergibt.

- **class `Sprechblase`** — Eine Blase: die Stelle im Rohtext (``von`` bis ``bis``), Autor, Datum, Art („kommentar“ \| „ins“ \| „del“), Text, Farbe und Kommentar-Id.
- **class `BlasenSchrift`** — Die Schrift der Blasen: Familie, Größe in Punkt, Gewicht (400 normal, 700 fett) und Kursiv.
- **class `BlasenEinstellung`** — Die Einstellungen der Sprechblasen (Optionen ▸ Befehle).
- **class `BlasenKatalog`** — Auswahlmöglichkeiten, Standardwerte und Maße der Sprechblasen.

### `framework/schnittstellen/version.py`

Programmversion; die Oberfläche liest sie über das Framework.

- `programmversion()` — Die Versionsnummer des Programms.

### `framework/schnittstellen/vorschau.py`

Anzeige-Port für die Vorschau im Dokumentfenster (Original ohne Markup, Seriendruck-Vorschau): was die Oberfläche dem Farmwork anbietet.

- **class `VorschauPort`**(Protocol)
  - `zeigen(kennung, art)` — Zeigt das Nebendokument ``kennung`` schreibgeschützt anstelle des Textes; ``art`` benennt die Vorschau (``original``, ``serien``).
  - `aktiv(art)` — Läuft gerade eine Vorschau dieser Art?
  - `beenden()` — Beendet die Vorschau und zeigt wieder den Text.

## `framework/schnittstellen/datentypen`

### `framework/schnittstellen/datentypen/__init__.py`

Tür des Pakets ``framework.schnittstellen.datentypen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/schnittstellen/datentypen/befehlsdaten.py`

Befehl und Ergebnis: der Hinweg von der Oberfläche zum Framework. Beides sind unveränderliche, Qt-freie Datentypen.

- **class `Befehl`**
- **class `Ergebnis`**

### `framework/schnittstellen/datentypen/cursordaten.py`

Schreibmarke für die Anzeige: Lage und Höhe in Seitenkoordinaten.

- **class `Schreibmarke`**

### `framework/schnittstellen/datentypen/dokumentdaten.py`

Auswahl für die Anzeige: Auswahlbereiche als Rechtecke in Seitenkoordinaten (die Oberfläche zeichnet sie).

- **class `Rechteck`**
- **class `Auswahlansicht`**

### `framework/schnittstellen/datentypen/effektdaten.py`

Unveränderliche Beschreibung von WordArt- und Texteffekten für die Oberfläche.

- **class `EffektDaten`** — Ein Effekt (oder ein Teil davon wie Schatten, Spiegelung, Leuchten, Verlauf) als Schlüssel-Wert-Paare.
- **class `EffektVorgabe`** — Eine benannte Vorgabe des Effekt-Menüs; ``abschnitt`` gruppiert Vorgaben (leer: keine Gruppe).

### `framework/schnittstellen/datentypen/einstellungsdaten.py`

Werte der Einstellungen: alles, was die JSON-Datei kennt (Wahrheitswerte, Zahlen, Zeichenketten, Listen, Wörterbücher oder nichts).


### `framework/schnittstellen/datentypen/ereignisdaten.py`

Arten der Ereignisse, die das Framework an die Oberfläche meldet (Rückweg).

- **class `Art`**(str, Enum)
- **class `Ereignis`**

### `framework/schnittstellen/datentypen/farben.py`

Die benannten Grundfarben des Programms für die Oberfläche (``Farbe.AKZENT`` statt ``"#2f6fb5"``): der Farmwork reicht die Werte des Kerns durch.

- `_fest(w)` — Unveränderliche Kopie eines Farbwerts: Folgen als Tupel, Tafeln als schreibgeschützte Wörterbücher.
- `grundfarben()` — Name → Wert aller Grundfarben des Kerns – Werte, kein Objekt des Kerns: Farbtexte, ``None``, Folgen als Tupel und Tafeln als

### `framework/schnittstellen/datentypen/formulardaten.py`

Unveränderliche Beschreibung der Formularfelder (Text, Auswahl, Datum, Kontrollkästchen, Schaltfläche) für die Oberfläche.

- **class `Feldbeschreibung`** — Ein Formularfeld: Art, Name und die Angaben der Art (leere Angaben gelten als nicht gesetzt).
- **class `FeldTreffer`** — Das Feld an einer Stelle: Stellen im Rohtext (``von`` bis ``bis``) und seine Beschreibung.

### `framework/schnittstellen/datentypen/geoeffnet.py`

Ergebnis des Öffnens einer Datei: die Kennung der neuen Sitzung und die Hinweise, was nicht übernommen werden konnte.

- **class `Geoeffnet`**

### `framework/schnittstellen/datentypen/layoutdaten.py`

Seitenübersicht für die Anzeige: Lage und Größe der Seiten im Dokumentfenster, Seitenzahl.

- **class `Seitenansicht`**
- **class `Seitenuebersicht`**
  - `anzahl()`

### `framework/schnittstellen/datentypen/menuedaten.py`

Menüs als Daten: Das Framework beschreibt, was ein Menü anbietet; die Oberfläche baut daraus ihr Menü. Unveränderlich und Qt-frei.

- **class `Menueeintrag`**

### `framework/schnittstellen/datentypen/objektdaten.py`

Unveränderliche Vorgaben neuer freier Objekte (Textfeld, WordArt) für die Oberfläche.

- **class `TextfeldVorgabe`** — Womit ein neues Textfeld beginnt: Text, Schrift, Schriftgröße in Punkt und Schriftfarbe.
- **class `WordartVorgabe`** — Womit ein neues WordArt beginnt: Text, Nummer der Formatvorlage, Schriftgröße in Punkt und Schrift.

### `framework/schnittstellen/datentypen/wasserzeichendaten.py`

Unveränderliche Angabe eines Wasserzeichens für die Oberfläche.

- **class `Wasserzeichenangabe`** — Ein Wasserzeichen: Text oder Bild (Bild als Text kodiert); weitere Angaben als Schlüssel-Wert-Paare.

### `framework/schnittstellen/datentypen/zeichenliste.py`

Zeichenliste: die Zeichenbefehle einer Seite als eigene, unveränderliche Datentypen. Die Oberfläche malt nur diese Liste (mit QPainter).

- **class `Zeichenbefehl`**
- **class `Zeichenliste`**

## `framework/serienbriefe`

### `framework/serienbriefe/__init__.py`

Tür des Pakets ``framework.serienbriefe``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/serienbriefe/befehle.py`

Befehle der Funktion „Sendungen“, die den Text ändern: Umschlag, Etiketten, Seriendruckfelder, Adressblock, Regel – für das Dokument mit der

- `_blatt_ersetzen(kennung, dokument, seite)` — Inhalt durch ``dokument`` ersetzen, dann das Blatt des Abschnitts an der Schreibmarke auf ``seite`` stellen (zwei Rückgängig-Schritte, wie bisher).
- `umschlag_aufbauen(kennung, format_name, absender, empfaenger)` — Ersetzt den Inhalt des Dokuments durch einen Umschlag und stellt das Blatt auf dessen Format.
- `etiketten_aufbauen(kennung, bogen, text, gleich)` — Ersetzt den Inhalt des Dokuments durch einen Etikettenbogen und stellt das Blatt darauf ein.
- `feld_einfuegen(kennung, name)`
- `adressblock_einfuegen(kennung, was)`
- `regel_einfuegen(kennung, feld, wert, dann, sonst)`
- `felder_hervorheben(kennung, an)`
- `naechster_einfuegen(kennung)`
- `felder_im_text(kennung)` — Die Namen der Seriendruckfelder im Text des Dokuments.
- `zuordenbare_felder(kennung)` — Die Seriendruckfelder im Text, die einer Spalte der Empfängerliste zugeordnet werden (ohne „Nächster Datensatz“).

### `framework/serienbriefe/formate.py`

Auswahllisten der Sendungen für die Oberfläche: Umschlagformate und Etikettenbögen als Namen (die Maße bleiben im Kern).

- `umschlag_formate()`
- `etiketten_boegen()`

## `framework/serienbriefe/datenquellen`

### `framework/serienbriefe/datenquellen/__init__.py`

Tür des Pakets ``framework.serienbriefe.datenquellen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/serienbriefe/datenquellen/serienquelle.py`

Datenquelle des Seriendrucks: Empfängerliste aus Text lesen und Spalten den Feldern im Text zuordnen.

- `tabelle_lesen(roh)`
- `quelle_lesen(pfad)` — Empfängerliste aus einer Textdatei (CSV mit ; oder , oder Tabulator; erste Zeile = Spaltennamen). → (Spalten, Sätze) oder None.
- `zugeordnet(satz, zuordnung)` — Satz mit den Namen der Felder im Text: ``zuordnung`` {Feld im Text: Spalte der Quelle}; ohne Eintrag gilt der gleiche Name.

## `framework/serienbriefe/erstellung`

### `framework/serienbriefe/erstellung/__init__.py`

Tür des Pakets ``framework.serienbriefe.erstellung``: öffentliche Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/serienbriefe/erstellung/etiketten.py`

Etiketten: ein Bogen als Tabelle ohne Rahmen, je Etikett eine Zelle.

- `etiketten_erstellen(bogen, text, gleich)` — Das Dokument des Etikettenbogens und seine Seiteneinrichtung; die Übernahme in den Editor ist Sache des Aufrufers.

### `framework/serienbriefe/erstellung/serienbrief.py`

Serienbrief: Briefe entstehen als Kopien des Dokuments, die über eine eigene Bearbeitungssitzung gefüllt werden; die Vorlage bleibt unverändert.

- `_satz_einsetzen(s, satz, von_bis)` — Felder und Regeln mit den Werten von ``satz`` füllen (``von_bis``: nur in diesem Bereich, Stellen im Rohtext).
- `brief_fuer(vorlage, satz)` — Ein Brief (Kopie der Vorlage). Steht „Nächster Datensatz“ im Text, gilt hinter jeder solchen Stelle der nächste Satz der Liste ``satz``.
- `saetze_je_brief(vorlage)` — Wie viele Datensätze ein Brief verbraucht (1 + Zahl der Felder „Nächster Datensatz“).
- `gruppen(vorlage, saetze)`
- `serienbrief_erzeugen(quelle, saetze)` — Alle Briefe in EIN Dokument, durch Seitenumbrüche getrennt. → (Dokument, Zahl der Briefe).

### `framework/serienbriefe/erstellung/umschlag.py`

Umschlag: Absender klein oben links, Empfänger rechts darunter, auf einem Dokumentmodell mit der Seiteneinrichtung des Umschlags.

- `umschlag_erstellen(format_name, absender, empfaenger)` — Das Dokument des Umschlags und seine Seiteneinrichtung; die Übernahme in den Editor ist Sache des Aufrufers.

## `framework/serienbriefe/platzhalter`

### `framework/serienbriefe/platzhalter/__init__.py`

Paket.


### `framework/serienbriefe/platzhalter/konstanten.py`

Gemeinsame Werte der Sendungen: Farben der Seriendruckfelder und Regeln, das Feld „Nächster Datensatz“, die Form eines Feldes ``{{Name}}``.

- `einzeilig(text)`

### `framework/serienbriefe/platzhalter/serienfelder.py`

Seriendruckfelder im Text: finden, einfügen (Feld, Adressblock, Regel, „Nächster Datensatz“) und hervorheben. Die Einfügefunktionen arbeiten auf einer

- `felder_im_text(dok)`
- `feld_einfuegen(s, name)` — Fügt ``{{name}}`` mit Feldfarbe ein; dahinter geht es ohne Feldfarbe weiter.
- `adressblock_einfuegen(s, was)`
- `regel_einfuegen(s, feld, wert, dann, sonst)`
- `felder_hervorheben(s, an)` — Hintergrund der Felder {{…}} an oder aus (ein Schritt).
- `naechster_einfuegen(s)` — Feld „Nächster Datensatz“: dahinter füllt der nächste Satz die Felder (z. B. mehrere Etiketten auf einem Blatt).

## `framework/sitzungen`

### `framework/sitzungen/__init__.py`

Tür des Pakets ``framework.sitzungen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/sitzungen/dokumentsteuerung.py`

Sitzung: offene Dokumente und das aktive Dokument. Nach außen gibt es nur Nummern (``int``) der Dokumente, nie Kern-Objekte.

- **class `_Datensatz`**
- **class `Sitzung`**
  - `__init__()`
  - `neu(grundschrift)`
  - `oeffnen_datei(pfad, kennwort)`
  - `_anlegen(dokument, meta, page)`
  - `_neben(dokument)` — Ein Nebendokument anlegen (abgeleitete Fassung für Vorschau oder Ausgabe): bekommt eine Kennung, wird aber weder aktiv noch als offenes
  - `neben_schliessen(nummer)` — Ein Nebendokument wieder freigeben (ein offenes Dokument bleibt unberührt).
  - `schliessen(nummer)`
  - `aktivieren(nummer)`
  - `bearbeiter_setzen(nummer, name)` — Wer bearbeitet: steht an nachverfolgten Änderungen und Kommentaren.
  - `nur_lesen_setzen(nummer, an)` — Schreibschutz des Dokuments: Änderungen über das Framework werden dann abgelehnt.
  - `markup_setzen(nummer, an)` — Markup zeigen oder ausblenden; meldet ``anzeige_geaendert``, die Oberfläche zeichnet danach.
  - `markup_an(nummer)`
  - `markup_filter(nummer)` — Der Markup-Filter des Dokuments (unveränderliche Sicht; Bearbeiter als ``frozenset``).
  - `markup_filter_setzen(nummer, **werte)`
  - `anzeige_melden(nummer)` — Etwas an der Anzeige des Dokuments hat sich geändert (Markup, Verfolgen) – ohne Änderung des Dokuments.
  - `ist_nur_lesen(nummer)`
  - `layout_option_setzen(nummer, name, wert)` — Eine Layout-Option der Ansicht (``buchstaben``, ``wort``, ``zeilenluft``, ``versteckt``, ``web``); ``None`` nimmt sie heraus.
  - `aktiv()`
  - `offene()`

### `framework/sitzungen/dokumentverwaltung.py`

Dokumentverwaltung ohne Oberfläche: Laden, Speichern, automatische Sicherung, Wiederherstellung, zuletzt benutzte Dateien.

- **class `DocumentManager`**
  - `__init__(settings)`
  - `laden(path, kennwort)` — Liest eine Datei; Fehler (DocumentIOError, PasswortNoetig) gehen an den Aufrufer.
  - `meta_fuer_speichern(meta)` — Dokument-Metadaten plus Einstellungen: Verfasser (Benutzername oder gelöscht).
  - `speichern(path, dokument, seite, meta, erwartet)` — Schreibt das Dokument; gibt den Bericht über nicht Übernommenes zurück. ``erwartet``: der zuletzt gesehene ``stand`` der Zieldatei
  - `speichern_dokument(kennung, path, abschnitt, meta, erwartet)` — Schreibt das Dokument ``kennung`` nach ``path`` (mit der Seiteneinrichtung des Abschnitts ``abschnitt``); → Hinweise über nicht Übernommenes. ``erwartet``: der zuletzt gesehene ``stand`` der
  - `zuletzt()`
  - `gelesen(path)`
  - `vergessen(path)`
  - `sichern(eintraege)` — Automatische Sicherung der geänderten Dokumente: je Dokument (Kennung, Abschnitt der Schreibmarke, Metadaten, Sicherungsmarke,
  - `wiederherstellbar(offene_token)`
  - `verwerfen(token)`

## `framework/zeichnen`

### `framework/zeichnen/__init__.py`

Tür des Pakets ``framework.zeichnen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `framework/zeichnen/einfuegen.py`

Vorschaubilder für das Einfügen (Form, Formel, WordArt in den älteren Stilen, Dateisymbol): Der Kern misst und zeichnet, hinaus geht nur das Rasterbild.

- `_fuellstil(fuell, art, x, y, w, h)` — Füllung einer Form als ``Style``: einfarbig, ``verlauf`` (hell nach Farbe), ``abgestuft`` (drei Stufen), ``glanz`` (obere Hälfte heller).
- `form(flaeche, ops, offen, ist_linie, vertikal, kasten, fuell, fuell_art, linie, strich, text)` — Eine Form aus ihrem Umriss ``ops`` im Rechteck ``kasten``: Füllung, Kontur und Text; ``vertikal``: Textfeld mit senkrecht laufendem Text.
- `formel(teile, pt, farbe)` — Die Formel aus ihren Stücken ``(Text, "normal" \| "hoch" \| "tief")``: kursiv, Hoch- und Tiefgestelltes verkleinert und versetzt.
- `wordart_stil(text, stil, schrift, pt, farbe, regenbogen)` — WordArt in einem der älteren Stile (Verlauf, Schatten, Umriss, Regenbogen, Welle); ``regenbogen``: die Farben des Regenbogenverlaufs.
- `datei_symbol(name, symbol, breite, farbe)` — Dateisymbol (``symbol``: Bildpunkte als RGBA) mit dem Namen darunter; ein zu langer Name wird in der Mitte gekürzt.

### `framework/zeichnen/raster.py`

Fläche und Rasterbild: Die Oberfläche beschreibt, wo und wie fein gezeichnet wird; der Kern zeichnet auf seine eigene Zeichenfläche.

- **class `Flaeche`**(NamedTuple) — Die Zeichenfläche: Größe in Bildpunkten (96 dpi), Auflösungsfaktor, Ursprung (links oben, in Koordinaten des Inhalts) und Papierfarbe RGBA.
- **class `Rasterbild`**(NamedTuple) — Fertige Bildpunkte: Breite und Höhe in Pixeln, Daten als RGBA (8 Bit je Kanal, Zeile für Zeile).
- **class `Rechteck`**(NamedTuple) — Ein Rechteck in Bildpunkten: links, oben, Breite, Höhe.
- `_malen(flaeche, zeichne)`
- `_rect(r)`

### `framework/zeichnen/smartart.py`

SmartArt zeichnen: Der Kern hält, was zum Dokument gehört (Knoten, Formate, Schrift), setzt und zeichnet den Text; die Oberfläche zeichnet nur ihre Formen.

- `smartart_beginnen(knoten, formate, format_alle)` — Ein neues SmartArt wird gezeichnet: Knoten, das Format je Knoten und das Format aller Knoten.
- `smartart_schrift(pt)` — Die Schrift des nächsten Textes: die Grundschrift des Dokuments in der Größe ``pt``.
- `smartart_schrift_uebernehmen(t)` — Die Schrift bekommt die Angaben des Textformats ``t`` (Name, Größe, fett, kursiv) über der aktuellen Schrift.
- `smartart_format_von(nr)` — Das Format des Knotens Nummer ``nr``: das des Knotens über dem von allen Knoten.
- `smartart_gruppen(pts)` — Oberste Ebene als Überschrift, alles Eingerückte darunter als Unterpunkte: [(Nr. der Überschrift, Text, [(Nr., Unterpunkt)])].
- `smartart_baum(pts)` — Die Wurzeln des Knotenbaums; jeder Knoten {i (Nr.), t (Text), e (Ebene), k (Kinder), a (Assistent)}.
- `smartart_text(flaeche, text, r, farbe, ausrichtung, umbruch)` — Den Text eines Kastens in der aktuellen Schrift setzen und zeichnen (senkrecht mittig).

### `framework/zeichnen/textsatz.py`

Kleine Texte außerhalb des Dokuments setzen und zeichnen: das Textfeld eines Objekts, das WordArt-Objekt und die Absatzvorschau der

- **class `_Textsatz`** — Das gesetzte Textfeld: ein Dokument in der Größe des Feldes (Innenabstand = Seitenrand), gesetzt von der Layout-Engine des Kerns. Was nicht mehr
  - `__init__(d, laeufe, b, h, standard_farbe, farbe_ueber)`
  - `_zeilen_seite1()`
- `textfeld_setzen(d, laeufe, b, h, standard_farbe, farbe_ueber)` — Den Text eines Textfelds (Angaben ``d``, Läufe ``laeufe``) in ein Feld ``b`` × ``h`` setzen; → Nummer des Satzes (mit ``textfeld_freigeben`` beenden).
- `textfeld_freigeben(nummer)`
- `textfeld_zeilen(nummer)` — Die Rechtecke der Textzeilen, die auf dem Feld stehen.
- `textfeld_hoehe(nummer)` — Obere Kante des Innenraums bis zur Unterkante der letzten Zeile auf dem Feld.
- `textfeld_farbe(nummer)` — Die Textfarbe des Feldes (Füllung des Textes, Farbe der Vorlage oder die eigene Farbe).
- `textfeld_blatt(nummer)` — Breite und Höhe des gesetzten Feldes in Bildpunkten (96 dpi).
- `textfeld_bild(nummer, faktor)` — Der gesetzte Text des Feldes (durchsichtiger Grund) in der Auflösung ``faktor``.
- `textfeld_passt(d, laeufe, b, h, standard_farbe)` — Wie viele Zeichen der Läufe im Feld ``b`` × ``h`` stehen (Anfang der ersten Zeile, die nicht mehr passt) — für verknüpfte Textfelder.
- `wordart_objekt(d)` — Das WordArt-Objekt ``d`` (nach einer Vorlage der Galerie) als Bild in doppelter Auflösung; dazu (oben, Höhe) jeder Zeile in Bildpunkten des Bildes.
- `absaetze(flaeche, r, texte, mittig)` — Absätze (Absatzformat, Zeichenformat, Text) in das Rechteck ``r`` setzen und zeichnen: die Vorschau der Formatierungsfenster.

### `framework/zeichnen/zeichnungen.py`

Einzelne Zeichnungen des Kerns (Sprechblasen, Linien, Zeichenzusätze, Wasserzeichen, Deckblatt, Platzhalter, Diagramm, SVG, WordArt) als Rasterbild.

- `blase(flaeche, autor, datum, farbe, text, r, schrift, farben)` — Eine Sprechblase wie eine Karte.
- `blasen_verbindung(flaeche, farbe, x_text, y_text, r, rechts)` — Linie vom Text zur Blase.
- `linie(flaeche, farbe, breite_pt, art, x1, y1, x2, y2, massstab)` — Eine einzelne Linie in ihrer Art.
- `rahmen(flaeche, farbe, breite_pt, art, seiten, r, massstab, innen_y)` — Die gemeinten Seiten eines Rechtecks in der Linienart.
- `unterstrich(flaeche, strecken, art, grundlinie, groesse, farbe)` — Unterstreichung in ihrer Art über die Strecken.
- `doppelt_durch(flaeche, r, grundlinie, groesse, farbe)` — Doppelt durchgestrichen.
- `betonung(flaeche, glyphen, art, grundlinie, groesse, farbe)` — Betonungszeichen über den Glyphen.
- `umschlossen(flaeche, kasten, wie, farbe, groesse)` — Umschlossenes Zeichen (Kreis, Quadrat …).
- `ruby(flaeche, x0, x1, grundlinie, groesse, ruby_, farbe)` — Ruby-Text über dem Grundtext.
- `wasserzeichen(flaeche, w, r)` — Das Wasserzeichen in ``r``.
- `deckblatt(flaeche, name, r, mit_text)` — Ein Deckblatt (mit oder ohne Beispieltext).
- `deckblatt_grafik(flaeche, name, r)` — Nur die Grafik eines Deckblatts.
- `platzhalter(flaeche, r)` — Platzhalter für ein fehlendes Bild.
- `svg(flaeche, daten, r)` — Ein SVG-Bild in ``r``; → (Bild, gelungen).
- `diagramm(flaeche, r, d, mit_geo)` — Das Diagramm ``d`` in ``r``; → (Bild, Rechtecke der Teile als ``(x, y, Breite, Höhe)``, bei mehreren Balken als Liste; leer ohne ``mit_geo``).
- `_seite_mit_raendern(raender_mm)`
- `seitenrahmen_rechteck(b, raender_mm, seite)` — Das Rechteck des Seitenrahmens ``b`` auf einer Seite mit dem Rechteck ``seite``; ``raender_mm``: Seitenränder (links, oben, rechts, unten).
- `seitenrahmen(flaeche, b, raender_mm, seite)` — Den Seitenrahmen ``b`` auf eine Seite zeichnen (Linie in ihrer Art oder Kunstrahmen).
- `bild(flaeche, r, daten, ellipse, rand, dreh, fuell, fuellbild, fx)` — Ein Bild in ``r`` mit Füllung, Kontur, Drehung und Effekten.
- `text_mit_effekt(flaeche, text, mitte, schrift, farbe, fx, kontur)` — Text mit Effekt, um ``mitte`` zentriert; ``schrift``: (Familie, Größe in pt, Gewicht, kursiv); ``kontur``: (Farbe, Breite in Bildpunkten).
- `wordart_masse(text, schrift, pt)` — Breite und Höhe einer WordArt-Vorschau.
- `wordart(flaeche, text, nr, schrift, pt)` — WordArt nach einem der Stile der Galerie.

## `pdf/anbindung`

### `pdf/anbindung/__init__.py`

Tür des Pakets ``pdf.anbindung``. Aufrufer außerhalb des Pakets importieren nur von hier.


## `pdf/funktionen`

### `pdf/funktionen/__init__.py`

Tür des Pakets ``pdf.funktionen``. Aufrufer außerhalb des Pakets importieren nur von hier.


## `pdf/hauptfenster`

### `pdf/hauptfenster/__init__.py`

Tür des Pakets ``pdf.hauptfenster``. Aufrufer außerhalb des Pakets importieren nur von hier.


## `pdf/kontextmenues`

### `pdf/kontextmenues/__init__.py`

Tür des Pakets ``pdf.kontextmenues``. Aufrufer außerhalb des Pakets importieren nur von hier.


## `pdf/werkzeugleisten`

### `pdf/werkzeugleisten/__init__.py`

Tür des Pakets ``pdf.werkzeugleisten``. Aufrufer außerhalb des Pakets importieren nur von hier.


## `pdf/werte`

### `pdf/werte/__init__.py`

Tür des Pakets ``pdf.werte``. Aufrufer außerhalb des Pakets importieren nur von hier.


## `praesentation/anbindung`

### `praesentation/anbindung/__init__.py`

Tür des Pakets ``praesentation.anbindung``. Aufrufer außerhalb des Pakets importieren nur von hier.


## `praesentation/funktionen`

### `praesentation/funktionen/__init__.py`

Tür des Pakets ``praesentation.funktionen``. Aufrufer außerhalb des Pakets importieren nur von hier.


## `praesentation/hauptfenster`

### `praesentation/hauptfenster/__init__.py`

Tür des Pakets ``praesentation.hauptfenster``. Aufrufer außerhalb des Pakets importieren nur von hier.


## `praesentation/kontextmenues`

### `praesentation/kontextmenues/__init__.py`

Tür des Pakets ``praesentation.kontextmenues``. Aufrufer außerhalb des Pakets importieren nur von hier.


## `praesentation/werkzeugleisten`

### `praesentation/werkzeugleisten/__init__.py`

Tür des Pakets ``praesentation.werkzeugleisten``. Aufrufer außerhalb des Pakets importieren nur von hier.


## `praesentation/werte`

### `praesentation/werte/__init__.py`

Tür des Pakets ``praesentation.werte``. Aufrufer außerhalb des Pakets importieren nur von hier.


## `system`

### `system/__init__.py`

Alles, was vom Betriebssystem abhängt, an einer Stelle.


## `system/dateisystem`

### `system/dateisystem/__init__.py`


### `system/dateisystem/dateisystem.py`

Dateisystem-Besonderheiten der Betriebssysteme an einer Stelle (heute: wie eine Datei für ``fsync`` geöffnet werden muss).

- `fsync_oeffnen(path)` — Dateikennung für ``os.fsync``. Windows braucht dafür einen schreibenden Zugriff, Linux und macOS genügt Lesen.
- `ordner_oeffnen(ordner)` — Kennung eines Ordners zum ``fsync`` (sichert das Umbenennen); wirft OSError, wo das Betriebssystem es nicht kann (Windows).
- `datenordner()` — Datenordner des Programms für Benutzerdaten wie Sicherungen, ohne Qt: dieselbe Stelle wie ``QStandardPaths.AppDataLocation`` für die Organisation

## `system/daten`

### `system/daten/__init__.py`

Allgemeine Datenhilfen ohne Fachbezug.


### `system/daten/unveraenderlich.py`

Unveränderliche Daten: Wörterbücher und Listen (wie sie das Dokumentformat kennt) einfrieren und als eigene, veränderbare Kopie wieder auftauen.

- `einfrieren(wert)` — Eine tiefe, unveränderliche Kopie: Wörterbücher werden schreibgeschützte Abbilder, Listen werden Tupel.
- `auftauen(wert)` — Eine tiefe, veränderbare Kopie: schreibgeschützte Abbilder werden Wörterbücher, Tupel werden Listen.

## `system/konfiguration`

### `system/konfiguration/__init__.py`

Speicher der Einstellungen (eine JSON-Datei, kein Fachwissen).


### `system/konfiguration/speicher.py`

JSON-Speicher der Einstellungen: eine Datei ``$XDG_CONFIG_HOME/lunivo/einstellungen.json`` (Standard ``~/.config/lunivo/``).

- `standarddatei()`
- **class `JsonSpeicher`**
  - `__init__(datei)`
  - `datei()`
  - `_lesen()`
  - `_schreiben()`
  - `vorhanden()`
  - `lesen(schluessel, vorgabe)`
  - `schreiben(schluessel, wert)`
  - `entfernen(schluessel)`
  - `mehrere_schreiben(werte)`
  - `schluessel()`
- `gemeinsamer_speicher()` — Der Speicher des Programms (eine Instanz je Prozess), damit alle Leser dieselben Werte sehen.

## `system/pfade`

### `system/pfade/__init__.py`

Tür des Pakets ``system.pfade``: der eine Eingang für alle Orte des Programms.

- `__getattr__(name)`
- `__dir__()`

### `system/pfade/benutzerorte.py`

Orte des Benutzers für Programmdaten, Zwischenspeicher, Einstellungen, nachgeladene Schriften und Vorlagen – je Betriebssystem erkannt.

- `_heim()`
- `_umgebung(variable, vorgabe)` — Absoluter Pfad aus der Umgebungsvariablen, sonst ``vorgabe`` unter dem Benutzerordner.
- `daten_basis()` — Grundordner für Benutzerdaten: Linux ``$XDG_DATA_HOME``, Windows ``%APPDATA%``, macOS ``~/Library/Application Support``.
- `cache_basis()` — Grundordner für Zwischengelagertes: Linux ``$XDG_CACHE_HOME``, Windows ``%LOCALAPPDATA%``, macOS ``~/Library/Caches``.
- `config_basis()` — Grundordner für Einstellungen: Linux ``$XDG_CONFIG_HOME``, Windows und macOS wie ``daten_basis``.
- `data_dir()` — Programmdaten des Benutzers (gelernte Wörter, Sicherungen, KI-Einstellungen …); wird bei Bedarf angelegt.
- `cache_dir()` — Wiederherstellbares Zwischengelagertes.
- `config_dir()` — Ordner der Einstellungsdatei (Linux: ``$XDG_CONFIG_HOME/lunivo``); wird bei Bedarf angelegt.
- `schriften_dir()` — Nachgeladene Lese-Schriften (schrift-holen.sh); Linux: ~/.local/share/fonts/lunivo-office.
- `vorlagen_dir()` — Vorgabeordner eigener Vorlagen, wenn der Benutzer keinen eigenen gewählt hat.

### `system/pfade/ressourcen_pfade.py`

Orte der Programmdaten: Ressourcen im Paket, Symbole/Bilder/Schriften unter ressourcen/, Programmordner für Mitgeliefertes.

- `programmsymbol_datei(anwendung, pixel)` — Pfad des Programmsymbols einer Anwendung („writer“, „pdf“, „praesentation“) in der Kantenlänge ``pixel``.

### `system/pfade/schriften.py`

Schriftordner des Betriebssystems (Qt-frei). Die Textsatz-Schicht fragt hier, statt selbst nach dem System zu unterscheiden.

- `schrift_ordner()` — Übliche Schriftordner des Systems; weitere über die Umgebungsvariable ``LUNIVO_SCHRIFTEN`` (liest die Schriftdatenbank).

### `system/pfade/zusatzpakete.py`

Zusatzpakete (Offline-Übersetzung, Stimmen, Lese-Schriften): Suchorte und Erkennung an einer Stelle.

- **class `Zusatzpaket`** — Ein Zusatzpaket mit allen Suchorten und den Orten, an denen tatsächlich etwas gefunden wurde.
  - `vorhanden()`
- `_zusatzwurzeln()` — Absolute Ordner aus ``LUNIVO_ZUSATZPAKETE``.
- `_suchorte(paket)`
- `argos_dirs()` — Suchorte für Argos-Sprachpakete (.argosmodel): Benutzerordner zuerst, dann der mitgelieferte Ordner beim Programm.
- `argos_pakete_dir()` — Beschreibbarer Ort, an dem Argos die installierten Sprachpakete ablegt (der mitgelieferte Ordner ist schreibgeschützt).
- `piper_dirs()` — Suchorte für Piper und seine Stimmen (stimme-holen.sh), der erste ist der aktuelle.
- `_inhalt(ordner)`
- `_mit_endung(ordner, endungen)`
- `zusatzpakete_erkennen()` — Alle Zusatzpakete mit ihren Suchorten und Fundorten; legt nichts an und lädt nichts.

## `system/plattform`

### `system/plattform/__init__.py`


### `system/plattform/protokoll.py`

Protokoll: eine Logdatei im Zwischenspeicher-Ordner, damit Fehler beim Laden, Speichern und Prüfen nicht still verschwinden.

- `schwaerzen(text)` — Schlüssel, Tokens und Kennwörter in einem Text durch „***“ ersetzen.
- **class `SchutzFilter`**(logging.Filter) — Schwärzt Meldung und Ablaufspur, bevor sie in die Logdatei geschrieben werden.
  - `filter(record)`
- `umgebung()`
- `benutzerfehler(log, fehler)` — Erwartet und für den Benutzer bestimmt: eine Zeile ohne Ablaufspur.
- `technischer_fehler(log, kontext, fehler)` — Die Umgebung versagt (Platte, Netz, Dienst): Art des Fehlers und Systemcode, ohne Ablaufspur.
- `unerwartet(log, kontext, fehler)` — Ein Programmfehler: vollständige Ablaufspur und Umgebung, damit er sich nachstellen lässt.
- `logdatei()`
- `einrichten(stufe)` — Logdatei einrichten und nicht abgefangene Fehler protokollieren; liefert den Pfad (oder None, wenn nicht schreibbar).

### `system/plattform/prozess.py`

Fremde Programme starten und sicher beenden — die einzige Stelle, die dabei auf das Betriebssystem Rücksicht nimmt.

- `bereinigte_umgebung(basis)` — Die Umgebung ohne Variablen, die nach Zugangsdaten aussehen (API-Schlüssel, Tokens, Kennwörter).
- `starten(args, **kw)` — ``subprocess.Popen`` mit eigener Prozessgruppe und bereinigter Umgebung (``env`` überschreibt).
- `_signal(p, hart)`
- `beenden(p, warte)` — Beendet den Prozess (und bei POSIX seine Gruppe) und wartet auf ihn, damit kein Zombie bleibt.

### `system/plattform/sperre.py`

Sperre auf eine Sperrdatei, die auch zwischen Lunivo-Fenstern (Prozessen) gilt: fcntl unter Linux/macOS, msvcrt unter Windows.

- **class `SperreBelegt`**(Exception) — Ein anderer Prozess hält die Sperre.
- `sperr_ordner()` — Ordner für die Sperrdateien (nur für den Benutzer); wird bei Bedarf angelegt.
- `sperre_oeffnen(datei)` — Sperrdatei öffnen und sofort sperren; gibt den Dateideskriptor zurück. Belegt → SperreBelegt, sonst OSError.
- `sperre_freigeben(fd)`

### `system/plattform/sprachausgabe.py`

Plattformanbindung der Sprachausgabe: Audio-Abspieler für Piper und der Sprachdienst des Systems.

- `programmname(name)` — Dateiname einer ausführbaren Datei auf diesem System (Windows: mit ``.exe``).
- `abspieler()` — Befehl, der rohe 16-Bit-Töne (22,05 kHz, mono) von stdin abspielt; ``None``, wenn dieses System keinen eingerichtet hat.
- `system_da()`
- `system_stimmen()` — Deutsche Stimmen des Sprachdienstes: ``[{"kennung", "name"}]``.
- `system_stoppen()`
- `system_sprechen(text, stimme, tempo)`
- `hinweis_fehlt()` — Verständliche Meldung, wenn keine Sprachausgabe eingerichtet ist.

## `vcl/qt/drucken`

### `vcl/qt/drucken/__init__.py`

Paket.


### `vcl/qt/drucken/bild_export.py`

Das Dokument als Bild schreiben: jede Seite als eigene Datei oder alle Seiten untereinander als ein langes Bild.

- **class `BildWahl`**
- `_frei(pfad)` — Ein Dateiname, den es noch nicht gibt (nichts Vorhandenes wird überschrieben): „Brief (2).png“.
- `_speichern(img, pfad, fmt)`
- `bilder_schreiben(kennung, name, wahl)` — Schreibt die Bilder nach ``wahl.ordner``. → die geschriebenen Dateien.
- `_seitenbilder_schreiben(ausgabe, stamm, endung, faktor, wahl)` — Jede Seite eine Datei, Seite für Seite gerastert (nie alle Seitenbilder gleichzeitig im Speicher).
- `_langes_bild_schreiben(ausgabe, stamm, endung, faktor, wahl)` — Alle Seiten untereinander in einem Bild; zuerst die Höhe abschätzen, damit es nicht zu groß für das Bildformat wird.

### `vcl/qt/drucken/drucken.py`

Drucken und Druckvorschau des Dokuments: dieselbe Layoutberechnung und derselbe Renderer wie die Zeichenfläche und das PDF.

- `papier_name(b_mm, h_mm)` — „A4“ für 210 × 297 (mit 2 mm Toleranz, in beiden Lagen), sonst „Benutzerdefiniert“.
- `bereich_lesen(text, gesamt)` — „1-3, 5“ → [1, 2, 3, 5]. Seiten außerhalb 1..gesamt fallen weg; ungültige Eingabe oder nichts Übriges → None.
- `seiten_nach_wahl(ein, gesamt)` — Welche Seiten das Druckfenster meint (aufsteigend); ohne gültigen Bereich alle.
- `blatt_zeichnen(p, rect, bilder, pro_blatt, rand)` — Setzt die Seitenbilder in einem Raster auf das Blatt; jedes wird ins eigene Feld eingepasst (Seitenverhältnis bleibt).
- **class `Ausgabe`** — Das Dokument einmal gesetzt (im Framework, anhand seiner Kennung); jede Seite lässt sich in beliebiger Größe rastern oder auf einen Zeichner malen
  - `__init__(kennung, nur_formular, optionen, nummer)` — ``kennung``: das Dokument im Framework. ``nummer``: eine schon geöffnete Ausgabe des Frameworks (dann zählt ``kennung`` nicht).
  - `anzahl()`
  - `seite_mm(n)` — Breite und Höhe der Seite ``n`` (ab 1) in Millimetern.
  - `groesse_px(n, zoom)` — Größe der Seite n bei 96 dpi mal Zoom.
  - `als_pdf(ziel, seiten)` — Die Seiten ``seiten`` (ab 1) als Vektor-PDF des Kerns nach ``ziel``; → Zahl der geschriebenen Seiten.
  - `_seite_malen(p, n, wasserzeichen)` — Die Seite ``n`` ist vom Kern gerendert (ohne Qt) und wird hier nur auf den Zeichner gelegt; Auflösung nach dem Maßstab des Zeichners (höchstens 300 dpi).
  - `malen(p, n)` — Die Seite ``n`` mit dem Ursprung links oben auf den Zeichner malen (Maße in 96-dpi-Bildpunkten). Mit Sprechblasen wird die Seite so verkleinert,
  - `bild(n, zoom, wasserzeichen)` — Das Blatt ``n`` als Bild; das Seitenbild kommt vom Kern, ``wasserzeichen`` (Text) zeichnet der Kern mit.
- **class `Zwischenseiten`**(Ausgabe) — Die Seiten der Druckvorschau.
  - `__init__(kennung, opt)`
- `seitenzahl(kennung)`
- `vorschau_bild(kennung, nummern, breite_px, optionen)` — Die Seiten ``nummern`` (ab 1) auf die gewünschte Breite gerastert — für die Vorschau im Druckfenster.
- `_vektor_drucken(printer, a, seiten, ein)` — Druck als Vektor-PDF des Kerns (``PdfZiel``): bei einem Drucker mit Zieldatei (PDF) direkt in die Datei, sonst über CUPS (``lp``) mit Kopien, Sortierung und beidseitigem
- `drucken(printer, kennung, ein)` — Druckt das Dokument ``kennung`` nach der Wahl ``ein`` (Ergebnis des Druckfensters). → Zahl der gedruckten Blätter.

## `vcl/qt/eingabe`

### `vcl/qt/eingabe/__init__.py`

Paket.


### `vcl/qt/eingabe/barrierefreiheit.py`

Barrierefreiheit prüfen — was Menschen mit Sehbehinderung den Text unlesbar macht.

- `_hell(c)`
- `kontrast(vorne, hinten)`
- `_ueberschriften_funde(ebenen, woerter)`
- `_link_fund(n)`
- `pruefe(editor)`

### `vcl/qt/eingabe/ki_dienst.py`

Öffentliche Fassade des KI-Dienstes; Fachlogik liegt in eigenen Mixins.

- **class `KIDienst`**(KIAnfragenMixin, KIAktionenMixin, KIDauerbetriebMixin, KIChatMixin, QObject)
  - `__init__(assistant, fenster, parent)`

### `vcl/qt/eingabe/korrektur_dienst.py`

Die Schreibhilfe: prüft im Hintergrund, hält den Stand, setzt Korrekturen ein.

- **class `_Signale`**(QObject)
- **class `_Lauf`**(QRunnable)
  - `__init__(rev, text, gelernt, signale, dokument, schalter)`
  - `run()`
- **class `WritingAssistant`**(QObject)
  - `__init__(settings, gelernt, parent)`
  - `an(name)`
  - `setze(name, wert)`
  - `setze_thema(name)`
  - `ak_an(name)`
  - `attach(editor)`
  - `_geaendert(pos, entfernt, hinzu)` — Bereichs-Invalidierung: Funde hinter der Änderung verschieben, Funde an der Änderung verwerfen, Bereich merken.
  - `dokument_geaendert()`
  - `pruefen(zaehlen, voll)` — zaehlen=True nur bei ausdrücklichem Prüfen (Knopf): dann zählt das Gedächtnis mit und es wird alles geprüft.
  - `pruef_schalter()` — Die Schalter für `pruefung.finde_probleme`: Optionen der Rechtschreibung und je Prüfer „schreibhilfe/pruefer_<name>“.
  - `_fertig_veraltet(rev, doc)` — Der Text (oder das Dokument) hat sich seit dem Start der Prüfung geändert.
  - `_eigene_funde_uebernehmen(roh)` — Eigene Funde (ganz oder nur die geprüfte Region) einsetzen; LanguageTool/KI gehen dabei nicht verloren.
  - `_fertig(rev, roh, doc)`
  - `_abstimmen(funde)` — Konsens zwischen den Quellen (``fund.abstimmen``) mit den gelernten Daten und dem Schalter der Gegenprobe.
  - `_text()` — Dokumenttext, je Dokumentrevision nur einmal gebildet (``toPlainText`` kopiert das ganze Dokument).
  - `_key(f)`
  - `_zeigen(meldung)`
  - `anzeigen(funde)`
  - `fund_aktuell(fund)` — Nur Karten/Funde der aktuellen Dokumentrevision dürfen Aktionen auslösen.
  - `funde_an(pos)`
  - `_menue_vorschlaege(gefunden, wort)` — (Text, Fund)-Paare: erst die Funde an der Stelle, dann Wörterbuch-/Klangvorschläge für ein unbekanntes Wort.
  - `_menue_aktionen(menu, gefunden, vorschlaege, wort)` — Kopf, fette Vorschläge und die Ignorieren-/Wörterbuch-Aktionen als QActions.
  - `erweitere_menue(menu, pos)` — Ein Kopf, ein Vorschlag je Möglichkeit, drei Aktionen — wie im Prüfbogen (Kontextmenü für Fehler-Aktionen).
  - `_wort_an(pos)` — (Wort, von, bis), wenn an der Stelle ein Wort steht, das das Wörterbuch nicht kennt.
  - `alle_ignorieren(wort)`
  - `zum_woerterbuch(wort)`
  - `ignorierte_wieder_pruefen()`
  - `gruendlich()`
  - `_lt_ignorieren(rev, funde, doc)` — Antwort verwerfen (True): anderes Dokument, Fehlermeldung (mit Status) oder geänderter Text.
  - `_lt_fertig(rev, funde, doc)`
  - `_ki_roh(text, vorschlaege)` — KI-Vorschläge als Fund-Dicts, der Reihe nach im Text verortet; nicht auffindbare entfallen.
  - `ki_fertig(rev, vorschlaege, dokument)` — KI-Vorschläge übernehmen; Antworten für ein gewechseltes oder geändertes Dokument verwerfen.
  - `aendern(fund)`
  - `lassen(fund)`
  - `alle_aendern()`
  - `vorschlaege(anfang)`
  - `autokorr(text_vor_cursor)`

## `vcl/qt/eingabe/ki`

### `vcl/qt/eingabe/ki/__init__.py`

Paket.


### `vcl/qt/eingabe/ki/arbeitslauf.py`

Kleine Worker-Hüllen für asynchrone KI-Aufträge.

- **class `_Sig`**(QObject)
- **class `_Lauf`**(QRunnable)
  - `__init__(auftrag, arbeit, sig)`
  - `run()`

### `vcl/qt/eingabe/ki/ki_aktionen.py`

KIAktionen: fachlich abgegrenzte KI-Dienstlogik.

- **class `KIAktionenMixin`** — Teilverantwortung des KI-Dienstes; wird von KIDienst eingebunden.
  - `korrigieren()`
  - `uebersetzen(sprache, modus)` — Übersetzen in die gewählte Sprache. ``modus``: „ersetzen“ setzt die Übersetzung an die Stelle der Markierung, „zeigen“ zeigt sie in der Schreibhilfe
  - `_methode(r)`
  - `text_aktion(aktion)`
  - `assistent(a)` — Schnelle KI-Aktion (Eigener Assistent): ein Name und ein Prompt. Wirkung „ersetzen“ wie Korrigieren, „anhaengen“ hinter den Text, „hinweis“ wie
  - `zusammenfassen()`
  - `analyse()`
  - `vorschlaege_holen()`
  - `thesaurus(danach)` — Synonyme zum Wort am Zeiger; danach(wort, woerter, von, bis) im Hauptthread.
  - `satz_vorschlag(fund, danach)` — Zu einem Hinweis („Langer Satz …“) einen Umschreibe-Vorschlag holen; ``danach(vorschlag)`` bekommt {alt, neu, grund} im Hauptthread.
  - `vorschlag_aktuell(v)` — Prüft den Herkunftsbezug, auch wenn ein Vorschlag nur verworfen werden soll.
  - `vorschlag_einsetzen(v)`

### `vcl/qt/eingabe/ki/ki_anfragen.py`

KIAnfragen: fachlich abgegrenzte KI-Dienstlogik.

- **class `KIAnfragenMixin`** — Teilverantwortung des KI-Dienstes; wird von KIDienst eingebunden.
  - `_werkzeug_erlaubt(name, argumente, server, art)` — Aus dem Arbeitsfaden: fragt im Hauptfenster, ob die KI das Werkzeug aufrufen darf, und wartet auf die Antwort.
  - `_werkzeug_fragen(name, argumente, server_art)`
  - `_server_erlaubt(name, befehl)` — Aus dem Arbeitsfaden: zeigt den vollständigen Startbefehl des MCP-Servers und fragt vor dem Start (ein Programm auf diesem Rechner).
  - `_hinweis_fenster(titel, text)` — Ein Hinweis, den man nicht übersehen kann (statt nur einer Zeile in der Statusleiste).
  - `merke_ergebnis(titel, text, vorlage)`
  - `beschaeftigt()`
  - `chat_beschaeftigt()` — Für die Chat-Eingabe: ein fortlaufender Assistent im Hintergrund sperrt sie nicht (``dauer_verdraengen`` räumt ihn beim Senden weg).
  - `kontext_pruefen()` — Von Editor-Signalen gerufen: ``kontextGeaendert`` nur, wenn sich Markierung oder Leer-Sein wirklich geändert haben.
  - `_bezug_stand()` — Nur wenn eine Antwort mit Bezug im Chat steht: (Editor, Revision), damit die Oberfläche „Ersetzen/Einfügen“ neu bewertet.
  - `kontext()` — (Markierung da, Dokument leer, Modell für den Chat verbunden, Name des Chat-Modells) aus Editor und Konfiguration.
  - `verfuegbar()`
  - `zettel(text)`
  - `_einwilligung(modell, umfang, zeichen)` — Fragt vor dem ersten Senden an einen Dienst im Internet. Gespeichert wird je Anbieter und Umfang („auszug“ oder „dokument“), mit Datum;
  - `_eingabe()`
  - `starte(meldung, arbeit, danach, eing, aufgabe, modell)` — arbeit(text) → Ergebnisdict (im Hintergrund); danach(ergebnis, eingabe) im Hauptthread.
  - `_eingabe_binden(eing, meldung)` — Der Eingabe ihr Dokument (für die Prüfung beim Zurückkommen) und den Titel der Aufgabe mitgeben. → False, wenn der Editor schon weg ist.
  - `_fertig(auftrag, r)` — Ergebnis einer Hintergrundanfrage im Hauptthread: ``danach`` ist „bild“, „dauer“, „chat“ oder die Funktion der Textaufgabe.
  - `_fertig_bild(r, eing)` — Das erzeugte Bild nur einfügen, wenn Dokument und Schreibposition noch die vom Sendezeitpunkt sind.
  - `_fertig_chat(r, eing)`
  - `_fertig_text(danach, r, eing)`
  - `_eingabe_gueltig(eing)` — Nur Antworten für den aktiven Editor, das Dokument und die Revision vom Sendezeitpunkt dürfen weiterlaufen.
  - `bild_aus_text(beschreibung)` — Markierter Text (oder der übergebene) ist die Bildbeschreibung; das Bild tritt an die Stelle der Markierung.
  - `_bild_fertig(r, eing)`
  - `_preis(cent)`
  - `_einsetzen(r, eing, ganz_text, markiert_text)`
  - `_anhaengen(r, eing, name)` — Das Ergebnis hinter die Markierung (ohne Markierung: ans Ende des Textes) setzen — als ein Schritt für Rückgängig.

### `vcl/qt/eingabe/ki/ki_chat.py`

KIChat: fachlich abgegrenzte KI-Dienstlogik.

- **class `KIChatMixin`** — Teilverantwortung des KI-Dienstes; wird von KIDienst eingebunden.
  - `chat_senden(text, bild)` — Neue Nutzernachricht in ``chat_modell`` aufnehmen und senden. False, wenn nichts gesendet wurde (leer, beschäftigt, keine Zustimmung).
  - `denktiefe()`
  - `denktiefe_setzen(stufe)`
  - `werkzeugmodus()`
  - `werkzeugmodus_setzen(modus)` — „fragen“ oder „automatisch“. „automatisch“ gilt nur für diese Sitzung (``KIKonfig.speichern`` schreibt es nie) und nur für Lesen und
  - `kann_bild()`
  - `kann_denken()`
  - `werkzeuge_vorhanden()` — MCP-Server an UND ein Modell, das Werkzeuge im Chat nutzt (Ollama oder eigener Anbieter, nicht Claude).
  - `bild_hinweis()`
  - `denken_hinweis()`
  - `werkzeuge_hinweis()`
  - `chat_wiederholen()` — Die letzte Nutzernachricht erneut senden; die davorliegende Antwort/der Fehler fällt weg.
  - `chat_neu()`
  - `chat_abbrechen()` — Eine laufende Antwort wird nicht mehr angezeigt. Der Hintergrundfaden selbst lässt sich im Thread-Pool nicht unterbrechen und läuft aus.
  - `_aktion_bezug(eing)` — Bezug einer Aktion aus ihrer Eingabe (Editor, Text, Basis, Revision zum Start); ganzes Dokument: Einfügen am Ende, kein Ersetzen.
  - `aktion_in_chat(name, text, cent, bezug)`
  - `_chat_anfragen(aufnehmen)`
  - `chat_bezug()` — Stelle im Text zum SENDEZEITPUNKT: Markierung (markiert=True) oder Schreibmarke; None ohne Editor. Nur im Speicher.
  - `_bezug_lage(index)` — (Bezug, Editor, Grund). Editor nur, wenn Bezug und aktueller Editor noch zusammenpassen.
  - `bezug_gueltig(index, ersetzen)` — Für die Oberfläche: darf die Antwort ``index`` jetzt eingefügt (bzw. ersetzt) werden? (ok, Grund).
  - `rezension_gueltig(index)` — Für die Oberfläche: darf die Antwort ``index`` als nachverfolgte Änderungen eingetragen werden? (ok, Grund).
  - `antwort_vorschau(index, ersetzen)` — Vorschau als [(art, text)] (gleich/entfernt/neu); leer, wenn nichts anzuwenden ist.
  - `antwort_diff(index)` — Für die Oberfläche: Stücke [(art, text)] Kern gegen die beim Fragen markierte Stelle, ohne Klick; None, wenn der Bezug ungültig ist oder (ohne Markierung) die Antwort keine Überarbeitung des Dokuments ist.
  - `antwort_index(nr)` — Kennung (``nr``) einer Nachricht → aktueller Index im Chat; None, wenn sie nicht mehr da ist.
  - `antwort_lage(index)` — Alles für das Vergleichsfenster in einem Aufruf: {gueltig, nr, vorher, nachher, stuecke, einfuegen, ersetzen, rezension}.
  - `antwort_einfuegen(index)` — Antwort ``index`` hinter der gemerkten Stelle einfügen (ein Schritt für Rückgängig). → (ok, Meldung); bei Ablehnung wird nichts geändert.
  - `antwort_ersetzen(index)` — Die beim Fragen markierte Stelle durch die Antwort ersetzen (ein Schritt); ohne Markierung das ganze Dokument, wenn die Antwort es überarbeitet. Nur bei unverändertem Text. → (ok, Meldung).
  - `antwort_rezension(index)` — Die Überarbeitung als nachverfolgte Änderungen (Autor „KI“) eintragen: Altes bleibt durchgestrichen stehen, Neues ist markiert (ein Schritt für Rückgängig).
  - `_antwort_anwenden(index, ersetzen, rezension)`
  - `_chat_bereit()` — Modell da und Zustimmungen erteilt? Bei Markierung gilt der Umfang „auszug“, sonst „dokument“ (die Sperre an der Sendestelle bleibt).
  - `_chat_los(verlauf, kennung)` — Kontext des Chats: die Markierung, wenn es eine gibt (weniger Text verlässt den Rechner), sonst das Dokument.
  - `_chat_teil(kennung, text)`

### `vcl/qt/eingabe/ki/ki_dauerbetrieb.py`

KIDauerbetrieb: fachlich abgegrenzte KI-Dienstlogik.

- **class `KIDauerbetriebMixin`** — Teilverantwortung des KI-Dienstes; wird von KIDienst eingebunden.
  - `dauerbetrieb()` — Hauptschalter: nur wenn er an ist, läuft irgendein fortlaufender Assistent.
  - `_dauer_einwilligung(modell)` — Klartext-Frage (nur bei Anbietern außerhalb dieses Rechners): „Sendet bei jeder Änderung den geänderten Absatz an <Anbieter>“.
  - `dauerbetrieb_setzen(an)` — Hauptschalter ein-/ausschalten; False, wenn das Einschalten abgelehnt wurde oder nicht möglich ist.
  - `assistent_an_setzen(id_, an)` — Einen fortlaufenden Assistenten an-/ausschalten (läuft erst, wenn auch ``dauerbetrieb()`` an ist); False bei Ablehnung.
  - `_dauer_aus(a, grund)` — Fehler oder fehlende Erlaubnis: den Assistenten ausschalten und es sagen — nie stumm wiederholen.
  - `dauer_geaendert(art)` — Von Dokument-/Markierungssignalen gerufen (oberflaeche/programmfenster.py): startet die Ruhezeit des Assistenten neu.
  - `_dauer_eingabe(a)`
  - `_dauer_editor_passt()` — Der Timer gehört zu dem Editor, dessen Änderung ihn ausgelöst hat; ein Tabwechsel darf keinen Assistenten im neuen Tab starten.
  - `_dauer_drossel_frei()` — False, wenn die Drossel noch wartet (Timer neu gestellt) oder die Stundengrenze erreicht ist (Pause gemeldet).
  - `_dauer_erlaubt(a, modell)` — Modell eingerichtet und Erlaubnis vorhanden? Sonst wird der Assistent mit Meldung ausgeschaltet.
  - `_dauer_starten(a, eing, schluessel, modell)`
  - `dauer_verdraengen()` — Interaktive Anfragen (Chat) haben Vorrang: einen laufenden fortlaufenden Assistenten abbrechen und sein Ergebnis verwerfen.
  - `_dauer_nach_vorrang()` — Nach der interaktiven Anfrage: den verdrängten Assistenten wieder einplanen.
  - `_dauer_los()` — Nach der Ruhezeit: den ersten fälligen Assistenten starten (die übrigen kommen nach seinem Ergebnis dran).
  - `_dauer_fertig(r, eing)`
  - `_dauer_kommentar(ed, eing, text, autor)`
  - `_dauer_ersetzen(a, eing, text, begruendung, r)` — Ersetzen nur nach Bestätigung; ein Undo-Schritt (``_einsetzen``).

## `vcl/qt/fenster`

### `vcl/qt/fenster/__init__.py`

Paket.


### `vcl/qt/fenster/app.py`

Einstieg: python -m lunivo_writer [Datei …]

- `main(argv)`

## `vcl/qt/fenster/befehle`

### `vcl/qt/fenster/befehle/__init__.py`

Paket.


### `vcl/qt/fenster/befehle/hilfen.py`

Gemeinsame Kleinigkeiten der Befehls-Bausteine.

- **class `FreiMenue`** — Die Menüs des Reiters Zeichentools: dieselben Baukasten-Menüs wie neben dem Bild, wirken aber auf den Editor, der bei der Wahl aktuell ist.
  - `formstile(cmd)`
  - `fuell(cmd)`
  - `kontur(cmd)`

### `vcl/qt/fenster/befehle/tabellenaktionen.py`

Die Tabellenaktionen „Einfügen“ und „Löschen“ - eine gemeinsame Definition für Tabellentools, Mini-Leiste und Kontextmenü.

- **class `Tabellenaktion`**(NamedTuple)

## `vcl/qt/fenster/befehle/hauptreiter`

### `vcl/qt/fenster/befehle/hauptreiter/__init__.py`

Unterpaket ``hauptreiter`` von ``framework.befehle``.


### `vcl/qt/fenster/befehle/hauptreiter/datei.py`

Befehle: Datei, Vorlagen, Schutz.

- **class `DateiBefehle`** — Befehle des Bandes: Datei, Vorlagen, Schutz. Ein Baustein von ``Befehle`` (siehe ``kern/befehlsliste.py``).
  - `zuletztOeffnen(pfad)`
  - `zuletztEntfernen(pfad)`
  - `optionen(k)`
  - `fensterWaehlen(tab)`
  - `neu(k)`
  - `oeffnen(k)`
  - `speichern(k)`
  - `speichernUnter(k)`
  - `w_speichernAls(k, ext)`
  - `speichernPdf(k)`
  - `drucken(k)`
  - `vorschau(k)`
  - `eigenschaften(k)`
  - `umbenennen(k)`
  - `schliessen(k)`
  - `beenden(k)`
  - `ueber(k)`
  - `rueckgaengig(k)`
  - `wiederholen(k)`
  - `neuAusVorlage(k)`
  - `vorlagenDurchsuchen(k)`
  - `dokumentSchuetzen(k)`
  - `exportierenPng(k)` — Öffnet den Bildexport in der rechten Spalte des Datei-Menüs.
  - `kopieSpeichern(k)`
  - `exportierenDocx(k)`
  - `exportierenOdt(k)`
  - `exportierenTxt(k)`
  - `druckerWaehlen(k)`
  - `menue_zuletzt()`

### `vcl/qt/fenster/befehle/hauptreiter/einfuegen.py`

Befehle: Einfügen.

- **class `EinfuegenBefehle`**(EinfuegenObjektBefehle) — Befehle des Bandes: Einfügen. Ein Baustein von ``Befehle`` (siehe ``kern/befehlsliste.py``).
  - `seitenumbruch(k)`
  - `tabelleRaster(k)`
  - `tabelleZeichnen(k)` — Stift: Rechteck aufziehen, die Tabelle kommt dorthin (``tabellen_bedienung.py`` der Zeichenfläche); Esc beendet.
  - `tabelleRadierer(k)` — Radiergummi: Klick auf eine Zellenlinie verbindet die Zellen daneben (``tabellen_bedienung.py``); Esc beendet.
  - `bild(k)`
  - `hyperlink(k)` — Fenster „Hyperlink“ (Datei oder Webseite, Aktuelles Dokument, E-Mail-Adresse).
  - `objekt(k, als_symbol)` — Fenster „Objekt einfügen“: Inhalt einer Datei (Text, Bild) oder ein Dateisymbol mit Link.
  - `_datei_einsetzen(pfad, art)` — Bild ins Dokument, Text (DOCX, ODT, RTF, TXT, MD) mit seinem Inhalt, alles andere als Dateisymbol mit Link.
  - `dateiObjekt(k)` — „Datei-Objekt“ wie in der Vorlage: gleich das Fenster „Dateiobjekt einfügen“ (Lunivos Dateifenster); die gewählte Datei kommt
  - `menue_objektKlappe()`
  - `kopfFussZeigen(k)`
  - `menue_seitenzahlKlappe()` — Seitenzahl wie in der Vorlage: zehn Vorgaben (Kopf-/Fußzeile links, Mitte, rechts, außen, innen), darunter Einfügen … und Entfernen.
  - `_seitenzahl_vorgabe(schl)`
  - `seitenzahlEinfuegen(k)` — Fenster „Seitenzahl einfügen“; „Übernehmen für“ entscheidet, welche Abschnitte es trifft. „Von aktueller Seite“ beginnt am
  - `seitenzahlenEntfernen(k)`
  - `_eigene_wasserzeichen()` — Eigene Wasserzeichen (Text oder Bild) aus den Einstellungen.
  - `menue_wasserzeichenKlappe()` — Wasserzeichen wie in der Vorlage: „Benutzerdefiniert“ (eigene + Hinzufügen), „Voreinstellung“, darunter Einfügen … und Entfernen.
  - `seitenzahlKlappe(k)`
  - `leereSeite(k, quer)` — Leere Seite: ein neues Blatt hinter der Seite der Schreibmarke (Vertikal/Horizontal; ohne Angabe wie die Seite davor).
  - `sonderzeichen(k)` — Fenster „Symbol“ (Weitere Symbole …) in der Seitenleiste; „Einfügen“ setzt das Zeichen an die Schreibmarke.
  - `_symbol_daten()` — Die eine Datenbasis von Klappe und Fenster „Symbol“: zuletzt verwendet, benutzerdefinierte Liste, Tastenkombinationen.
  - `symbol_tasten_anwenden()` — Tastenkombinationen der benutzerdefinierten Symbole als Kürzel des Hauptfensters setzen (alte werden ersetzt).
  - `_sym(name)`
  - `menue_umbruecheKlappe()` — Umbrüche wie in der Vorlage: Seite, Spalte, Textfluss, dann die vier Abschnittsumbrüche.
  - `menue_leereSeiteKlappe()`
  - `menue_tabelleKlappe()` — Tabelle wie in der Vorlage: 10 × 10 Zellen (fügt an der Schreibmarke ein), darunter Einfügen, Zeichnen, Text ↔ Tabelle;
  - `menue_bildKlappe()`
  - `menue_textfeldKlappe()`
  - `textfeldVertikal(k)` — Textfeld mit senkrecht laufendem Text: dasselbe freie Objekt wie das waagerechte (Rahmen, Griffe, Schnellleiste), Richtung vertikal.
  - `textfeldMehrzeilig(k)`
  - `menue_schnellbausteineKlappe()` — Schnellbausteine wie in der Vorlage: AutoText-Liste ▸ und Felder …
  - `_bausteine_fuellen(m)` — AutoText-Liste wie in der Vorlage: die vier Seitenzahl-Texte, dann die eigenen und mitgelieferten Bausteine, zuletzt
  - `_autotext_seite(teile)`
  - `autotextHinzufuegen(k)` — Die Markierung als AutoText (Textbaustein) speichern; der Name kommt aus dem Fenster „AutoText erstellen“.
  - `schnellbausteine(k)`
  - `felder(k)` — Fenster „Felder“ (Schnellbausteine ▸ Felder …). TOC fügt ein echtes Inhaltsverzeichnis ein, TC einen ausgeblendeten
  - `menue_symbolKlappe()` — Symbol wie in der Vorlage: zuletzt verwendete und benutzerdefinierte Symbole als Kacheln, darunter „Weitere Symbole …“.
  - `_symbole_zuletzt()`
  - `_symbol_merken(z)`
  - `_symbol_einfuegen(z)`
  - `symbol(k)`
  - `zahl(k)`
  - `textInTabelle(k)`
  - `tabelleInText(k)`
  - `inhaltsverzeichnis(k)` — Fenster „Inhaltsverzeichnis“ (Füllzeichen, Ebenen, Seitenzahlen, Verknüpfungen); OK fügt es ein oder schreibt das
  - `verzeichnisseAktualisieren(k)`

### `vcl/qt/fenster/befehle/hauptreiter/einfuegen_objekte.py`

Einfügen-Befehle für Illustrationen, Text, Symbole und Seiten.

- **class `EinfuegenObjektBefehle`**
  - `_bild_einfuegen(img, alt, art, daten)`
  - `formenGalerie(k)`
  - `menue_formenKlappe()` — Formen wie in der Vorlage: Gruppen (Linie, Rechteck, Standardformen, Blockpfeile, …) mit kleinen Umrissbildern.
  - `formEinfuegen(k, name)` — Die Form ``name`` (Katalog ``formen_katalog``, auch Linien und Pfeile) einfügen: im Zeichenbereich dort, sonst als freies Objekt.
  - `zeichenbereich(k)` — Einfügen ▸ Formen ▸ Neuer Zeichenbereich (siehe ``editor/objekte/formen.py``).
  - `zeichnen(k)`
  - `smartart(k)`
  - `smartartText(k)`
  - `menue_smartartLayout()`
  - `menue_smartartFarben()`
  - `wordart(k)`
  - `wordartVorgabe(k, nr)` — WordArt aus der Galerie: fügt sofort „Hier Text einfügen“ im gewählten Stil als freies Objekt ein — ausgewählt (Rahmen, acht Griffe,
  - `wordartBearbeiten(k)` — Text und Stil des gewählten WordArt-Objekts im Fenster „WordArt“ ändern.
  - `textfeldBearbeiten(k)` — Im gewählten Textfeld direkt schreiben (Doppelklick, Enter oder F2 auf das Textfeld).
  - `menue_wordartKlappe()` — Galerie „Formatvorlage“: 15 Stile als „A“ auf hellem Kachelgrund (wie in der Vorlage, auch im dunklen Thema gut zu erkennen).
  - `menue_gleichungKlappe()` — Gleichung wie in der Vorlage: eingebaute Gleichungen als große Kacheln mit Namen, darunter „Neue Gleichung einfügen …“.
  - `menue_deckblattKlappe()` — Deckblätter wie in der Vorlage: Kopf „Stil“ mit Hochformat/Querformat, darunter die Gestaltungen als Seitenbilder in vier Spalten
  - `deckblattVorlage(k, vorlage, quer)` — Aus der Galerie (``gewaehlt`` liefert den Namen als ``k``) oder als Befehl ``deckblattVorlage:["Sonne"]``.
  - `menue_diagrammKlappe()` — Klappe am Diagramm-Knopf: Diagramm … (Fenster) und Neuer Zeichenbereich.
  - `diagramm(k)`
  - `piktogramm(k)`
  - `screenshot(k)`
  - `_aufnehmen(nur_bereich)`
  - `_bereich_fertig(pm)`
  - `_foto_einfuegen(pm)`
  - `textfeld(k)`
  - `initiale(k)`
  - `textAusDatei(k)`
  - `formel(k)`
  - `schnelltabelle(k)`
  - `deckblatt(k)`
  - `datumUhrzeit(k)`
  - `textbaustein(k)`
  - `textbausteine(k)`
  - `schnellbaustein(k)` — F3: steht vor der Schreibmarke ein Kürzel, kommt der Baustein sofort; sonst die Liste aller Bausteine zum Auswählen.

### `vcl/qt/fenster/befehle/hauptreiter/ki.py`

Befehle: KI, Vorlesen.

- **class `KIBefehle`** — Befehle des Bandes: KI, Vorlesen. Ein Baustein von ``Befehle`` (siehe ``kern/befehlsliste.py``).
  - `w_schnelleAktionErstellen(k)` — „Schnelle KI-Aktion erstellen“: ein Eintrag (art „aktion“) in der Liste der Assistenten.
  - `w_kiAssistentErstellen(k)` — „Neuen Assistenten erstellen“: das Fenster ``KIAssistentDialog`` (oberflaeche/dialoge/ki/ki_dialoge.py); ``werte()`` liefert die Felder für
  - `menue_assistenten()` — Das Menü „KI-Aktionen“: Schnelle KI-Aktionen und fortlaufende Assistenten (mit Haken an/aus) getrennt, neu anlegen, entfernen, Ergebnisse.
  - `menue_silbenTrennungMenue()` — Zur Silbentrennung: wo man die Trennstriche sieht (die Bearbeitungsansicht zeigt sie nicht) und die Einstellungen.
  - `silbentrennungVorschau(k)`
  - `menue_silbenMenue()`
  - `vorlesen(k)`
  - `vorlesenAbSatz(k)`
  - `vorlesenStopp(k)`
  - `stimmeWaehlen(k)`
  - `kiKorrektur(k)`
  - `kiVorschlaege(k)`
  - `kiUmformulieren(k)`
  - `kiZusammenfassen(k)`
  - `w_kiUebersetzenErsetzen(k)`
  - `w_kiUebersetzenZeigen(k)`
  - `kiEntwerfen(k)`
  - `w_chatUmschalten(k)`
  - `_ki_einstellungen(reiter)`
  - `w_kiEinstellungen(k)`
  - `w_kiKonfiguration(k)`
  - `w_kiSprache(k)`
  - `w_eigenenAnbieterHinzufuegen(k)`
  - `w_kiVergleich(k, nr)` — Vorher/Nachher-Fenster einer KI-Antwort (Kennung ``nr`` der Chat-Nachricht) in der Seitenleiste.
  - `w_kiErgebnisse(k)`
  - `kiTextInBild(k)`
  - `kiTextAktion(k, aktion)`

### `vcl/qt/fenster/befehle/hauptreiter/pruefen.py`

Befehle: Überprüfen, Schreibhilfe, Vergleichen.

- **class `PruefenBefehle`** — Befehle des Bandes: Überprüfen, Schreibhilfe, Vergleichen. Ein Baustein von ``Befehle`` (siehe ``kern/befehlsliste.py``).
  - `woerterZaehlen(k)` — Wörter zählen wie in der Vorlage: Statistiken des Dokuments, auf Wunsch samt Fuß- und Endnoten.
  - `_jetzt_pruefen()` — Prüfen (F7): ohne Text eine deutliche Rückmeldung statt einer leeren Seitenleiste.
  - `rechtschreibung(k)`
  - `w_pruefen(k)`
  - `gruendlichPruefen(k)`
  - `wellen(k)` — Rote Wellenlinien beim Schreiben an/aus (derselbe Schalter wie „We“ in der Seitenleiste und in „Welche Hilfe wann“).
  - `an_wellen()`
  - `vorhersage(k)`
  - `an_vorhersage()`
  - `autokorrektur(k)`
  - `an_autokorrektur()`
  - `tafelZeigen(k)`
  - `welcheHilfe(k)`
  - `w_optionenOeffnen(k, seite)`
  - `zeilenfokus(k)`
  - `an_zeilenfokus()`
  - `bearbeitungSperren(k)`
  - `an_bearbeitungSperren()`
  - `lesemodus(k)`
  - `an_lesemodus()`
  - `_fassung_laden(pfad)` — Die Datei als Fassung beim Framework laden; → ihre Nummer (``None``, wenn sie sich nicht lesen lässt).
  - `_ergebnis_blatt(titel, ziel, page)` — Öffnet das Ergebnis (``ziel``: Nummer eines Dokuments, das das Framework bereithält) in einem neuen Blatt.
  - `dokumenteVergleichen(k)`
  - `dokumenteZusammenfuehren(k)`
  - `_neues_blatt(titel)`
  - `umschlag(k)`
  - `etiketten(k)`
  - `seriendruckfeld(k)`
  - `adressblock(k)`
  - `seriendruckregel(k)`
  - `seriendruck(k)`
  - `_form_dialog(art)`
  - `formTextfeld(k)`
  - `formAuswahl(k)`
  - `tabstopps(k)`
  - `geheZu(k, art)` — „Gehe zu“ (Strg+G): der Reiter im Feld „Suchen und ersetzen“ der linken Seitenleiste.
  - `vollbild(k)`
  - `an_vollbild()`
  - `formDatum(k)`
  - `formKasten(k)`
  - `formKnopf(k)`
  - `formLeeren(k)`
  - `thesaurus(k)`
  - `_wie_geschrieben(alt, neu)`
  - `barrierefrei(k)`
  - `pruefsprache(k)`
  - `pruefsprache_aktuell()`
  - `pruefsprache_setzen(kennung)` — Die Sprache des Dokuments für die Korrekturhilfen (wird in der Datei vermerkt) — vom Band und vom Fenster „KI-Einstellungen“ benutzt.

### `vcl/qt/fenster/befehle/hauptreiter/seite.py`

Befehle: Seite, Abschnitte, Spalten.

- `_abschnitt_wasserzeichen(ps, i, nr, bereich, w, alt)` — Das Wasserzeichen, das der Abschnitt Nummer ``i`` nach „Übernehmen für“ bekommt; ``_UNVERAENDERT``, wenn er es behält.
- **class `SeiteBefehle`** — Befehle des Bandes: Seite, Abschnitte, Spalten. Ein Baustein von ``Befehle`` (siehe ``kern/befehlsliste.py``).
  - `w_setzeRandVorgabe(k, art)`
  - `galerie_randVorgaben()` — Die Randvorgaben der Galerie im Band: ``[(art, Beschriftung), ...]``.
  - `randVorgabeWaehlen(art)`
  - `setzeRaender(oben, unten, links, rechts)`
  - `w_randVorgabeJetzt()`
  - `seitenraender(k, *_)`
  - `spaltenSetzen(k, n)`
  - `w_spaltenJetzt()`
  - `spalten(k)`
  - `spaltenumbruch(k)` — Der Text danach beginnt in der nächsten Spalte (bei einer Spalte: auf der nächsten Seite).
  - `w_setzePapier(k, art)`
  - `w_papierJetzt()`
  - `w_querJetzt()`
  - `w_setzeQuer(k, quer)` — Hochformat (False) oder Querformat (True) für den Abschnitt am Zeiger.
  - `querformat(k)`
  - `w_setzeThema(k, wahl)`
  - `w_themaJetzt()`
  - `_haken_auffrischen(m, jetzt)` — Vor dem Aufklappen die aktuelle Kachel markieren (die Menüs werden nur einmal gebaut).
  - `menue_raenderKlappe()`
  - `menue_ausrichtungKlappe()`
  - `menue_groesseKlappe()`
  - `menue_spaltenKlappe()`
  - `menue_textrichtungKlappe()` — Textrichtung wie in der Vorlage. Lunivo setzt Text nur waagerecht; die senkrechten Richtungen bleiben grau.
  - `menue_zeilennummernKlappe()`
  - `zeilennummernArt(k, art)` — ``art``: None = keine, "" = fortlaufend, "seite" = jede Seite neu.
  - `_ohne_zeilennr()`
  - `zeilennummernUnterdruecken(k)` — Der Absatz an der Schreibmarke (oder die markierten) bekommt keine Zeilennummern — oder wieder welche.
  - `menue_ausrichtenKlappe()` — Ausrichten wie in der Vorlage: die Form oder das freie Bild am Blatt ausrichten; was eine Mehrfachauswahl braucht, bleibt grau.
  - `_seite_aendern(**felder)`
  - `menue_seitenfarbe()`
  - `menue_seitenfarbeKlappe()` — Seitenfarbe wie in der Vorlage: Palette, darunter Hintergrundbild und anderer Hintergrund (in Lunivo noch grau) und das
  - `seitenfarbe(k)`
  - `wasserzeichen(k)`
  - `_wasserzeichen_setzen(w, bereich)` — Wasserzeichen für das ganze Dokument oder nur den Abschnitt mit der Schreibmarke („Übernehmen für“).
  - `seitenrahmen(k)`
  - `netzlinien(k)`
  - `an_netzlinien()`
  - `absatzabstand(k)`
  - `_abstand_setzen(vor, nach)`
  - `zeilennummern(k)`
  - `an_zeilennummern()`
  - `silbentrennung(k)`
  - `an_silbentrennung()`
  - `textrichtung(k)`
  - `textrichtungLinks(k)`
  - `textrichtungRechts(k)`
  - `zeilenumbruch(k)` — Zeilenumbruch ohne neuen Absatz (Umschalt+Enter).
  - `an_textrichtung()`
  - `menue_designsKlappe()`
  - `designSetzen(k, name)` — Design: Schrift der Überschriften und des Textes, Farbe der Überschriften — für das ganze Dokument (ein Schritt).
  - `menue_farbenKlappe()`
  - `farbschemaSetzen(k, name)`
  - `_farbe_eigen()`
  - `menue_schriftartenKlappe()`
  - `schriftpaarSetzen(k, name)`
  - `menue_effekteKlappe()`
  - `effektSetzen(k, name)` — Effekt an die markierte Form bzw. das markierte freie Bild; ist nichts markiert, an alle im Dokument.
  - `designs(k)`
  - `farbschema(k)`
  - `designSchriften(k)`
  - `designEffekte(k)`
  - `abschnittsumbruch(k, art)`
  - `abschnittLoeschen(k)`
  - `abschnittVorher(k)`
  - `abschnittNaechster(k)`
  - `abschnittNavigation(k)`
  - `abschnittEinstellungen(k)`
  - `schriftartMehr(k)`
  - `papierformatFenster(k)`
  - `fusszeileBearbeiten(k)`
  - `tabelleSortieren(k)`

### `vcl/qt/fenster/befehle/hauptreiter/serien.py`

Befehle: Seriendruck (Reiter „Mailings“ nach der Vorlage).

- **class `SerienBefehle`** — Befehle des Kontext-Reiters „Mailings“. Ein Baustein von ``Befehle`` (siehe ``kern/befehlsliste.py``).
  - `_serie()`
  - `_hat_quelle()`
  - `_gewaehlte()` — Die angehakten Sätze, mit den Namen der Felder im Text.
  - `an_serienVorschau()`
  - `an_serienHervorheben()`
  - `serienReiter(k)` — Verweise ▸ Seriendruck: den Reiter „Mailings“ zeigen und dorthin wechseln.
  - `serienSchliessen(k)`
  - `serienQuelle(k)` — Datenquelle öffnen: eine Empfängerliste als Text (CSV mit ; , oder Tabulator; erste Zeile = Spaltennamen).
  - `_quelle_setzen(pfad, spalten, saetze)`
  - `serienQuelleSchliessen(k)`
  - `menue_serienQuelleKlappe()`
  - `serienEmpfaenger(k)`
  - `serienFeld(k)`
  - `serienNaechster(k)`
  - `serienHervorheben(k)` — Seriendruckfelder hervorheben: der farbige Hintergrund der Felder an oder aus (nur Anzeige, ändert den Text nicht).
  - `serienZuordnen(k)`
  - `_briefe()`
  - `_vorschau_auffrischen()`
  - `serienVorschau(k)` — Seriendruck-Vorschau an/aus: zeigt den Brief des gewählten Datensatzes; die Vorlage bleibt unverändert.
  - `_gehe_satz(wohin)`
  - `serienErster(k)`
  - `serienVorheriger(k)`
  - `serienNaechsterSatz(k)`
  - `serienLetzter(k)`
  - `feld_datensatz()` — Das Feld zwischen „Vorheriger“ und „Nächster Datensatz“: Nummer des gezeigten Datensatzes (Eingabe springt dorthin).
  - `_datensatz_anzeigen()`
  - `serienNeuesDokument(k)` — In neuem Dokument zusammenführen: alle Briefe hintereinander, je Brief eine neue Seite.
  - `serienEinzeln(k)` — In anderem neuen Dokument zusammenführen: jeder Brief als eigene DOCX-Datei in einem Ordner.
  - `serienDrucker(k)` — An Drucker zusammenführen: die Briefe in ein neues Dokument und gleich das Druckfenster.

### `vcl/qt/fenster/befehle/hauptreiter/text.py`

Kompatible Fassade für Zeichen-, Absatz- und Formatvorlagenbefehle.

- **class `TextBefehle`**(TextZeichenBefehle, TextAbsatzBefehle, TextVorlagenBefehle) — Befehle des Bandes: Zeichen und Absatz; öffentliche Fassade.

### `vcl/qt/fenster/befehle/hauptreiter/text_absatz.py`

TextAbsatzBefehle: fachlich abgegrenzte Bandbefehle.

- **class `TextAbsatzBefehle`** — Teilbereich der Textbefehle; wird von TextBefehle zusammengesetzt.
  - `punkte(k)`
  - `an_punkte()`
  - `zahlen(k)`
  - `an_zahlen()`
  - `_listenraster(art, titel)` — Auswahl der Aufzählungs- bzw. Nummerierungsarten: dieselben Kacheln und Listen wie im Fenster „Nummerierung und Aufzählungszeichen“.
  - `_liste_setzen(spec)`
  - `listeDialog(seite)` — Fenster „Nummerierung und Aufzählungszeichen“ (Baukasten); das Ergebnis gilt für den Absatz an der Schreibmarke.
  - `menue_aufzaehlungKlappe()`
  - `menue_nummerierungKlappe()`
  - `einzugMehr(k)`
  - `einzugWeniger(k)`
  - `einzugGenau(k)`
  - `ebeneHoeher(k)`
  - `ebeneTiefer(k)`
  - `links(k)`
  - `an_links()`
  - `mitte(k)`
  - `an_mitte()`
  - `rechts(k)`
  - `an_rechts()`
  - `block(k)`
  - `an_block()`
  - `menue_zeilenabstandKlappe()`
  - `steuerzeichenZeigen(k)`
  - `an_steuerzeichenZeigen()`
  - `verteilt(k)`
  - `formatUebertragen(k)`
  - `an_formatUebertragen()`
  - `sortieren(k)` — Sortiert die markierten Absätze (ohne Markierung das ganze Dokument); „Text sortieren“ fragt Schlüssel, Typ und Richtung,
  - `menue_absatzSchattierung()`
  - `menue_absatzRahmen()`
  - `_rahmen_seite(schluessel)` — Eintrag des Rahmen-Menüs: einzelne Seiten ein-/ausschalten, alle, außen oder keine.
  - `absatzRahmen(k, seite)` — Fenster „Rahmen und Schattierung“ (Reiter Rahmen · Seitenrand · Schattierung); ``seite`` wählt den Reiter.

### `vcl/qt/fenster/befehle/hauptreiter/text_vorlagen.py`

TextVorlagenBefehle: fachlich abgegrenzte Bandbefehle.

- **class `TextVorlagenBefehle`** — Teilbereich der Textbefehle; wird von TextBefehle zusammengesetzt.
  - `_stile_fertig()` — Nach jeder Änderung an den Vorlagen: Galerie neu füllen, Tastenkombinationen der Vorlagen in allen Dokumenten neu setzen.
  - `_taste_belegt(taste, eigene)` — Name dessen, was die Tastenkombination schon hat (Befehl im Fenster oder andere Vorlage), sonst None.
  - `neueFormatvorlage(k)` — Fenster „Neue Formatvorlage“ (Baukasten); die Werte kommen vom Absatz an der Schreibmarke.
  - `formatvorlageAendern(name)` — Rechtsklick auf eine Vorlage in der Galerie ▸ Ändern …: dasselbe Fenster, der Name steht fest.
  - `formatvorlageLoeschen(name)`

### `vcl/qt/fenster/befehle/hauptreiter/text_zeichen.py`

TextZeichenBefehle: fachlich abgegrenzte Bandbefehle.

- **class `TextZeichenBefehle`** — Teilbereich der Textbefehle; wird von TextBefehle zusammengesetzt.
  - `stilAnwenden(name)`
  - `stilVorschau(name, ed)` — Stilvorschau (Überfahren der Galerie): „Fließtext“ gilt als „Standard“.
  - `schriftGroesser(k)`
  - `schriftKleiner(k)`
  - `schlicht(k)`
  - `fett(k)`
  - `_zeichen_dict()` — Das wirksame Zeichenformat an der Schreibmarke als Wörterbuch (Modellnamen); in Kopf-/Fußzeile aus deren Feld.
  - `an_fett()`
  - `kursiv(k)`
  - `an_kursiv()`
  - `unter(k)`
  - `an_unter()`
  - `menue_unterstrichKlappe()` — Wie in der Vorlage: die Linienarten als Bild, „Mehr Unterstreichungen …“ (Fenster Schriftart) und „Unterstreichungsfarbe“ mit der
  - `_unterfarbe(farbe)` — Farbe der Unterstreichung; ist der Text noch nicht unterstrichen, wird er es einfach (wie in der Vorlage).
  - `durchJetzt(k)`
  - `an_durchJetzt()`
  - `symbolname_durchJetzt()`
  - `menue_durchKlappe()`
  - `_durch_waehlen(art)`
  - `betonung(k)` — Betonungszeichen (Punkt über jedem Buchstaben) an- oder ausschalten; andere Zeichen wählt das Fenster „Schriftart“.
  - `an_betonung()`
  - `menue_einstellungenKlappe()` — Knopf „Einstellungen“ wie in der Vorlage: die Fenster des Reiters Start.
  - `stileGalerie(k)` — Knopf „Stile“ der Arbeitsleiste: die Galerie aller Formatvorlagen (mit Anlegen, Ändern und Löschen) unter dem Knopf.
  - `formatvorlagenBereich(k)` — „Formatvorlagen und Formatierung“: die Liste aller Formatvorlagen in der rechten Seitenleiste (wie der Bereich der Vorlage).
  - `objekteWaehlen(k)` — Springt zum nächsten Bild im Text und markiert es (dann erscheinen die Bildtools).
  - `zeichenumriss(k)`
  - `an_zeichenumriss()`
  - `zeichenschattierung(k)`
  - `an_zeichenschattierung()`
  - `texteffekte(k)` — „Texteffekte formatieren“ in der rechten Seitenleiste: die Änderungen wirken sofort an der Markierung, solange der Bereich offen ist.
  - `_effekt_setzen(**teile)` — Einen Teil der Texteffekte der Markierung ersetzen (Wert ``None`` nimmt ihn weg); die übrigen Effekte bleiben.
  - `menue_texteffekteKlappe()` — Menü am Knopf „Texteffekte“ wie in der Vorlage: WordArt, Schatten, Spiegelung, Leuchteffekt (je mit Bildchen zum Anklicken), 3D-Drehung und
  - `texteffekteFenster(k)` — Dasselbe als eigenes Fenster (mit „OK“), wie es das Schriftart-Fenster und die Formatvorlage benutzen.
  - `effekt(k)`
  - `durch(k)`
  - `an_durch()`
  - `hoch(k)`
  - `an_hoch()`
  - `tief(k)`
  - `an_tief()`
  - `schreibweise(k)`
  - `symbolname_schreibweise()`
  - `_aa_waehlen(wahl)`
  - `menue_schreibweiseKlappe()`
  - `schreibweiseFenster(k)` — Das Fenster „Groß-/Kleinschreibung“ (Zusatzfenster in der Seitenleiste).
  - `zeichenSkalierung(k, prozent)` — Zeichenskalierung: Breite der Zeichen des gewählten Texts in Prozent (wie „Skalieren“ im Fenster Schriftart).
  - `zeichenSkalierungJetzt()` — Aktuelle Zeichenskalierung in Prozent am Cursor (für den Haken im Menü Zeichen-Layout).
  - `umschlosseneZeichen(k)` — Das Fenster „Eingeschlossene Zeichen“: der gewählte Text bekommt Kreis, Quadrat, Dreieck oder Raute.
  - `phonetischesLeitzeichen(k)` — Das Fenster „Phonetisches Leitzeichen“: Leittext über dem gewählten Text.
  - `_farbmenue(setzen, ohne_text, vorschau, **opt)` — Die gemeinsame Farbpalette; ``setzen`` bekommt eine QColor oder None („keine“).
  - `schriftfarbeJetzt(k)`
  - `menue_schriftfarbeKlappe()`
  - `hervorhebenJetzt(k)`
  - `menue_hervorhebenKlappe()`

## `vcl/qt/fenster/befehle/kontextreiter`

### `vcl/qt/fenster/befehle/kontextreiter/__init__.py`

Unterpaket ``kontextreiter`` von ``framework.befehle``.


### `vcl/qt/fenster/befehle/kontextreiter/bildtools.py`

Befehle: Kontext-Reiter „Bildtools“ für frei positionierte Bilder (Datei, Bildschirmfoto, Piktogramm): Zuschneiden, Größe, Farbe.

- **class `BildToolsBefehle`**
  - `_bz()` — Das gewählte freie Bild (``bildlayout``-Ziel) oder None (dann Hinweis in der Statuszeile).
  - `bildZuschneidenModus(k)` — Zuschneiden ein/aus: schwarze Eckwinkel und Kantenstriche; Ziehen schneidet ab (der Zuschnitt wird als Anteil gespeichert).
  - `an_bildZuschneidenModus()`
  - `bildZuschneidenForm(k, name)` — Nach Form zuschneiden: ``name`` ist eine Form des Formenkatalogs (zum Beispiel „Ellipse“, „Herz“).
  - `bildZuschneidenSkala(k, verhaeltnis)` — Nach Skala zuschneiden: Seitenverhältnis wie ``"16:9"``, ``"4:3"``, ``"1:1"`` (mittiger Ausschnitt).
  - `bildDrehen(k, richtung)` — Das Bild um 90° drehen: ``richtung`` ist ``"rechts"`` oder ``"links"`` (nutzt ``zeichenDrehen``).
  - `bildZuschneidenZuruecksetzen(k)` — Form und Größe zurücksetzen: Maske und Zuschnitt entfernen, das ganze Bild im ursprünglichen Seitenverhältnis.
  - `bildGroesseZuruecksetzen(k)` — Größe zurücksetzen: Originalgröße des sichtbaren Ausschnitts in Bildpunkten.
  - `bildSeitenverhaeltnis(k)` — Seitenverhältnis sperren ein/aus (auch Ziehen an den Kanten hält es dann).
  - `an_bildSeitenverhaeltnis()`
  - `bildTransparent(k, toleranz)` — Transparente Farbe: eine Farbe des Bildes wählen (Farbfenster), alle gleichen Bildpunkte werden durchsichtig.
  - `bildVergroessern(k)` — Lupe der Schnellleiste: das Bild in seiner Auflösung in der Seitenleiste zeigen, Zoom per Regler oder Mausrad (nur ansehen).
  - `bildHelligkeit(k, schritt)` — Heller (+10) oder dunkler (-10): Helligkeit des Bildes um ``schritt`` Prozent ändern (-100 bis 100). Nicht zerstörend: der Wert steht als
  - `bildKontrast(k, schritt)` — Kontrast erhöhen (+10) oder verringern (-10) um ``schritt`` Prozent (Angabe ``kontrast``, nicht zerstörend).
  - `bildAendern(k, pfad)` — Bild ändern: eine andere Bilddatei an die Stelle des Bildes setzen (Größe, Lage und Rahmen bleiben).
  - `bildKomprimieren(k)` — Bilder komprimieren: weggeschnittene Bereiche löschen und auf 144 dpi (Anzeigegröße) verkleinern.
  - `bildZuruecksetzen(k)` — Bild zurücksetzen: Zuschnitt, Farbe, Rahmen, Füllung, Effekte und Drehung zurück (Lage und Alternativtext bleiben).
  - `_bild_frei()` — (Editor, Ziel) des gewählten frei positionierten Bildes (Datei, Bildschirmfoto, Piktogramm …) oder (Editor, None).
  - `bildFarbe(k)`
  - `bildZuschneiden(k)`
  - `objektDrehen(k)`
  - `objektAusrichten(k)`
  - `_bild()`
  - `bildGroesse(k)`
  - `bildBreite(k)`
  - `anordnen(k)` — Textumbruch / Position: Objekt mit Text in der Zeile oder frei, vom Text umflossen.
  - `bildOriginal(k)`
  - `bildAltText(k)` — Alternativtext und „Als dekorativ markieren“ in der Seitenleiste (``BildAlternativtextPanel``); Änderungen gelten sofort.
  - `bildEntfernen(k)`

### `vcl/qt/fenster/befehle/kontextreiter/diagrammtools.py`

Befehle: Kontext-Reiter „Diagrammtools“ für das Diagramm als freies Objekt (``editor/objekte/frei_objekt.py``, Art ``diagramm``).

- `_nummer(k, nr)` — Bandbefehle mit Angabe (``diagrammStil:[2]``) bekommen (Knopf, Nummer); direkte Aufrufe dürfen die Nummer als erstes Argument geben.
- **class `DiagrammToolsBefehle`**
  - `_dg()` — Die Daten des gewählten Diagramms (Kopie) oder None.
  - `_dg_set(**kw)` — Daten des gewählten Diagramms ändern (None entfernt die Angabe) und neu zeichnen; ohne Diagramm ein Hinweis in der Statuszeile.
  - `diagrammDatenBearbeiten(k)` — Titel, Rubriken und Datenreihen des gewählten Diagramms im vorhandenen Datenfenster bearbeiten.
  - `diagrammTypAendern(k, untertyp)` — Mit ``untertyp`` (``diagrammTypAendern:["linie"]``, Namen aus ``diagramm.TYPEN``) wird die Diagrammart direkt gesetzt; ohne Angabe öffnet
  - `menue_diagrammSchnelllayout()`
  - `diagrammSchnelllayout(k, nr)` — Schnelllayout Nummer ``nr`` (0 bis 18, siehe ``SCHNELLLAYOUT_ANZEIGE`` für die Reihenfolge der Kacheln) anwenden — für Kacheln der Schnellleiste.
  - `menue_diagrammFarben()` — Die Farbreihen der Diagrammvorlagen (``diagramm.VORLAGEN``), je mit der ersten Farbe als Muster.
  - `diagrammFarben(k, nr)` — Farbzeile Nummer ``nr`` aus ``diagramm.farbschemen_flach()`` (Gruppen „Farbig“ dann „Monochrom“) anwenden — für Kacheln der Schnellleiste.
  - `diagrammElement(k, name, wert)` — Ein Diagrammelement umschalten (``diagrammElement:["achsen"]``) oder setzen (``wert`` True/False, bei ``legende`` auch die Lage
  - `_element_an(name)`
  - `diagrammElementListe(k)` — Für die Liste „Diagrammelemente“: [(Name, Anzeigename, Haken)] in der Reihenfolge der Vorlage.
  - `diagrammTitel(k)`
  - `an_diagrammTitel()`
  - `diagrammLegende(k)`
  - `an_diagrammLegende()`
  - `diagrammBeschriftungen(k)`
  - `an_diagrammBeschriftungen()`
  - `diagrammStil(k, nr)` — Diagrammstil ``nr`` (Nummer in ``diagramm.STILE``, Liste: ``diagramm.stile_liste()``).
  - `diagrammZuruecksetzen(k)` — Farben, Titel/Legende/Beschriftungen, Elemente, Filter, Teilformate und Stil auf den Standard zurück; Daten, Diagrammart und Alternativtext bleiben.
  - `diagrammTeile(k)` — Die wählbaren Teile des gewählten Diagramms [(Schlüssel, Anzeigename)] für das Feld „Diagrammbereich“ (leer ohne Diagramm).
  - `diagrammTeilWaehlen(k, schluessel)` — Einen Diagrammteil wählen (``diagrammTeilWaehlen:["reihe_0"]``; ohne Schlüssel: Auswahl aufheben). Zeichnet nicht neu.
  - `feld_diagrammTeil()` — Anzeigename des gewählten Teils fürs Feld „Diagrammbereich“ (ohne Auswahl: „Diagrammbereich“).
  - `diagrammTeilFormat(k, angaben, **kw)` — Format des gewählten Teils ändern: ``fuell`` (Farbe oder Wörterbuch), ``linie``, ``schatten``, ``reflektion``, ``leuchten``, ``weich``, ``d3``, ``drehung``,
  - `diagrammFilterDaten(k)` — Für das Popup „Diagrammfilter“: {"reihen": [(Name, Haken)], "rubriken": [(Name, Haken)]} — Haken = sichtbar.
  - `diagrammFilterSetzen(k, ausgeblendet)` — „Übernehmen“: {"reihen": [Namen], "rubriken": [Namen]} = die ausgeblendeten Einträge (leer/None = alles zeigen).
  - `diagrammNamenQuelleLesen(k)` — Gewählte Namensquelle: ``"zeile1"`` (Standard), ``"spalte_a"`` oder ``"keine"`` (Radio im Reiter „Name“).
  - `diagrammNamenQuelle(k, quelle)` — Namensquelle wählen: ``"zeile1"`` (Standard: Reihennamen und Rubriken wie eingegeben), ``"spalte_a"`` (Reihen und Rubriken tauschen die
  - `diagrammNamenSetzen(k, namen)` — Reihen/Rubriken umbenennen: {"reihen": [(alt, neu)], "rubriken": [(alt, neu)]}. Leere oder doppelte neue Namen bleiben beim alten Namen;
  - `diagrammAltText(k, titel, beschreibung)` — Alternativtext des Diagramms (``alt_titel``, ``alt_beschreibung``; in DOCX steht die Beschreibung als ``descr``); ``""`` löscht.
- `_umbenennen(alte, paare)` — Alter Name → neuer Name. Leer oder doppelt: der alte Name bleibt.
- `_filter_umbenennen(aus, rn, kn)` — Die ausgeblendeten Reihen und Rubriken unter ihren neuen Namen; leere Gruppen fallen weg.
- `_element_befehle()` — Je Element ``an_diagrammElement_<name>`` (Haken) und ``diagrammElement_<name>`` (Umschalten) — für Knöpfe, die keine Angabe mitgeben.

### `vcl/qt/fenster/befehle/kontextreiter/formtools.py`

Befehle zu Formen als freie Objekte (Zeichentools): Formstil-Raster, Füllungs-Palette, Anpassungsgriff, Form tauschen, Punkte bearbeiten.

- **class `FormToolsBefehle`**
  - `_form()`
  - `_form_hinweis()`
  - `formstileRaster(k)` — Daten der Galerie „Formstile“: 6 Zeilen × 7 Spalten (``editor/objekte/formen_stile.formstile_raster``).
  - `formStilRaster(k, zeile, spalte)` — Stil (Zeile, Spalte) des Rasters auf die gewählte Form: Füllung, Verlaufsart, Linie, Strichbreite und Effekt.
  - `zeichenFuellungDaten(k)` — Daten des Füllungs-Popups aus dem Baustein ``oberflaeche/baukasten/basis/farben.py``: {"thema": Zeilen × 10 Spalten, "standard": [Farben],
  - `formAnpassen(k, wert, index)` — Parameter ``index`` des Anpassungsgriffs der gewählten Form auf ``wert`` setzen (``formen.anpass_setzen``).
  - `kann_formAnpassen()`
  - `formAendern(k, name)` — „Form bearbeiten ▸ Form ändern“: die gewählte Form durch ``name`` (Katalogname) ersetzen; Größe, Füllung und Kontur bleiben.
  - `formPunkteBearbeiten(k)` — „Punkte bearbeiten“: die gewählte Form wird zur Freiform (``editor/objekte/freiform.py``, Punktliste in ``daten["punkte"]``) und zeigt ihre
  - `kann_formPunkteBearbeiten()`
  - `kann_formText()`
  - `kann_klappe_formVorlagen()`
  - `_form_farbe(feld, titel)`
  - `_form_aendern(**kw)`
  - `menue_formFuellung()`
  - `menue_formKontur()`
  - `menue_formVorlagen()`
  - `_form_vorlage(name)`
  - `formText(k)`
  - `gruppieren(k)`
  - `gruppeAufheben(k)`

### `vcl/qt/fenster/befehle/kontextreiter/kontext.py`

Befehle: Kontext-Reiter: Tabelle, Bild, Formen, Zeichnen.

- **class `KontextBefehle`**(TabellenBefehle, TabellenFormatBefehle, ZeichenToolsBefehle) — Befehle des Bandes: Kontext-Reiter: Tabelle, Bild, Formen, Zeichnen. Ein Baustein von ``Befehle`` (siehe ``kern/befehlsliste.py``).
  - `absatzFormatZuruecksetzen(k)` — Absatzformat (Blockformat) der Absätze an der Schreibmarke/Auswahl auf Standard; Zeichenformat bleibt. Ein Rückgängig-Schritt.
  - `wortExtras(k)` — Wort-Extras: Absätze aufräumen (Markierung, sonst das ganze Dokument).
  - `menue_wortExtrasKlappe()` — Das Menü „Wort-Extras“ wie in der Vorlage, mit dem Untermenü „Löschen“; jeder Eintrag ist ein Schritt für Rückgängig.
  - `_wort_extra(text, befehl)`
  - `exportierenRtf(k)`

### `vcl/qt/fenster/befehle/kontextreiter/smartart_knoten_zustand.py`

Befehle: Zustand des gewählten SmartArt-Knotens – seine Maße fürs Band und ob „Aufzählungszeichen einfügen“ geht.

- **class `SmartArtKnotenZustand`**
  - `smartartKnotenMasse()` — (Breite, Höhe) des gewählten Knotens in mm; ohne gewählten Knoten None (dann gelten die Maße des Objekts).
  - `kann_smartartAufzaehlung()` — Ein Knoten ist gewählt und das Layout erlaubt Aufzählungspunkte (im Organigramm sind Unterpunkte eigene Knoten: im Foto grau).
  - `smartartAufzaehlung(k)` — Ohne Wirkung, solange der Knopf grau ist.

### `vcl/qt/fenster/befehle/kontextreiter/smartarttools.py`

Befehle: Kontext-Reiter „SmartArt-Design“ für das SmartArt als freies Objekt (``editor/objekte/frei_objekt.py``, Art ``smartart``).

- **class `SmartArtToolsBefehle`**
  - `_sa()`
  - `_sa_hinweis()`
  - `_sa_tun(f, *args)`
  - `smartartKnotenWaehlen(k, ident)` — Knoten wählen (``smartartKnotenWaehlen:["k2"]``; ohne Id: Auswahl aufheben). Zeichnet nicht neu.
  - `smartartKnotenText(k, ident, text)` — Den Text eines Knotens setzen (Eintippen im Knoten).
  - `smartartFormEinfuegen(k, wie)` — „Form einfügen“: ``nach`` \| ``vor`` \| ``unter`` \| ``ueber`` \| ``assistent`` relativ zum gewählten Knoten (ohne Auswahl: hinter den letzten);
  - `smartartLevel(k, richtung)` — „Level erhöhen“ (``erhoehen``) / „Level reduzieren“ (``reduzieren``): der gewählte Knoten samt Unterknoten.
  - `smartartLevelErhoehen(k)`
  - `smartartLevelReduzieren(k)`
  - `smartartVerschieben(k, richtung)` — „Vorwärts“ (``vor``) / „Rückwärts“ (``zurueck``): den Knoten unter seinen Geschwistern verschieben.
  - `smartartVorwaerts(k)`
  - `smartartRueckwaerts(k)`
  - `smartartAufzaehlung(k)` — „Aufzählungszeichen einfügen“: ein Aufzählungspunkt „Text“ unter dem gewählten Knoten.
  - `smartartRechtsLinks(k)` — „Layout von rechts nach links“ umschalten (``rtl``); Zustand: ``an_smartartRechtsLinks``.
  - `an_smartartRechtsLinks()`
  - `smartartHierarchie(k, art)` — Organigramm-Variante: ``standard`` \| ``beide`` \| ``haengend_links`` \| ``haengend_rechts`` (nur bei den Layouts Organigramm/Hierarchie).
  - `smartartStil(k, nr)` — Formenstil 0 bis 4 (``SA.STILE``: Flach, Einfach, Hell, Kräftig, 3D).
  - `smartartLayout(k, name)` — Layout wechseln (Schlüssel aus ``SA.LAYOUTS``); Knoten und Farben bleiben.
  - `_sa_kann(was, richtung)`
  - `kann_smartartKnotenWaehlen()`
  - `kann_smartartFormEinfuegen()`
  - `kann_smartartAufzaehlung()`
  - `kann_smartartLevelErhoehen()`
  - `kann_smartartLevelReduzieren()`
  - `kann_smartartVorwaerts()`
  - `kann_smartartRueckwaerts()`
  - `kann_smartartHierarchie()`
  - `kann_smartartRechtsLinks()`
  - `kann_smartartStil()`

### `vcl/qt/fenster/befehle/kontextreiter/tabellen.py`

Befehle: Kontext-Reiter „Tabellentools“, Aufbau: Zeilen/Spalten einfügen und löschen, Zellen verbinden/teilen, Tabelle teilen, Eigenschaften.

- **class `TabellenBefehle`**
  - `_tab()`
  - `tabelleZeileOben(k)`
  - `tabelleZeileUnten(k)`
  - `tabelleSpalteLinks(k)`
  - `tabelleSpalteRechts(k)`
  - `tabelleZeileLoeschen(k)`
  - `tabelleSpalteLoeschen(k)`
  - `tabelleLoeschen(k)`
  - `tabelleZellenLoeschen(k)` — Löschen ▸ Zellen löschen …: ganze Zeile oder Spalte der Zelle.
  - `tabelleVerbinden(k)`
  - `tabelleTeilen(k)`
  - `tabelleTabelleTeilen(k)` — Tabelle oberhalb der Zeile der Schreibmarke teilen: die Zeilen ab hier kommen in eine neue Tabelle darunter.
  - `tabelleImFluss(k)` — Eine frei platzierte (am Verschiebegriff versetzte) Tabelle wieder in den Textfluss setzen.
  - `tabelleEigenschaften(k)`
  - `_tabellen_aktionsmenue(name)` — Menü „Einfügen“ bzw. „Löschen“ aus der gemeinsamen Definition (``kern/tabellenaktionen.py``): Band, Mini-Leiste und Kontextmenü.
  - `menue_tabelleEinfuegenAktionen()`
  - `menue_tabelleLoeschenAktionen()`

### `vcl/qt/fenster/befehle/kontextreiter/tabellen_format.py`

Befehle: Kontext-Reiter „Tabellentools“, Gestaltung: Rahmen, Schattierung, Vorlagen, Optionen, Zellausrichtung, Maße, Gitternetz, Textrichtung.

- **class `TabellenFormatBefehle`**
  - `tabelleRahmen(k)`
  - `an_tabelleRahmen()`
  - `tabelleRahmenSchattierung(k)` — Rechtsklick ▸ Rahmen und Schattierung: der Baustein-Dialog (ohne Reiter Seitenrand), vorbelegt aus Tabelle und Zelle.
  - `_tabelle_rahmen_schattierung_anwenden(e, linie, fuell)` — Rahmen der Tabelle (Linie oder None = ohne) und Füllfarbe der markierten Zellen bzw. der Zelle der Schreibmarke.
  - `tabelleBeschriftung(k, oben)` — „Beschriftung …“ für die Tabelle der Schreibmarke: dasselbe Fenster wie Verweise ▸ Beschriftung (``BeschriftungDialog``),
  - `menue_tabelleSchattierung()`
  - `menue_tabelleVorlagen()`
  - `_tabelle_vorlage(name)` — Vorlage auf die Tabelle der Schreibmarke anwenden; Kopfzeile/Streifen/Erste Spalte stehen je Tabelle.
  - `_tabellen_option(key)` — Option (kopf/streifen/spalte) der Tabelle der Schreibmarke umschalten; ist eine Vorlage gesetzt, wird sie neu angewendet.
  - `tabelleKopfzeile(k)`
  - `tabelleStreifen(k)`
  - `tabelleErsteSpalte(k)`
  - `_an_tabellen_option(key)`
  - `an_tabelleKopfzeile()`
  - `an_tabelleStreifen()`
  - `an_tabelleErsteSpalte()`
  - `_zelle_ausrichten(wo)`
  - `zelleOben(k)`
  - `zelleMitte(k)`
  - `zelleUnten(k)`
  - `_zelle_waagrecht(wo)`
  - `zelleLinks(k)`
  - `zelleZentriert(k)`
  - `zelleRechts(k)`
  - `menue_tabelleAutoAnpassen()`
  - `_tabelle_anpassen(art)`
  - `tabelleBreite(k)` — Breite der Spalte der Schreibmarke in cm festlegen (Eingabe; gesetzt über ``tabelleMasse``).
  - `tabelleMasse(breite_mm, hoehe_mm)` — Band-Zahlenfelder der Tabellentools: Spaltenbreite der Schreibmarke und/oder Mindesthöhe ihrer Zeile in mm setzen.
  - `tabelleMasseLesen()` — (Breite der Spalte, Höhe der Zeile) der Schreibmarke in mm für die Zahlenfelder des Bandes; ``None`` außerhalb einer Tabelle.
  - `an_tabelleGitternetz()`
  - `tabelleGitternetz(k)` — Gitternetzlinien umschalten: hellgraue gestrichelte Zellränder; wirkt nur bei Tabellen ohne Rahmen.
  - `menue_tabelleTextrichtung()`
  - `tabelleTextrichtung(k)` — Auswahl der Textrichtung der Zelle (waagrecht / rechts nach links).
  - `_tabelle_richtung(richtung)` — Textrichtung der Zelle der Schreibmarke bzw. aller markierten Zellen setzen.

### `vcl/qt/fenster/befehle/kontextreiter/texttools.py`

Befehle: Kontext-Reiter „Texttools“ (und die Galerien von „Zeichentools“) für die freien Objekte WordArt und Textfeld.

- **class `TextToolsBefehle`**
  - `tt_art()` — Welches freie Textobjekt ist markiert? ``wordart`` \| ``textfeld`` \| None.
  - `_wa()`
  - `_wa_set(**kw)` — Angaben des markierten WordArt/Textfelds ändern; ohne Auswahl ein Hinweis in der Statuszeile.
  - `ttSchriftart(name)`
  - `ttGroesse(pt)`
  - `_tt_pt(delta)`
  - `ttGroesser(k)`
  - `ttKleiner(k)`
  - `ttSchlicht(k)` — Formatierung löschen: Schrift, Auszeichnungen, Hervorhebung, Effekte, Liste und Absatzwerte zurück auf die Vorgabe der Vorlage.
  - `_tt_umschalten(schl, standard)`
  - `ttFett(k)`
  - `an_ttFett()`
  - `ttKursiv(k)`
  - `an_ttKursiv()`
  - `ttUnter(k)`
  - `an_ttUnter()`
  - `ttDurch(k)`
  - `an_ttDurch()`
  - `ttHoch(k)`
  - `an_ttHoch()`
  - `ttTief(k)`
  - `an_ttTief()`
  - `menue_ttUnter()` — Wie bei Start: die Linienarten als Bild, „Mehr Unterstreichungen …“ und die Unterstreichungsfarbe; wirkt auf das Objekt.
  - `_tt_unter_dialog()` — Das Fenster „Schriftart“ mit der Unterstreichung des Objekts; übernommen werden Art und Farbe der Linie.
  - `menue_ttDurch()`
  - `ttHervorJetzt(k)`
  - `menue_ttHervor()`
  - `ttSchriftfarbeJetzt(k)`
  - `menue_ttSchriftfarbe()`
  - `_tt_liste_setzen(spec)` — Aufzählung/Nummerierung des Objekts: dieselben Angaben wie im Start-Reiter (``editor/text/listen``), ``None`` = keine Liste.
  - `_tt_liste_ist(aufzaehlung)`
  - `ttPunkte(k)`
  - `an_ttPunkte()`
  - `ttZahlen(k)`
  - `an_ttZahlen()`
  - `_tt_listenraster(art, titel)` — Dieselbe Auswahl wie bei Start (alle Aufzählungszeichen und Nummerierungen), gilt für den Text im Objekt.
  - `_tt_listendialog(seite)`
  - `menue_ttPunkte()`
  - `menue_ttZahlen()`
  - `ttEinzugMehr(k)`
  - `ttEinzugWeniger(k)`
  - `ttSortieren(k)` — Zeilen des WordArt-Textes sortieren (A–Z, beim nächsten Mal Z–A).
  - `menue_ttTextrichtung()` — Textrichtung wie in der Vorlage (dieselben sechs Einträge mit Bildchen wie bei Start), wirkt auf den Text im Objekt.
  - `_tt_ausr(wie)`
  - `ttLinks(k)`
  - `ttMitte(k)`
  - `ttRechts(k)`
  - `ttBlock(k)`
  - `ttVerteilt(k)`
  - `an_ttLinks()`
  - `an_ttMitte()`
  - `an_ttRechts()`
  - `an_ttBlock()`
  - `an_ttVerteilt()`
  - `menue_ttZeilenabstand()`
  - `ttStil(nr)` — WordArt-Formatvorlage (0–14) auf das markierte WordArt anwenden; die Textfüllung, Kontur und Effekte setzen sich neu.
  - `galerie_ttWordartStile()`
  - `_wa_kachel(i)`
  - `menue_ttStile()` — Alle 15 Stile als „A“ auf hellem Grund (wie das Menü neben Einfügen ▸ WordArt), wirkt auf das markierte WordArt.
  - `menue_ttTextfuellung()`
  - `menue_ttTextkontur()`
  - `menue_ttTexteffekte()`
  - `_wa_effekt(**teile)`
  - `_effekt_menue(setzen, _schl)` — Schatten, Spiegelung und Leuchteffekt mit Bildchen (wie bei Start ▸ Texteffekte); ``setzen(**teil)`` schreibt den Teil.
  - `ttFormstil(schl)`
  - `galerie_ttFormstile()` — Die drei Kacheln „Abc“ im Band (schwarzer, blauer, oranger Rand) und das Menü mit allen 42 Formstilen.
  - `menue_ttFormFuellung()`
  - `menue_ttFormKontur()`
  - `ttFormEffekte(k)` — Weitere Formeffekte: die Seitenleiste „Formatierung“ auf dem Reiter Effekte (Schatten, Reflektion, Leuchten, Weiche Kanten).
  - `menue_ttFormEffekte()` — Schatten, Spiegelung und Leuchteffekt der Form (wie die Voreinstellungen der Seitenleiste), darunter „Weitere Effekte …“.
  - `ttFormatUebertragen(k)` — Format des markierten WordArt/Textfelds (Schrift, Auszeichnungen, Farben, Effekte, Form) aufnehmen; beim nächsten markierten Objekt
  - `an_ttFormatUebertragen()`
  - `_tt_felder()` — Die Textfelder, mit denen das markierte verknüpft werden kann (Schlüssel, Anzeigename): nicht es selbst, keins mit Vorgänger.
  - `menue_ttVerknuepfung()` — Das markierte Textfeld mit einem anderen verknüpfen (der Text läuft weiter) oder die Verknüpfung lösen.
  - `ttVerknuepfen(k, ziel)` — Das markierte Textfeld mit ``ziel`` verknüpfen: was nicht mehr hineinpasst, läuft dort weiter.
  - `ttVerknuepfungLoesen(k)`
  - `menue_ttEinstellungen()` — Einstellungen wie in der Vorlage: die Fenster zum markierten Objekt (Seitenleiste „Formatierung“, Layout, Text).
  - `ttTextBearbeiten(k)`
  - `_tt_gehe(richtung)` — Das vorige/nächste WordArt oder Textfeld des Dokuments markieren (am Ende springt es an den Anfang).
  - `ttVoriges(k)`
  - `ttNaechstes(k)`

### `vcl/qt/fenster/befehle/kontextreiter/zeichentools.py`

Befehle: Kontext-Reiter „Zeichentools“ für frei positionierte Bilder und Formen: Ausrichten, Drehen, Ebene, Umbruch, Layout, Maße.

- **class `ZeichenToolsBefehle`**
  - `_zeichen()` — (Editor, Ziel) des markierten Bildes oder (Editor, None).
  - `_zeichen_edit()`
  - `menue_zeichenFormstile()`
  - `menue_zeichenFuellung()`
  - `menue_zeichenGliederung()`
  - `kann_klappe_zeichenFuellung()`
  - `menue_zeichenAusrichten()`
  - `menue_zeichenDrehen()`
  - `menue_zeichenEbene()`
  - `zeichenEffekte(k)`
  - `zeichenFormatUebertragen(k)`
  - `zeichenAusrichten(k, wie)`
  - `zeichenDrehen(k, grad)`
  - `zeichenEbene(k, wo)`
  - `zeichenVorn(k)`
  - `zeichenHinten(k)`
  - `zeichenUmbruch(k)`
  - `zeichenLayout(k)`
  - `zeichenMasse(breite_mm, hoehe_mm)`

## `vcl/qt/fenster/dateien`

### `vcl/qt/fenster/dateien/__init__.py`

Paket.


### `vcl/qt/fenster/dateien/dateien.py`

Dateien, Vorlagen, Wiederherstellung.

- **class `DateienBaustein`**(DateienOeffnenBaustein, DateienVorlagenBaustein, DateienSpeichernBaustein, DateienExportBaustein, DateienDruckenBaustein, DateienReiterBaustein) — Dateien, Vorlagen, Wiederherstellung. Baustein von ``MainWindow`` (siehe ``lunivo_writer/oberflaeche/programmfenster.py``).

### `vcl/qt/fenster/dateien/dateien_drucken.py`

Druckfunktionen des Hauptfensters.

- **class `DateienDruckenBaustein`**
  - `druck_start()` — Letzte Wahl im Druckfenster; Hintergrund, Grafik und Leerseiten teilen sich die Schalter mit den Optionen.
  - `druck_merken(e)`
  - `druck_vorschau(t)`
  - `_druck_args(t)`
  - `druck_ansicht(t, parent)` — Das Druckfenster ohne Knopfzeile (Menü ▸ Drucken, zweite Spalte).
  - `print_dialog()` — Drucken (Strg+P, Schnellzugriff, Druckvorschau): die Seite „Drucken“ im Menü, kein eigenes Fenster.
  - `druckfenster()` — Dasselbe als eigenes Fenster (für Aufrufer ohne Menü).
  - `druck_hilfe()`
  - `drucke_nach_wahl(t, e)` — Druckt das Blatt `t` nach der Wahl `e` (Druckfenster oder Menü ▸ Drucken).
  - `_drucker_eigenschaften(dlg, name)`
  - `print_preview()`
  - `ausgabe_ppi()` — Standard-Ausgabeziel: Auflösung für „Als Bild exportieren“.
  - `druckoptionen()`
  - `_blasen_fuer_druck()`
  - `_silben_fuer_druck()`
  - `_neuer_drucker()`
  - `_vor_dem_drucken(tab)` — „Felder vor dem Drucken aktualisieren“: Verzeichnisse neu rechnen.

### `vcl/qt/fenster/dateien/dateien_export.py`

PDF- und Bildexport für das Hauptfenster.

- **class `DateienExportBaustein`** — PDF- und Bildexportfunktionen des Hauptfensters.
  - `pdf_wahl_start(t)` — Die Vorgaben für das PDF-Fenster und den PDF-Weg über „Speichern unter“ (Kennwörter werden nie gemerkt).
  - `export_pdf_dialog()` — Öffnet den PDF-Export als Seite in der zweiten Spalte des Datei-Menüs.
  - `pdf_export_widget()` — Baut die PDF-Exportseite des Datei-Menüs; alle Exportwahloptionen bleiben erhalten.
  - `bild_export_widget()` — Baut die Bildexportseite des Datei-Menüs; schreibt Bilder ohne ein separates Exportfenster.
  - `_pdf_schreiben(t, path, wahl)` — Schreibt die PDF. Ohne ``wahl`` (Weg über „Speichern unter“) gelten die gemerkten Exportoptionen, ganzes Dokument, ohne Kennwort.

### `vcl/qt/fenster/dateien/dateien_oeffnen.py`

Öffnen und Anlegen von Dokumenten im Hauptfenster.

- **class `DateienOeffnenBaustein`** — Methoden zum Erstellen und Öffnen von Dokumenten.
  - `new_document()`
  - `_add_tab(tab)`
  - `open_dialog()`
  - `open_path(path)`
  - `_show_report(rep, title, when)`
  - `_zeige_hinweise(hinweise, title, when)`

### `vcl/qt/fenster/dateien/dateien_reiter.py`

Reiterverwaltung und zusätzliche Tastenkürzel für das Hauptfenster.

- **class `DateienReiterBaustein`** — Kontextmenüs, Schließen von Dokumentreitern und Reiter-Tastenkürzel.
  - `reiter_menue(index, pos)` — Kontextmenü am Dokumentreiter.
  - `_reiter_schliessen(behalten, nur_andere)`
  - `close_tab(index)`
  - `_zusatz_kuerzel()` — Kürzel ohne eigene Aktion (Tabelle in windows/kuerzel.py zeigt sie in der Hilfe).
  - `_tab_weiter(d)`

### `vcl/qt/fenster/dateien/dateien_speichern.py`

Speicherfunktionen für das Hauptfenster.

- **class `DateienSpeichernBaustein`** — Speichern und Exportieren von Dokumentdateien.
  - `save()`
  - `_save_tab(tab)`
  - `save_as()`
  - `save_as_format(ext)` — Speichern unter mit vorgewähltem Dateiformat (Untermenü „Speichern unter ▸“) — dasselbe Fenster wie „Speichern unter“.
  - `_ask_path(tab, title, only)` — Das eine Speichern-Fenster: Dateiname und Dateityp. `only` wählt den Dateityp vor, alle anderen bleiben wählbar.
  - `_save_tab_as(tab, only)`
  - `_darf_ueberschreiben(tab, path)` — Fragt nach, bevor eine Datei überschrieben wird, die außerhalb von Lunivo geändert wurde oder offen ist.
  - `_write(tab, path, mark_saved)`
  - `save_copy()`
  - `export_as(ext, title)`

### `vcl/qt/fenster/dateien/dateien_vorlagen.py`

Vorlagen und Wiederherstellung des Hauptfensters.

- **class `DateienVorlagenBaustein`** — Methoden für Dokumentvorlagen und Wiederherstellung.
  - `benutzerdaten()`
  - `neu_aus_vorlage()` — Die Seite „Neu“ im Menü: alle Vorlagen als Blätter mit Vorschau.
  - `neu_aus_wahl(art, wert)` — Legt ein neues Dokument nach der Wahl auf der Seite „Neu“ an: leer, ein Gerüst oder eine Abschrift einer Vorlagendatei.
  - `als_vorlage_speichern(ordner)` — Legt das Blatt als Vorlage ab: im Vorlagenordner oder (``ordner``) in einer seiner Rubriken.
  - `autosave_now()`
  - `offer_recovery()`

## `vcl/qt/fenster/fenster`

### `vcl/qt/fenster/fenster/__init__.py`

Paket.


### `vcl/qt/fenster/fenster/anwendung.py`

Anwendungsstart: QApplication einrichten, Einstellungen und Theme laden, Hauptfenster zeigen, sauber beenden.

- `programm_symbol(anwendung)` — Programmsymbol einer Lunivo-Anwendung („writer“, „pdf“, „praesentation“) in allen vorhandenen Größen.
- **class `LunivoApplication`**
  - `__init__(argv)`
  - `start()`
  - `_abbauen()` — Fenster vor dem Interpreter-Ende abbauen: PySide räumt sonst in falscher Reihenfolge ab (Heap-Fehler beim Beenden).

### `vcl/qt/fenster/fenster/bearbeiten.py`

Bearbeiten, Einfügen, Seite.

- **class `BearbeitenBaustein`** — Bearbeiten, Einfügen, Seite. Baustein von ``MainWindow`` (siehe ``lunivo_writer/oberflaeche/programmfenster.py``).
  - `paste_plain()`
  - `choose_color()`
  - `choose_highlight()`
  - `paragraph_dialog()`
  - `tabstopp_dialog()`
  - `_lesehilfe_auf(e)`
  - `mini_zeigen(ed, pos, rechtsklick, menue)`
  - `markup_neu()` — Markup- und Sprechblasen-Einstellungen haben sich geändert: Seitenrand für Blasen und Auszeichnung neu aufbauen.
  - `versteckt_anwenden(e)`
  - `silbenfarben_anwenden(e)`
  - `lineale_anwenden(tab)`
  - `formatzeichen_anwenden(e)` — Formatierungszeichen für Reiter: Absatzmarken und Leerzeichen/Tabstopps getrennt (Optionen ▸ Ansicht).
  - `marken_setzen(absatz, leer)` — Absatzmarken und/oder Leerzeichen und Tabstopps ein- oder ausschalten (None = unverändert).
  - `ansicht_optionen_anwenden()` — Statusleiste, QuickInfo, Bedienschrift, Symbolgröße — aus den Optionen.
  - `lesehilfe_anwenden()`
  - `set_marken(an)`
  - `chat_oeffnen(vorlage)`
  - `vorlesen(ab_hier)`
  - `stimme_waehlen()`
  - `_nav_aktion(name, b)`
  - `zeige_navigation(tab)`
  - `autor_angaben()`
  - `toggle_navigation()`
  - `toggle_lesemodus()`
  - `set_theme(wahl)`
  - `thema_ist_dunkel()`
  - `thema_wechseln()` — Schneller Zugang zu Hell und Dunkel (Strg+Umschalt+D, Statusleiste, Ansicht-Menü): wechselt zum jeweils anderen.
  - `thema_anzeigen()`
  - `_bereiche_bauen()`
  - `_chat_knopf_pruefen(neu)` — Der schwebende KI-Chat-Knopf ist weg, solange der Chat in der Seitenleiste offen ist – und solange derselbe Chat über das Chat-Symbol der
  - `ki_schnell_zeigen()` — Die Schnellen KI-Aktionen mit Zugriff „Schnellzugriff“ in der Schnellzugriffsleiste zeigen.
  - `_page_change(fn)`
  - `set_margins(top, bottom, left, right)`
  - `set_orientation(landscape)`
  - `set_paper(name)`
  - `page_setup()`

### `vcl/qt/fenster/fenster/dokument_sync.py`

Synchronisierung zwischen aktivem Dokument, Ribbon und Statusleiste.

- `_feld_setzen(feld, setter, wert)` — Setzt den Wert eines Feldes, ohne dessen Signale auszulösen.
- **class `DokumentSyncMixin`** — Hält UI-Felder und Statusanzeige mit dem aktiven Dokument synchron.
  - `_regler_bewegt(v)`
  - `_zoom_anzeigen(f)`
  - `_ansicht_gewaehlt(art)` — Ansichtswahl der Statusleiste: Befehl ausführen und anzeigen, was danach gilt (auch wenn sich nichts ändern ließ).
  - `ansicht_anzeigen()` — Dokumentansicht, Vollbild und Augenschutz an den Knöpfen der Statusleiste zeigen.
  - `_sync_later()`
  - `_sync_format()`
  - `_sync_kontexte(e)` — Schaltet die Kontext-Reiter nach dem gewählten Objekt. → Art des Textobjekts (WordArt, Textfeld) oder None.
  - `_sync_seitenmasse(f)` — Maßfelder im Reiter Seitenlayout.
  - `_sync_status()`

### `vcl/qt/fenster/fenster/einstellungen_uebernahme.py`

Einmalige Übernahme der früheren QSettings-Werte in die JSON-Einstellungen.

- `_umwandeln(wert)`
- `einmalig_uebernehmen(einstellungen)` — Übernimmt alle QSettings-Werte beim ersten Start; gibt die Zahl der übernommenen Werte zurück (0, wenn schon geschehen).

### `vcl/qt/fenster/fenster/fenster_verwaltung.py`

Mehrere Hauptfenster: Liste, Neues Fenster, Anordnen, Fensterliste, Schließen.

- **class `FensterVerwaltungMixin`** — Baustein von ``MainWindow`` (siehe ``lunivo_writer/oberflaeche/programmfenster.py``).
  - `alle_fenster()` — Alle sichtbaren Programmfenster (``MainWindow`` ist das einzige Fenster mit diesem Baustein).
  - `neues_fenster()` — Das aktuelle Dokument in einem zweiten Fenster öffnen (eigene Kopie, keine Synchronisation).
  - `fenster_anordnen(art)`
  - `fensterliste_menue()`
  - `closeEvent(ev)`

### `vcl/qt/fenster/fenster/gemeinsam.py`

Gemeinsame Werte der Bausteine.

- **class `_QuickInfo`**(QObject) — Schluckt die Hinweistexte (QuickInfo) an Knöpfen und Feldern, wenn sie ausgeschaltet sind (Optionen ▸ Ansicht).
  - `__init__()`
  - `eventFilter(obj, ev)`

### `vcl/qt/fenster/fenster/oberflaeche.py`

Oberfläche: Register oder Symbolleisten.

- **class `OberflaecheBaustein`** — Oberfläche: Register oder Symbolleisten. Baustein von ``MainWindow`` (siehe ``lunivo_writer/oberflaeche/programmfenster.py``).
  - `_symbole_anwenden()`
  - `_band_erzeugen()`
  - `oberflaeche_aendern(art, menueleiste)`
  - `neu_bauen_band()`
  - `_band_neu_bauen()`

### `vcl/qt/fenster/fenster/programmfenster.py`

Hauptfenster: Menüleiste, Schnellzugriff, Ribbon, Dokumentreiter, Statusleiste.

- **class `MainWindow`**(ReiterZustandMixin, FensterVerwaltungMixin, DokumentSyncMixin, DateienBaustein, BearbeitenBaustein, OberflaecheBaustein, BackstageBaustein, QMainWindow)
  - `__init__(settings)`
  - `_act(text, slot, shortcut, checkable, tip, symbol)`
  - `_build_actions()`
  - `_build_menu()`
  - `_fill_recent()`
  - `_clear_recent()`
  - `_build_status()`
  - `word_count()` — Wörter zählen (Fenster wie Überprüfen ▸ Wörter zählen).
  - `show_info()`
  - `show_options(seite)` — Die Optionen stehen in der Datei-Ansicht („☰ Menü ▸ Optionen“); ohne Register-Band als Fenster.
  - `toggle_fullscreen(on)`
  - `about()`

### `vcl/qt/fenster/fenster/reiter_zustand.py`

Aktives Dokument und Reiter des Hauptfensters: Zugriff, Titel, Umschalten, Verdrahtung neuer Reiter.

- **class `ReiterZustandMixin`** — Baustein von ``MainWindow`` (siehe ``lunivo_writer/oberflaeche/programmfenster.py``).
  - `current_tab()`
  - `current_editor()`
  - `_ed(fn)`
  - `_doc_tabs()`
  - `_tab_title(tab)`
  - `_update_tab_titles()`
  - `_update_window_title()`
  - `_tab_changed(_i)`
  - `_refresh_ui()`
  - `_connect_tab(tab)`
  - `_verbinde_felder()` — Verbindet die Band-Felder; wird erneut aufgerufen, sobald später gebaute Reiter neue Felder liefern (jedes Feld nur einmal).
  - `stil_anwenden(name)`
  - `schrift_anwenden(familie)` — Bestätigte Schriftfamilie: erst die Live-Vorschau beenden (sonst nähme sie die Änderung zurück), dann im Kern setzen (Markierung oder Tippformat).
  - `groesse_anwenden(pt)` — Bestätigte Schriftgröße in Punkt (Komma oder Punkt); ungültige Eingaben bleiben wirkungslos.
  - `_schrift_gewaehlt(index)`
  - `_size_chosen(*_)`

## `vcl/qt/rendering/diagramme`

### `vcl/qt/rendering/diagramme/__init__.py`

Tür des Pakets ``vcl.qt.rendering.diagramme``: alle öffentlichen Namen des Pakets. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `vcl/qt/rendering/diagramme/diagramm.py`

Diagramme als Bild (Einfügen ▸ Diagramm), gezeichnet von der Kern-Engine (``core.layout.drucklayout.ausgabe.diagrammzeichner``). Keine Oberfläche.

- `_filtern(kategorien, reihen, ausgeblendet)` — Diagrammfilter: → (Stellen der sichtbaren Reihen, Stellen der sichtbaren Rubriken, Rubriken, Reihen) ohne die ausgeblendeten.
- `bild(untertyp, titel, kategorien, reihen, b, h, legende, kombi, farben, kachel, titel_an, legende_pos, labels, stil, skala, elemente, ausgeblendet, teil_format, geo)` — ``skala``: Bild in dieser Auflösung (Maße ``b``/``h`` logisch, das Bild ist ``skala``-mal so groß, Schrift bleibt scharf).
- `_kern_bild(d, b, h, skala, geo)`
- `_namen_aus_spalte_a(kategorien, reihen, aus)`
- `_namen_keine(kategorien, reihen, aus)`
- `namen_angewendet(kategorien, reihen, ausgeblendet, quelle)` — Namensquelle (Reiter „Name“ des Diagrammfilters) auf die Daten anwenden, ohne sie zu ändern: ``zeile1`` = wie gespeichert; ``spalte_a`` = die
- `bild_aus_daten(d, b, h, skala, geo)` — Das Diagramm aus den gespeicherten Daten (``a["daten"]``) in b × h Bildpunkten.
- `_legenden_namen(u, namen, kategorien)`
- `_achsenteile(u, el)` — Achsen und Hauptrasterlinie der Wertachse (nur Arten mit Achsen).
- `teile(daten)` — Die wählbaren Teile des Diagramms (Schlüssel, Anzeigename), in der Reihenfolge des Feldes „Diagrammbereich“: Diagrammbereich,
- `teil_geo(daten, b, h)` — Wie ``teil_rechtecke``, aber mit allen Angaben der Geometrie (auch ``balken_<n>`` = Liste der einzelnen Balken einer Reihe).
- `teil_rechtecke(daten, b, h)` — Schlüssel (siehe ``teile``) → QRectF in Bildpunkten des gezeichneten Bildes (b × h, logische Maße) — zum Anklicken. Die Lage kommt

### `vcl/qt/rendering/diagramme/diagramm_format.py`

- `bild_kodieren(img, laengste_seite)` — Ein Füllbild für die Daten des Diagramms: höchstens ``laengste_seite`` Bildpunkte, PNG, als Text (steckt im „lunivo:“-Titel der DOCX-Datei).
- `bild_dekodieren(text)`
- `pinsel(fuell, r)` — (Pinsel, Deckkraft 0…1) der Füllung; ``r`` ist das Rechteck, das gefüllt wird (ohne: der Pinsel gilt für das jeweils gezeichnete Objekt,
- `flaeche_zeichnen(p, r, fuell)`
- `flaeche_bild(fuell, w, h, aufl)` — Die Füllung als Bild (für die Effekte, die mit einem Bild arbeiten).
- `_strichmuster(art)` — (Strichmuster in Linienbreiten, runde Enden) der neuen Strichtypen; None für die, die ``freie_bilder._stift`` kennt.
- `stift(linie, standard_farbe, r)` — Der Stift einer ``linie`` (Breite in pt): Strichart über ``freie_bilder._stift``, dazu Transparenz, Abschluss, Verknüpfung und Farbverlauf.
- `_verlauf_pinsel(v, r, alpha)`
- `rahmen_zeichnen(p, r, linie)` — Die Linie um ein Rechteck; ``kombiniert`` (Doppelt, Dick–dünn) zeichnet die Konturformen von ``textfx``, ``rund`` rundet die Ecken.
- `fx_normal(fmt)` — Die Effekte eines Teils im Format von ``bildeffekte`` (``True`` und ältere Angaben ergänzt).
- `teil_zeichnen(p, r, fmt, grund, nur_hinter)` — Füllung und Effekte eines Teils unter dem Diagramm. Ohne Füllung brauchen die Effekte eine Fläche: dann dient ``grund`` (Hintergrund des Stils).
- `textfarbe(t, standard)` — Farbe des Textes mit Transparenz; „Keine Füllung“ ist ganz durchsichtig.
- `box_rect(teil, r, t, gesamt_breite)` — Das Feld des Teils um den Text: ohne „Größe der Form dem Text anpassen“ ist der Titel so breit wie das Diagramm; die Ränder liegen außen herum.
- `text_feld(box, t)` — Der Platz für den Text im Feld des Teils (``box_rect`` ohne die Ränder).
- `pfeil_zeichnen(p, spitze, von, art, breite_pt, groesse, farbe)` — Ein Linienende an ``spitze``; ``von`` ist der benachbarte Punkt der Linie (gibt die Richtung).

### `vcl/qt/rendering/diagramme/diagramm_stile.py`

- `_monochrom(basis)` — Sechs Töne einer Farbe, vom dunklen zum hellen.
- `farbschemen_gruppen()` — Die Gruppen „Farbig“ und „Monochrom“ mit ihren Farbzeilen (Kopie von ``FARBSCHEMEN``).
- `farbschemen_flach()` — Alle Farbzeilen hintereinander (Nummer = Argument von ``diagrammFarben``).

### `vcl/qt/rendering/diagramme/diagramm_teile.py`

Diagrammteile am gewählten Diagramm (freies Objekt): Auswahl, Treffer beim Mausklick und Formate je Teil. Keine Oberfläche.

- `teil_gewaehlt(ed)` — Schlüssel des gewählten Diagrammteils des gewählten Diagramms oder None (auch wenn der Teil inzwischen fehlt).
- `teil_name(ed)` — Anzeigename des gewählten Teils (Feld „Diagrammbereich“ in den Diagrammtools); leer, wenn keiner gewählt ist.
- `teil_waehlen(ed, schluessel)` — Einen Teil wählen (None: Auswahl aufheben). Das Bild wird nicht neu gezeichnet.
- `geo_gemerkt(ed, d, b, h)` — Geometrie der Teile, zwischengemerkt, bis sich Daten oder Größe ändern.
- `teil_bei(ed, pos)` — Der Diagrammteil unter ``pos`` (QPointF im Editor, dieselben Koordinaten wie die Rechtecke von ``ed._frei_liste()``) für das gewählte
- `_diagramm_punkt(pos, r, dreh, b, h)` — ``pos`` im Editor als Punkt im Diagramm (Breite ``b`` × Höhe ``h``); die Drehung um die Mitte von ``r`` wird zurückgenommen.
- `_treffer(geo, erlaubt, lp)` — (Rang, Teil) aller Teile, die ``lp`` enthalten; kleinster Rang gewinnt (Balken vor Gitterstreifen vor Flächen nach Größe).
- `diagramm_teil_format_lesen(ed, teil)` — Das Format des gewählten Teils (oder von ``teil``) als Kopie; leer, wenn nichts gesetzt ist oder kein Diagramm gewählt ist. Beim Diagrammbereich
- `_ohne_leer(w)`
- `_objekt_effekt_setzen(obj_fx, k, v)`
- `_format_wert_setzen(fmt, k, v)` — Einen Wert ins Teilformat: None/False entfernt, Wörterbücher der ``_ZUSAMMEN`` werden mit den vorhandenen zusammengeführt (leer = entfernt).
- `_objekt_effekte_lesen(ed)`
- `_werte_setzen(fmt, obj_fx, kw)` — Werte ins Teilformat bzw. (Effekte des Diagrammbereichs) ins Objekt; True, wenn Objekteffekte berührt wurden.
- `_text_drehung(ed, kw)` — „Text nicht drehen“: die Drehung des Objekts merkt sich das Diagramm für das Zeichnen.
- `diagramm_teil_format_setzen(ed, teil, **kw)` — Format des gewählten Teils (``teil`` nennt einen anderen) ändern und das Diagramm neu zeichnen. ``fuell`` (Farbe, Wörterbuch, ``""`` = keine

## `vcl/qt/rendering/formen`

### `vcl/qt/rendering/formen/__init__.py`

Tür des Pakets ``vcl.qt.rendering.formen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `vcl/qt/rendering/formen/anzeige.py`

Anzeige fertig gerenderter Bilder des Kerns: Der Kern rendert (ohne Qt, erreichbar über ``writer.anbindung.zeichnen``), die Oberfläche legt das Rasterbild nur auf ihren Zeichner.

- `_ausgerichtet(p, x, y, b, h, hoechst)` — Das Bild passgenau auf das Pixelraster des Bildschirms legen: → ``(Faktor, x, y, Breite, Höhe)`` in Koordinaten des Zeichners. Der Faktor enthält die Bildschirm-
- `seite_malen(p, breite_px, hoehe_px, erzeuge, hoechst)` — Ein vom Kern gesetztes Blatt der Größe ``breite_px`` × ``hoehe_px`` (Bildpunkte bei 96 dpi) mit dem Ursprung links oben auf ``p`` legen; die Auflösung
- `raster_malen(p, bereich, erzeuge, rand, hoechst, ueber)` — Was der Kern über ``writer.anbindung.zeichnen`` zeichnet, als fertiges Rasterbild auf ``p`` legen: ``erzeuge(flaeche)`` → ``(breite, hoehe, rgba)``; ``flaeche``
- `raster_bild(breite_px, hoehe_px, erzeuge, grund, faktor)` — Das Bild, das der Kern über ``writer.anbindung.zeichnen`` zeichnet (Fläche der Größe ``breite_px`` × ``hoehe_px``, Ursprung links oben), als ``QImage``:

### `vcl/qt/rendering/formen/bild_einfuegen.py`

Bild einfuegen: aus ``vcl.qt.rendering.formen.einfuegen`` herausgelöst.

- `qimage_einfuegen(ed, img, alt, art, daten)` — Bild an der Schreibmarke einfügen. art/daten (Form, WordArt, Diagramm, …) bleiben am Bild, damit es sich wieder bearbeiten
- `piktogramm_bild(name, px, farbe)`
- `datei_symbol_bild(name, symbol, breite)` — Dateisymbol mit Namen darunter (Einfügen ▸ Objekt ▸ Als Symbol anzeigen); Name und Zusammensetzung zeichnet der Kern.
- `bild_ersetzen(ed, wandle)` — wandle(QImage) → QImage; das Bild im Text wird durch das Ergebnis ersetzt (Anzeigebreite bleibt, Seitenverhältnis folgt).
- `bild_original(ed)`
- `farbe_anwenden(img, modus)`
- `zuschneiden(img, links, oben, rechts, unten)`
- `drehen(img, art)`

### `vcl/qt/rendering/formen/bilddaten.py`

Originaldaten von Bildern: Bytes und Format der Datei, aus der ein Bild stammt.

- **class `BildQuelle`** — Originalbytes eines Bildes. ``ersatz_png``: Pixelersatz für Vektorformate (SVG, EMF, WMF).
  - `endung()`
  - `medientyp()`
- `entpacken(blob)` — gzip-gepackte Bilddaten (SVGZ, EMZ, WMZ) entpacken, höchstens ``MAX_ENTPACKT_BYTES``.
- `merken(img, blob, ersatz_png, nur_raster)` — Die Originalbytes zu diesem Bild ablegen. None, wenn das Bild leer oder das Format unbekannt ist.
- `quelle_zu(img)` — Das Original zu diesem Bild, solange seine Bildpunkte unverändert sind; sonst None (dann PNG schreiben).
- `uebernehmen(von, nach)` — Ein Bild mit gleichen Bildpunkten, aber eigenem Schlüssel (zum Beispiel nach einer verlustfreien Kopie) behält das Original.
- `png_bytes(img)`
- `fuer_schreiben(img, erlaubt)` — → (Bytes, Dateiendung, Medientyp) für das Speichern: das Original, wenn die Bildpunkte unverändert sind und der Schreiber das Format
- `mit_ausrichtung_lesen(blob)` — Bilddaten lesen und eine EXIF-Drehung/-Spiegelung (Fotos von Kameras und Telefonen) anwenden — so zeigt Word das Bild und so bleibt das
- `svg_bereinigen(svg)` — Verweise auf andere Dateien oder Adressen entfernen (nur ``data:`` und ``#``-Verweise im Bild bleiben).
- `_renderer(q)`
- `_svg_groesse(r)`
- `svg_raster(svg, seite)` — Rasterfassung eines SVG (transparent, längste Seite ``seite``); leeres QImage, wenn QtSvg es nicht lesen kann.
- `bild_aus_svg(svg, ersatz_png)` — Ein SVG als Bild mit Vektorquelle. ``ersatz_png``: vorhandene Ersatzgrafik (aus DOCX/ODT) als Rasterfassung; sonst wird gerastert.
- `ist_svg(img)`
- `anzeigegroesse(img)` — Startgröße auf dem Blatt in px: bei SVG das Maß aus ``width``/``height`` bzw. ``viewBox``, sonst die Bildgröße.
- `BD_svg_daten(q)` — Die SVG-Bytes der Quelle, von Skripten und fremden Verweisen bereinigt (wie vor dem Zeichnen mit Qt).
- `zeichnen(p, r, img)` — Das Bild in ``r`` zeichnen; ein unverändertes SVG als Vektor (scharf in jeder Zoomstufe, auch im PDF), sonst die Bildpunkte.
- `platzhalter(breite, hoehe)` — Ersatz für ein Bild, dessen Daten fehlen oder nicht lesbar sind: graue Fläche mit Rahmen und Kreuz in der Größe des Bildes (gezeichnet über das Rendering-Backend).
- `bild_aus_datei(pfad, still)` — Eine Bilddatei als QImage laden und ihr Original ablegen. Leeres QImage, wenn sie sich nicht lesen lässt;
- `_aus_datei(pfad)`

### `vcl/qt/rendering/formen/bildeffekte.py`

- `_merken(schluessel, bauen)`
- `gespiegelt(img, waagrecht, senkrecht)` — Das Bild gespiegelt (links ↔ rechts und/oder oben ↔ unten). Die eine Stelle dafür: ``QImage.flipped`` gibt es ab Qt 6.9,
- `_maske(bild, groesse, ellipse)` — Die Form des Bildes (Alpha) in der gewünschten Größe: das Bild selbst, in einer Ellipse beschnitten, wenn ``ellipse``.
- `_getoent(maske, farbe)`
- `_weich(img, radius)` — Weichzeichnen durch Verkleinern und Vergrößern (billig und gleichmäßig); der Rand muss vorher frei sein.
- `weiche_kanten(bild, r, ellipse, radius_pt)` — Das Bild mit weich auslaufendem Rand (Alpha nimmt zum Rand hin ab), in der Größe ``r``.
- `_schatten_bild(bild, w, h, ellipse, farbe, weich_px, faktor)` — (Bild des Schattens mit Rand ringsum, Randbreite): die getönte Form, um ``faktor`` skaliert und weichgezeichnet.
- `unter_zeichnen(p, bild, r, ellipse, fx)` — Leuchten, Schatten und Reflektion hinter dem Bild (in der Reihenfolge der Schichten: Leuchten zuerst).
- `_stufenfarbe(basis, material, licht, t)` — Farbe der Tiefe in Stufe ``t`` (0 = vorn, 1 = hinten) nach Material und Beleuchtung (dieselben Namen wie bei den Texteffekten).
- `extrusion_zeichnen(p, bild, r, ellipse, d3, dreh)` — 3D-Format: die Form des Bildes (Alpha) als Tiefe nach hinten gestapelt (``tiefe`` pt, Farbe, Material, Beleuchtung), dazu eine Kontur
- `bild_nachbearbeiten(bild, r, ellipse, fx)` — Das Bild für das Zeichnen vorbereiten: oberer Abschluss des 3D-Formats eingearbeitet, dann im Raum gedreht (3D-Drehung). Die Form ist danach
- `_projektion(w, h, dreh)` — (Zielviereck, Faktor) der gedrehten Bildfläche: Drehung um X, Y, Z und Perspektive (Sichtwinkel ``persp``, 0 = parallel), eingepasst in ``w`` × ``h``.
- `drehung_3d(bild, r, ellipse, dreh)` — Das Bild (Größe ``r``) im Raum gedreht (``x``, ``y``, ``z`` Grad, ``persp``); dieselbe Größe, die Fläche passt vollständig hinein.
- `_erodiert(m, rad)` — Die Form um ``rad`` px nach innen verkleinert (Schnitt der in acht Richtungen verschobenen Form).
- `_band(aussen, innen)`
- `_licht(band, art, st, umgekehrt)` — Das Band mit Licht von links oben: hell oben links, dunkel unten rechts (``st`` = Stärke 0…1).
- `abschluss_oben(bild, r, ellipse, ab)` — Oberer Abschluss: ein Rand der Breite ``breite`` pt rundum, von links oben beleuchtet; ``hoehe`` pt bestimmt die Stärke von Licht und Schatten.
- `abschluss_symbol(art, groesse)` — Bildchen für die Auswahl der Abschlussart: eine graue Fläche mit dem Abschluss.

### `vcl/qt/rendering/formen/bildlayout.py`

Das Fenster „Layout“ (oberflaeche/baukasten/dokument/layout_dialog.py) mit einem Bild verbinden: Werte vom Bild lesen, die Wahl auf das Bild anwenden.

- `ziel(ed)` — („frei“, Schlüssel, Angabe, Bild) oder („text“, Objekt) für das markierte Bild; sonst None.
- `_achse_lesen(a, waagerecht)`
- `verschieben_wahl(a)` — Vorwahl der Radios „Mit Text verschieben“ / „Fester Text“ im Popup Layoutoptionen eines freien Objekts: ``"mit_text"``, ``"fest"`` oder
- `lesen(ed, z)`
- `_box(page, bezug, waagerecht)`
- `_achse_schreiben(a, w, page, waagerecht)`
- `_mass(w, page, waagerecht, alt)`
- `anwenden(ed, z, werte)` — Schreibt die Wahl des Fensters (oder eines Teils davon: nur die genannten Schlüssel) auf das Bild.
- `_speichern_frei(ed, key, neu)`
- `format_lesen(ed, z)` — Füllung, Kontur und Effekte des markierten freien Bildes im Format des Panels (``ObjektFormatPanel``); sonst None.
- `fx_alle(ed, fx)` — Seitenlayout ▸ Effekte: dieselben Effekte an alle frei liegenden Bilder und Formen des Dokuments (``{}`` nimmt sie weg). → Anzahl.
- `format_aus_panel(ed, z, werte)` — Wendet die Werte des Panels an: Füllung, Kontur und alle Effekte (fehlende Effekte sind ausgeschaltet).
- `format_setzen(ed, z, fuell, rand, rand_teil, fx)` — Füllung (``fuell``: Wörterbuch oder None) und/oder Kontur (``rand``: Wörterbuch oder None; ``rand_teil`` ändert nur einzelne Angaben der
- `fuellbild_setzen(ed, z, bild)` — „Füllung ▸ Bild“: das Bild als Füllung; es liegt als Ressource des Dokuments.
- `frei_aendern(ed, z, **teile)` — Einzelne Angaben des markierten freien Bildes ersetzen (Schlüssel der Angabe: ``dreh``, ``hinter`` …).
- `ausrichten(ed, z, wie)` — Das freie Bild am Blatt ausrichten (links/mitte/rechts, oben/mittig/unten).
- `drehen(ed, z, grad)`
- `ebene(ed, z, vorn)` — „Eine Ebene nach vorne/hinten“: das Bild liegt vor oder hinter dem Text (frei positioniert).
- `masse_lesen(ed, z)` — Breite und Höhe des markierten Bildes in mm.
- `masse_setzen(ed, z, breite_mm, hoehe_mm)`
- `format_merken(z)` — Füllung, Kontur und Effekte des markierten freien Bildes zum „Format übertragen“.
- `format_uebertragen(ed, z, merk)`
- `_hoehe_je_breite(img, a)` — Höhe je Breite des sichtbaren Ausschnitts von ``img`` (mit Zuschnitt ``zu`` der Angabe).
- `frei_bild_ersetzen(ed, z, wandle)` — ``wandle(QImage) → QImage``: das Bild des markierten freien Bildes wird durch das Ergebnis ersetzt (Anzeigebreite bleibt, die Höhe
- `frei_original(ed, z)` — Farbänderung und Zuschnitt zurücknehmen (das ursprüngliche Bild, gleiche Anzeigebreite).
- `frei_original_groesse(ed, z)` — Das Bild in seiner Pixelgröße.
- `frei_entfernen(ed)` — Das gewählte Bild löschen (wie die Entf-Taste).

### `vcl/qt/rendering/formen/bildwerkzeuge.py`

Weitere Bildtools für frei positionierte Bilder (Datei, Bildschirmfoto, Piktogramm): Seitenverhältnis sperren, transparente Farbe,

- `frei_bild(ed)` — Das gewählte freie Bild (Datei, Bildschirmfoto, Piktogramm) als Ziel für ``bildlayout``, sonst None.
- `sperre(z)`
- `sperre_umschalten(ed, z, an)` — Seitenverhältnis sperren: Ziehen an den Kanten hält es dann auch, die Größen-Eingabe ebenfalls.
- `farbe_transparent(img, farbe, toleranz)` — Alle Bildpunkte, die ``farbe`` (innerhalb der Toleranz je Farbkanal) gleichen, werden durchsichtig.
- `transparent(ed, z, farbe, toleranz)`
- `aendern(ed, z, bild, alt)` — Bild ändern: ``bild`` ersetzt den Inhalt; Größe, Lage, Rahmen, Füllung und Effekte bleiben, Zuschnitt und Farbänderung entfallen.
- `aus_datei(ed, z, pfad)`
- `komprimieren(ed, z, beschnitt_loeschen)` — Bild komprimieren: weggeschnittene Bereiche löschen (wenn ``beschnitt_loeschen``) und auf ``KOMPRIMIEREN_FAKTOR`` × Anzeigegröße
- `werte(a)` — (Helligkeit, Kontrast) in Prozent aus der Angabe des Bildes.
- `korrigiert(bild, hell, kontrast)` — Das Bild mit Helligkeit und Kontrast (Prozent): Kontrast streckt die Werte um die Mitte, Helligkeit verschiebt sie; Alpha bleibt.
- `korrektur_setzen(ed, z, hell, kontrast)` — Helligkeit und/oder Kontrast (begrenzt auf -100 bis 100) des freien Bildes setzen; 0 entfernt die Angabe.
- `korrektur_schritt(ed, z, hell, kontrast)` — Helligkeit/Kontrast um die Schritte ``hell``/``kontrast`` (Prozent) ändern.
- `zuruecksetzen(ed, z)` — Bild zurücksetzen: ursprüngliches Bild (vor Farbänderungen), kein Zuschnitt, keine Maske, Rahmen, Füllung, Effekte und Drehung weg;

### `vcl/qt/rendering/formen/bildzuschnitt.py`

Zuschneiden frei positionierter Bilder — nicht zerstörend (die Bilddaten bleiben unverändert).

- `formen_kategorien()` — Die Formen zum Zuschneiden: (Kategorie, [Formnamen]) aus dem Formenkatalog, ohne Linien — für die Galerie.
- `lesen(a)` — (links, oben, rechts, unten) als Anteile; ohne Zuschnitt (0, 0, 0, 0).
- `hat(a)`
- `anzeige(bild, a)` — Der sichtbare Ausschnitt von ``bild`` (mit Formmaske); ohne Zuschnitt und Maske das Bild selbst. Zwischengespeichert.
- `_quelle(ed, a)`
- `_skalen(a)` — Anzeigepunkte je Anteil des ganzen Bildes (waagerecht, senkrecht).
- `setzen(ed, z, zu, maske, b, h)` — Zuschnitt ``zu`` = (links, oben, rechts, unten) als Anteile (None: Zuschnitt entfernen) und/oder Formmaske (``""``: entfernen); was nicht
- `skala(ed, z, breite, hoehe)` — Nach Skala (Seitenverhältnis) zuschneiden: der größte mittige Ausschnitt mit diesem Verhältnis; die Breite des Rahmens bleibt.
- `skala_text(ed, z, text)` — ``"16:9"`` (oder ``(16, 9)``) → ``skala``. „Frei“ (kein festes Verhältnis) ändert nichts und gilt als gelungen.
- `form(ed, z, name)` — Nach Form zuschneiden: der Ausschnitt wird in die Form (Name aus dem Formenkatalog) eingepasst; Zuschnitt bleibt.
- `zuruecksetzen(ed, z)` — Form und Größe zurücksetzen: Maske und Zuschnitt weg, das ganze Bild in der bisherigen Breite im ursprünglichen Seitenverhältnis.
- `aus_ziehen(a0, neu, griff)` — Zuschneiden durch Ziehen an einem Griff: ``a0`` die Angabe vor dem Ziehen, ``neu`` die mit der gezogenen Größe (``b``, ``h``).

### `vcl/qt/rendering/formen/einfuegen.py`

- `_leer(w, h)`
- `diagramm_bild(art, titel, kategorien, reihen, b, h)` — ``art``: Untertyp aus ``editor.diagramme.diagramm.TYPEN`` oder einer der früheren Namen (Säulen, Balken, Linie, Kreis).
- `deckblatt_einfuegen(ed, vorlage, titel, untertitel, autor, datum)` — Setzt ein Deckblatt an den Anfang des Dokuments; danach beginnt der Text auf einer neuen Seite.
- `text_aus_datei(ed, pfad)` — Fügt den Inhalt einer Datei (DOCX, ODT, RTF, TXT …) an der Schreibmarke ein; → Hinweise über Nicht-Übernommenes. Eine Datei, die sich nicht
- `datum_feldanweisung(fmt)` — Qt-Datumsformat → DOCX-Feld (DATE, bei reinen Uhrzeiten TIME) für „Automatisch aktualisieren“.
- `datum_text(fmt, sprache)`
- `initiale(ed, zeilen)` — Erster Buchstabe des Absatzes groß und fett (im Absatz, in der Zeile).
- `textfeld(ed, text, breite)` — Ein Textfeld als einzellige Tabelle mit Rahmen.

### `vcl/qt/rendering/formen/form_einfuegen.py`

Form einfuegen: aus ``vcl.qt.rendering.formen.einfuegen`` herausgelöst.

- `_abgerundet(x, y, w, h, rad)`
- `_polygon(punkte)`
- `_form_pfad(art, r, adj, punkte)` — (Umriss als Pfad, offen?) für Freiformen, Anpassungsformen und Katalogformen; ``None`` für die eingebauten Grundformen.
- `_grundform_ops(art, x, y, w, h)` — (Umriss, offen?) einer eingebauten Grundform im Rechteck (x, y, w, h).
- `form_bild(art, breite, hoehe, fuell, linie, strich, text, skala, adj, fuell_art, punkte)` — ``skala``: Bild in dieser Auflösung (Maße und Strich bleiben logisch, das Bild ist ``skala``-mal so groß) — für scharfe freie Formen.

### `vcl/qt/rendering/formen/formen.py`

- `_zeichnen(d)`
- `_gruppe_zeichnen(kinder)`
- `aendern(ed, **felder)` — Parameter der markierten Form ändern (fuell, linie, strich, text, form, breite, hoehe) und neu zeichnen. Eine als freies Objekt
- `vorlage(ed, name)`
- `gruppieren(ed)` — → '' bei Erfolg, sonst die Begründung.
- `gruppe_aufheben(ed)`
- `zeichenbereich_bild(d, skala)` — Der Bereich ``d`` (``breite``, ``hoehe``, ``kinder``) als Bild, ``skala``-fach aufgelöst (Maße bleiben logisch).
- `anpass_griffe(form, rect, adj)` — Lage aller Anpassungsgriffe der Form im Rechteck ``rect`` (QRectF, beliebiges Koordinatensystem; Ergebnis im selben) — leer, wenn die Form
- `anpass_griff(form, rect, adj, index)` — Lage des Griffs ``index`` (QPointF) oder None, wenn die Form keinen hat.
- `anpassen(form, wert, adj, index)` — Neue Parameterliste für ``daten["adj"]``: Parameter ``index`` = ``wert`` (begrenzt), die übrigen bleiben; leer bei einer Form ohne Griff.
- `anpass_setzen(ed, wert, index)` — Parameter ``index`` der gewählten freien Form setzen und neu zeichnen.
- `form_wechseln(ed, name)` — Die gewählte freie Form durch ``name`` ersetzen; Größe, Füllung und Kontur bleiben, die Anpassung (``adj``) fällt weg.
- `frei_daten(ed)` — Die Parameter der gewählten Form als freies Objekt (Kopie) oder None.
- `zeichenbereich_einfuegen(ed)` — Einen leeren Zeichenbereich als freies Objekt einfügen (Größe: ``STANDARD_MASS["zeichenbereich"]``, höchstens die Inhaltsbreite). → Id.
- `in_zeichenbereich(ed, form)` — Form in den gewählten Zeichenbereich setzen; False, wenn keiner gewählt ist (dann kommt die Form als eigenes Objekt aufs Blatt).

### `vcl/qt/rendering/formen/formen_anpassen.py`

Anpassungsgriffe der Formen (die gelbe Raute): welche Form welche Parameter hat, wie der Pfad daraus entsteht und wo der Griff liegt.

- `_poly_pfad(punkte, r)`
- `_pt(r, x, y)`
- `_anteil(r, p)`
- `_rund(standard)`
- `_stern(zacken, innen)`
- `_pfeil(richtung, schaft, kopf)` — [Schaft (Dicke als Anteil der Quermaße), Kopf (Länge des Kopfes als Anteil der Längsmaße)].
- `_doppelpfeil(waagrecht, schaft, kopf)` — [Schaft, Kopf (je Seite, Anteil der Längsmaße 0 … 0.5)].
- `_fuenfeckpfeil(kopf)`
- `_kreuz(arm)` — [Armdicke] als Anteil von Breite und Höhe.
- `_trapez(neigung)` — [Neigung] = Versatz der kurzen Seite als Anteil der Breite (0 … 0.5).
- `_parallelogramm(neigung)`
- `_dreieck(spitze)` — [Lage der Spitze] als Anteil der Breite (0 … 1).
- `_ring(dicke)` — [Dicke] des Rings als Anteil der kürzeren Seite (0.05 … 0.5).
- `anpassbar(name)`
- `standard(name)`
- `_voll(name, adj)` — Die Parameter mit Standardwerten für fehlende Stellen, auf die Grenzen begrenzt.
- `pfad(name, r, adj)`
- `griffe(name, r, adj)` — Die Lage der Anpassungsgriffe (je Parameter einer) im selben Koordinatensystem wie ``r``.
- `setzen(name, wert, adj, index)` — Neue Parameterliste: Parameter ``index`` = ``wert`` (auf die Grenzen begrenzt), die anderen bleiben.
- `wert_aus_punkt(name, r, punkt, index)` — Der Parameter ``index``, wenn der Griff an ``punkt`` gezogen wird (auf die Grenzen begrenzt).

### `vcl/qt/rendering/formen/formen_katalog.py`

Die Formen der Galerie Einfügen ▸ Formen, nach Gruppen wie in der Vorlage: Linie, Rechteck, Standardformen, Blockpfeile, Formelformen,

- `_poly(*punkte)` — Vieleck aus Anteilen (0…1) der Breite und Höhe.
- `_vieleck(n, drehung)`
- `_stern(zacken, innen)`
- `_linie(*punkte, pfeil_ende, pfeil_anfang)`
- `_kurve(pfeil_ende, pfeil_anfang)` — S-förmige Kurvenverbindung von links oben nach rechts unten (waagerechte Enden), auf Wunsch mit Pfeilspitzen.
- `_bogen(start, spanne)`
- `_abgerundet(radius)`
- `_ellipse(r)`
- `_ring(r)`
- `_zylinder(r)`
- `_herz(r)`
- `_mond(r)`
- `_smiley(r)`
- `_wolke(r)`
- `_dokument(r)`
- `_welle(r)`
- `_fahne(r)` — Fahne: Mast links, wehendes Tuch rechts.
- `_legende(form)`
- `_tropfen(r)` — Kreis mit einer Ecke oben rechts (Tropfen).
- `_rechteck(r)`
- `namen()`
- `hat(name)`
- `ist_linie(name)`
- `anpassbar(name)` — Hat die Form Anpassungsgriffe (siehe ``formen_anpassen``)?
- `pfad(name, r, adj)` — Der Pfad der Form in ``r``; ``adj`` = Parameter der Anpassungsgriffe (fehlt er oder hat die Form keine, gilt die Standardform).

### `vcl/qt/rendering/formen/formen_stile.py`

- `formstil(zeile, spalte)` — Die Werte des Stils: {"fuell": Farbe oder "" (keine), "fuell_art": "" \| verlauf \| abgestuft \| glanz, "linie": Farbe, "strich": pt,
- `formstile_raster()` — Das Raster für die Galerie: [Zeile][Spalte] = {"zeile", "spalte", "name" (z. B. „Voll – Blau“), **Werte von ``formstil``}.

### `vcl/qt/rendering/formen/frei_objekt.py`

- `_pfad_festhalten(d, k)` — Eine Katalogform behält ihren Umriss als Vektorpfad (0…1) in den Parametern des Modells; der Kern zeichnet sie damit selbst (scharf in jeder Größe, im Editor und im PDF
- `_form_zeichnen(d, b, h)` — Eine Form (``editor/objekte/formen.py``/``einfuegen.py``) in b × h Bildpunkten, in doppelter Auflösung.
- `_diagramm_zeichnen(d, b, h)` — Ein Diagramm (``editor/diagramme/diagramm.py``) aus den gespeicherten Daten, in b × h Bildpunkten, in doppelter Auflösung.
- `_smartart_zeichnen(d, _b, _h)`
- `_piktogramm_zeichnen(d, _b, _h)`
- `_zeichenbereich_zeichnen(d, b, h)` — Zeichenbereich (``editor/objekte/formen.py``): gestrichelter Rand und die ``kinder`` (Formen mit Lage x/y), in doppelter Auflösung.
- `zeichnen(art, d, b, h)`
- `_anzeige_mass(art, img, b, h)` — Größe auf dem Blatt in Bildpunkten: WordArt aus dem Bild (ohne Überbreite), SmartArt wie das Bild (sofern keine Größe vorgegeben),
- `einfuegen(ed, art, daten, b, h)` — Fügt das Objekt als freies Objekt am Absatz der Schreibmarke ein und wählt es aus. → Id des Objekts.
- `bild_einfuegen(ed, img, bb, hh, art, daten, alt)` — Der gemeinsame Weg aller freien Bilder und Objekte: ``img`` als Darstellung, Größe auf die Inhaltsbreite begrenzt, danach ausgewählt.
- `ziel(ed)` — (Art, Daten, Id, Angabe, Bild) des gewählten Objekts (WordArt, Textfeld, Form, Diagramm, SmartArt) oder None.
- `art_gewaehlt(ed)`
- `daten_lesen(ed, art)`
- `aendern(ed, art, **kw)` — Parameter des gewählten Objekts ändern (siehe ``_aendern_innen``).
- `_daten_vorbereiten(d, kw)` — Vor dem Ändern: Vorlage und neuer Text setzen Altes zurück, ein Zeichenformat fürs ganze Objekt löscht gleiche Angaben der Läufe.
- `_kasten_setzen(neu, a, k, v)` — Füllung, Strichstärke, Effekt und Linie des Kastens ums Objekt.
- `_eintrag_setzen(art, k, v, d, neu, a)` — Ein Schlüssel von ``kw`` (außer Größe) in ``daten`` oder in den Kasten schreiben.
- `_aendern_innen(ed, art, **kw)` — Parameter des gewählten Objekts ändern und neu zeichnen. ``breite``/``hoehe`` (px) ändern die Größe; ``form_fuell`` (Farbe oder ``""``)
- `daten_still(ed, art, **kw)` — Daten des gewählten Objekts ändern, ohne das Bild neu zu zeichnen (z. B. die Auswahl eines Diagrammteils); None entfernt den Schlüssel.
- `text_bereich(a, bild)` — Wo der Text im Objekt liegt, als Anteil (0..1) von Breite/Höhe — für die graue Textmarkierung wie in der Vorlage (nur WordArt).
- `text_werte_lesen(ed)` — Die Textoptionen (Format von ``texteffekt.py``) des gewählten Objekts.
- `text_werte_anwenden(ed, werte)` — Die Textoptionen der Seitenleiste wirken auf den Text im gewählten Objekt: Füllung (Farbe, Transparenz), Kontur (Farbe, Breite).
- `_speichern_angabe(ed, key, a)`
- `_neu_setzen(ed, key, a)` — Das Bild des Textfelds aus seinen Daten neu zeichnen und die Angabe sichern.
- `_text_uebernehmen(da, db)` — Den Text (und die Läufe) von ``db`` an ``da`` hängen; ``db`` wird leer.
- `verknuepfen(ed, von_key, nach_key)` — Textfeld ``von`` mit Textfeld ``nach`` verknüpfen: was in ``von`` nicht mehr passt, läuft in ``nach`` weiter (wie „Verknüpfung erstellen“).
- `loesen(ed, key)` — Die Verknüpfung des Textfelds zu seinem Nachfolger lösen (steht ``key`` am Ende einer Kette, die zu seinem Vorgänger): der Nachfolger
- `_kette_verteilen(ed, kette, voll, hat_laeufe, gesehen)` — Den vollen Text auf die Felder der Kette verteilen; nur Felder mit geändertem Anteil neu setzen.
- `kette_aktualisieren(ed)` — Jede Kette neu verteilen: der Text des ersten Feldes (mit seinen Zeichenformaten) füllt ein Feld nach dem anderen; geändert werden nur

### `vcl/qt/rendering/formen/freie_bilder.py`

- `_zu_gross(blob)` — Liest nur die Maße aus dem Bildkopf; Bilder über ``MAX_BILDPUNKTE`` werden abgelehnt, bevor Qt sie anlegt.
- `bild_aus_daten(blob)` — Ein Bild aus Dateidaten. Qt kennt kein EMF; viele DOCX-Bilder (eingescannte Unterschriften) sind aber EMF-Hüllen um ein Bitmap
- `farbe_aus_element(el, ns)` — Eine DrawingML-Farbe (srgbClr, prstClr, schemeClr) mit lumMod, lumOff, satMod, tint und shade. ``ns``: Namensräume für XPath.
- `duoton(img, dunkel, hell)` — Das Bild in zwei Farben: Schwarz wird ``dunkel``, Weiß wird ``hell``, dazwischen Verlauf (DrawingML ``a:duotone``). Durchsicht bleibt.
- `rechteck(a, blatt_b, blatt_h, ml, mt, inhalt_b, inhalt_h, absatz_y, spalte_x, seite)` — Das Rechteck des Bildes auf dem Blatt. ``absatz_y``: oberer Rand des Absatzes (Blattkoordinate), ``spalte_x``: linker Rand der Spalte.
- `fuell_pinsel(fuell, r, fuellbild)` — Der Pinsel für die Füllung eines Bildes (hinter durchsichtigen Stellen): ``farbe``, ``verlauf``, ``graduell`` (zwei Farben), ``muster``,
- `_stift(rand)` — Die Kontur eines Bildes als Stift (Stärke in Bildpunkten, Art wie bei den Linien).
- `_png_daten(bild)` — Die Bildpunkte als PNG für das Backend (kleine Ablage nach ``cacheKey``, damit nicht bei jedem Zeichnen neu kodiert wird).
- `_ueber_backend(p, bild, r, ellipse, rand, dreh, fuell, fuellbild, fx)` — Bild mit Füllung, Kontur, Drehung und Effekten über ``core.layout.drucklayout.ausgabe`` zeichnen. Vektorbilder (SVG, EMF/WMF) gehen mit ihren Originalbytes an das Backend.
- `bild_zeichnen(p, bild, r, ellipse, rand, dreh, fuell, fuellbild, fx)` — Bild in ``r``; ``ellipse``: in einer Ellipse beschnitten; ``rand``: {"b": px, "farbe": "#rrggbb", "art": Linienart} eine Linie um die Form;
- `versatz_fuer(a, r, page, n)` — Die Angaben ``xh``/``yv`` (ohne Ausrichtung), mit denen das Bild im Rechteck ``r`` steht — zum Verschieben und Verändern der Größe.

### `vcl/qt/rendering/formen/freiform.py`

Freiform: die Punkte einer Form (Zeichentools ▸ Form bearbeiten ▸ Punkte bearbeiten). Keine Oberfläche.

- `innen(daten, b, h)` — Das Zeichenrechteck der Form im Bild von b × h Bildpunkten (wie in ``einfuegen.form_bild``).
- `aus_pfad(pfad, r)` — Die Elemente des Pfads, auf das Rechteck ``r`` bezogen (Anteil 0..1). Ein Teilpfad, der zum Anfang zurückkehrt, wird mit ``Z`` geschlossen.
- `aus_form(daten, b, h)` — Die Punktliste der gewählten Form in ihrer Größe (Pfeilspitzen der Linien werden zu eigenen Teilpfaden).
- `pfad(punkte, r)` — Der Pfad der Punktliste im Rechteck ``r``.
- `geschlossen(punkte)` — Gibt es einen geschlossenen Teilpfad (dann wird gefüllt, sonst nur die Linie gezeichnet)?
- `rollen(punkte)` — Je Element: ``"knoten"`` (Punkt), ``"steuer"`` (Kurven-Steuerpunkt) oder ``"zu"`` (Schließen).
- `knoten(punkte)`
- `_teil(punkte, i)` — Anfang und Ende (einschließlich) des Teilpfads, zu dem Element ``i`` gehört.
- `verschieben(punkte, i, x, y)` — Element ``i`` an (x, y) setzen; ein Punkt nimmt seine Steuerpunkte mit.
- `loeschen(punkte, i)` — Punkt ``i`` entfernen (die Nachbarn verbinden sich); None, wenn es kein Punkt ist oder der Teilpfad zu klein würde
- `_kubisch(p0, p1, p2, p3, t)`
- `_kanten(punkte)` — Alle Kanten als (Index des Elements, Art, Stützpunkte): Art ``"L"`` (p0, p1), ``"C"`` (p0, c1, c2, p1) oder ``"Z"`` (letzter Punkt → Anfang).
- `naechste_kante(punkte, x, y, b, h)` — Die Kante, die (x, y) (Anteile) am nächsten liegt: (Abstand in Bildpunkten b × h, Index, Art, Stützpunkte, t) oder None.
- `einfuegen(punkte, x, y, b, h, toleranz)` — Einen Punkt auf der nächsten Kante einfügen (bei einer Kurve wird sie dort geteilt, ihre Form bleibt). → (neue Liste, Index des

### `vcl/qt/rendering/formen/geometrie.py`

Qt-Geometrie ↔ Geometrie der Oberfläche ohne Qt (``writer.werte``; alle Maße in Bildpunkten, y nach unten — wie bei Qt, also ohne Umrechnung der Einheit).

- `point_from_qt(p)` — ``QPointF`` oder ``QPoint`` → ``Punkt``.
- `point_to_qt(p)`
- `size_from_qt(s)` — ``QSizeF`` oder ``QSize`` → ``Groesse``.
- `size_to_qt(s)`
- `rect_from_qt(r)` — ``QRectF`` oder ``QRect`` → ``Rechteck``.
- `rect_to_qt(r)`
- `margins_from_qt(m)` — ``QMarginsF`` oder ``QMargins`` → ``Raender``.
- `margins_to_qt(m)`

### `vcl/qt/rendering/formen/linie.py`

- `_bauen()` — Die Linienarten der Auswahl „Formatvorlage“: Schlüssel → (Name, Strichart, DOCX-Wert, Bahnen, wellig). Die Tabelle steht Qt-frei in ``core/rendering/linien.py``;
- `docx_wert(art)` — Wert von ``w:val`` für eine Linienart (unbekannt: einfach).
- `art_aus_docx(wert)`
- **class `Linie`**
  - `text()`
  - `polster()` — (oben, unten, links, rechts) in pt, wenn ein eigener Abstand gesetzt ist.
  - `aus_text(text)`
  - `mit_seiten(seiten)`
  - `stift(massstab)` — QPen der Linie (bei Mehrfachlinien die Gesamtbreite); ``massstab`` rechnet pt in Bildpunkte um (96/72 am Bildschirm, mal Zoom).
  - `_bahn_stift(w, dicke, strich)`
  - `zeichne(p, x1, y1, x2, y2, massstab)` — Eine einzelne Linie in ihrer Art: einfach, gestrichelt, mehrfach (Bahnen nebeneinander) oder wellig (gezeichnet über ``core/rendering/linien.py``).
  - `rahmen_zeichnen(p, r, massstab, innen_y)` — Zeichnet die gemeinten Seiten eines Rechtecks in der Linienart. ``innen_y``: Höhen der Linien zwischen Absätzen (nur wenn ``h`` gesetzt ist).

### `vcl/qt/rendering/formen/muster.py`

- `kachel(schluessel, muster, fuell)` — Eine 8 × 8-Kachel des Musters; ohne Füllfarbe bleibt der Grund durchsichtig.
- `pinsel(schluessel, muster, fuell)` — Der Pinsel für den Hintergrund eines Absatzes (Muster über Füllfarbe).

### `vcl/qt/rendering/formen/pfad.py`

Pfade zwischen Qt und der Oberfläche ohne Qt: ``QPainterPath`` → ``Vektorpfad`` (Pfadanweisungen, ``writer.werte``) und zurück. Der Formenkatalog baut

- `pfad_zu_vektor(pfad)`
- `_pfade(ops)` — Teilpfade der Anweisungen: ein neues ``M``, ``E`` oder ``R`` beginnt einen eigenen Pfad.
- `vektor_zu_pfad(v)` — Die Pfadanweisungen ``v.ops`` als ein ``QPainterPath`` (alle Teilpfade zusammen, ohne sie zu vereinigen).

### `vcl/qt/rendering/formen/seitenrahmen.py`

Der Rahmen um die Seite („Rahmen und Schattierung“ ▸ Seitenrand): Lage, Abstände, Kunstrahmen.

- `_raender_mm(page)`
- `rechteck(b, page, seite)` — Das Rechteck des Rahmens in Bildpunkten, auf einer Seite mit dem Rechteck ``seite`` (gerechnet im Kern).
- `zeichnen(p, b, page, seite)` — Den Seitenrahmen auf eine Seite zeichnen (Linie in ihrer Art oder Kunstrahmen), über das Rendering-Backend.

### `vcl/qt/rendering/formen/sprechblasen.py`

- `menue_rect(r)` — Die Fläche des Menüzeichens „☰“ oben rechts in der Blase (für den Klick).
- `zeichnen(p, bl, r, font, druck)` — Eine Blase zeichnen wie eine Karte: Kreis mit Initial, Name fett, Datum, Menüzeichen, darunter der Text — Farben des Designs, Kreis in der Farbe des Kommentars. Gezeichnet vom Kern.
- `verbindung(p, bl, x_text, y_text, r, rechts)` — Linie vom Text zur Blase: waagerecht aus dem Seitenrand, dann zur Mitte der Kopfzeile.

### `vcl/qt/rendering/formen/textur.py`

Kleine, selbst gezeichnete Texturen für Vorschau und Füllung. Ohne Oberfläche.

- `textur(name, groesse)` — Eine kleine, selbst gezeichnete Textur (Vorschau und Füllung): ``papier``, ``granit``, ``holz``, ``stoff``, ``marmor``, ``sand``.

### `vcl/qt/rendering/formen/vektor_bilder.py`

Vektorbilder aus Textprogrammen auf Qt legen: EMF und WMF (Windows-Metafiles). Ausgewertet und gerastert wird vom Kern über

- `_qimage(erg)` — ``(breite, hoehe, RGBA)`` des Kerns als ``QImage``.
- `bild_lesen(blob)` — Ein eingebettetes Bild lesen: Pixelformate direkt, EMF/WMF über den Interpreter des Kerns (auch gepackt als EMZ/WMZ). Leeres QImage, wenn es sich nicht lesen lässt.
- `_leer(img)` — Ist das Bild ganz durchsichtig? (zur Probe auf 16 × 16 verkleinert)
- `emf_bild(blob, hoehe_px, breite_px)` — Das EMF gezeichnet in ein Bild (Größe: ``breite_px``/``hoehe_px`` oder aus dem Rahmen, doppelt so fein wie 96 dpi, höchstens ``MAX_SEITE_PX``); ``None``, wenn unlesbar.
- `wmf_bild(blob, breite_px, hoehe_px)`
- `_auf_zeichner(blob, p, ziel)` — Das Metafile in der Auflösung des Zeichners rastern lassen und passgenau in ``ziel`` legen. ``False``, wenn es nicht lesbar ist.
- `emf_zeichnen(blob, p, ziel)` — Das EMF in ``ziel`` legen (der Kern zeichnet in der Auflösung des Zeichners). ``False``, wenn es kein lesbares EMF ist.
- `wmf_zeichnen(blob, p, ziel)`

## `vcl/qt/rendering/smartart`

### `vcl/qt/rendering/smartart/__init__.py`

Tür des Pakets ``vcl.qt.rendering.smartart``: alle öffentlichen Namen des Pakets. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `vcl/qt/rendering/smartart/smartart.py`

- `_inline_daten(ed)` — Daten eines SmartArt, das als Bild im Text sitzt.
- `daten_der_auswahl(ed)` — Daten des gewählten SmartArt: zuerst das freie Objekt, sonst ein älteres Bild im Text.
- `einfuegen(ed, daten)` — Fügt das SmartArt als freies Objekt ein: Rahmen, Griffe und Schnellleiste wie bei WordArt. ``daten`` = Daten, ein Katalogeintrag oder dessen Schlüssel.
- `knoten_gewaehlt(ed)` — Id des gewählten Knotens des gewählten SmartArt (freies Objekt) oder None.
- `knoten_waehlen(ed, ident)` — Knoten wählen (None: Auswahl aufheben). Das Bild wird nicht neu gezeichnet.
- `knoten_text(ed, ident)` — Der Text des Knotens (ohne Aufzählungspunkte) oder None.
- `format_lesen(ed)` — Werte für die Seitenleiste (siehe Framework): Format des gewählten Knotens, ohne Auswahl das von allen Knoten.
- `kann(ed, was, richtung)` — Ob ein Knotenbefehl gerade geht (zum Ausgrauen); siehe Framework.
- `zeichnen_mit_knoten(daten)` — Das SmartArt als Bild und dazu die Rechtecke aller Knoten (id → QRectF in Bildpunkten dieses Bildes).
- `zeichnen(daten)`
- `knoten_rechtecke(daten, b, h)` — id → QRectF der Knoten aus dem Zeichnen. Mit ``b``/``h`` (Größe des Objekts auf dem Blatt) umgerechnet in dessen Bildpunkte, sonst in
- `bild_rechtecke(daten, b, h)` — id → QRectF des Bildfelds der Knoten (nur Layouts mit Bildfeld, sonst leer), umgerechnet wie ``knoten_rechtecke``.
- `punkt_rechtecke(daten, b, h)` — id → (QRectF des Felds mit den Aufzählungspunkten des Knotens, Überschrift steht mit im Feld), umgerechnet wie ``knoten_rechtecke``.
- `_inline_aendern(ed, neu)` — Ein SmartArt, das als Bild im Text steht: Daten ändern, neu zeichnen, Breite behalten.
- `aendern(ed, **felder)` — Daten des gewählten SmartArt ändern und neu zeichnen (Breite bleibt, Seitenverhältnis folgt). Ein neuer ``text`` (anders als der zu den
- `_im_objekt(pos, r, a)` — ``pos`` (Editor) in den Koordinaten des ungedrehten Objekts der Größe ``a["b"]`` x ``a["h"]``; ``r`` ist sein Rechteck im Editor.
- `_knoten_rechtecke_gemerkt(ed, d, b, h)` — ``knoten_rechtecke``, gemerkt am Editor, solange Daten (ohne Auswahl) und Größe gleich bleiben.
- `knoten_bei(ed, pos)` — Die Id des Knotens unter ``pos`` (QPointF im Editor, dieselben Koordinaten wie die Rechtecke von ``ed._frei_liste()``) im gewählten SmartArt;
- `bildfeld_bei(ed, pos)` — Die Id des Knotens, dessen Bildfeld unter ``pos`` liegt (Koordinaten wie ``knoten_bei``), im gewählten SmartArt; sonst None.
- `punktfeld_bei(ed, pos)` — Die Id des Knotens, dessen Feld mit den Aufzählungspunkten unter ``pos`` liegt (Koordinaten wie ``knoten_bei``); sonst None.
- `knoten_zeilen(ed, ident, mit_kopf)` — Die Zeilen des Knotens zum Schreiben im Feld: (mit ``mit_kopf`` zuerst die Überschrift, dann) je Aufzählungspunkt eine Zeile.
- `knoten_zeilen_setzen(ed, ident, zeilen, mit_kopf)` — Die im Feld geschriebenen Zeilen in den Knoten übernehmen (Gegenstück zu ``knoten_zeilen``; leere Zeilen fallen weg) und neu zeichnen.
- `knoten_bild(ed, ident)` — Das Bild des Knotens (kodierter Text) oder leer.
- `knoten_bild_setzen(ed, ident, img)` — Das Bild im Bildfeld eines Knotens setzen (``None`` oder leeres Bild: entfernen) und neu zeichnen.
- `knoten_text_setzen(ed, ident, text)` — Den Text eines Knotens setzen (Eintippen im Knoten) und neu zeichnen.
- `_knoten_schreiben(ed, kn, auswahl)`
- `format_setzen(ed, **kw)` — Format des gewählten Knotens (ohne Auswahl: aller Knoten) ändern; ``kw`` wie ``teil_format`` des Diagramms (``fuell``, ``linie``, ``schatten`` …, ``text``).
- `befehl_form(ed, wie)` — ``smartartFormEinfuegen``: neuen Knoten relativ zum gewählten (``wie`` siehe ``form_einfuegen``); der neue Knoten wird gewählt.
- `befehl_level(ed, richtung)`
- `befehl_verschieben(ed, richtung)`
- `befehl_aufzaehlung(ed)`

### `vcl/qt/rendering/smartart/smartart_zeichnen.py`

- `_alle(n)`
- `_spiegel(r)`
- `_merke(i, r)` — Rechteck des Knotens Nummer ``i`` (Stelle in der Knotenliste) für ``knoten_rechtecke`` merken.
- `_farbe(daten, ebene)`
- `_stilfarbe(c)` — Die Füllfarbe, die der Formenstil aus der Farbe macht (für den Textkontrast).
- `_text_farbe(c)`
- `_fuellen(p, c, r)` — Stift und Pinsel nach dem Formenstil: 0 flach (ohne Rand), 1 einfach, 2 hell (Farbrand), 3 kräftig (dicker dunkler Rand), 4 3D (Verlauf).
- `_text_zeichnen(p, r, flags, t)` — Text immer ungespiegelt (auch bei „von rechts nach links“, wo die Formen gespiegelt werden). Gesetzt und gezeichnet wird vom Kern; hier
- `_schrift(p, text, groesse)`
- `_kasten(p, r, text, c, rund, nr)`
- `_kasten_format(p, r, c, fm)` — Füllung, Effekte und Linie des eigenen Formats auf Pinsel und Stift setzen.
- `_pinsel_setzen(p, r, fu)`
- `_pfeil(p, a, b, c)`
- `_bild(b, h)`
- `_text(p, r, t, c, groesse)`
- `_bunt(daten, i)`
- `_spalten(daten, pts, b)`
- `_gruppenliste(daten, pts, b)`
- `_matrix(daten, pts, b)`
- `_chevron(daten, pts, b)`
- `_radial(daten, pts, b)`
- `_zielscheibe(daten, pts, b)`
- `_trichter(daten, pts, b)`
- `_zeitachse(daten, pts, b)`
- `_stufen(daten, pts, b)`
- `_standard_baum(daten, wurzeln, b)` — Blätter nebeneinander, Eltern mittig über ihren Kindern; Assistenten stehen eine Zeile unter dem Eltern, die übrigen Kinder darunter.
- `_haengend_baum(daten, wurzeln, b, variante)` — Hängende Layouts: die Kinder stehen untereinander neben einer senkrechten Linie unter dem Eltern (links, rechts oder abwechselnd beidseits).
- `_organigramm(daten, pts, b)`
- `_liste(daten, pts, b)`
- `_prozess(daten, pts, b)`
- `_zyklus(daten, pts, b)`
- `_pyramide(daten, pts, b)`
- `_eintraege(pts)` — Oberste Ebene als Eintrag: [(Nr., Überschrift, Textzeilen (Aufzählungspunkte und Unterpunkte), [Nr. der Unterpunkte])].
- `_merke_mehrere(nummern, r)`
- `_zeilen(p, r, zeilen, grund, kopf)` — Aufzählungszeilen linksbündig in ``r`` (Textfarbe nach dem Untergrund ``grund``); ``kopf`` steht vorweg, wenn gegeben.
- `_blockraster(daten, pts, b)`
- `_punktliste(daten, pts, b)`
- `_balkenliste(daten, pts, b)`
- `_beschreibungsliste(daten, pts, b)`
- `_spaltenrahmen(daten, pts, b)`
- `_merke_punktfeld(i, r, mit_kopf)` — Rechteck des Felds mit den Aufzählungspunkten des Knotens Nummer ``i`` merken (zum Anklicken und Schreiben). ``mit_kopf``: die Überschrift
- `_merke_bildfeld(i, r)` — Rechteck des Bildfelds des Knotens Nummer ``i`` für ``bild_rechtecke`` merken (zum Anklicken).
- `_knotenbild_zeichnen(p, i, r)` — Das Bild des Knotens Nummer ``i`` füllt sein Bildfeld ``r`` (mittig beschnitten, nie gespiegelt); ``False``, wenn der Knoten keines hat.
- `_bildliste(daten, pts, b)`
- `_perspektive(daten, pts, b)`
- `_konvergenz(daten, pts, b)`
- `_kartenprozess(daten, pts, b)`
- `_kreisbeziehung(daten, pts, b)`
- `_segmentzyklus(daten, pts, b)`

## `vcl/qt/rendering/textfelder`

### `vcl/qt/rendering/textfelder/__init__.py`

Tür des Pakets ``vcl.qt.rendering.textfelder``: alle öffentlichen Namen des Pakets. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `vcl/qt/rendering/textfelder/deckblatt.py`

- `zeichnen(p, name, r, mit_text)` — Gestaltung ``name`` auf das Blatt ``r`` (QPainter, QRectF): für die Galerie.
- `grafik_bild(name, breite_px, hoehe_px)`
- `einfuegen(ed, name, quer)` — Deckblatt ``name`` als ersten Abschnitt an den Anfang setzen (ersetzt ein vorhandenes).
- `_bild_text(img)`

### `vcl/qt/rendering/textfelder/felder.py`

Felder einfügen (Einfügen ▸ Schnellbausteine ▸ Felder …) wie in Kays Vorlage: Feldnamen, Feldfunktionen und Assistent.

- `vorgabe(name)`
- `_schalter(anweisung, zeichen)`
- `_ohne_schalter(anweisung)`
- `schreibweise(n, art)`
- `zahl_formatieren(wert, muster)` — Zahl nach einem Muster wie ``#.##0,00``, ``0 %`` (deutsche Schreibweise); ohne Muster so kurz wie möglich.
- `_seitenzahl(wort, k, art)` — NUMPAGES / SECTIONPAGES.
- `_zeitfeld(wort, roh, k)` — TIME / DATE / PRINTDATE.
- `ergebnis(anweisung, kontext)` — Feldanweisung über den Qt-freien Kern auswerten.
- `formel(text, kontext)` — Ausdruck rechnen; ValueError bei Fehlern. Bereiche (ABOVE …) kommen aus ``kontext["bereiche"]``, Textmarken aus
- `_fehler(n)`
- `_funktion(n, w)`
- `_zahl(text)`
- `tabellen_bereiche(ed)` — Zahlen über, unter, links und rechts der Zelle an der Schreibmarke (leer außerhalb von Tabellen).
- `kontext_sammeln(ed, autor, pfad)`
- `feld_einfuegen(ed, anweisung, text, versteckt)` — ``versteckt``: ausgeblendeter Text (TC-Einträge stehen wie in Textprogrammen unsichtbar im Text).

### `vcl/qt/rendering/textfelder/formel_einfuegen.py`

Formel einfuegen: aus ``vcl.qt.rendering.formen.einfuegen`` herausgelöst.

- `formel_teile(text)` — Einfache Schreibweise → [(Text, "normal"\|"hoch"\|"tief")]:  a^2  x_{12}  sqrt(x)  frac(a,b)  \alpha
- `formel_bild(text, pt, farbe)` — Die Formel als Bild (Vorschau im Fenster „Formel“ und in der Gleichungsgalerie): kursive Stücke, Hoch- und Tiefgestelltes verkleinert und versetzt; gezeichnet vom Kern.
- `formel_einfuegen(ed, text)` — Fügt die Formel als Text mit hoch- und tiefgestellten Teilen an der Schreibmarke ein.

### `vcl/qt/rendering/textfelder/formular.py`

- `einfuegen(ed, m, wert)` — Feld an der Schreibmarke (oder anstelle der Markierung) einfügen.
- `alle_zuruecksetzen(ed)` — Alle Felder auf ihren Anfangswert (Platzhalter, leeres Kästchen) zurücksetzen. → Zahl der zurückgesetzten Felder.
- `nur_formulardaten(kennung)` — „Nur Formulardaten drucken“ in der KOPIE hinter ``anschluss`` (Änderungs-Port). → Zahl der Felder.
- `wert_von(ed, v, e)`
- `_ersetzen(ed, v, e, m, text, leer)`
- `_ist_leer(ed, pos)`
- `_klick_kasten(ed, v, e, m, fenster)`
- `_klick_knopf(ed, v, e, m, fenster)` — Die Aktion der Schaltfläche: Felder zurücksetzen, Drucken oder als PDF exportieren.
- **class `_Eingabe`** — Wer fragt den Benutzer nach Datum oder Text eines Formularfeldes? Die Oberfläche setzt ``eingabe_anbieter`` beim Start auf ihr
  - `getDatum(eltern, titel, frage, datum)`
  - `getText(eltern, titel, frage, text, kennwort)`
  - `zeigeAuswahl(eltern, optionen, global_pos, gewaehlt)` — Liste der Möglichkeiten an ``global_pos``; ein Eintrag ruft ``gewaehlt(eintrag)``.
- `_klick_auswahl(ed, v, e, m, fenster)`
- `_klick_datum(ed, v, e, m, fenster)`
- `_klick_text(ed, v, e, m, fenster)`
- `klick(ed, pos, fenster)` — Klick in ein Feld: Kontrollkästchen wechselt, Auswahl zeigt die Liste, Text und Datum fragen nach dem Wert, die Schaltfläche löst

### `vcl/qt/rendering/textfelder/frei_objekt_text.py`

- `richtung_anwenden(img, richtung, zeilenbaender)` — Die Textrichtung am fertigen (waagerecht gesetzten) Bild: senkrecht_rl und dreh90 laufen von oben nach unten (Zeilen von rechts nach links),
- `effekte_auf_text(img, ef, text_hoehe, farbe)` — Leuchten und Spiegelung am fertig gezeichneten Text (durchsichtiges Bild in doppelter Auflösung).
- `wordart_zeichnen(d)` — Das WordArt-Objekt als Bild in doppelter Auflösung; Satz und Zeichnung kommen vom Kern (``core/rendering/wordartobjekt.py``), hier wird nur die Textrichtung am Bild angewendet.
- **class `_Satz`** — Das gesetzte Textfeld: Der Kern setzt den Text in einem eigenen kleinen Dokument in der Größe des Feldes (Innenabstand = Seitenrand); das Framework
  - `__init__(d, laeufe, b, h, farbe_ueber)`
  - `zeilen_seite1()`
  - `text_hoehe()` — Obere Kante des Innenraums bis zur Unterkante der letzten Zeile auf dem Feld.
  - `malen(p)`
- `_text_passt(d, laeufe, b, h)` — Wie viele Zeichen der Läufe im Feld ``b`` x ``h`` stehen (Anfang der ersten Zeile, die nicht mehr passt) — für verknüpfte Textfelder.
- `_text_malen(img, d, satz, b, h)` — Den gesetzten Text ins Bild malen; mit dem Effekt „Schatten“ darunter derselbe Text in der Schattenfarbe, leicht versetzt.
- `_zeilenbaender(satz, hoehe)` — (oben, Höhe) jeder Textzeile in Bildpunkten des Bildes; dazu der Rand darüber und darunter als eigene Bänder, damit nichts verloren geht.
- `textfeld_zeichnen(d, b, h)` — Nur der Text (durchsichtig); Füllung und Rand legt die Angabe des Bildes darum (so wirken Füllung und Kontur der Schnellleiste).

### `vcl/qt/rendering/textfelder/wasserzeichen.py`

- `bild_zu_text(img)`
- `bild_aus_text(text)`
- `zeichnen(p, w, r)` — Das Wasserzeichen ``w`` auf die Seite ``r`` (96-dpi-Bildpunkte) zeichnen: Lage, Größe und Deckkraft rechnet ``core/rendering/wasserzeichen.py``, gezeichnet wird über das Backend.

## `vcl/qt/rendering/wordart`

### `vcl/qt/rendering/wordart/__init__.py`

Tür des Pakets ``vcl.qt.rendering.wordart``: alle öffentlichen Namen des Pakets. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `vcl/qt/rendering/wordart/effekt_umwandlung.py`

Umwandlung zwischen den unveränderlichen Effektbeschreibungen des Frameworks und den Wörterbüchern, mit denen die Darstellung der Effekte arbeitet.

- `_wert_zu_dict(w)`
- `zu_dict(e)` — Eine neue, veränderbare Kopie des Effekts.
- `_wert_zu_daten(w)`
- `zu_daten(d)` — Die unveränderliche Beschreibung zu einem Effekt-Wörterbuch (``None`` bleibt ``None``).

### `vcl/qt/rendering/wordart/texteffekt.py`

Texteffekte, die Lunivo zeichnet: Füllung des Textes (Farbe, Transparenz) und Kontur (Farbe, Breite, Linienart).

- `strich_setzen(pen, art)` — Strichart (Muster oder Qt-Stil) in einen Stift schreiben.
- `aus_zeichen(z)` — Der Effekt eines Zeichenformats des Dokumentenmodells (Schlüssel ``effekt``: Wörterbuch oder JSON-Text) mit den Vorgaben von ``EFFEKT``.
- `zu_zeichen(w)` — Die Änderung des Zeichenformats, die den Effekt setzt (nur was von der Vorgabe abweicht; kein Effekt: ``effekt`` wird entfernt).
- `_fuellart_ableiten(w)` — Füllart und Kontur aus den gelesenen Effekten ableiten: ein Verlauf, ein Muster oder Bild als Füllung; eine Kontur mit Verlauf oder Form.
- `_kontur_aus_stift(p, w)` — Farbe, Breite (pt) und Strichart der Textkontur aus dem Stift des Zeichenformats.
- `als_text(w)` — Nur Transparenz und Kontur; ``""`` wenn weder noch.
- `aus_text(text, farbe)`

### `vcl/qt/rendering/wordart/textfx.py`

- `schatten_vorgaben()` — [(Abschnitt, Name, Schatten)].
- `reflektion_vorgaben()` — [(Name, Spiegelung)].
- `leuchten_vorgaben()` — [(Name, Leuchteffekt)].
- `wordart_vorgaben()` — [(Name, vollständiger Effekt)].
- `hat_effekt(fx)`
- `als_text(fx)`
- `aus_text(text)`
- `_farbe(hexwert, transparenz)`
- `_verlauf(rect, v)`
- `fuell_pinsel_von(d, rect)` — Der Pinsel zu ``fuell_pinsel`` (Muster, Textur, Bild); ``rect``: Fläche, über die ein Bild gestreckt wird.
- `_weich(p, pfad, farbe, radius)` — Pfad mit weichem Rand: gefüllt, dazu Striche in wachsender Breite und sinkender Deckkraft.
- `_richtung(winkel)`
- `_helligkeit(c, f)`
- `_normale(a, q, b)` — Die Einheitsnormale am Eckpunkt ``q`` zwischen Vorgänger ``a`` und Nachfolger ``b`` (fehlende Nachbarn zählen nicht).
- `_linienzug_versetzt(pts, zu, abstand)` — Die Eckpunkte eines Linienzugs entlang ihrer Normalen um ``abstand`` verschoben (``zu``: geschlossen).
- `_versetzt(pfad, abstand)` — Der Pfad seitlich um ``abstand`` verschoben (Eckpunkte entlang ihrer Normalen, mit begrenzter Spitze); für Linien und geschlossene Formen.
- `_kontur_pfade(pfad, breite, form, art)` — Die Flächen einer Konturlinie: einfach ein Strich, doppelt zwei Streifen mit Lücke, dick–dünn/dünn–dick zwei ungleiche, dreifach drei Streifen.
- `_basisname(basis_farbe)`
- `_fx_reflektion(p, pfad, aussen, r, grundlinie, schrift_px, basis_farbe)` — Spiegelung unter der Grundlinie, nur außerhalb der Buchstaben.
- `_tiefe_farbe(basis, f, licht)`
- `_fx_3d(p, pfad, aussen, d3)` — 3D-Format: Tiefenschichten hinter dem Text, optional mit Kontur.
- `_fx_schatten_aussen(p, pfad, aussen, s, rect, grundlinie)` — Schatten hinter dem Text (``aussen`` oder ``persp``).
- `_fx_leuchten(p, pfad, aussen, g)`
- `_fx_fuellung(p, pfad, fx, rect)` — Verlauf- und Pinselfüllung (Muster, Textur, Bild) über den Buchstaben.
- `_fx_schatten_innen(p, pfad, s, rect)`
- `_fx_kontur(p, pfad, fx, rect, kontur)` — Konturlinie (einfach/mehrfach, Farbe oder Verlauf), wenn sie Lunivo zeichnet.
- `fx_zeichnen(p, pfad, fx, grundlinie, schrift_px, basis_farbe, kontur)` — Die Effekte zu einem Textstück zeichnen. ``pfad``: Umrisse in Zeichenkoordinaten, ``grundlinie``: y der Schriftlinie, ``schrift_px``: Schriftgröße.
- `_fx_hinter(p, pfad, aussen, fx, rect, grundlinie, schrift_px, basis_farbe)` — Die Effekte hinter dem Text: Spiegelung, 3D-Tiefe, Schatten außen, Leuchten.
- `_fx_ueber(p, pfad, fx, rect, kontur)` — Die Effekte über dem Text: Füllung, Schatten innen, Kontur.
- `vorschau_zeichnen(p, rect, text, font, fx, farbe, kontur)` — Text mit Effekt zentriert in ein Rechteck zeichnen (Kacheln und Vorschau der Fenster); der Text selbst wird hier mitgezeichnet.

### `vcl/qt/rendering/wordart/textfx_vorgaben.py`

- `voreinstellung_icon(fx, groesse, text, farbe, kontur)` — Kachelbild einer Voreinstellung: ein „A“ mit dem Effekt auf weißem Grund (``kontur``: (Farbe, Breite, Form) wie bei ``vorschau_zeichnen``).
- `text_kachel_icon(fx, groesse)` — Kachelbild der Effektmenüs im Text (Schatten, Spiegelung, Leuchten): ein hellblaues „A“ mit blauem Rand, plastisch, wie in der Vorlage.
- `form_kachel_icon(fx, groesse)` — Kachelbild des Schattenmenüs eines Objekts: ein abgerundetes Rechteck mit weichem Verlauf (hellblau, blauer Rand) und dem Effekt auf weißem Grund.
- `wordart_icon(w, groesse)` — Kachelbild einer WordArt-Formatvorlage.

### `vcl/qt/rendering/wordart/textfx_zeichen.py`

- `_rgba(farbe)`
- `_unterstrich(p, strecken, art, grundlinie, groesse, farbe)` — Unterstreichungen (doppelt, dick, lang gestrichelt, Wellen in zwei Stärken, nur Wörter) vom Kern gezeichnet.
- `unter_zeichnen(p, x0, y, x1, art, farbe, groesse)` — Eine Unterstreichungsart als Linie von ``x0`` bis ``x1`` in Höhe ``y`` (für Auswahllisten wie das Menü am Knopf „Unterstrichen“).
- `unter_symbol(art, groesse, farbe)` — Bildchen einer Unterstreichungsart für Auswahllisten (dieselbe Zeichnung wie im Text).
- `_doppelt_durch(p, rect, grundlinie, groesse, farbe)` — Die zweite Durchstreichlinie (die erste zeichnet der Textsatz): zwei Linien in Höhe der Kleinbuchstaben.
- `_betonung(p, glyphen, art, grundlinie, groesse, farbe)` — Betonungszeichen: ein Punkt, Kreis oder Komma über (oder ein Punkt unter) jedem Buchstaben.
- `_umschlossen(p, kasten, wie, farbe, groesse)` — Die Form um die Zeichen: „reduzieren“ legt sie eng an, „erweitern“ lässt dem Symbol Raum.
- `_ruby(p, x0, x1, grundlinie, groesse, ruby, farbe)` — Der Leittext über dem Basistext, in kleinerer Schrift, nach der gewählten Ausrichtung.

### `vcl/qt/rendering/wordart/wordart_einfuegen.py`

Wordart einfuegen: aus ``vcl.qt.rendering.formen.einfuegen`` herausgelöst.

- `wordart_vorlage_bild(text, nr, schrift, pt)` — WordArt nach einem der 15 Stile der Galerie: Füllverlauf, Kontur und Schatten (gezeichnet über ``core/rendering/wordart.py``).
- `wordart_bild(text, stil, schrift, pt, farbe, vorlage)` — WordArt in einem der älteren Stile (Verlauf, Schatten, Umriss, Regenbogen, Welle) oder nach einer Vorlage der Galerie; gezeichnet vom Kern.

## `vcl/qt/schrift`

### `vcl/qt/schrift/__init__.py`

Paket.


### `vcl/qt/schrift/schreibweise.py`

Groß-/Kleinschreibung und Sortierreihenfolge als reine Textfunktionen (ohne Oberfläche, einzeln testbar).

- `umwandeln(text, art)`
- `_zahl(t)` — Die erste Zahl im Text (Komma oder Punkt als Dezimalzeichen); ohne Zahl ganz vorn.
- `_datum(t)`
- `sortiert(texte, *, absteigend, typ, gross_klein)` — Die Texte in der gewünschten Reihenfolge. ``typ``: ``text``, ``zahl`` (erste Zahl im Text) oder ``datum`` (TT.MM.JJJJ).
- `felder(text, trenner)` — Die Felder eines Absatzes (getrennt durch Tab, Komma oder ein anderes Zeichen).
- `feldzahl(texte, trenner)`
- `reihenfolge(texte, schluessel, *, trenner, gross_klein, sprache, kopfzeile)` — Neue Reihenfolge der Absätze (Indizes). ``schluessel``: bis zu drei (Feld oder None für den ganzen Absatz, Typ, absteigend) — der erste

## `vcl/qt/widgets/bausteine`

### `vcl/qt/widgets/bausteine/__init__.py`

Wiederverwendbare Bausteine der Lunivo-Oberfläche, nach Zuständigkeit in Unterpaketen:


## `vcl/qt/widgets/bausteine/abstaende`

### `vcl/qt/widgets/bausteine/abstaende/__init__.py`

Abstände, Maße und Raster der Oberfläche.

- `__getattr__(name)`
- `__dir__()`

### `vcl/qt/widgets/bausteine/abstaende/mass.py`

Zentrale Maße der gemeinsamen Bausteine und Fenster — benannte Konstanten nach Rolle, damit gleiche Werte nur einmal stehen.


### `vcl/qt/widgets/bausteine/abstaende/plan_raster.py`

Plan raster: aus ``vcl.qt.widgets.bausteine.abstaende.raster`` herausgelöst.

- **class `PlanRaster`**(RasterLayout) — ``QGridLayout``, dessen Zellen der Breite folgen. Unterklassen liefern ``_anordnung(breite)``; ``setGeometry`` legt die Elemente in die Zellen
  - `__init__(eltern)`
  - `_anordnung(breite)`
  - `_vergessen(it)` — Unterklassen streichen ein entnommenes Element aus ihrer eigenen Beschreibung.
  - `_innen(i)` — Index im Gitter für den Elementindex ``i`` (die Restzeile wird übersprungen); -1, wenn es ihn nicht gibt.
  - `count()`
  - `itemAt(i)`
  - `takeAt(i)`
  - `elemente()`
  - `addItem(it, *gitter)` — Ein Element kommt sofort ins Gitter (vorläufige Zelle); seine Zelle bei der tatsächlichen Breite bekommt es beim nächsten Legen.
  - `_neu_aufnehmen(it)` — Unterklassen merken sich das neue Element (Spanne, Einheit …).
  - `element_widget(w)` — ``w`` aufnehmen, ohne ``_neu_aufnehmen`` (für Unterklassen mit eigener Beschreibung).
  - `element_layout(l)`
  - `_schluessel(it)`
  - `_uebernehmen(a)`
  - `_innen_rest()`
  - `setGeometry(r)`
  - `hasHeightForWidth()`
  - `heightForWidth(breite)`
  - `minimumHeightForWidth(breite)`
  - `maximumSize()`
  - `expandingDirections()`

### `vcl/qt/widgets/bausteine/abstaende/raster.py`

- **class `RasterSpalte`**(RasterLinie) — Elemente untereinander.
  - `__init__(eltern)`
- **class `RasterZeile`**(RasterLinie) — Elemente nebeneinander.
  - `__init__(eltern)`
- `kanten_anordnung(plaetze, breite, hoehe)` — Gitter aus Rechtecken (Element, x, y, b, h): jede Kante eines Elements wird eine Gitterlinie, jedes Element belegt die Zellen zwischen

### `vcl/qt/widgets/bausteine/abstaende/raster_hilfen.py`

Raster hilfen: aus ``vcl.qt.widgets.bausteine.abstaende.raster`` herausgelöst.

- **class `RasterLayout`**(QGridLayout) — Gemeinsame Basis aller Layouts der Oberfläche (für ``isinstance``-Prüfungen und gemeinsame Hilfen).
  - `leeren()` — Alle Elemente aus den Zellen nehmen (nicht löschen) → [(Element, Zeile, Spalte, Zeilen, Spalten)] in der bisherigen Reihenfolge.
  - `zelle_setzen(it, r, c, rs, cs, ausrichtung)` — Ein (genommenes) Element in eine Zelle legen; ein verschachteltes Layout bekommt dabei wieder dieses Layout als Eltern.
  - `_rastermass(spalten, zeilen, sdehn, zdehn)` — Spaltenbreiten, Zeilenhöhen und Dehnungen übernehmen; nur, was sich ändert (jedes Setzen löst sonst einen neuen Layoutlauf aus).
- **class `Anordnung`** — Was ein ``PlanRaster`` bei einer Breite ins Gitter legt. ``zellen``: (Element, Zeile, Spalte, Zeilen, Spalten, Ausrichtung oder None).

### `vcl/qt/widgets/bausteine/abstaende/raster_linie.py`

Raster linie: aus ``vcl.qt.widgets.bausteine.abstaende.raster`` herausgelöst.

- `_ausrichtung(a)` — Ausrichtung als ``Qt.AlignmentFlag`` (auch aus ``0`` oder einer Zahl).
- **class `RasterLinie`**(RasterLayout) — Elemente der Reihe nach in einer Gitterspalte (``senkrecht``) oder Gitterzeile. Reihenfolge = Zellenfolge; Dehnung je Element = Dehnung
  - `__init__(senkrecht, eltern)`
  - `senkrecht()`
  - `_lage(k)`
  - `_stelle(i)`
  - `_naechste()`
  - `_dehnung_setzen(k, d)`
  - `_dehnung_lesen(k)`
  - `_dehnungen_abgleichen()` — Wie bei einer Reihe von Elementen: ein ausgeblendetes oder entferntes Element gibt seinen Anteil am freien Platz ab. Eine Gitterzeile
  - `setGeometry(r)`
  - `_platz(i)` — Index für ein Einfügen; ``None`` = hinten anhängen ohne Umordnen.
  - `_neu_ordnen(i)` — Das zuletzt angehängte Element an die Stelle ``i`` rücken und alle Zellen der Reihe nach neu belegen.
  - `_belegen(items, dehn)`
  - `_anhaengen(setzen, i, dehnung)`
  - `addWidget(w, dehnung, ausrichtung, **kw)`
  - `insertWidget(i, w, dehnung, ausrichtung, **kw)`
  - `addLayout(l, dehnung, **kw)`
  - `insertLayout(i, l, dehnung, **kw)`
  - `addItem(it, *gitter)`
  - `insertItem(i, it)`
  - `addSpacerItem(s)`
  - `insertSpacerItem(i, s)`
  - `_abstandhalter(groesse, dehnbar)`
  - `addStretch(dehnung)`
  - `insertStretch(i, dehnung)`
  - `addSpacing(groesse)`
  - `insertSpacing(i, groesse)`
  - `addStrut(groesse)` — Mindestmaß quer zur Richtung (wie bei ``QBoxLayout``).
  - `setStretch(i, dehnung)`
  - `stretch(i)`
  - `setStretchFactor(ziel, dehnung)`
  - `spacing()`
  - `direction()`
  - `senkrecht_stellen()` — Die Elemente untereinander statt nebeneinander (gleiche Reihenfolge, gleiche Dehnungen).
  - `waagerecht_stellen()`
  - `setDirection(richtung)`

## `vcl/qt/widgets/bausteine/drag_drop`

### `vcl/qt/widgets/bausteine/drag_drop/__init__.py`

Paket.


### `vcl/qt/widgets/bausteine/drag_drop/zwischenablage.py`

Zwischenablage: Text in die Zwischenablage legen — die eine Stelle dafür im Baukasten (Chat-Blasen u. a.).

- `in_zwischenablage(text)`

## `vcl/qt/widgets/bausteine/farben`

### `vcl/qt/widgets/bausteine/farben/__init__.py`

Farben der Oberfläche.

- `__getattr__(name)`
- `__dir__()`

### `vcl/qt/widgets/bausteine/farben/darstellung.py`

Darstellung — wie eine Seite ihre Widgets für das Designsystem kennzeichnet, ohne selbst zu gestalten.

- `eigenschaft(widget, **werte)`
- `rolle(widget, name, **werte)`
- `farbflaeche(widget, hintergrund, schrift)` — Hintergrund und Schrift aus Benutzerdaten (Ausnahme, siehe oben).
- `papierfeld(feld)` — Textfeld, das auf dem weißen Blatt liegt (Kopf- und Fußzeile bearbeiten): Papier, schwarze Schrift, kein Rahmen – unabhängig vom Thema,
- `papierleiste(leiste)` — Leiste mit Knöpfen, die auf dem weißen Blatt liegt (Seitenzahl-Knöpfe der Kopf- und Fußzeile): helle Knöpfe mit dunkler Schrift, unabhängig vom Thema.
- `papierpanel(menue, inhalt, hauptknopf)` — Aufklappfeld, das zu den Knöpfen auf dem weißen Blatt gehört (Seitenzahl einfügen): weißer Grund, dunkle Schrift, helle Kacheln, die gewählte
- `grundschrift(wurzel)` — Kennzeichnet die Wurzel einer Dashboard-Seite (Eigenschaft ``dashboard``): alle Bedienelemente darunter erhalten die Grundschrift
- `zahlfeld_ohne_pfeilknoepfe(feld)` — Zahlfeld mit schmalem Innenrand und ohne gezeichnete Auf-/Ab-Knöpfe (Stil der Höhenfelder im Band) — der eine Ort dieses Stils.
- `schriftfarbe(widget, farbe)` — Schriftfarbe, die erst zur Laufzeit feststeht (Name aus Daten, z. B. der Titel einer Panel-Beschreibung) — zweite zugelassene Ausnahme neben ``farbflaeche``.
- `farbknopf(knopf, farbe)` — Knopf, der eine vom Menschen gewählte Farbe zeigt (Farbfeld der Eigenen Farben) — Rand und Rundung aus ``mass``.
- `stufe_mit_farbe(label, farbe)` — Runde Stufe (Initialen eines Autors) auf einer Farbe aus Daten, weiße fette Schrift.
- `knoten_eingabe(feld)` — Eingabefeld über einem SmartArt-Knoten: Papiergrund, Symbolschrift, Rand in der Auswahlfarbe.
- `knoten_zeilen_eingabe(feld)` — Mehrzeiliges Eingabefeld über den Aufzählungspunkten eines SmartArt-Knotens: wie ``knoten_eingabe``.
- `objekttext_eingabe(feld, grund, farbe)` — Schreibfeld direkt im Objekt (WordArt, Textfeld): Grund und Schrift aus dem Objekt, ohne Rand, Auswahl in der Objekttext-Farbe.

### `vcl/qt/widgets/bausteine/farben/dashboard_regeln.py`

Dashboard-Regeln — die EINE Quelle für das Aussehen der Dashboard-Seiten (Datei-Ansicht, Optionen, Speichern-Fenster).

- `_unter_wurzel(text)` — Rollenregeln gelten nur unter einer Dashboard-Wurzel und sind dort spezifischer als die Grundschrift.
- `dashboard_regeln(f)` — QSS-Text der Dashboard-Seiten; ``f`` sind die Themenfarben aus ``thema.py``.

### `vcl/qt/widgets/bausteine/farben/farben.py`

Farbdaten für jede Palette im Programm: Themenfarben mit Abstufungen, Standardfarben, zuletzt benutzte.

- `mische(a, b, anteil)` — Mischt Farbe a zum Anteil (0…1) mit Farbe b.
- `abstufungen(farbe)` — Fünf Abstufungen einer Themenfarbe, von hell nach dunkel (Weiß geht nur nach Grau, Schwarz nur nach Grau).
- `thema_raster()` — Zeilen der Themenfarben: erst die Grundfarben, darunter die fünf Abstufungen.
- `zuletzt_laden()`
- `zuletzt_merken(farbe)`

### `vcl/qt/widgets/bausteine/farben/grundfarben.py`

Die Grundfarben der Oberfläche (``Farbe.AKZENT`` statt ``"#2f6fb5"``): eine eigene Farbtafel der Oberfläche mit den Werten aus ``writer``.

- **class `Farbe`** — Grundfarben der Oberfläche; die Namen sind dieselben wie im Kern, die Werte eine Kopie.

### `vcl/qt/widgets/bausteine/farben/karte.py`

Karte/Zeile: die eine Quelle für abgesetzte Flächen in den Seitenleisten (Kommentar, Fund, Funktionszeile, KI-Blase).

- `als_karte(widget, art)` — Kennzeichnet das Widget als Karte der Art ``art``: zeile (anklickbar, durchsichtig), karte (Fund), kompakt (Kommentar), ki/markiert (Blase mit Streifen links),
- `karte_regeln(fokus, ki, grau, fehler)` — QSS-Text aller Kartenarten; Farben ``fokus`` (Fokusrahmen, KI-Streifen), ``ki`` (Streifen KI-Blase), ``grau`` (Streifen sonst), ``fehler`` (Fehlerkarte) kommen vom Thema.

### `vcl/qt/widgets/bausteine/farben/oberflaeche_regeln.py`

Oberflächen-Regeln — die EINE Quelle für das Aussehen aller Rollen außerhalb des Dashboards (Ribbon, Seitenleisten, Dialoge, Formulare).

- `oberflaeche_regeln(f, fehler)` — QSS-Text der Rollen; ``f`` sind die Themenfarben aus ``thema.py``, ``fehler`` die Fehlerfarbe des Themas.

## `vcl/qt/widgets/bausteine/farben/thema`

### `vcl/qt/widgets/bausteine/farben/thema/__init__.py`

Thema und Stil der Oberfläche.

- `__getattr__(name)`
- `__dir__()`

### `vcl/qt/widgets/bausteine/farben/thema/thema.py`

Hell/Dunkel über Qt-Paletten (Stil „Fusion“) — keine Stylesheets für das Grundlayout.

- `kopf_symbolfarbe()` — Symbolfarbe für den grünen Kopfbereich im Thema Mint (dunkel auf Hellgrün); sonst ``None`` = Farbe der Palette.
- **class `_RundFilter`**(QObject) — Rundet die Ecken eines Widgets (Maske), solange er installiert ist; Radius aus ``MINT_FARBEN``.
  - `eventFilter(obj, ev)`
  - `runden(w)`
- `karten_rand()` — Breite des Kartenrands der Seitenleisten-Panels im aktuellen Thema (Mint: ``luft``, sonst 0).
- `karten_luft(seite)` — So viel breiter als sein Inhalt ist ein Seitenleisten-Panel im aktuellen Thema: Mint der Kartenrand auf beiden Seiten, in Hell/Dunkel die Luft
- `kopf_grund()` — Die Farbe der Kopfzeile des Bandes im aktuellen Thema (Mint: der grüne Kopf, sonst die Fensterfläche) – für Teile, die sich selbst darauf zeichnen.
- `karte_einrichten(widget, layout, breite, seite)` — Seitenleisten-Karte: gemeinsame Eigenschaft für das Stylesheet und der Innenrand = Breite des Kartenrands, sonst überdeckt der Rand die
- `_karten_rand_setzen(widget)`
- `mint_abstaende(fenster)` — Thema-Hook für das Hauptfenster: im Thema Mint Außenränder um Arbeitsbereich und Band, Band als Karte, Dokumentfläche mit runden Ecken;
- `apply_theme(app, mode)`
- `_ist_dunkel(app)`
- `kennfarbe(dunkel)` — Akzentfarbe und helle Akzentfläche der laufenden Anwendung für das helle oder dunkle Thema.
- `_pfeile(farbe)` — Dropdown-Pfeile aus dem zentralen Lucide-Katalog für Qt-Stylesheets.
- `_kreuz(farbe)`
- `_stil(app)`
- `_setze(app, mode)`
- `_mint_palette()`
- `_helle_palette()` — Feste helle Grundpalette (wie Fusion hell), unabhängig von der Palette des Plattformdesigns.
- `_hell_feinschliff(app)` — Helle Palette: Fläche um das Blatt; mit „Weichem Kontrast“ warme Töne.
- `Qt_white()`

## `vcl/qt/widgets/bausteine/interaktion/feld`

### `vcl/qt/widgets/bausteine/interaktion/feld/__init__.py`

Eingabefeld als Baustein aus Form, Inhalt und Verhalten.


### `vcl/qt/widgets/bausteine/interaktion/feld/feld.py`

Zeilenfeld als Baustein aus Form, Inhalt und Verhalten.

- `zeilenfeld(form, text, *, platzhalter, name, nur_lesen, bei_aenderung, bei_eingabe, passwort, aktiv, eltern)`

### `vcl/qt/widgets/bausteine/interaktion/feld/form.py`

Form des Eingabefeldes: Mindesthöhe und Breite je Rolle – die eine Stelle dafür.

- `formen(feld, form)`

### `vcl/qt/widgets/bausteine/interaktion/feld/inhalt.py`

Inhalt des Eingabefeldes: Text, Platzhalter und Name für Bedienungshilfen.

- `beschriften(feld, text, platzhalter, name)`

### `vcl/qt/widgets/bausteine/interaktion/feld/verhalten.py`

Verhalten des Eingabefeldes: nur lesen, Rückruf bei Änderung und bei Eingabetaste.

- `verbinden(feld, nur_lesen, bei_aenderung, bei_eingabe, passwort, aktiv)`

## `vcl/qt/widgets/bausteine/interaktion/felder`

### `vcl/qt/widgets/bausteine/interaktion/felder/__init__.py`

Wiederverwendbare Bedienelemente.


### `vcl/qt/widgets/bausteine/interaktion/felder/angepasste_reiter.py`

Angepasste reiter: aus ``vcl.qt.widgets.bausteine.interaktion.felder.formular_gitter`` herausgelöst.

- **class `AngepassteReiter`**(QTabWidget) — Reiter, deren Höhe dem gewählten Reiter folgt (ein ``QTabWidget`` richtet sich sonst nach dem höchsten und lässt kürzeren Reitern leeren Platz).
  - `__init__(parent)`
  - `_aktuelle_seite(_i)` — Nur die gewählte Seite bestimmt die Höhe: die anderen zählen für das Layout nicht mit (sonst bleibt unter kürzeren Reitern leerer Platz).
  - `tabInserted(index)`
  - `_mass(minimum)`
  - `hasHeightForWidth()`
  - `heightForWidth(breite)` — Die Höhe der gewählten Seite bei dieser Breite (Seiten aus ``FormularGitter`` brechen um): so bleibt unter kürzeren Reitern kein leerer Platz.
  - `sizeHint()`
  - `minimumSizeHint()`

### `vcl/qt/widgets/bausteine/interaktion/felder/assistenten_liste.py`

Die Liste der Assistenten (Schnelle KI-Aktionen und fortlaufende Assistenten) mit Hauptschalter — EIN Baustein für KI-Einstellungen und Optionen.

- **class `AssistentenListe`**(QWidget)
  - `__init__(fenster, parent)`
  - `_haupt_geklickt(an)`
  - `neu_lesen()`

### `vcl/qt/widgets/bausteine/interaktion/felder/auswahl_bereich.py`

Der Bereich „Auswahl“ (Start ▸ Auswählen ▸ Auswahlbereich) als Baustein: alle Bilder, Formen, Diagramme und Tabellen des Dokuments in einer

- `objekte(ed)` — [(Beschriftung, Ziel)] aller Objekte in Dokumentreihenfolge; Ziel ``("text", von, bis)``, ``("frei", Id)`` oder ``("tabelle", von, bis)``.
- **class `AuswahlBereich`**(PanelFaehig, QDialog)
  - `__init__(parent, ed)`
  - `fuellen()`
  - `_markieren(it)`

### `vcl/qt/widgets/bausteine/interaktion/felder/auswahl_liste.py`

Auswahlliste mit Rahmen und hohen Zeilen — der eine Baustein für „Eintrag aus einer Liste wählen“ (Sprachen, Stimmen).

- **class `AuswahlListe`**(QListWidget)
  - `__init__(eintraege, mindesthoehe)`
  - `currentData()`
  - `currentText()`
  - `findData(daten)`
  - `setCurrentIndex(i)`
  - `setCurrentText(text)`

### `vcl/qt/widgets/bausteine/interaktion/felder/farben_dialog.py`

Farben dialog: aus ``vcl.qt.widgets.bausteine.interaktion.felder.farbwaehler`` herausgelöst.

- **class `FarbenDialog`**(PanelFaehig, QDialog) — Das Fenster „Farben“ (öffnet sich in der Seitenleiste). ``farbe()`` gibt nach OK die gewählte Farbe zurück.
  - `__init__(parent, start, titel)`
  - `_transparenz_zeile()` — „Transparenz“: Schieber und Zahlenfeld in Prozent (100 % = deckend) — beide halten dieselbe Zahl.
  - `_deckkraft_zeigen()`
  - `passe_an(breite, hoehe)` — Das Standard-Raster so groß machen, wie die Seitenleiste Platz hat (Breite für 17 Spalten, Höhe für 18 Zeilen samt Reitern und Probe).
  - `farbe()` — Die gewählte Farbe samt Transparenz (Alpha); ohne Änderung am Schieber ist sie deckend.
  - `deckkraft()`

### `vcl/qt/widgets/bausteine/interaktion/felder/farbwaehler_hilfen.py`

Farbwaehler hilfen: aus ``vcl.qt.widgets.bausteine.interaktion.felder.farbwaehler`` herausgelöst.

- **class `Modell`**(QObject) — Die gewählte Farbe, als Farbton/Sättigung/Wert gehalten (der Farbton geht bei Grau nicht verloren).
  - `__init__(start)`
  - `farbe()`
  - `setze(c, melden)`
  - `setze_deckkraft(prozent)`
  - `setze_hsv(h, s, v)`
- **class `_Leiste`**(QWidget) — Helligkeit (Wert): oben hell, unten dunkel, mit Pfeil am rechten Rand.
  - `__init__(modell)`
  - `paintEvent(_e)`
  - `_setze(pos)`
  - `mousePressEvent(e)`
  - `mouseMoveEvent(e)`
- **class `_Proben`**(QWidget) — Eine Fläche, oben „Neu“, unten „Aktuell“.
  - `__init__(modell, aktuell)`
  - `paintEvent(_e)`
- **class `_FlaechePaar`**(QWidget) — Farbfläche und Helligkeitsleiste als ein Bedienelement; die Größe folgt den beiden (``ordne`` nach jeder Änderung).
  - `__init__(flaeche, leiste)`
  - `ordne()`
- **class `_ProbeBlock`**(QWidget) — Die Probe mit „Neu“ oben und „Aktuell“ unten daneben.
  - `__init__(probe)`

### `vcl/qt/widgets/bausteine/interaktion/felder/flache_reiter_leiste.py`

- `_gross(text)`
- `_mische(a, b, anteil)` — Farbe a zum Anteil (0…1) mit b gemischt.
- **class `ReiterDropdown`** — Die Leiste als ein Dropdown (statt vieler Reiter nebeneinander): Taste mit dem Namen des aktuellen Reiters, Liste aller sichtbaren Reiter mit Haken am aktuellen;
  - `_wahl_einrichten()`
  - `_wahl_zeigen(an)` — Dropdown ein/aus; Name und Lage nachziehen.
  - `_wahl_fuellen()`
- **class `FlacheReiterLeiste`**(ReiterDropdown, QTabBar)
  - `__init__(art, parent)`
  - `_sichtbar()`
  - `_knopf_breite(i)`
  - `_schrift(groesse)`
  - `_breiten()` — Breite je sichtbarem Reiter: Unterreiter gleich breit, Hauptreiter nach Länge der Beschriftung (der Pfeilknopf zählt mit).
  - `_soll()` — Natürliche Breite jedes sichtbaren Hauptreiters (Beschriftung gemessen, Pfeilknopf zählt mit).
  - `_als_dropdown()` — Passen die Hauptreiter in ihrer natürlichen Breite nicht nebeneinander? Dann zeigt das Dropdown die Wahl (Reiter mit Knopf bleiben Reiter: ihr Pfeil hätte im Dropdown keinen Platz).
  - `_neu_anordnen()` — Größe, aktiver Reiter, Texte oder Reiterzahl haben sich geändert: Dropdown oder Reiterleiste zeigen und neu auslegen.
  - `_text_flaeche(i, breite)`
  - `_groesse(breiten)` — Die Schriftgröße: so groß wie möglich, aber so, dass das längste Wort jedes Reiters ganz hineinpasst (nie „…“).
  - `_text_hoehe(fm, i, breite)`
  - `_hoehe(breiten, gr)`
  - `tabSizeHint(index)`
  - `minimumTabSizeHint(index)`
  - `sizeHint()`
  - `minimumSizeHint()`
  - `resizeEvent(e)`
  - `tabLayoutChange()`
  - `_pfeil_rect(i, gr)` — Die Fläche des Pfeils hinter dem Text des Reiters ``i`` (leer ohne Knopf).
  - `changeEvent(e)`
  - `mousePressEvent(e)`
  - `paintEvent(_e)`
- `abstand_unter_reiter(lay, leiste)` — Eine freistehende Reiterleiste (ohne ``QTabWidget``) bekommt denselben Abstand zu ihrem Inhalt wie jeder Reiter (``ABSTAND_UNTER_REITER``).
- `flach_machen(reiter, art)` — Setzt eine ``FlacheReiterLeiste`` in das ``QTabWidget`` (``setTabBar`` gilt nur vor dem ersten Reiter, darum werden die Seiten neu eingesetzt).
- `alle_flach(wurzel, art)` — Alle Reiter unter ``wurzel`` (``QTabWidget``) bekommen dieselbe flache Leiste: EIN Aussehen für alle Reiter in den Seitenleisten-Fenstern.

### `vcl/qt/widgets/bausteine/interaktion/felder/flache_reiter_leiste_hilfen.py`

Flache reiter leiste hilfen: aus ``vcl.qt.widgets.bausteine.interaktion.felder.flache_reiter_leiste`` herausgelöst.

- **class `ReiterUeberlauf`** — Basis der Reiterleisten mit Knopf „•••“ (Band, Dokumente, Register: ``UeberlaufLeiste``) und Menü der Reiter, die nicht mehr in die Leiste passen.
  - `_mehr_einrichten()`
  - `_mehr_menue()`

### `vcl/qt/widgets/bausteine/interaktion/felder/flaeche.py`

Flaeche: aus ``vcl.qt.widgets.bausteine.interaktion.felder.farbwaehler`` herausgelöst.

- **class `_Flaeche`**(QWidget) — Farbton quer, Sättigung von oben (voll) nach unten (grau).
  - `__init__(modell)`
  - `setGroesse(b, h)` — Größe ändern und das Farbbild neu rechnen.
  - `paintEvent(_e)`
  - `_setze(pos)`
  - `mousePressEvent(e)`
  - `mouseMoveEvent(e)`

### `vcl/qt/widgets/bausteine/interaktion/felder/fluss_layout.py`

Fluss layout: aus ``vcl.qt.widgets.bausteine.interaktion.felder.formular_gitter`` herausgelöst.

- **class `FlussLayout`**(PlanRaster) — Elemente in gleich breiten Gitterspalten, die umbrechen: so viele Spalten, wie in die Breite passen, der Rest in den nächsten
  - `__init__(abstand, zentriert)`
  - `_neu_aufnehmen(it)`
  - `_einheiten()` — Beschriftung + nächstes Feld sind eine Einheit, alles andere steht für sich (ausgeblendete Elemente zählen nicht).
  - `_masse(einheiten)` — → (Breite der Beschriftungsspalte, Breite der Feldspalte, Breite einer Einheit).
  - `spalten(breite)`
  - `_anordnung(breite)`
  - `setGeometry(r)` — ``zentriert``: das ganze Gitter (nicht jedes Element) steht mittig in der verfügbaren Breite.
  - `sizeHint()`
  - `minimumSize()`

### `vcl/qt/widgets/bausteine/interaktion/felder/formular_gitter.py`

- `tabellen_gitter(eltern, *, rand, abstand, waagerecht, senkrecht, oben_links)` — DIE eine Stelle im Projekt, an der ein ``QGridLayout`` erzeugt wird. Für Zellen, deren Spalten feste Aufgaben haben (Kachelraster, Zwei-Listen-Gerüst,
- **class `UmbruchSchalter`**(QCheckBox) — Ankreuzfeld, dessen Text bei Platzmangel umbricht (``QCheckBox`` selbst kann das nicht).
  - `__init__(text, parent)`
  - `natuerliche_breite()` — Breite des Ankreuzfelds in einer Zeile, ohne Umbruch (damit kurz/lang richtig entschieden wird; ``sizeHint`` ist wegen des Umbruchs klein).
  - `_indikator()`
  - `hasHeightForWidth()`
  - `heightForWidth(breite)`
  - `sizeHint()`
  - `minimumSizeHint()`
  - `paintEvent(ev)`
- `abschnittstitel(text)` — Die Überschrift eines Abschnitts: klein, gedämpft, Großbuchstaben — überall gleich (Gruppen, Spalten, Bereiche in Fenstern).
- `reiter_knopf_stil(knopf)` — Der Reiterknopf (``QToolButton``, ``checkable``) mit Unterstrich in der Hervorhebungsfarbe — für selbst gebaute Reiterleisten.
- `abschnittsband(text)` — Eine Überschrift als graues Band über einer Gruppe von Kacheln (Menüs mit mehreren Gruppen); Schriftgröße der Oberfläche.
- `mittig(widget)` — Ein Element fester Größe (Vorschau, Farbraster …) in der Mitte der Breite.
- **class `_Einheit`** — Ein Paar (Beschriftung + Feld) oder ein breites Element.
  - `__init__(beschriftung, feld, reihe, gewichte)`
- `_hoehe_bei(item, breite)`
- `ist_dropdown(w)` — Ein Dropdown (Auswahlfeld, Schriftauswahl, Dropdown-Taste, Kopf-Dropdown, Strichart, Farbfeld; Knöpfe tragen die Eigenschaft ``dropdownFeld``):
- `einzeilig(item)`
- `felder_angleichen(wurzel)` — Alle einzeiligen Felder (Zahl, Text, Farbe) und beschriftete Knöpfe unter ``wurzel`` auf ``FELDHOEHE``; Dropdowns bleiben bei ``DROPDOWN_HOEHE``. Auch für
- **class `FormularGitter`**(PlanRaster) — Formular als ``QGridLayout``: bei jeder Breite werden Beschriftungen und Felder neu auf Gitterzellen verteilt (zwei Paare nebeneinander,
  - `__init__(parent)`
  - `_nimm(objekt)`
  - `zeile(beschriftung, feld)` — Beschriftung (Text oder Widget) und das Feld (Widget oder Layout) dahinter.
  - `breit(objekt)`
  - `nebeneinander(*felder, spalten, abstand)` — Felder ohne Beschriftung gleich breit in einer Zeile; ``spalten`` größer als die Zahl der Felder lässt den Rest der Zeile frei (halbe Zeile).
  - `reihe(*paare, gewichte, vorn)` — Mehrere Felder nebeneinander, jedes mit der Beschriftung darüber: ``reihe(("Schriftart:", a), ("Größe:", b), gewichte=(3, 1))``.
  - `_neu_aufnehmen(item)`
  - `_vergessen(it)`
  - `sizeHint()`
  - `minimumSize()`
  - `_anordnung(breite)`
  - `setGeometry(rect)`
  - `_beschriftungen_nachfuehren()` — Ein ausgeblendetes Feld nimmt seine Beschriftung mit (sonst bliebe sie als Waise am alten Platz stehen); wird das Feld wieder gezeigt, kommt sie zurück.
  - `_reihe_legen(e, breite, y, out)`
  - `_kurz(e, breite)` — Ein einzelnes Ankreuzfeld, Optionsfeld oder ein Knopf, der höchstens eine halbe Zeile braucht.
  - `_gleich_hoch()` — Alle einzeiligen Bedienelemente (Menü, Zahl, Text, Knopf) dieses Formulars gleich hoch: die Höhe des höchsten natürlichen Elements, ohne feste Pixelwerte.
  - `_plan(breite)` — → ([(Element, x, y, Breite, Höhe)], Gesamthöhe) bei dieser Breite.
  - `_spaltenmass(paare, breite)` — → (Breite der Beschriftungen, Spaltenzahl, Beschriftung darüber?).
  - `_breit_legen(einheiten, i, breite, y, out)` — Ein Element ohne Beschriftung; kurze Einzelelemente (Ankreuzfeld, Option, Knopf) stehen zu zweit/zu dritt nebeneinander. → (y, i).
  - `_paarzeile_legen(zeile, mass, y, out)` — Eine Zeile aus ein oder zwei Beschriftung/Feld-Paaren. → neues y.
  - `_paar_daneben(u, x0, sp, bw)` — Beschriftung links, Feld rechts. → ([Plätze], Zeilenhöhe).
- `gruppe(titel, *, karte)` — Eine Gruppe von Feldern mit Titel: flach wie die Abschnittstitel (Großbuchstaben, Linie darüber); ``karte=True`` = Gruppenkasten des Stils

### `vcl/qt/widgets/bausteine/interaktion/felder/formular_gitter_hilfen.py`

Formular gitter hilfen: aus ``vcl.qt.widgets.bausteine.interaktion.felder.formular_gitter`` herausgelöst.

- `_natuerlich(item)`

### `vcl/qt/widgets/bausteine/interaktion/felder/kachel_feld.py`

Beschriftete Kacheln zum Anklicken, immer genau eine gewählt (zum Beispiel die Umbruchart eines Bildes).

- **class `KachelFeld`**(QWidget)
  - `__init__(parent, *, spalten, groesse, mit_text, fliessend)`
  - `hinzu(schluessel, text, bild)`
  - `_neu_legen(spalten)` — Kacheln in ``spalten`` Spalten neu ins Raster setzen (nur Anordnung, Auswahl und Signale bleiben).
  - `_spalten_angleichen()` — Alle Kachelspalten gleich breit (die breiteste Kachel) und gleich dehnbar: Kacheln stehen in sauberen Spalten untereinander.
  - `minimumSizeHint()`
  - `resizeEvent(ev)` — Mit ``fliessend=True`` so viele Spalten, wie in die Breite passen (``spalten`` ist das Höchstmaß).
  - `_fokus_ziel()` — Nur eine Kachel ist per Tab erreichbar: die gewählte, sonst die erste.
  - `eventFilter(obj, ev)`
  - `setze(schluessel, melden)`
  - `aktuell()`

### `vcl/qt/widgets/bausteine/interaktion/felder/kacheln.py`

Kacheln: aus ``vcl.qt.widgets.bausteine.interaktion.felder.farbwaehler`` herausgelöst.

- **class `_Kacheln`**(QWidget) — Rundes Kachelraster: Farbton quer, oben hell und blass, unten dunkel; ganz unten die Graustufen.
  - `__init__(modell)`
  - `skaliere(zelle)` — Die Kacheln in dieser Größe (Bildpunkte) neu legen: so groß, wie Breite und Höhe der Seitenleiste es zulassen.
  - `_feld(s, z)`
  - `_bei(pos)`
  - `paintEvent(_e)`
  - `mousePressEvent(e)`
  - `mouseDoubleClickEvent(e)`

### `vcl/qt/widgets/bausteine/interaktion/felder/karten_raster.py`

KartenRaster: ein Raster mit gemeinsamem Maßsystem für Karten, Schalter und Knöpfe.

- `spanne_von(name_oder_text)` — Spanne aus einem Namen der zentralen Tabelle (``"breit"``), aus ``"2x1"`` oder aus einem Paar.
- `_platzieren(spannen, n)` — Platzierung im Raster mit ``n`` Spalten → je Element (Zeile, Spalte, Spalten, Zeilen): der Reihe nach an die erste freie Stelle ab dem
- `_zeilenhoehen(stellen, noetig, a, gleich, zmin)` — Höhe jeder Rasterzeile; ``noetig[i]`` = Höhe, die Element i für seinen Inhalt braucht. ``gleich``: eine gemeinsame Zeileneinheit, so
- **class `KartenRaster`**(PlanRaster) — Karten im gemeinsamen Raster: ein ``QGridLayout`` mit so vielen gleich breiten Spalten, wie die Breite zulässt; jede Karte belegt ihre
  - `__init__(parent, min_breite, abstand, spalten_fest, gleiche_hoehe, spanne_nach_inhalt, zeile_min, hoechstens_anzahl)` — ``spanne_nach_inhalt``: jedes Element belegt so viele Spalten, wie sein Inhalt braucht (Chips, Schlagwörter) — feine Spalten
  - `addWidget(w, spanne)`
  - `_neu_aufnehmen(it)`
  - `_vergessen(it)`
  - `setSpanne(w, spanne)`
  - `spalten(breite)`
  - `_sichtbar()`
  - `_anordnung(breite)` — Zellen bei der Breite ``breite``: Spaltenzahl aus der Breite, Platzierung der Reihe nach, Zeilenhöhen aus dem Inhalt.
  - `setGeometry(r)` — Das Gitter bekommt genau die Breite der gleich breiten Zellen (der Rundungsrest bleibt rechts frei): gleiche Spanne = gleiche Größe.
  - `_spanne(it, n, zb, a)` — Spanne eines Elements; mit ``spanne_nach_inhalt`` aus seiner natürlichen Breite bei der aktuellen Zellenbreite.
  - `sizeHint()`
  - `minimumSize()`
- `kacheln_legen(gitter, kacheln, spalten)` — Kacheln der Reihe nach in ``spalten`` Spalten ins Gitter setzen (zeilenweise, links oben beginnend).
- `kachel_gitter(kacheln, spalten, *, eltern, rand, abstand, waagerecht, senkrecht, oben_links, rest_dehnt)` — Kachelraster fester Kachelgröße (Farben, Formen, Seitenbildchen …): die Rasterlogik für alle Stellen, an denen das Gitter der Zweck ist.
- `_ist_kurz(it, max_breite)` — Ein sichtbares kurzes Ankreuzfeld, Optionsfeld oder ein kurzer Knopf, der ins Raster darf.
- `_alle_layouts(fenster)` — Jedes Layout des Fensters genau einmal, auch die verschachtelten.
- `_gruppe_ins_raster(l, von, bis)` — Die Elemente ``von`` bis ``bis`` (ausschließlich) des Layouts in ein ``KartenRaster`` an derselben Stelle legen.
- `_gruppen_buendeln(l, max_breite)` — Jede Folge von mindestens zwei kurzen Elementen im Layout bündeln. → Zahl der Gruppen.
- `kurze_gruppen_ins_raster(fenster, max_breite)` — Zentrale Automatik für jedes Fenster der Seitenleiste: aufeinanderfolgende kurze Ankreuzfelder, Optionsfelder und Knöpfe in einer senkrechten Rasterlinie

### `vcl/qt/widgets/bausteine/interaktion/felder/listen_leiste.py`

Liste mit Knopfleiste: der EINE Baustein für jede Liste, die man hinzufügen, bearbeiten und entfernen kann (KI-Modelle, KI-Werkzeuge …).

- **class `ListenLeiste`**(QFrame)
  - `__init__(neu_tip, min_hoehe, parent)`
  - `_knopf(symbol, tip)`
  - `knoepfe_pruefen(*_)`

### `vcl/qt/widgets/bausteine/interaktion/felder/mass_feld.py`

Zahlenfeld mit Maßeinheit: intern immer Millimeter, angezeigt in der gewählten Einheit (Optionen ▸ Speichern).

- `set_einheit(name)`
- `einheit()`
- **class `MassSpin`**(QDoubleSpinBox) — Wert in mm, Anzeige in der gewählten Maßeinheit; wer „mm“ eingibt oder „2 cm“ tippt, wird verstanden.
  - `textFromValue(v)`
  - `valueFromText(text)`
  - `validate(text, pos)`
- `spin(value, lo, hi, suffix, step, decimals)`
- **class `EinheitFeld`**(QWidget) — Zahlenfeld mit Einheiten-Auswahl daneben (wie „0 char ▾“ in der Vorlage): der Wert ist immer in Millimetern, angezeigt wird er in der
  - `__init__(wert_mm, lo, hi, einheiten, start, leer_bei_null)`
  - `_faktor()`
  - `_zeige()`
  - `_gelesen(v)`
  - `value()`
  - `setValue(mm)`
- `einheit_name()` — Kürzel der Maßeinheit der Oberfläche (Optionen ▸ Speichern) als Schlüssel von ``FELD_EINHEITEN``.

### `vcl/qt/widgets/bausteine/interaktion/felder/pipette.py`

Die Pipette: eine Farbe vom Bildschirm aufnehmen.

- **class `_Pipette`**(QWidget)
  - `__init__(bild, geometrie)`
  - `_tick()`
  - `_fokus_pruefen()`
  - `_zustand(zustand)`
  - `focusOutEvent(e)`
  - `_ende(farbe)`
  - `_farbe_bei(p)`
  - `paintEvent(_e)`
  - `mouseMoveEvent(e)`
  - `mouseReleaseEvent(e)`
  - `keyPressEvent(e)`
- `farbe_vom_bildschirm(parent)` — Die Farbe unter dem nächsten Linksklick (blockiert höchstens ``ZEIT_S`` Sekunden); None bei Abbruch, Zeitablauf oder wenn der Bildschirm nicht aufnehmbar ist.

### `vcl/qt/widgets/bausteine/interaktion/felder/regler.py`

Regler: aus ``vcl.qt.widgets.bausteine.interaktion.felder.farbwaehler`` herausgelöst.

- **class `_Regler`**(QWidget) — Farbmodell (RGB, HSV, HSL), drei Zahlenfelder und die Schreibweise #rrggbb — gleich in allen Karteireitern.
  - `__init__(modell)`
  - `_modus(text)`
  - `_modus_zeigen()`
  - `werte()`
  - `auffrischen()`
  - `_tippen()`
  - `_hex()`

### `vcl/qt/widgets/bausteine/interaktion/felder/ring.py`

Ring: aus ``vcl.qt.widgets.bausteine.interaktion.felder.farbwaehler`` herausgelöst.

- **class `_Ring`**(QWidget) — Farbring (Farbton) mit Dreieck (Sättigung und Wert). Das Dreieck dreht mit: Die reine Farbe zeigt auf ihren Farbton.
  - `__init__(modell)`
  - `skaliere(k)` — Ring und Dreieck im Maßstab ``k`` (1,0 = 270 × 250 Bildpunkte).
  - `_ecken()`
  - `paintEvent(_e)`
  - `_schwerpunkt(q, a, b, c)`
  - `_wirke(pos)`
  - `mousePressEvent(e)`
  - `mouseMoveEvent(e)`
  - `mouseReleaseEvent(_e)`

### `vcl/qt/widgets/bausteine/interaktion/felder/schalter.py`

Chips und an/aus-Schalter der Oberfläche — ein Baustein statt einzelner Stylesheets.

- `chip_stil()` — Auswahl-Chip mit Rahmen; gewählt: Akzentfläche.
- `chip_gruen_stil()` — Grüner Schalter-Chip (gewählt = ``Farbe.AN``).
- `schalter_an_stil()` — Die Kapsel „an“ (gefüllt).
- `schalter_aus_stil()` — Die Kapsel „aus“ (nur Rahmen).
- **class `KippSchalter`**(QAbstractButton) — Kleiner Kippschalter (Schiene mit rundem Knopf), gezeichnet in Paletten­farben: an = Akzent, aus = Rand. Maße aus ``mass.py``; ``toggled(bool)`` wie beim Ankreuzfeld.
  - `__init__(an, parent)`
  - `sizeHint()`
  - `paintEvent(_e)`

### `vcl/qt/widgets/bausteine/interaktion/felder/schiebe_feld.py`

Regler und Schrittfeld für Dialoge.

- `_knopf(text)`
- **class `SchrittFeld`**(QWidget)
  - `__init__(lo, hi, suffix, schritt, nachkomma, wert)`
  - `value()`
  - `setValue(v)`
- **class `SchiebeFeld`**(QWidget)
  - `__init__(lo, hi, suffix, schritt, nachkomma, wert)`
  - `_zeige(w, melden)`
  - `value()`
  - `setValue(v, melden)`

### `vcl/qt/widgets/bausteine/interaktion/felder/ueberlauf_leiste.py`

Ueberlauf leiste: aus ``vcl.qt.widgets.bausteine.interaktion.felder.flache_reiter_leiste`` herausgelöst.

- **class `UeberlaufLeiste`**(ReiterUeberlauf, QTabBar) — Gewöhnliche Reiterleiste (Band, Dokumente, Register) nach derselben Regel wie ``FlacheReiterLeiste``: keine Rollpfeile, kein angeschnittener Reiter.
  - `__init__(parent)`
  - `setTabVisible(index, sichtbar)`
  - `isTabVisible(index)`
  - `gezeigt(index)`
  - `tabInserted(index)`
  - `tabRemoved(index)`
  - `_verschoben(von, nach)`
  - `_verfuegbar()`
  - `_versteckte()`
  - `_sichtbare_waehlen(wollen, gesamt)` — Welche Reiter bei der verfügbaren Breite sichtbar bleiben (der aktive immer).
  - `_sichtbarkeit_setzen(zeige)`
  - `_mehr_knopf_setzen()`
  - `neu_verteilen()`
  - `sizeHint()`
  - `minimumSizeHint()`
  - `resizeEvent(e)`
  - `tabLayoutChange()`

### `vcl/qt/widgets/bausteine/interaktion/felder/winkel_feld.py`

Winkelfeld: Drehknopf (QDial) und Zähler „0,0°“ mit „−“ und „+“ (wie der Schattenwinkel der Vorlage).

- **class `WinkelFeld`**(QWidget)
  - `__init__(lo, hi, suffix, schritt, nachkomma, wert)`
  - `_vom_knopf(v)`
  - `_vom_zaehler(v)`
  - `value()`
  - `setValue(v)`

## `vcl/qt/widgets/bausteine/interaktion/haken`

### `vcl/qt/widgets/bausteine/interaktion/haken/__init__.py`

Haken und Auswahlknopf als Bausteine aus Form, Inhalt und Verhalten.


### `vcl/qt/widgets/bausteine/interaktion/haken/form.py`

Form von Haken und Auswahlknopf (Kontrollkästchen, Optionsfeld): Mindesthöhe je Rolle – die eine Stelle dafür.

- `formen(haken, form)`

### `vcl/qt/widgets/bausteine/interaktion/haken/haken.py`

Haken (Kontrollkästchen) als Baustein aus Form, Inhalt und Verhalten (das Optionsfeld steht im Baustein ``option``).

- `haken(form, text, *, an, aktion, tooltip, name, aktiv, eltern)`

### `vcl/qt/widgets/bausteine/interaktion/haken/inhalt.py`

Inhalt von Haken und Auswahlknopf: Beschriftung, Quickinfo und Name für Bedienungshilfen.

- `beschriften(haken, text, tooltip, name)`

### `vcl/qt/widgets/bausteine/interaktion/haken/verhalten.py`

Verhalten von Haken und Auswahlknopf: Zustand, Aktivierung und Rückruf beim Umschalten.

- `verbinden(haken, an, aktion, aktiv)`

## `vcl/qt/widgets/bausteine/interaktion/knopf`

### `vcl/qt/widgets/bausteine/interaktion/knopf/__init__.py`

Der Knopf als Baustein aus Form, Inhalt und Verhalten (je eine Datei); ``knopf.py`` setzt sie zusammen.

- `__getattr__(name)`
- `__dir__()`

### `vcl/qt/widgets/bausteine/interaktion/knopf/form.py`

Form des Knopfes: Größe und Gewicht je Rolle – die EINE Stelle dafür. Ändert sich eine Form hier (aus den Maßen in ``basis/mass``), ändern sich alle Knöpfe dieser Form

- `formen(knopf, form, groesse, ohne_rand)` — Wendet die Form auf den Knopf an; ``groesse`` (Breite, Höhe) legt eine feste Größe fest, die der Aufrufer aus dem Inhalt ableitet; ``ohne_rand``: flacher Druckknopf.

### `vcl/qt/widgets/bausteine/interaktion/knopf/inhalt.py`

Inhalt des Knopfes: Beschriftung, Symbol, Quickinfo und Name für die Bedienungshilfen – unabhängig von seiner Form und seinem Verhalten.

- `beschriften(knopf, text, symbol, tooltip, name, symbolgroesse, symbolfarbe, symbol_einpassen, symbolbild, bildgroesse, symbol_merken, objektname, rolle)` — Setzt Text (mit ``&`` für das Tastenkürzel), Symbol (Name aus dem Symbolsatz, Größe nach ``SYMBOLGROESSEN``, auf Wunsch in fester Farbe), Quickinfo und den Namen

### `vcl/qt/widgets/bausteine/interaktion/knopf/knopf.py`

Der Knopf als Baustein: setzt Form (``form.py``), Inhalt (``inhalt.py``) und Verhalten (``verhalten.py``) zusammen. Jede Funktion baut ihre Knöpfe so – ein Knopf wird

- `knopf(form, text, *, symbol, symbolgroesse, aktion, tooltip, name, aktiv, kuerzel, standard, umschaltbar, an, hand, ohne_rand, symbol_einpassen, symbol_merken, objektname, rolle, eltern)` — Druckknopf aus Form, Inhalt und Verhalten.
- `werkzeugknopf(form, text, *, symbol, symbolgroesse, symbolfarbe, symbol_einpassen, symbolbild, bildgroesse, groesse, aktion, tooltip, name, aktiv, kuerzel, umschaltbar, an, hand, flach, symbol_merken, objektname, rolle, eltern)` — Werkzeugknopf (flach, meist nur Symbol) aus Form, Inhalt und Verhalten. ``flach=False``: ohne Hervorhebung beim Überfahren (``autoRaise`` aus).

### `vcl/qt/widgets/bausteine/interaktion/knopf/verhalten.py`

Verhalten des Knopfes: Aktion beim Klick, ob er aktiv ist, Tastenkürzel und ob er der Standardknopf ist – getrennt von Form und Inhalt.

- `verbinden(knopf, aktion, aktiv, kuerzel, standard, umschaltbar, an, hand)` — Verbindet die Aktion mit dem Klick (ohne den ``checked``-Wert des Signals), setzt Aktivierung, Kürzel, Umschalten und den Handzeiger.

## `vcl/qt/widgets/bausteine/interaktion/option`

### `vcl/qt/widgets/bausteine/interaktion/option/__init__.py`

Baustein Optionsfeld: ``option(form, text, …)`` – Form, Inhalt und Verhalten liegen in getrennten Dateien.


### `vcl/qt/widgets/bausteine/interaktion/option/form.py`

Form des Optionsfeldes (Auswahlknopf): Mindesthöhe je benannter Form – die eine Stelle dafür.

- `formen(option, form)`

### `vcl/qt/widgets/bausteine/interaktion/option/inhalt.py`

Inhalt des Optionsfeldes: Beschriftung, Quickinfo und Name für Bedienungshilfen.

- `beschriften(option, text, tooltip, name)`

### `vcl/qt/widgets/bausteine/interaktion/option/option.py`

Optionsfeld als Baustein aus Form, Inhalt und Verhalten.

- `option(form, text, *, an, aktion, tooltip, name, aktiv, gruppe, nummer, eltern)`

### `vcl/qt/widgets/bausteine/interaktion/option/verhalten.py`

Verhalten des Optionsfeldes: Zustand, Aktivierung, Rückruf beim Umschalten und Gruppe (nur eine Option je Gruppe gewählt).

- `verbinden(option, an, aktion, aktiv, gruppe, nummer)`

## `vcl/qt/widgets/bausteine/rahmen`

### `vcl/qt/widgets/bausteine/rahmen/__init__.py`

Rahmen, Linien und Schatten der Oberfläche.

- `__getattr__(name)`
- `__dir__()`

### `vcl/qt/widgets/bausteine/rahmen/dialog_rahmen.py`

Grundgerüst für kleine Dialoge: Formular, optionale Vorschau, OK/Abbrechen und Zusatzknöpfe wie „Entfernen“.

- **class `_KnopfLayout`**(PlanRaster) — Zusatzknöpfe links, „Abbrechen“ und „OK“ rechts — in einer Gitterzeile, wenn sie nebeneinander passen; sonst stehen die Zusatzknöpfe
  - `__init__()`
  - `extra(widget)`
  - `haupt(widget)`
  - `_neu_aufnehmen(item)`
  - `_vergessen(it)`
  - `sizeHint()`
  - `minimumSize()`
  - `_anordnung(w)`
  - `_plan(w)`
- **class `Knopfzeile`**(QWidget) — Die Knopfzeile unten in jedem Fenster — der einzige Ort, der sie baut: links Zusatzknöpfe, rechts „Abbrechen“ und „OK“ (gleich breit).
  - `__init__(dialog, *links, bei_ok, ok_text, abbrechen_text, nur_ok, schliessen)`
  - `zusatz_knopf(k)`
  - `zusatz(text, aktion, *, schliesst)` — Knopf neben OK/Abbrechen (z. B. „Entfernen“); ``schliesst`` beendet das Fenster mit OK.
- `knopfzeile(dialog, *links, **kw)` — Eine Knopfzeile für ``dialog`` (zum Einsetzen in ein Layout); Wahlmöglichkeiten wie bei ``Knopfzeile``.
- `fussleiste(dialog, layout, *links, bei_ok, ok_text, abbrechen_text, nur_ok)` — Knopfzeile unten ins ``layout`` setzen. Gibt den OK-Knopf zurück (``bei_ok`` ersetzt ``accept``, z. B. zum Prüfen vor dem Schließen).
- `_symbol(art)` — Lucide-Symbol für Abbrechen oder Bestätigen.
- **class `VorschauFlaeche`**(QWidget) — Weißes Blatt, auf das der Dialog mit ``zeichne(painter, rect)`` seine Vorschau malt.
  - `__init__(zeichne, hoehe, flaeche)` — ``flaeche=False``: kein weißes Feld mit Rand; ``zeichne`` malt direkt auf den Fensterhintergrund (z. B. ein einzelnes Blatt).
  - `paintEvent(e)`
- **class `DialogRahmen`**(QDialog) — Unterklassen füllen ``self.form`` (``zeile(...)``) und liefern ``ergebnis()``. Wer sich ändert, ruft ``aktualisieren()``.
  - `__init__(parent, titel, vorschau)`
  - `zeile(beschriftung, widget)`
  - `zusatzknopf(text, aktion, *, schliesst)` — Knopf neben OK/Abbrechen (z. B. „Entfernen“); ``schliesst`` beendet den Dialog mit OK.
  - `aktualisieren(*_)`
  - `ergebnis()`
  - `showEvent(e)` — Beim ersten Anzeigen: aufeinanderfolgende kurze Ankreuzfelder, Optionen und Knöpfe einer Gitterspalte kommen ins ``KartenRaster``.

### `vcl/qt/widgets/bausteine/rahmen/linien.py`

Linien: Stärke, Art, Farbe — als Wert, als Auswahlzeile für Dialoge und als Rahmen-Menü (unten, oben, links, rechts …).

- `linien_symbol(art, groesse, farbe, breite_pt)`
- **class `LinienZeile`**(QWidget) — Eine Zeile in einem Menü: links ein Text (kann leer sein), rechts die Linie in ihrer Art und Stärke — wie die Auswahl „Linienart“ und
  - `__init__(text, art, breite_pt, farbe, parent, maler)` — ``maler(painter, x0, y, x1, farbe)`` zeichnet statt einer Rahmenlinie etwas anderes, zum Beispiel eine Unterstreichungsart.
  - `enterEvent(e)`
  - `leaveEvent(e)`
  - `mouseReleaseEvent(e)`
  - `paintEvent(e)`
- `linien_menue_zeile(menue, text, art, breite_pt, aktion, maler)` — Hängt eine ``LinienZeile`` als Eintrag in ein Menü; ein Klick ruft ``aktion`` und schließt das Menü.
- **class `LinienWahl`**(QWidget) — Eine Zeile aus Art, Stärke und Farbe. Meldet jede Änderung als ``Linie``.
  - `__init__(linie, *, arten, breiten, frei, parent)` — ``frei``: eine Stärke, die nicht in der Liste steht, kommt als eigener Eintrag dazu (statt auf die nächste zu runden).
  - `setLinie(linie)`
  - `linie()`
  - `_aend()`
- **class `RahmenSeiten`**(Flag)
- `rahmen_symbol(seiten, groesse)` — Kleines Quadrat, in dem nur die gemeinten Linien kräftig sind.

### `vcl/qt/widgets/bausteine/rahmen/schatten.py`

Der weiche Schatten um das Blatt auf der Arbeitsfläche.

- `blattschatten(p, blatt, dunkel)` — Zeichnet den Schatten um ``blatt`` (vor dem Blatt aufrufen: das Blatt deckt den inneren Teil zu). ``dunkel``: dunkle Arbeitsfläche.

## `vcl/qt/widgets/bausteine/rahmen/rahmen`

### `vcl/qt/widgets/bausteine/rahmen/rahmen/__init__.py`

Baustein Rahmen: ``rahmen(form, …)`` – Form, Inhalt und Verhalten liegen in getrennten Dateien.


### `vcl/qt/widgets/bausteine/rahmen/rahmen/form.py`

Form des Rahmens: Rahmenart und Schatten je benannter Form – die eine Stelle dafür. Linienbreite, Radius und Farbe stehen im Thema bzw. in ``basis/karte.py``.

- `formen(rahmen, form)`

### `vcl/qt/widgets/bausteine/rahmen/rahmen/inhalt.py`

Inhalt des Rahmens: Objektname (für das Thema) und die Kartenart aus ``basis/karte.py``.

- `beschriften(rahmen, name, karte)`

### `vcl/qt/widgets/bausteine/rahmen/rahmen/rahmen.py`

Rahmen als Baustein aus Form, Inhalt und Verhalten.

- `rahmen(form, *, karte, name, sichtbar, eigenschaften, eltern)`

### `vcl/qt/widgets/bausteine/rahmen/rahmen/verhalten.py`

Verhalten des Rahmens: sichtbar und eine Eigenschaft für das Thema (zum Beispiel ``fokus`` beim Eingabekasten).

- `verbinden(rahmen, sichtbar, eigenschaften)`

## `vcl/qt/widgets/bausteine/schrift`

### `vcl/qt/widgets/bausteine/schrift/__init__.py`

Schriften und Texte der Oberfläche.

- `__getattr__(name)`
- `__dir__()`

### `vcl/qt/widgets/bausteine/schrift/beschriftung.py`

Beschriftungen ohne Auszeichnungssprache: Text mit Schrifteigenschaften oder Markdown (`Qt.MarkdownText`).

- `md_escape(text)` — Sonderzeichen eines Textes für Markdown unschädlich machen (z. B. wenn er in `**…**` eingebettet wird).
- `text_label(text, *, fett, pt, durchgestrichen, umbruch, auswaehlbar)` — Beschriftung aus reinem Text; Zeilenumbrüche des Textes bleiben erhalten.
- `md_label(markdown, *, umbruch)` — Beschriftung aus Markdown (fett, durchgestrichen, Absätze) — Qt zeigt es selbst an.

### `vcl/qt/widgets/bausteine/schrift/schriftarten.py`

Schriftarten der Oberfläche an EINER Stelle: Vorschauen und Textproben nennen nur den Namen der Rolle, nie den Schriftnamen.


### `vcl/qt/widgets/bausteine/schrift/texte.py`

Gedämpfte Texte und Trennlinien der Oberfläche — ein Baustein statt einzelner Stylesheets.

- `_stil(klein, zusatz)`
- `hinweis_label(text, *, umbruch, klein, zusatz)`
- `hinweis_stil(label, *, klein, zusatz)` — Macht ein vorhandenes Label zum gedämpften Hinweistext (für Labels, die anders gebaut werden, z. B. mit eigener Schrift oder Ausrichtung).
- `kleintext_label(text)` — Kleine gedämpfte Beschriftung (z. B. „Für wen“), ohne Zeilenumbruch.
- `trennlinie(*, senkrecht, tief)` — Feine Trennlinie: waagerecht (Standard) oder ``senkrecht``; ``tief`` = die vertiefte Linie des Stils, sonst eine Linie in ``midlight``.
- `auffrischen(widget)` — Setzt den Stil eines Hinweistexts nach einem Themenwechsel mit der neuen ``Farbe.HINWEIS`` neu.
- `marke_faerben(w, grund, schrift, rest)` — Farbige Marke (Chip-Label): ``grund``/``schrift`` sind Farben; ist ``grund`` die Akzentfarbe, kommen Fläche und Schrift aus dem Thema

## `vcl/qt/widgets/bausteine/skalierung`

### `vcl/qt/widgets/bausteine/skalierung/__init__.py`

Paket.


### `vcl/qt/widgets/bausteine/skalierung/daten.py`

Datenschicht der Oberfläche — die unterste Stufe: Inhalte stehen in ``ressourcen/daten/*.json``, nicht im Code.

- `lade(name)`
- `text(stichwort)` — Der Text zu einem Stichwort aus ``ressourcen/daten/texte.json``. Fehlt das Stichwort, erscheint es selbst — so fällt eine Lücke sofort auf.

## `vcl/qt/widgets/bausteine/symbole/bauteile`

### `vcl/qt/widgets/bausteine/symbole/bauteile/__init__.py`

Wiederverwendbare Widgets (Symbole, Fließlayout, Live-Vorschau, Minisymbolleiste).

- `__getattr__(name)`
- `__dir__()`

### `vcl/qt/widgets/bausteine/symbole/bauteile/kontextmenue.py`

Das Rechtsklick-Menü des Textes, deutsch und in der Reihenfolge der Vorlage: Zwischenablage, Format übertragen, Schriftart, Absatz,

- `_symbole()`
- `menue_bauen(editor, fenster)` — Das Menü für den Editor ``editor`` des Fensters ``fenster``; der Aufrufer zeigt es und löscht es danach.
- `_symbol(name)`
- `_tabellenmenue(m, punkt, b, editor, lesen, auswahl)` — Das Menü in einer Tabelle (Reihenfolge der Vorlage): Zwischenablage · Zeilen/Spalten/Zellen · Rahmen, Anpassen, Ausrichtung, Eigenschaften.
- `objektmenue_bauen(editor, fenster)` — Das Rechtsklick-Menü eines gewählten Objekts (Bild, Form, Textfeld, Diagramm, SmartArt …): Zwischenablage, Layout, Anordnen, Größe, Alternativtext,
- `_smartartmenue(m, punkt, b, editor, lesen)` — Arbeitsmodus SmartArt: Text und Bildfeld des gewählten Knotens, Formen, Ebenen, Aufzählung und Layout — die Befehle und Klappen des Bandes
- `_diagrammmenue(m, punkt, editor, lesen)` — Arbeitsmodus Diagramm: Zurücksetzen, Diagrammtyp und Daten — die Befehle des Bandes (``diagrammtools.py``). → Text der Zeile „Formatieren“

### `vcl/qt/widgets/bausteine/symbole/bauteile/lese_ende_knopf.py`

Großer Knopf „Lesemodus beenden“, der im Lesemodus oben mittig über dem Fenster schwebt (Band und Seitenleiste sind dann ausgeblendet).

- **class `LeseEndeKnopf`**(QPushButton)
  - `__init__(fenster, aktion)`
  - `zeigen(sichtbar)`
  - `platzieren()`
  - `eventFilter(obj, e)`

### `vcl/qt/widgets/bausteine/symbole/bauteile/live_vorschau.py`

Live-Vorschau: Beim Überfahren einer Formatvorlage, Schrift, Größe oder Farbe zeigt das Dokument das Ergebnis schon — ohne dass etwas

- **class `LiveVorschau`**
  - `__init__(fenster)`
  - `aktiv()`
  - `zeigen(anwenden)` — anwenden(editor) wendet das Format an; es wird beim nächsten `ende()` zurückgenommen.
  - `ende()`
- **class `Ueberfahren`**(QObject) — Event-Filter: Zeiger über dem Knopf → Vorschau, Zeiger weg oder Klick → Vorschau beenden.
  - `__init__(vorschau, anwenden)`
  - `eventFilter(o, e)`
- **class `VorschauCombo`**(Auswahlfeld) — Auswahlfeld, dessen Einträge beim Überfahren (highlighted) als Vorschau gezeigt werden.
  - `__init__(vorschau_fn, ende_fn, parent)`
  - `hidePopup()`
- **class `VorschauFontCombo`**(Schriftauswahl)
  - `__init__(vorschau_fn, ende_fn, parent)`
  - `hidePopup()`

### `vcl/qt/widgets/bausteine/symbole/bauteile/mini_leiste.py`

Minisymbolleiste: schwebende Leiste mit den häufigsten Formaten über der Auswahl oder am Rechtsklick.

- `_symbole()`
- **class `MiniLeiste`**(QFrame)
  - `__init__(fenster)`
  - `_stil_setzen()` — Bei Themenwechsel Symbole und Menüs in der neuen Schriftfarbe neu zeichnen (Aussehen der Leiste: ``oberflaeche/thema.py``).
  - `_anordnen(tabelle)` — Die beiden Zeilen für den Text- oder den Tabellenmodus füllen (die Knöpfe sind dieselben, nur Auswahl und Reihenfolge wechseln).
  - `_tabellenzeile()` — „Einfügen ▾“ und „Löschen ▾“ als große Symbolknöpfe mit Beschriftung darunter (wie in der Vorlage); Menüs aus ``kern/tabellenaktionen.py``.
  - `_aktionsmenue(b, aktionen)`
  - `tabellenmodus()` — Tabellenmodus (Regel im Kern, abgefragt über ``writer.funktionen.objekte``): mehrere Zellen oder die ganze Tabelle markiert, über den Verschiebegriff gewählt oder
  - `_modus_anwenden()` — Knöpfe des Modus anordnen; ``True``, wenn sich der Modus geändert hat (Größe und Platz müssen neu gesetzt werden).
  - `_ausrichtung_menue()`
  - `_rahmen_menue()`
  - `_menue_setzen(b, tun)` — Das Menü ist dasselbe wie im Band (Einfügen, Farbpaletten mit „Zuletzt benutzt“ und Vorschau, Zeilenabstand); es entsteht nach jeder Wahl neu.
  - `_nach_farbe(b, tun)`
  - `_schrift(name)`
  - `_groesse(text)`
  - `_tun(tun)`
  - `aktualisieren()`
  - `zeigen(editor, global_pos, rechtsklick, menue)` — Über global_pos zeigen; am Rechtsklick richtet sich die Leiste nach dem Menü (menue = dessen Größe) und überlappt es nie.
  - `_platzieren()` — Größe neu messen und die Leiste über (bzw. am Rechtsklick neben) ``_pos`` setzen; überlappt das Menü nie.
  - `_neben_menue(p, menue, g)` — Platz für die Leiste um das Kontextmenü: über dem Klickpunkt, sonst unter, sonst neben dem Menü; nie überlappend.
  - `_pruefen(editor)`
- **class `_Zu`**(QObject) — Schließt die Leiste bei Tastendruck, Mausrad und Fokusverlust des Editors.
  - `__init__(leiste, editor)`
  - `eventFilter(o, e)`

### `vcl/qt/widgets/bausteine/symbole/bauteile/schweb_knopf.py`

Ein runder Knopf, der unten rechts über dem Blatt schwebt.

- **class `SchwebKnopf`**(QToolButton)
  - `__init__(editor, symbol, tipp, aktion)`
  - `platzieren()`
  - `eventFilter(obj, e)`

### `vcl/qt/widgets/bausteine/symbole/bauteile/symbole.py`

Einheitliche Symbole: 24×24-Strichzeichnungen aus Lucide, mit Qt gerendert.

- `pfade_original()` — Die mitgelieferten Symbole, ohne Austausch.
- `pfade()`
- `uebersteuern(tausch)` — Austausch {Symbolname: Katalogname} anwenden (Ansicht ▸ Symbol austauschen); leere Zuordnung stellt alles zurück.
- `katalog_bild(name, px, farbe, strich)`
- `pfad_bild(pfad, px, farbe)` — Eine Zeichnung (Katalogpfad oder eigene) als Bild — für Vorschau und Auswahlfenster.
- `hat(name)`
- `_symbolpfad(name)` — Gibt zuerst das semantische Standardsymbol, sonst das Lucide-Katalogsymbol zurück.
- `eigene_zeichnung(text, gefuellt)` — SVG oder Pfaddaten → Zeichnung, auf 24 × 24 gebracht und mittig eingepasst (Zeichenkette für den Austausch).
- `_svg(pfad, farbe)`
- `svg_datei(name, farbe)` — Lucide-SVG als Datei für Qt-Stylesheets, die SVG-Daten nicht direkt annehmen.
- `_pixmap(name, farbe, px)`
- `_hybrid_pixmap(datei, px, aus)` — Farbiges Lunivo-Hybrid-Symbol (eigene SVG-Datei); „aus“ = abgeblendet für deaktivierte Knöpfe.
- `_hybrid_icon(name, px)` — Das Hybrid-Symbol zu ``name`` in hell oder dunkel — nur, wenn es eines gibt und das Symbol nicht vom Nutzer getauscht wurde.
- `icon(name, px, farbe)` — Symbol in den Farben der aktuellen Palette (hell/dunkel), ausgegraut wenn deaktiviert.
- `in_rechteck(p, name, rc, farbe, rand)` — Ein Symbol mittig in ein Rechteck malen — für Knöpfe, die eine Zeichenfläche selbst zeichnet (Knöpfe neben Objekten, Tabellengriffe).
- `icon_aus_pfad(pfad, px)` — Ein Liniensymbol aus einem Pfad (24er-Raster, Strichstil wie die übrigen Symbole) in den Farben der Palette.
- `leeren()`
- `setze(knopf, name, px)` — Symbol auf einen Knopf setzen und den Namen merken: beim Wechsel zwischen hell und dunkel bekommt er sein Symbol in der neuen Farbe zurück.
- `alle_neu()` — Nach einem Farbwechsel: alle Knöpfe mit gemerktem Symbol neu beziehen (der Zwischenspeicher ist dann schon geleert).

### `vcl/qt/widgets/bausteine/symbole/bauteile/symbole_hybrid.py`

Lunivo Hybrid: die eigene, farbige Iconfamilie (ressourcen/icons/lunivo-hybrid/hell\|dunkel/*.svg).

- `_weitere()` — Die vom Erzeugungsskript geschriebene Zuordnung (zuordnung.json) ergänzt die Liste oben; Einträge oben haben Vorrang.
- `datei(name, dunkel)` — Pfad der Hybrid-SVG zu einem Oberflächen-Symbolnamen, sonst ``None``.

### `vcl/qt/widgets/bausteine/symbole/bauteile/textfeld_fragmente.py`

Die Textstücke eines Absatzes (``QTextBlock.begin()``) in einem eigenständigen Qt-Textfeld (``QTextEdit``, ``QTextBrowser``) der Reihe nach — Hilfsmittel der

- `absatz_fragmente(block)`

## `vcl/qt/widgets/bausteine/symbole/medien`

### `vcl/qt/widgets/bausteine/symbole/medien/__init__.py`

Medien- und Bildbausteine. Tür des Pakets: Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `vcl/qt/widgets/bausteine/symbole/medien/alternativtext_abschnitt.py`

Abschnitt „ALTERNATIVTEXT“ (Titel und Beschreibung) für die Seite „Größe und Eigenschaften“ — nach der Vorlage.

- **class `AlternativtextAbschnitt`**(Abschnitt)
  - `__init__(parent, mit_titel, mit_dekorativ)`
  - `_start(*_)`
  - `setze(titel, text)` — Ohne Meldung; ein Feld mit dem Fokus (Eingabe läuft) bleibt unberührt.
  - `_dekorativ(an)`
  - `_felder_sperren(an)`
  - `setze_dekorativ(an)` — Ohne Meldung.

### `vcl/qt/widgets/bausteine/symbole/medien/bild_alternativtext_panel.py`

Seitenleiste „Alternativtext“ für ein Bild: Beschreibung und „Als dekorativ markieren“ (der Abschnitt ``AlternativtextAbschnitt``).

- **class `BildAlternativtextPanel`**(QWidget)
  - `__init__(parent, werte)`
  - `werte()`
  - `_melde()`
  - `setze(werte)`

### `vcl/qt/widgets/bausteine/symbole/medien/bild_export.py`

„Als Bild exportieren“: die Bildlayoutkarten und Einstellungen in der rechten Spalte des Datei-Menüs.

- **class `_Karte`**(QAbstractButton) — Eine wählbare Karte mit Bildchen und Beschriftung; gewählt mit blauem Rand und Haken in der Ecke.
  - `__init__(text, lang)`
  - `sizeHint()`
  - `paintEvent(_e)`
  - `_bildchen(p, dunkel)`
- **class `BildExportAnsicht`**(QWidget) — Bildexport als Seite in der zweiten Spalte des Datei-Menüs.
  - `__init__(parent, startordner, dpi, exportieren, zurueck)`
  - `_ordner_waehlen()`
  - `_exportieren()`
  - `_erstes_bild_oeffnen()`
  - `_zielordner_oeffnen()`
- `_abschnitt(titel, hilfe, layout)`
- `_bilder_ordner()`

### `vcl/qt/widgets/bausteine/symbole/medien/bild_zoom.py`

Das Fenster „Vergrößern“ (Lupe in der Schnellleiste am Bild): das Bild in seiner Auflösung ansehen, mit Regler und Mausrad zoomen.

- **class `_Ansicht`**(QScrollArea) — Rollbereich, dessen Mausrad (mit oder ohne Strg) den Zoom ändert.
  - `__init__(bei_zoom)`
  - `wheelEvent(e)`
- **class `BildZoomFenster`**(PanelFaehig, QDialog)
  - `__init__(parent, bild, titel)`
  - `aktualisieren(_w)` — Das Bild im gewählten Maßstab zeigen.

### `vcl/qt/widgets/bausteine/symbole/medien/bildformate.py`

Die gemeinsame Dateiliste aller Bild-Fenster (Einfügen, Bild ändern, Füllung, Wasserzeichen). Der Chat hat seine eigene (PNG, JPEG, WebP).


### `vcl/qt/widgets/bausteine/symbole/medien/datei_symbole.py`

Lokale, vollständige Dateityp-Symbole aus der zentralen Iconsammlung.

- `icon_namen(name)` — Liefert den passenden lokalen Dateityp und den generischen Rückfall.
- `datei_symbol(name)` — Je Dateityp einmal gerendert und wiederverwendet.
- `_datei_symbol_rendern(name)` — Rendert ein vollständiges farbiges Dateiblatt aus einem gebündelten SVG.

### `vcl/qt/widgets/bausteine/symbole/medien/design_bildchen.py`

Bildchen für die Galerien Designs, Farben, Schriftarten und Effekte (Reiter Seitenlayout). Jede Funktion gibt einen Zeichner

- `_text(p, r, text, familie, px, ausr, fett, farbe)`
- `design_zeichner(farben, kopf)` — Weiße Karte mit „Aa“ in der Überschriftschrift und den sechs Akzentfarben als Band.
- `farbreihe_zeichner(farben, name)` — Eine Zeile der Liste „Farben“: acht Farbfelder, rechts daneben der Name.
- `schriftpaar_zeichner(name, kopf, text)` — Eine Zeile der Liste „Schriftarten“: Kästchen „Aa“, darüber der Name, dann die Überschrift- und die Textschrift in sich selbst.
- `effekt_zeichner(fx)` — Blauer Blockpfeil auf hellem Feld, mit dem Effekt gezeichnet (wie er an Formen erscheint).

### `vcl/qt/widgets/bausteine/symbole/medien/listen_symbole.py`

Kleine Vorschaubilder für Aufzählungs- und Nummerierungsarten (drei Zeilen mit Zeichen davor).

- `liste_zeichner(marke)` — ``marke``: 'disc', 'circle', 'square' oder die Zeichenfolge der ersten drei Nummern (z. B. '1.\|2.\|3.'); None = Keine.

### `vcl/qt/widgets/bausteine/symbole/medien/seiten_bildchen.py`

Kleine Seitenbilder für Galerien (Einfügen ▸ Seitenzahl, Wasserzeichen, Deckblatt). Jede Funktion gibt einen Zeichner

- `_blatt(p, r, verhaeltnis)` — Ein weißes Hochformat-Blatt mittig in ``r``; gibt das Blattrechteck zurück.
- `_zeilen(p, r, n)`
- `seitenzahl_zeichner(ort, ausrichtung)` — ``ort``: "kopf" \| "fuss"; ``ausrichtung``: "left" \| "center" \| "right" \| "aussen" \| "innen" (zwei Seiten nebeneinander).
- `wasserzeichen_vorschau(w)` — Blatt mit einem beliebigen Wasserzeichen (Text oder Bild, Lage, Transparenz) wie in der Ausgabe (``editor/seite/wasserzeichen.py``).
- `wasserzeichen_zeichner(text, winkel, farbe)`
- `plus_zeichner(beschriftung)` — Kachel „Hinzufügen“: großes graues Plus auf hellem Feld.
- `deckblatt_zeichner(vorlage)` — Die Deckblätter aus ``editor.dokument.einfuegen.DECKBLATT_VORLAGEN`` im Kleinen: Titel als dicker Balken, Angaben als dünne Zeilen.
- `raender_zeichner(oben, unten, links, rechts)` — Blatt mit dem Satzspiegel als Rahmen (Seitenlayout ▸ Ränder); die Maße in mm, Blatt A4.
- `format_zeichner(quer)` — Hoch- oder Querformat: ein Blatt mit gestrichelter Mittellinie.
- `papier_zeichner()` — Blatt mit Eselsohr (Seitenlayout ▸ Größe).
- `textrichtung_zeichner(art)` — Kästchen mit „ABC“ in der jeweiligen Richtung: "waagerecht", "senkrecht_rl", "senkrecht_lr", "dreh90", "dreh270", "asiatisch270".

### `vcl/qt/widgets/bausteine/symbole/medien/umbruch_symbole.py`

Die Bildchen für den Textumbruch um ein Bild (wie in der Vorlage): Textzeilen in Grau, das Bild als blaues Feld.

- `umbruch_zeichner(art)`

## `vcl/qt/widgets/bausteine/symbole/piktogramme`

### `vcl/qt/widgets/bausteine/symbole/piktogramme/__init__.py`

Piktogramme (Symbole) der Oberfläche.


### `vcl/qt/widgets/bausteine/symbole/piktogramme/piktogramme.py`

Der Piktogramm-Katalog (Name → 24×24-Pfad) und das Bild eines Piktogramms — neutral, ohne Oberfläche.

- `katalog()` — Alle 1800 Lucide-Symbole (Name → 24×24-Pfad) — für Piktogramm einfügen und Symbol austauschen.
- `katalog_bild(name, px, farbe, strich)`

## `vcl/qt/widgets/bausteine/tastaturnavigation`

### `vcl/qt/widgets/bausteine/tastaturnavigation/__init__.py`

Tastenkürzel der Oberfläche.


### `vcl/qt/widgets/bausteine/tastaturnavigation/kuerzel.py`

Tastenkürzel — eine Tabelle für die Hilfe und für die Kürzel, die nicht an einer Aktion des Fensters hängen.

- `als_markdown()` — Die Tabelle als Markdown — das zeigt der Hilfe-Dialog über ``QTextBrowser.setMarkdown``.

## `vcl/qt/widgets/bausteine/zustaende/geruest`

### `vcl/qt/widgets/bausteine/zustaende/geruest/__init__.py`

Unterpaket ``geruest`` von ``oberflaeche.baukasten``.


### `vcl/qt/widgets/bausteine/zustaende/geruest/abschnitt_gruppe.py`

Aufklappbare Abschnitte als Gruppe: höchstens einer ist offen.

- **class `EinzelOffen`**
  - `__init__(*abschnitte)`
  - `_geoeffnet(offen)`
  - `schliesse_alle()`

### `vcl/qt/widgets/bausteine/zustaende/geruest/befehlsseite.py`

Befehlsseite — eine Seite aus Titel, Gruppen und Befehlsknöpfen, vollständig aus einer Beschreibung gebaut.

- `zurueck_knopf(titel, zurueck)` — Der Rückweg einer Unterseite oder Ansicht: Pfeil nach links mit dem Namen der Seite — EIN Knopf für Optionen, Handbuch und jede Unterseite.
- `seitentitel(v, titel, zurueck)` — Die Titelzeile einer Seite. Mit ``zurueck`` ist sie der Rückweg-Knopf (Unterseite), sonst die schlichte Überschrift (Seite aus dem Menü).
- `seitenrahmen(titel, zurueck)` — Leere, scrollbare Seite mit Titelzeile — der Boden für jede Seite der Datei-Ansicht. ``zurueck``: siehe ``seitentitel``.
- `gruppenkopf(v, name, hinweis)`
- `befehlsknopf(v, spec, ausloeser, aktiv)`
- `befehlsseite(beschreibung, ausloeser, aktiv, zurueck)`
- `inhaltsseite(titel, inhalt, scrollen, zurueck)` — Seite mit Titel, deren Inhalt ein fertiges Widget aus einem Fachmodul ist (z. B. die Tastenkürzel). ``scrollen=False``: der Inhalt scrollt selbst.

### `vcl/qt/widgets/bausteine/zustaende/geruest/einklappgruppe.py`

Eingeklappte Gruppe („Weitere Einstellungen“): ein Knopf mit Pfeil, darunter der Inhalt, der erst auf Wunsch aufgeht.

- **class `EinklappGruppe`**(QWidget) — Knopf plus Inhalt. Der Inhalt kommt in ``innen`` (ein ``RasterSpalte``).
  - `__init__(titel, parent)`
  - `_zeigen(offen)`
  - `ausklappen(offen)`
  - `ist_offen()`

### `vcl/qt/widgets/bausteine/zustaende/geruest/fenster_stapel.py`

Fenster in einem Fenster: Unterfenster öffnen sich als Seite im selben Fenster statt als neues Fenster darüber.

- **class `FensterStapel`**(QDialog)
  - `__init__(wurzel, parent)`
  - `oeffne(d, fertig)` — Ein Fenster als oberste Seite einlegen; ``fertig()`` wird nach „OK“ gerufen.
  - `_beendet(d, ergebnis)`
  - `_zurueck()`
  - `_kopf_neu()`
- `ausfuehren(d)` — ``d`` als oberstes Fenster eines Stapels zeigen und warten (wie ``d.exec()``): seine Unterfenster öffnen sich als Seiten im selben Fenster.
- `stapel_von(w)`
- `zeige_unter(elter, d, fertig)` — ``d`` als Unterfenster von ``elter`` zeigen; ``fertig()`` läuft nach „OK“. Im ``FensterStapel`` als Seite, sonst als Fenster mit ``exec``.

### `vcl/qt/widgets/bausteine/zustaende/geruest/kachelraster.py`

Responsives Dashboard-Kachelraster auf der zentralen Grid-Fabrik.

- **class `Kachelraster`**(QWidget)
  - `__init__(parent)`
  - `hinzu(kachel, ganze_breite)`
  - `_spaltenzahl()`
  - `_ordnen(force)`
  - `resizeEvent(e)`

### `vcl/qt/widgets/bausteine/zustaende/geruest/module.py`

Modulregister — jedes Modul meldet sich selbst an; Rahmen (Dashboards, Fenster) fragen das Register, statt Listen zu führen.

- **class `Modul`**(NamedTuple)
- `anmelden(bereich, schluessel, titel, bauer, rang)`
- `liste(bereich)`

### `vcl/qt/widgets/bausteine/zustaende/geruest/panel_rahmen.py`

Rahmen eines Feldes in einer Seitenleiste: Titel, davor/dahinter Knöpfe, ein Menü (⋯ oder ⚙) und ✕ zum Schließen; darunter der Inhalt.

- `panel_kopf(*teile, dehnen)` — Die Kopfzeile aller Seitenleistenfenster samt Trennlinie darunter: ``teile`` von links nach rechts.
- `_knopf(symbol, tipp)`
- **class `PanelRahmen`**(QWidget)
  - `__init__(titel, menue_zeichen, menue, knoepfe, schliessbar, titel_teile)` — ``knoepfe``: Folge von (Lucide-Name oder Text, Tooltip, Funktion) — stehen vor dem Menü.
  - `showEvent(e)` — Beim ersten Anzeigen: aufeinanderfolgende kurze Ankreuzfelder, Optionen und Knöpfe einer Gitterspalte kommen ins ``KartenRaster``.
- `rollflaeche(inhalt, *, immer)` — Der Rollbereich in Seitenleisten-Panels: ohne Rahmen, nie seitlich rollend, Rollbalken nach Bedarf — mit ``immer=True`` steht er immer

### `vcl/qt/widgets/bausteine/zustaende/geruest/rollen.py`

Layout-Rollen — die EINE Stelle, an der Ränder und Abstände festgelegt werden.

- `anwenden(lay, rolle)` — Ränder UND Abstand der Rolle auf ein vorhandenes Layout anwenden.
- `spalte(rolle, eltern)` — Gitterspalte (Elemente untereinander) mit den Rändern und Abständen der Rolle.
- `reihe(rolle, eltern)` — Gitterzeile (Elemente nebeneinander) mit den Rändern und Abständen der Rolle.
- `raender(layout, rolle)` — Nur die Ränder der Rolle auf ein vorhandenes Layout (z. B. ``widget.layout()``) anwenden.
- `rand(rolle)`

### `vcl/qt/widgets/bausteine/zustaende/geruest/schmal.py`

Ein Fenster auf eine schmale Breite bringen (Seitenleiste), ohne dass etwas abgeschnitten wird oder seitlich gerollt werden muss.

- `_alle_layouts(w)`
- `_breite(l)`
- `_zeile_zu_fluss(l)`
- `_abstand(g)`
- `_tabelle_umbrechen(g, avail)`
- `_spalten_umbrechen(g, zeilen, avail)` — So viele Spalten nebeneinander, wie hineinpassen; der Rest darunter.
- `_zeile_einheiten(items)` — Beschriftung und das folgende Feld bleiben zusammen (eine Einheit).
- `_zeilen_umbrechen(g, zeilen, avail)` — Jede Zeile läuft über mehrere Gitterzeilen, wenn sie nicht passt.
- **class `_Umbruchtext`**(QLabel) — Der Text neben einem Ankreuzfeld, mit Zeilenumbruch; ein Klick darauf schaltet das Feld wie sonst der Text.
  - `__init__(knopf, text)`
  - `eventFilter(obj, ev)`
  - `mouseReleaseEvent(ev)`
- `_knopf_umbrechen(l, k)`
- `_nein(l)` — Ein Layout (oder eines darüber), das nicht umbrechen soll: ``layout.setProperty("schmal_nein", True)``.
- `_beschriftungen_umbrechen(d, breite)` — Lange Texte laufen in die nächste Zeile statt über den Rand.
- `_kontrollfelder_umbrechen(l, breite)`
- `_layout_umbrechen(l, breite)`
- `schmal_machen(d, breite)` — Alles in ``d``, was breiter als ``breite`` Pixel ist, umbrechen.
- `_breite_gitter(g)`

### `vcl/qt/widgets/bausteine/zustaende/geruest/spalten.py`

Zweispalter: links Navigation/Blatt/Liste, rechts Inhalt — der eine Baustein für alle zweispaltigen Seiten.

- **class `ZweiSpalter`**(QWidget) — ``links``/``rechts``: beliebige Widgets. ``breit_ab``: Breite, ab der sie nebeneinander stehen (``0`` = immer nebeneinander,
  - `__init__(links, rechts, *, breit_ab, links_breite, oben, breit_stretch, gestapelt_stretch, raender_breit, raender_gestapelt, abstand, parent)`
  - `anordnen(breit)` — Setzt Richtung, Reihenfolge, Ränder und Breite neu; bei gleichem Zustand geschieht nichts.
  - `resizeEvent(e)`

### `vcl/qt/widgets/bausteine/zustaende/geruest/werkbank.py`

Werkbank: die Funktionen eines Reiters der Schreibhilfe als große, selbsterklärende Zeilen (Symbol, Name, Hinweis, Tastenkürzel, bei Schaltern „an/aus“).

- **class `FunktionsZeile`**(QFrame) — Eine große, anklickbare Zeile; mit Tastatur bedienbar (Tab, Leertaste oder Eingabe) und mit Fokusrahmen.
  - `__init__(f, fenster)`
  - `mouseReleaseEvent(e)`
  - `keyPressEvent(e)`
  - `_los()`
  - `_in_navigation()`
  - `_beschreibung(an)` — Was ein Bildschirmleser zusätzlich zum Namen hört: Art, Zustand, Hinweis, Kürzel.
  - `aktualisieren()`
- **class `Werkbank`**(QScrollArea) — Die Zeilen eines Reiters; ``oben`` (optional) ist ein Widget über den Zeilen, etwa ein Hinweis.
  - `__init__(fenster, reiter, oben, nur, ohne)`
  - `aktualisieren()`

### `vcl/qt/widgets/bausteine/zustaende/geruest/zugaenglichkeit.py`

Zugängliche Namen für Knöpfe ohne eigenen Namen (Screenreader, Sprachsteuerung).

- `name_fuer(knopf)` — Der Name, den ein Screenreader für diesen Knopf lesen soll: Text, sonst Tooltip, ohne Tastenkombination und Erklärung.
- **class `NamenFilter`**(QObject) — Setzt beim ersten Anzeigen eines Knopfes den zugänglichen Namen, wenn noch keiner gesetzt ist.
  - `eventFilter(obj, ev)`
  - `einhaengen(app)`

### `vcl/qt/widgets/bausteine/zustaende/geruest/zusatz_panel.py`

Zusatzfenster in der Seitenleiste: ein Fenster (zum Beispiel „Nummerierung und Aufzählungszeichen“) öffnet sich nicht über dem Text, sondern als Seite

- **class `_Seite`**(QWidget) — Eine Seite des Panels: oben der Inhalt des Fensters (rollt bei Bedarf, nie seitlich, steht oben in seiner natürlichen Höhe),
  - `__init__(d)`
  - `_anheften(d)` — Die Knopfzeile des Fensters aus seinem Layout nehmen (sie bleibt mit dem Fenster verbunden).
  - `freigeben()` — Fenster wieder aus der Seite lösen (der Aufrufer liest danach noch Werte aus ihm).
- `zusatz_knopf(symbol, tipp, aktion, name)` — Ein Knopf der Titelzeile (Zurück, Schließen, Anheften): flach, mit Symbol aus ``icons``.
- `zusatz_kopf(*teile)` — Die Titelzeile der Seitenleistenfenster samt Linie darunter: ``teile`` von links nach rechts; das erste QLabel/der Titel nimmt den freien Platz.
- **class `ZusatzPanel`**(QWidget) — Die Seite in der Seitenleiste. Unterfenster (``zeige_unter``) legen sich als weitere Seite darüber, mit „← Zurück“.
  - `__init__()`
  - `oeffne(d, fertig)`
  - `_beendet(d, ergebnis)`
  - `unter_ausfuehren(d)` — Ein weiteres Fenster als Seite über die offene legen und warten (wie ``exec``): zum Beispiel „Farben“ aus „Rahmen und Schattierung“.
  - `_zurueck()`
  - `_schliessen()`
  - `oberste_schliessen()` — Die oberste Seite schließen, wie der Knopf „Schließen“ der Titelzeile (für den Knopf der Unterfunktion in der Randleiste).
  - `_kopf_neu()`
  - `raeumen()`
- `ausfuehren_in(seite, d, vorher, nachher)` — ``d`` als unterste Seite von ``seite`` zeigen und warten (wie ``d.exec()``). ``vorher()`` zeigt die Seitenleiste, ``nachher()`` stellt sie zurück.
- `ausfuehren_im_stapel(stapel, d, breite, hoehe)` — ``d`` als Seite in einem anderen Stapel zeigen und warten (wie ``d.exec()``) — zum Beispiel in der linken Seitenleiste, damit ein
- `leiste_fuer(d)` — Die Seitenleiste, in der ``d`` sich zeigen soll — oder None (dann wie bisher als Fenster): Panels aus, kein Hauptfenster, oder ein anderes Fenster hält schon den Fokus.
- **class `PanelFaehig`** — Zusatzfenster (Einstellungen, die man selten braucht): ``exec()`` zeigt sie in der Seitenleiste statt über dem Text.
  - `exec()`

## `vcl/qt/widgets/bausteine/zustaende/pruefung`

### `vcl/qt/widgets/bausteine/zustaende/pruefung/__init__.py`

Prüfungen der Darstellung (Wächter); sie lesen nur Quelltext und importieren nichts aus Qt.


### `vcl/qt/widgets/bausteine/zustaende/pruefung/darstellung_waechter.py`

Wächter der Darstellung: findet in den Dateien der Oberfläche alles, was sein Aussehen selbst festlegt, statt es aus dem Baukasten zu beziehen.

- `_name(n)`
- `_zahlen(n)` — Enthält der Ausdruck eine Zahl außer 0, 1, -1? Halbieren (``/ 2``, ``// 2``) zählt nicht.
- `_ist_text(n)`
- `_mass_argumente(name, n)` — Die Argumente, die ein Maß tragen: bei ``QPen`` die Breite, bei ``drawRoundedRect`` die Radien, bei ``QFont`` die Größe, sonst alle.
- `_text_konstanten(baum)`
- `stellen(baum)` — Alle Stellen einer Datei, die ihre Darstellung selbst festlegen: (Zeile, Art).
- `pruefe_alles()` — Datei (relativ zu ``src/``) → ihre Stellen; nur Dateien mit mindestens einer Stelle.

## `vcl/qt/widgets/dialoge`

### `vcl/qt/widgets/dialoge/__init__.py`

Paket.


### `vcl/qt/widgets/dialoge/bild_groesse_dialog.py`

Bild groesse dialog: aus ``vcl.qt.widgets.dialoge.dokument_dialoge`` herausgelöst.

- **class `BildGroesseDialog`**(PanelFaehig, QDialog)
  - `__init__(breite_px, hoehe_px, parent)`
  - `_b(v)`
  - `_h(v)`
  - `breite_px()`
  - `hoehe_px()`

### `vcl/qt/widgets/dialoge/dokument_dialoge.py`

- **class `PageSetupDialog`**(PanelFaehig, QDialog)
  - `__init__(page, parent)`
  - `result_page()`
  - `accept()`
- **class `HeaderFooterDialog`**(PanelFaehig, QDialog)
  - `__init__(title, hf, parent)`
  - `value()` — (Text, Ausrichtung) der Zeile.
- **class `BildZuschneidenDialog`**(PanelFaehig, QDialog) — „Bild zuschneiden“: wie viele Bildpunkte links, oben, rechts und unten abgeschnitten werden.
  - `__init__(parent)`
  - `werte()` — (links, oben, rechts, unten) in Bildpunkten.

### `vcl/qt/widgets/dialoge/eigene_zeichnung_dialog.py`

Eigene zeichnung dialog: aus ``vcl.qt.widgets.dialoge.oberflaeche_dialoge`` herausgelöst.

- **class `EigeneZeichnungDialog`**(PanelFaehig, QDialog) — „Eigene Zeichnung …“: eine SVG-Datei oder nur Pfaddaten hineinkopieren; die Vorschau zeichnet beim Tippen mit.
  - `__init__(parent)`
  - `_schau()`
  - `_ok()`

### `vcl/qt/widgets/dialoge/oberflaeche_dialoge.py`

- **class `RegisterAnpassenDialog`**(PanelFaehig, QDialog) — Reiter ein-/ausblenden und umordnen — wie „Menüband anpassen“.
  - `__init__(parent, settings, daten)`
  - `_schieben(d)`
  - `_speichern()`
- **class `SchnellzugriffDialog`**(PanelFaehig, QDialog) — Welche Knöpfe in der Schnellzugriffsleiste neben dem ☰-Menü stehen.
  - `__init__(parent, settings, alle, aktuell)`
  - `_speichern()`
- **class `OberflaecheDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, settings)`
  - `wahl()`

### `vcl/qt/widgets/dialoge/oberflaeche_dialoge_hilfen.py`

Oberflaeche dialoge hilfen: aus ``vcl.qt.widgets.dialoge.oberflaeche_dialoge`` herausgelöst.

- `lade_json(settings, key, standard)`
- `_satz(text, gedaempft)` — Erklärung über den Feldern: bricht um.

### `vcl/qt/widgets/dialoge/optionen.py`

Optionen — das Fenster hinter „☰ Menü ▸ Optionen“ (F9): sechs Seiten in einer flachen Liste, oben eine Suche.

- **class `OptionenAnsicht`**(LesenSeiten, AnsichtSeiten, DateiSeiten, BefehleSeiten, LunivoSeiten, NameKiSeiten, QWidget) — Alle Optionen als Ansicht (Liste und Suche links, Seite rechts) — sie steht in der Datei-Ansicht („☰ Menü ▸ Erweiterte
  - `__init__(fenster, seite)`
  - `eventFilter(obj, ev)`
  - `_erklaere(name)`
  - `gehe_zu(key)` — Eine Seite zeigen; frühere Seitennamen führen auf die neue Seite und klappen dort den passenden Bereich auf.
  - `_index_bauen()`
  - `_suchen(q)`
  - `_springe(it)`
  - `_band_merken()` — Die Änderung steht in den Einstellungen; das Band wird beim Verlassen der Seite neu gebaut (nicht bei jedem Klick).
  - `_band_jetzt(*_a)`
  - `hideEvent(ev)`
- **class `OptionenDialog`**(QDialog) — Die Optionen als eigenes Fenster (für Aufrufe außerhalb der Datei-Ansicht); gleicher Inhalt wie `OptionenAnsicht`.
  - `__init__(fenster, seite)`

### `vcl/qt/widgets/dialoge/symbol_tauschen_dialog.py`

Symbol tauschen dialog: aus ``vcl.qt.widgets.dialoge.oberflaeche_dialoge`` herausgelöst.

- **class `SymbolTauschenDialog`**(PanelFaehig, QDialog) — Ein Symbol austauschen — wie in der ersten Fassung: Getauscht wird die Zeichnung, nicht der Knopf; sie ändert sich überall,
  - `__init__(parent, settings, name)`
  - `_befehle()`
  - `_kopf_zeigen()`
  - `_gitter_zeigen()`
  - `_anwenden(meldung)`
  - `_waehle(katalogname)`
  - `_eigene()`
  - `_dieses_zurueck()`
  - `_alle_zurueck()`
  - `reject()` — Abbrechen (auch Esc und ✕) nimmt zurück, was in diesem Fenster getauscht wurde.

### `vcl/qt/widgets/dialoge/tabellen_eigenschaften_dialog.py`

Tabellen eigenschaften dialog: aus ``vcl.qt.widgets.dialoge.dokument_dialoge`` herausgelöst.

- **class `TabellenEigenschaftenDialog`**(PanelFaehig, QDialog) — „Tabelleneigenschaften“ (Reiter „Tabelle“ und „Spalte und Zelle“). Ändert die Tabelle nicht selbst; der Aufrufer liest ``werte()``
  - `__init__(parent, breite_prozent, ausrichtung, rand, abstand, kopfzeile, *, werte)`
  - `setze(w)`
  - `_sichtbar(*_)`
  - `werte()`

### `vcl/qt/widgets/dialoge/table_dialog.py`

Table dialog: aus ``vcl.qt.widgets.dialoge.dokument_dialoge`` herausgelöst.

- `_titel(text, feld)`
- **class `TableDialog`**(PanelFaehig, QDialog) — „Tabelle einfügen“ wie in der Vorlage: Tabellengröße, Einstellung für optimale Breite, Abmessungen für neue Tabellen speichern.
  - `__init__(parent, vorgabe)`
  - `spaltenbreite_px()` — Feste Breite jeder Spalte in Bildpunkten; None: automatisch (Seitenbreite).

### `vcl/qt/widgets/dialoge/zoom_dialog.py`

Zoom dialog: aus ``vcl.qt.widgets.dialoge.dokument_dialoge`` herausgelöst.

- **class `ZoomDialog`**(PanelFaehig, QDialog) — Ansicht ▸ Zoom: feste Stufen, Seitenbreite, ganze Seite oder eigener Wert.
  - `__init__(parent, aktuell)`
  - `ergebnis()`

## `vcl/qt/widgets/dialoge/dokument`

### `vcl/qt/widgets/dialoge/dokument/__init__.py`

Dokument-, Druck- und Exportbausteine. Tür des Pakets: Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `vcl/qt/widgets/dialoge/dokument/aenderungs_fenster.py`

Vorher/Nachher-Fenster einer KI-Antwort in der Seitenleiste (Einfügen, Ersetzen, Kopieren).

- **class `AenderungsFenster`**(PanelFaehig, QDialog) — ``dienst``: der KI-Dienst; ``nr``: Kennung der Chat-Nachricht (nicht der Index). Aktueller Stand: ``self.lage()`` (= ``dienst.antwort_lage``),
  - `__init__(dienst, nr, parent)`
  - `_bereich(v, titel, *, kopieren)` — Überschrift (bei ``kopieren`` mit Kopier-Symbol rechts in derselben Zeile) und darunter das Feld, das den freien Platz teilt.
  - `passe_an(_breite, hoehe)` — Die Seite nimmt die ganze Höhe der Seitenleiste; die beiden Felder teilen sich, was Überschriften und Knöpfe übrig lassen.
  - `index()`
  - `lage()`
  - `neu_lesen()` — Zustand des Dienstes neu lesen: Texte, Knöpfe, Hinweis. Ist die Antwort nicht mehr im Gespräch, sind die Aktionen gesperrt.
  - `_hinweis(text)`
  - `_trennen(*_)`
  - `_einfuegen()`
  - `_ersetzen()`
  - `_rezension()`
  - `_anwenden(aktion)`

### `vcl/qt/widgets/dialoge/dokument/aenderungs_vorschau.py`

Änderungsvorschau: schreibgeschütztes Feld, das Stücke ``(art, text)`` zeigt — „entfernt“ durchgestrichen, „neu“ unterstrichen, „gleich“ normal.

- `_hinterlegt(farbe)`
- **class `AenderungsVorschau`**(QTextEdit)
  - `__init__(stuecke, *, frei)`
  - `stuecke_setzen(stuecke, markdown)` — ``markdown``: „neu“-Stücke sind Markdown und erscheinen so, wie sie ins Dokument kommen (Überschriften, Listen, Tabellen, Hervorhebungen).
  - `_format(art)`
  - `_markdown_dokument(text)` — Markdown für die Anzeige in diesem Vorschaufeld lesen (nur Darstellung; die Übernahme ins Dokument geht über die zentrale Bearbeitung).
  - `_zeichnen()`
  - `_hoehe()`
  - `resizeEvent(e)`
  - `changeEvent(e)`

### `vcl/qt/widgets/dialoge/dokument/druck_dialog.py`

Das Druckfenster: oben die Reiter „Standard“, „Lunivo-Office“ und „Drucker“, darunter die Vorschau des Blattes (eine Spalte).

- `_kopf(text)`
- `_drucker_liste()`
- `_combo(eintraege, aktuell)`
- **class `_Reiter`**(AngepassteReiter) — Reiter, deren Höhe mit der Breite mitgeht: schmal umbrechen die Beschriftungen, die Seite wird höher (sonst überlappen die Felder).
  - `hasHeightForWidth()`
  - `heightForWidth(w)`
- **class `DruckAnsicht`**(QWidget) — Reiter oben, Vorschau darunter. ``geaendert`` kommt bei jeder Änderung der Wahl.
  - `__init__(seiten, papier_mm, quer, start, *, auswahl, vorschau, parent)`
  - `_angeordnet(breit)`
  - `_standard(s, hoch, quer, auswahl)`
  - `_papier_combo(aktuell)`
  - `_programm(s)`
  - `_druckerseite(s)`
  - `_verdrahten()`
  - `_gleich(von, nach)`
  - `_drucker_gewaehlt(*_)`
  - `drucker_setzen(kopien, beidseitig)` — Nach den Einstellungen des Systems: Kopien und Beidseitig übernehmen.
  - `ergebnis()`
  - `gueltig()` — Ein eigener Seitenbereich muss mindestens eine Seite treffen.
  - `_blatt_mm()`
  - `_blaetter()`
  - `_aenderung()`
  - `_gehe(i)`
  - `_neu_laden()`
  - `_zeichnen(p, r)`
- **class `DruckDialog`**(PanelFaehig, QDialog) — Das Druckfenster mit Knopfzeile: Hilfe links, „Abbrechen“ und „Drucken“ rechts.
  - `__init__(parent, seiten, papier_mm, quer, start, *, auswahl, vorschau, hilfe)`
  - `_pruefen()`
  - `ergebnis()`

### `vcl/qt/widgets/dialoge/dokument/druckvorschau.py`

Die Druckvorschau als ganzes Fenster: oben Drucken…, Blattwechsel, Ansicht (Eine/Zwei/Alle Seiten), Zoom, Einpassen, Vorschau schließen.

- **class `DruckVorschau`**(QDialog)
  - `__init__(parent, quelle)`
  - `_zoomknopf(text, tip, faktor)`
  - `_schritt()`
  - `showEvent(e)`
  - `einpassen()` — Zoom, bei dem die Seiten der Ansicht ganz ins Fenster passen (bei „Alle Seiten“ die Breite einer Seite).
  - `_zoom_setzen(z)`
  - `_gehe(n)`
  - `_aufbauen()`

### `vcl/qt/widgets/dialoge/dokument/eingabe_fenster.py`

Kleine Abfrage in der Seitenleiste: eine Frage, darunter eine Auswahl oder ein Textfeld, unten „Abbrechen“ und „OK“.

- **class `EingabeFenster`**(PanelFaehig, QDialog) — Frage mit Auswahlliste (``eintraege``) oder, ohne Einträge, mit einem Textfeld.
  - `__init__(parent, titel, frage, eintraege, aktuell, text, kennwort, mehrzeilig, datum)`
  - `wert()` — Der gewählte Eintrag oder der getippte Text.
  - `getItem(parent, titel, frage, eintraege, aktuell, bearbeitbar)` — Wie ``QInputDialog.getItem``; (``bearbeitbar`` gibt es nicht — Auswahl nur aus der Liste).
  - `getText(parent, titel, frage, text, kennwort)` — Wie ``QInputDialog.getText``; ``kennwort=True`` zeigt Punkte statt der Zeichen.
  - `getMultiLineText(parent, titel, frage, text)` — Wie ``QInputDialog.getMultiLineText``.
  - `getDatum(parent, titel, frage, datum)` — Ein Datum aus dem Kalender wählen; Rückgabe ``(QDate, ok)``.
  - `zeigeAuswahl(parent, optionen, global_pos, gewaehlt)` — Auswahlfeld im Text: Liste der Möglichkeiten an ``global_pos``; ein Eintrag ruft ``gewaehlt(eintrag)``.
- `_beim_editor_anmelden()` — Der Editor fragt über ``formular.eingabe_anbieter``; er kennt die Oberfläche nicht, hier wird ihm dieses Fenster mitgegeben.

### `vcl/qt/widgets/dialoge/dokument/erstellen_fenster.py`

Basis der Erstellen-Fenster „Schnelle KI-Aktion“ und „Neuen Assistenten erstellen“: Hinweis, Vorlagen-Chips, Name, Prompt, Knopfzeile.

- **class `ErstellenFenster`**(PanelFaehig, QDialog)
  - `__init__(fenster, titel, hinweis, vorlagen_namen, *, meldung, ok_text)`
  - `name_zeile(beschriftung, platzhalter, symbol)` — Namensfeld; mit ``symbol`` (Symbolwahl) steht es links daneben, die Beschriftungen darüber.
  - `prompt_zeile(beschriftung, platzhalter)`
  - `abschliessen()`
  - `vorlage_gewaehlt(i)` — Hier füllt die Unterklasse die Felder aus der Vorlage Nr. ``i``.
  - `_ok()`

### `vcl/qt/widgets/dialoge/dokument/gliederung_anpassen_dialog.py`

Gliederung anpassen dialog: aus ``vcl.qt.widgets.dialoge.dokument.liste_dialog`` herausgelöst.

- **class `GliederungAnpassenDialog`**(PanelFaehig, QDialog) — „Gliederung anpassen“ (auch „Aufzählungszeichen anpassen“): je Ebene Zahlenformat, Zahlenart, Startzahl, Schriftart, Position und Text,
  - `__init__(parent, defn, *, titel)`
  - `_erweitern(an)`
  - `_wechsel(i)`
  - `_lesen()`
  - `_vorher_gewaehlt(_i)`
  - `_pruefen()`
  - `defn()`
  - `_male(p, rect)` — Die neun Ebenen mit ihren Nummern; die gewählte Ebene hat schwarze Linien, die anderen graue (wie in der Vorlage).

### `vcl/qt/widgets/dialoge/dokument/kachel_fueller.py`

Kachel fueller: aus ``vcl.qt.widgets.dialoge.dokument.liste_dialog`` herausgelöst.

- **class `_KachelFueller`**(QObject) — Ein Kachelraster füllt seine Breite mit drei Kacheln je Zeile (Größe folgt der Breite) und ist genau so hoch wie seine Zeilen.
  - `__init__(raster, spalten)`
  - `eventFilter(obj, ev)`
  - `_anpassen()`

### `vcl/qt/widgets/dialoge/dokument/layout_dialog.py`

Das Fenster „Layout“ für Bilder und Formen: Position, Textumbruch, Größe — nach der Vorlage.

- `_combo(eintraege, aktuell)`
- `_zeile(g, _r, radio, *rest)` — Eine Wahlzeile: der Knopf mit seinem Feld, dahinter (falls da) „Beschriftung + Feld“ — nebeneinander oder untereinander, je nach Breite.
- **class `LayoutDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, werte)`
  - `_achse(titel, w, waagerecht)`
  - `_achse_ein(f)` — Nur die Felder der gewählten Zeile sind bedienbar (wie in der Vorlage).
  - `_position(w)`
  - `_umbruch(w)`
  - `_mass(titel, w)`
  - `_groesse(w)`
  - `_orig_anzeigen()`
  - `_skal_nachziehen()` — Die Skalierung in Prozent aus der aktuellen Größe im Verhältnis zur Originalgröße.
  - `_skal_bezug()` — Wovon die Prozente gelten: die Originalgröße des Bildes — oder die Größe beim Öffnen, wenn „Relativ zur Originalbildgröße“ aus ist.
  - `_groesse_geaendert(hoehe)` — Höhe oder Breite getippt: bei gesperrtem Seitenverhältnis zieht das andere Maß mit.
  - `_skal_geaendert(hoehe)`
  - `_zuruecksetzen()`
  - `_pruefen()` — Zeilenumbruch und Abstand zum Text gelten nur bei Quadrat, Passend und Transparent.
  - `_achse_lesen(f)`
  - `_mass_lesen(f)`
  - `werte()`

### `vcl/qt/widgets/dialoge/dokument/layout_dialog_objekt.py`

Das Fenster „Layout“ eines Bildes oder freien Objekts nach der Vorlage (Fotos „Im Textfluss“ und „SmartArt“).

- **class `LayoutDialogObjekt`**(LayoutDialog)
  - `__init__(parent, werte, art)`
  - `_pruefen()`
  - `_abstand_ordnen()`
  - `_relativ_sperren()`
  - `_ohne_original()`
  - `_orig_anzeigen()`
- `layout_dialog_fuer(art)` — Der Fensterbau für die Objektart: ``layout_dialog_fuer(art)(parent, werte)``.

### `vcl/qt/widgets/dialoge/dokument/liste_dialog.py`

- `kachel_bild(spec, groesse)` — Dieselbe Kachel wie im Fenster „Nummerierung und Aufzählungszeichen“, verkleinert für die Auswahl im Band.
- `aufzaehlungen()` — Die Aufzählungsarten der Auswahl: Punkt, Quadrat und die Zeichen ◆ ✤ ➤ ✓ ✧ (wie im Fenster).
- `nummerierungen()`

### `vcl/qt/widgets/dialoge/dokument/liste_dialog_hilfen.py`

Liste dialog hilfen: aus ``vcl.qt.widgets.dialoge.dokument.liste_dialog`` herausgelöst.

- `_rahmen(p, groesse)`
- `_bild(spec, groesse)`
- **class `_Zahlenformat`**(QWidget) — Zahlenformat, Zahlenart, Startzahl und „Schriftart …“ der Nummer — gemeinsam für „Nummerierung anpassen“ und „Gliederung anpassen“.
  - `__init__(tipp, breit)` — ``breit``: die Anordnung der Gliederung (Zahlenformat und Vorlage über die ganze Breite, „Beginnen mit“ in einer eigenen Zeile;
  - `setze(format, stil, start, zeichen)`
  - `_schriftart()`
- `_gl_bild(defn, groesse)` — Kachel einer Gliederung: die Ebenen 1 bis 3 mit ihren Nummern.

### `vcl/qt/widgets/dialoge/dokument/listen_dialog.py`

Listen dialog: aus ``vcl.qt.widgets.dialoge.dokument.liste_dialog`` herausgelöst.

- `benutzerlisten()`
- `_merke(listen)`
- `_raster(eintraege, bild)`
- **class `ListenDialog`**(PanelFaehig, QDialog)
  - `kompakt_machen()` — Für die schmale Seitenleiste: kleinere Kacheln (drei je Zeile), Reiter mit Überlauf hinter „•••“, Fenster ohne feste Größe.
  - `passe_an(breite, hoehe)` — Je breiter die Seitenleiste, desto mehr Kacheln je Zeile (vier bis sechs), damit die Auswahl ohne Rollen auskommt.
  - `__init__(parent, aktuell, *, seite)`
  - `_anfangsauswahl(aktuell, seite)` — Die Auswahl beim Öffnen: das bisherige Format, sonst die Vorgabe des Aufrufs (Aufzählung oder Nummerierung).
  - `_raster_zu(aktuell)` — Das Raster, in dem ein bisheriges Format steht: Gliederung, Aufzählung oder Nummerierung.
  - `_fuelle_benutzer()`
  - `_male(p, rect)`
  - `_eintragen(s)` — Ein selbst angepasstes Format kommt in den Reiter „Nummerierung“ und in die Liste der eigenen Formate.
  - `_eintragen_gl(d, raster)`
  - `_aktuell()`
  - `_auswahl()`
  - `_knoepfe(*_)`
  - `_anpassen()`
  - `_loeschen()`
  - `ergebnis()` — Die gewählte Liste, oder None bei „Kein“.

### `vcl/qt/widgets/dialoge/dokument/nummerierung_anpassen_dialog.py`

Nummerierung anpassen dialog: aus ``vcl.qt.widgets.dialoge.dokument.liste_dialog`` herausgelöst.

- **class `NummerierungAnpassenDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, spec)`
  - `_erweitern(an)`
  - `_pos_neu()`
  - `spec()`
  - `_zeichen()`
  - `_zeichen(w)`
  - `_neu()`
  - `_male(p, rect)` — Vorschau wie in der Vorlage: oben und unten graue Balken, dazwischen drei Nummern mit je zwei schwarzen Zeilen.

### `vcl/qt/widgets/dialoge/dokument/pdf_export.py`

Eingebettete, schrittweise PDF-Exportansicht für Lunivos Datei-Menü.

- `_abschnitt(titel, hilfe, layout)`
- `_einklappen(titel, beschreibung, inhalt, offen)`
- `_kennwort()`
- **class `PdfExportAnsicht`**(QWidget) — PDF-Export als dauerhaft sichtbare zweite Menüspalte, keine separates Dialogfenster.
  - `__init__(parent, start, seiten, aktuelle, markierung, exportieren, zurueck)`
  - `_schutz(s)`
  - `_seiten_schalten(an)`
  - `_durchsuchen()`
  - `ergebnis()`
  - `_ok()`
  - `wahl()`

### `vcl/qt/widgets/dialoge/dokument/positionen.py`

Positionen: aus ``vcl.qt.widgets.dialoge.dokument.liste_dialog`` herausgelöst.

- **class `_Positionen`**(QWidget) — Nummernposition (Ausrichtung der Nummer, Abstand) und Textposition (Tabstopp-Leerstelle nach, Einzug bei) — gemeinsam für
  - `__init__()`
  - `setze(ausr, art, tab, einzug)`
  - `werte()`

### `vcl/qt/widgets/dialoge/dokument/sortieren_dialog.py`

Das Fenster „Text sortieren“ als Baustein (Start ▸ Absatz ▸ Sortieren): ein Hauptschlüssel und bis zu zwei weitere („Anschließend nach“),

- `_feld(w, breite)` — Feldhöhe wie überall; ``breite`` nur für kleine Felder (ein Zeichen), sonst richtet sich das Feld nach dem Gitter.
- **class `SortierOptionenDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, trenner, gross_klein, sprache, nur_spalte)`
  - `trenner()`
- **class `_Schluessel`** — Ein Schlüssel „nach … Typ … Aufsteigend/Absteigend“ im ``FormularGitter`` ``g``: Feld über die Breite, darunter Typ, dann die Richtung.
  - `__init__(g, eltern, mit_keine)`
  - `fuellen(felder)`
  - `_aktiv()`
  - `wert()`
- **class `SortierenDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, texte)`
  - `_aktualisieren()` — Felder gibt es erst, wenn die Absätze durch den Trenner geteilt sind; ohne Felder sind die weiteren Schlüssel und die
  - `_optionen()`
  - `werte()`

### `vcl/qt/widgets/dialoge/dokument/speichern_fenster.py`

Das eine Speichern-Fenster: Orte links, Ordnerinhalt rechts, unten Dateiname und Dateityp.

- `_symbol(name, px)`
- **class `_DateiModell`**(QFileSystemModel) — Dateimodell mit deutschen Spaltenköpfen (Qt liefert sie sonst englisch).
  - `headerData(section, orientation, role)`
- **class `_Symbole`**(QFileIconProvider) — Ordner und Dateien in der Liste mit denselben Liniensymbolen wie der Rest des Fensters.
  - `__init__()`
  - `icon(info)`
- `_ordner(art)`
- **class `SpeichernFenster`**(QDialog) — ``typen``: Liste (Endung, Filtertext) wie („.docx“, „DOCX-Dokument (*.docx)“). ``ergebnis()`` → (Pfad, Endung).
  - `__init__(parent, titel, startpfad, typen, vorwahl, oeffnen, mehrere)`
  - `_bauen_links(titel)` — Links: Titel und Orte.
  - `_bauen_leiste(rv)` — Rechts oben: Zurück/Vor/Hoch, Pfad, Neuer Ordner, Ansichten.
  - `_bauen_ansichten(rv)` — Dateiliste (Baum) und Kacheln im Stapel.
  - `_bauen_unten(rv, name, vorwahl, oeffnen)` — Name und Typ mit den Knöpfen; liefert die beiden Beschriftungen.
  - `_modus_anpassen(l1, l2, oeffnen, mehrere)` — Öffnen (auch mehrere) und Ordner wählen weichen von „Speichern“ ab.
  - `_ort(text, pfad, ic)`
  - `_knopf(ic, tipp, aktion, pruefbar)`
  - `endung()`
  - `gehe_zu(pfad, merken)`
  - `zurueck()`
  - `vor()`
  - `hoch()`
  - `_pfad_zeigen()`
  - `ansicht(nr)`
  - `neuer_ordner()`
  - `_filter_setzen()`
  - `_typ_gewechselt()`
  - `_angeklickt(idx)`
  - `_auswahl_geaendert(*_a)`
  - `_doppelklick(idx)`
  - `zielpfad()` — Pfad aus Ordner und Dateiname; die Endung des gewählten Dateityps gilt (eine andere bekannte wird ersetzt).
  - `speichern()` — Die Eingabe im Namensfeld bestätigen: je nach Art des Fensters Dateien öffnen, einen Ordner wählen oder den Speicherort festlegen.
  - `_warnen(text)`
  - `_hinein(ordner)` — Ein Ordnername wurde eingegeben: hineingehen statt bestätigen.
  - `_oeffnen_bestaetigen(text)`
  - `_ordner_bestaetigen(text)`
  - `_speicherort_bestaetigen(text)`
  - `_ersetzen_erlaubt(pfad)` — Fragt, ob die vorhandene Datei ersetzt werden darf (Vorgabe: Abbrechen).
  - `ergebnis()`
  - `dateien()`
- `speicherort_waehlen(parent, titel, startpfad, typen, vorwahl)` — Öffnet das Speichern-Fenster. → (Pfad mit Endung, Endung) oder None bei Abbruch.
- `ordner_waehlen(parent, titel, startordner)` — Dasselbe Fenster zum Wählen eines Ordners. → Ordner oder None bei Abbruch.
- `datei_waehlen(parent, titel, start, filter_text, mehrere)` — Dasselbe Fenster zum Öffnen. ``filter_text`` im Qt-Stil („Dokumente (*.docx *.odt);;Alle Dateien (*)“).
- `datei_speichern(parent, titel, startpfad, filter_text)` — Speichern mit einem Filter im Qt-Stil („JSON (*.json)“) — für Lunivos eigene Dateien (Sicherungen, Gelerntes …).
- **class `Dateifenster`** — Dieselben Aufrufe wie ``QFileDialog.get…`` (Rückgabe wie dort), aber mit Lunivos eigenem Fenster.
  - `getOpenFileName(parent, titel, start, filter_text, *_a, **_k)`
  - `getOpenFileNames(parent, titel, start, filter_text, *_a, **_k)`
  - `getSaveFileName(parent, titel, start, filter_text, *_a, **_k)`
  - `getExistingDirectory(parent, titel, start, *_a, **_k)`
- `_ordner_name_fragen(parent)` — Kleines Fenster „Neuer Ordner“ in der Größe der übrigen Felder (statt des winzigen Eingabefensters von Qt).

### `vcl/qt/widgets/dialoge/dokument/stimme_dialog.py`

Das Fenster „Stimme und Tempo“ als Baustein: Stimme aus einer ``AuswahlListe``, die den freien Platz füllt, Tempo mit Regler.

- **class `StimmeDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, stimmen, kennung, tempo, bereich)`
  - `passe_an(_breite, hoehe)` — Die Seite nimmt die ganze Höhe der Seitenleiste; die Stimmenliste füllt, was Tempo und Hinweis übrig lassen.
  - `stimme()`
  - `tempo()`

### `vcl/qt/widgets/dialoge/dokument/tabstopp_dialog.py`

Das Fenster „Tabstopps“ als Baustein: Position, Ausrichtung und Füllzeichen festlegen, löschen, alle löschen.

- `aus_absatz(af, dokument)` — Die Tabstopps eines wirksamen Absatzformats (Wörterbuch des Dokumentenmodells) als Liste aus Millimetern, Ausrichtung und Füllzeichen.
- `_text(mm, art, fuell)`
- **class `TabstoppDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, stopps, standard_mm)` — ``standard_mm``: Standardabstand der Tabstopps des Dokuments (``None``: das Feld bleibt weg).
  - `_fuellen()`
  - `_knoepfe(*_)`
  - `_zeile(i)`
  - `festlegen()`
  - `loeschen()`
  - `alle()`
  - `stopps()`
  - `standard_abstand()` — Der Standardabstand in Millimetern (``None``, wenn das Fenster ohne dieses Feld aufgerufen wurde).

### `vcl/qt/widgets/dialoge/dokument/tasten_dialog.py`

Das Fenster „Tastenkombination“ als Baustein: eine Tastenkombination aufnehmen und zuweisen.

- **class `TastenDialog`**(QDialog)
  - `__init__(parent, aktuell, *, belegt)`
  - `taste()`
  - `_pruefen(*_)`

## `vcl/qt/widgets/dialoge/einfuegen`

### `vcl/qt/widgets/dialoge/einfuegen/__init__.py`

Paket.


### `vcl/qt/widgets/dialoge/einfuegen/baustein_dialog.py`

Baustein dialog: aus ``vcl.qt.widgets.dialoge.einfuegen.einfuegen_dialoge`` herausgelöst.

- **class `BausteinDialog`**(PanelFaehig, QDialog) — Textbausteine: links die Liste (mitgelieferte und eigene), rechts die Vorschau; Name und Kürzel oben. „Aus Markierung …“ merkt den markierten Text
  - `__init__(parent, ed)`
  - `_fuellen(wahl)`
  - `_aktuell()`
  - `_zeigen()`
  - `_neu()`
  - `resizeEvent(ev)`
- **class `BausteinDialog`**(PanelFaehig, QDialog) — Textbausteine: links die Liste (mitgelieferte und eigene), rechts die Vorschau; Name und Kürzel oben. „Aus Markierung …“ merkt den markierten Text
  - `__init__(parent, ed)`
  - `_fuellen(wahl)`
  - `_aktuell()`
  - `_zeigen()`
  - `_vorschau_fuellen(absaetze)` — Die Vorschau (ein eigenes Anzeigefeld) mit den Absätzen eines mitgelieferten Bausteins füllen: ``{"runs": [{"t", "fett", "kursiv", …}], "ausr"}``.
  - `_neu()`
  - `_weg()`
  - `_einfuegen()`

### `vcl/qt/widgets/dialoge/einfuegen/bildschirmfoto.py`

Bildschirmfoto: ganzer Bildschirm oder aufgezogener Bereich.

- **class `BereichWahl`**(QWidget) — Vollbild mit eingefrorenem Bildschirm; mit der Maus einen Bereich aufziehen (Esc bricht ab).
  - `__init__(bild)`
  - `paintEvent(ev)`
  - `_quelle(r)`
  - `mousePressEvent(e)`
  - `mouseMoveEvent(e)`
  - `mouseReleaseEvent(e)`
  - `keyPressEvent(e)`

### `vcl/qt/widgets/dialoge/einfuegen/datum_dialog.py`

Datum dialog: aus ``vcl.qt.widgets.dialoge.einfuegen.einfuegen_dialoge`` herausgelöst.

- **class `DatumDialog`**(PanelFaehig, QDialog) — Wie die Vorlage: links „Verfügbare Formate“, rechts „Sprache“, darunter „Automatisch aktualisieren“ (dann als Datumsfeld).
  - `__init__(parent, sprache)`
  - `_loc()`
  - `_fuellen(*_)`
  - `ergebnis()`
  - `feldanweisung()` — Bei „Automatisch aktualisieren“ die Feldanweisung (DATE/TIME), sonst None.
- **class `DatumDialog`**(PanelFaehig, QDialog) — Wie die Vorlage: links „Verfügbare Formate“, rechts „Sprache“, darunter „Automatisch aktualisieren“ (dann als Datumsfeld).
  - `__init__(parent, sprache)`
  - `_loc()`
  - `_fuellen(*_)`
  - `ergebnis()`
  - `feldanweisung()` — Bei „Automatisch aktualisieren“ die Feldanweisung (DATE/TIME), sonst None.

### `vcl/qt/widgets/dialoge/einfuegen/diagramm_daten_dialog.py`

Diagramm daten dialog: aus ``vcl.qt.widgets.dialoge.einfuegen.einfuegen_dialoge`` herausgelöst.

- **class `DiagrammDatenDialog`**(PanelFaehig, QDialog) — Titel und Daten des Diagramms (Unterfenster von „Diagramm einfügen“): erste Spalte Rubriken, weitere Spalten Datenreihen.
  - `__init__(parent, titel, kategorien, reihen)`
  - `_reihe_dazu()`
  - `daten()`
- **class `DiagrammDatenDialog`**(PanelFaehig, QDialog) — Titel und Daten des Diagramms (Unterfenster von „Diagramm einfügen“): erste Spalte Rubriken, weitere Spalten Datenreihen.
  - `__init__(parent, titel, kategorien, reihen)`
  - `_reihe_dazu()`
  - `daten()`

### `vcl/qt/widgets/dialoge/einfuegen/diagramm_fenster.py`

„Diagramm einfügen“ nach Kays Vorlage (einfuegen/07 und Prüfkatalog): links die Diagrammarten mit eigenen Bildchen, oben die

- `art_symbol(sym, px)` — Diagrammart-Symbol aus dem zentralen Lucide-Katalog.
- **class `DiagrammDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, vorhanden)` — ``vorhanden``: Daten eines vorhandenen Diagramms (Diagrammart, Titel, Rubriken, Reihen, Kombination) — dann öffnet das Fenster damit.
  - `_kombi_tabelle()`
  - `_kombi_fuellen()` — Eine Zeile je Datenreihe; Werte aus ``self.kombi``.
  - `_kombi_geaendert(*_)`
  - `kompakt_machen()` — In der Seitenleiste: die Diagrammarten wie in der Vorlage in einer Spalte über der Vorschau (alle sichtbar, ohne Rollbalken),
  - `passe_an(breite, _hoehe)` — Auf die echte Breite der Seitenleiste: zwei Spalten Diagrammarten, Vorschau so breit wie der Platz.
  - `_gruppe(zeile)`
  - `_beispiel_laden(untertyp)`
  - `_vorlagen_hinweis()`
  - `_waehle(untertyp)`
  - `_daten()`
  - `_ist_kombi()`
  - `bild(breite, hoehe)`
  - `daten()`
  - `aktualisieren(*_)`

### `vcl/qt/widgets/dialoge/einfuegen/einfuegen_dialoge.py`

- **class `FormelDialog`**(PanelFaehig, QDialog)
  - `__init__(parent)`
  - `_zeige(*_)`
- **class `DeckblattDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, autor)`
- **class `FormelDialog`**(PanelFaehig, QDialog)
  - `__init__(parent)`
  - `_zeige(*_)`
- **class `DeckblattDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, autor)`

### `vcl/qt/widgets/dialoge/einfuegen/einfuegen_dialoge_hilfen.py`

Einfuegen dialoge hilfen: aus ``vcl.qt.widgets.dialoge.einfuegen.einfuegen_dialoge`` herausgelöst.

- `_ok(dlg)`
- **class `_Vorschau`**(QLabel) — Vorschaubild, das sich der Breite anpasst (in der Seitenleiste kleiner, nie breiter als 460 px).
  - `__init__()`
  - `setze(img)`
  - `_neu()`
  - `resizeEvent(ev)`
- **class `VorschauMixin`**
  - `_vorschau_bauen(layout)`
  - `_zeige(img)`
- `_layout_bildchen(p, r, name)` — Graue Miniatur eines SmartArt-Layouts (selbst gezeichnet, ``oberflaeche/baukasten/dropdown/objektmenues/smartart_menues.py``).
- **class `VorschauMixin`**
  - `_vorschau_bauen(layout)`
  - `_zeige(img)`

### `vcl/qt/widgets/dialoge/einfuegen/einfuegen_fenster.py`

- **class `ZahlDialog`**(PanelFaehig, QDialog) — Feld „Zahl“, darunter die Liste „Zahlentyp“ (wie die Vorlage „Zahl“).
  - `__init__(parent)`
  - `ergebnis()` — Die Zahl im gewählten Typ; ``ValueError`` bei falscher Eingabe.
  - `_pruefen()`
- **class `AutoTextDialog`**(PanelFaehig, QDialog) — „AutoText erstellen“: Name für die Markierung (Vorschlag: ihre ersten Wörter).
  - `__init__(parent, markierung)`
  - `name()`

### `vcl/qt/widgets/dialoge/einfuegen/einfuegen_fenster_hilfen.py`

Einfuegen fenster hilfen: aus ``vcl.qt.widgets.dialoge.einfuegen.einfuegen_fenster`` herausgelöst.

- `_titel(text, feld)`

### `vcl/qt/widgets/dialoge/einfuegen/felder_dialog.py`

Felder dialog: aus ``vcl.qt.widgets.dialoge.einfuegen.einfuegen_fenster`` herausgelöst.

- **class `FelderDialog`**(PanelFaehig, QDialog) — „Felder“ wie in der Vorlage: links „Feld auswählen“ mit den Feldnamen, rechts „Feldeigenschaften“ mit Feldfunktionen,
  - `__init__(parent, kontext)`
  - `kompakt_machen()` — In der Seitenleiste: die Feldnamen als Liste von begrenzter Höhe.
  - `_zeile(schl, text, w, aktiv)`
  - `_box(eintraege, bearbeitbar, daten)`
  - `_assistent_formel(name)`
  - `_assistent_adresse(name)`
  - `_assistent_zahlenformat(name)`
  - `_assistent_seitenverweis(name)`
  - `_assistent_seq(name)`
  - `_assistent_tc(name)`
  - `_assistent_datum(name)`
  - `_assistent_toc(name)`
  - `_assistent_variable(name)`
  - `_assistent_serienfeld(name)`
  - `_assistent_formatvorlage(name)`
  - `_zeigen(name)`
  - `_wert(schl)`
  - `_bauen(*_)` — Feldfunktion aus dem Assistenten (außer bei Formel, die man selbst schreibt).
  - `_formel_format(muster)`
  - `_formel_einsetzen(box)`
  - `_gueltig()`
  - `_pruefen(*_)`
  - `feld()` — (Feldanweisung, Ergebnis); mit „Formatierung beibehalten“ trägt die Anweisung ``\* MERGEFORMAT``.

### `vcl/qt/widgets/dialoge/einfuegen/form_dialog.py`

Form dialog: aus ``vcl.qt.widgets.dialoge.einfuegen.einfuegen_dialoge`` herausgelöst.

- **class `FormDialog`**(PanelFaehig, QDialog, VorschauMixin)
  - `__init__(parent, form)`
  - `bild()`
  - `daten()`
  - `aktualisieren(*_)`
- **class `FormDialog`**(PanelFaehig, QDialog, VorschauMixin)
  - `__init__(parent, form)`
  - `bild()`
  - `daten()`
  - `aktualisieren(*_)`

### `vcl/qt/widgets/dialoge/einfuegen/formular_dialog.py`

Dialog zum Anlegen eines Formularfelds (Textfeld, Auswahlliste, Datum, Kontrollkästchen, Schaltfläche).

- **class `FormFeldDialog`**(PanelFaehig, QDialog)
  - `__init__(fenster, art, bestehend)`
  - `_ok()`
  - `meta()`

### `vcl/qt/widgets/dialoge/einfuegen/hyperlink_dialog.py`

Hyperlink dialog: aus ``vcl.qt.widgets.dialoge.einfuegen.einfuegen_fenster`` herausgelöst.

- **class `HyperlinkDialog`**(PanelFaehig, QDialog) — „Hyperlink“ wie in der Vorlage: links „Link zu“ (Datei oder Webseite, Aktuelles Dokument, E-Mail-Adresse), oben „Anzuzeigender Text“
  - `__init__(parent, *, text, ziele, ordner, adressen)`
  - `_ordner_setzen(pfad)`
  - `_ordner_zeigen(pfad)`
  - `_doppelklick(i)`
  - `_quickinfo()`
  - `art_waehlen(i)`
  - `_pruefen()`
  - `adresse_zu_href(adresse)` — Eingabe → Linkziel: Dateipfad → file://…, „www.…“ → https://…, sonst unverändert.
  - `ergebnis()`

### `vcl/qt/widgets/dialoge/einfuegen/layout_galerie.py`

Layout galerie: aus ``vcl.qt.widgets.dialoge.einfuegen.einfuegen_dialoge`` herausgelöst.

- **class `_LayoutGalerie`**(QWidget) — Galerie der SmartArt-Layouts: Bildchen (selbst gezeichnet) in einem KachelFeld, die Spaltenzahl folgt der Breite.
  - `__init__(namen, zeichner, aktuell)`
  - `_bauen(spalten)`
  - `_klick(name)`
  - `setze(name)`
  - `aktuell()`
  - `resizeEvent(ev)`
- **class `_LayoutGalerie`**(QWidget) — Galerie der SmartArt-Layouts: Bildchen (selbst gezeichnet) in einem KachelFeld, die Spaltenzahl folgt der Breite.
  - `__init__(namen, zeichner, aktuell)`
  - `_bauen(spalten)`
  - `_klick(name)`
  - `setze(name)`
  - `aktuell()`
  - `resizeEvent(ev)`

### `vcl/qt/widgets/dialoge/einfuegen/objekt_dialog.py`

Objekt dialog: aus ``vcl.qt.widgets.dialoge.einfuegen.einfuegen_fenster`` herausgelöst.

- **class `ObjektDialog`**(PanelFaehig, QDialog) — „Objekt einfügen“ wie in der Vorlage. „Neu“ (ein eingebettetes Objekt eines anderen Programms anlegen) kann Lunivo nicht und bleibt grau;
  - `__init__(parent, *, als_symbol, ordner)`
  - `_suchen()`
  - `art()` — "symbol" \| "bild" \| "text" \| "" (keine Datei).
  - `_beschreiben()`

### `vcl/qt/widgets/dialoge/einfuegen/piktogramm_dialog.py`

Piktogramm dialog: aus ``vcl.qt.widgets.dialoge.einfuegen.einfuegen_dialoge`` herausgelöst.

- **class `PiktogrammDialog`**(PanelFaehig, QDialog)
  - `__init__(parent)`
  - `_fuellen(q)`
  - `ergebnis()`
- **class `PiktogrammDialog`**(PanelFaehig, QDialog)
  - `__init__(parent)`
  - `_fuellen(q)`
  - `ergebnis()`

### `vcl/qt/widgets/dialoge/einfuegen/seitenzahl_dialog.py`

Seitenzahl dialog: aus ``vcl.qt.widgets.dialoge.einfuegen.einfuegen_fenster`` herausgelöst.

- **class `SeitenzahlDialog`**(PanelFaehig, QDialog) — „Seitenzahl einfügen“ wie in der Vorlage: Format und Position, Kapitelnummer einbeziehen (Formatvorlage, Trennzeichen, Beispiele),
  - `__init__(parent, page)`
  - `_zustand(*_a)`
  - `werte()`

### `vcl/qt/widgets/dialoge/einfuegen/smart_art_dialog.py`

Smart art dialog: aus ``vcl.qt.widgets.dialoge.einfuegen.einfuegen_dialoge`` herausgelöst.

- **class `SmartArtDialog`**(PanelFaehig, QDialog, VorschauMixin) — SmartArt auswählen (wie in der Vorlage „Grafik auswählen“): Galerie der Layouts, darunter Name, Beschreibung und Vorschau, OK.
  - `__init__(parent, daten)`
  - `layout_()`
  - `_layout(name)`
  - `daten()`
  - `aktualisieren(*_)`
- `_layout_bildchen(p, r, name)` — Graue Miniatur eines SmartArt-Layouts (selbst gezeichnet, ``oberflaeche/baukasten/dropdown/objektmenues/smartart_menues.py``).
- **class `SmartArtDialog`**(PanelFaehig, QDialog, VorschauMixin) — SmartArt auswählen (wie in der Vorlage „Grafik auswählen“): Galerie der Layouts, darunter Name, Beschreibung und Vorschau, OK.
  - `__init__(parent, daten)`
  - `layout_()`
  - `_layout(name)`
  - `daten()`
  - `aktualisieren(*_)`

### `vcl/qt/widgets/dialoge/einfuegen/smartart_dialog_foto.py`

SmartArt-Auswahl nach der Vorlage (Foto „Grafik auswählen“): Reiter „Alle“, große Kacheln, darunter Vorschau mit Name und Beschreibung, ein blauer OK-Knopf.

- `_weg(w)`
- **class `_GrosseGalerie`**(_LayoutGalerie) — Die Layout-Galerie mit Kacheln im Seitenverhältnis des Fotos.
  - `__init__(namen, zeichner, aktuell)`
  - `_bauen(spalten)`
  - `resizeEvent(ev)`
- **class `SmartArtDialogFoto`**(SmartArtDialog)
  - `__init__(parent, daten)`

### `vcl/qt/widgets/dialoge/einfuegen/sonderzeichen_dialog.py`

Sonderzeichen dialog: aus ``vcl.qt.widgets.dialoge.einfuegen.sonderzeichen`` herausgelöst.

- **class `SonderzeichenDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, einfuegen, daten, *, bei_tasten)`
  - `_symbole()`
  - `_schrift_neu(*_)`
  - `_gewaehlt(cp)`
  - `_code_zeigen()`
  - `_code_getippt(text)`
  - `_sonderzeichen()`
  - `_benutzer()`
  - `_breiten()`
  - `resizeEvent(ev)`
  - `showEvent(ev)`
  - `_benutzer_fuellen(wahl)`
  - `_liste_aus_widget()`
  - `_liste_knoepfe()`
  - `_haken(*_)`
  - `_verschieben(schritt)`
  - `_entfernen()`
  - `_zuruecksetzen()`
  - `_taste_festlegen()`
  - `_tasten_melden()`
  - `zeichen_jetzt()` — Das Zeichen, das „Einfügen“ gerade einfügt: je nach Reiter aus Raster, Sonderzeichen oder benutzerdefinierter Liste.
  - `_reiter(i)`
  - `_knoepfe()`
  - `_einfuegen()`
  - `_zu_benutzer()`

### `vcl/qt/widgets/dialoge/einfuegen/sonderzeichen_hilfen.py`

Sonderzeichen hilfen: aus ``vcl.qt.widgets.dialoge.einfuegen.sonderzeichen`` herausgelöst.

- **class `SymbolDaten`** — Zuletzt verwendet, benutzerdefinierte Symbole (Zeichen, Haken) und Tastenkombinationen — in den Einstellungen (``get``/``set``).
  - `__init__(einstellungen, standard, anzahl)`
  - `_lesen(key, leer)`
  - `zuletzt()`
  - `merken(z)`
  - `benutzer()` — Die Liste „Benutzerdefinierte Symbole“ in ihrer Reihenfolge, je Zeichen mit Haken (``True``: in der Klappe zu sehen).
  - `setze_benutzer(liste)`
  - `sichtbar()`
  - `zuruecksetzen()`
  - `tasten()`
  - `setze_tasten(tasten)`
- **class `_Speicher`**
  - `__init__()`
  - `get(key, default)`
  - `set(key, wert)`
- **class `_TastenFenster`**(PanelFaehig, TastenDialog) — „Tastenkombination“ als Seite über dem Fenster „Symbol“.

### `vcl/qt/widgets/dialoge/einfuegen/trenner_dialog.py`

Trenner dialog: aus ``vcl.qt.widgets.dialoge.einfuegen.einfuegen_fenster`` herausgelöst.

- **class `TrennerDialog`**(PanelFaehig, QDialog) — „Text in Tabelle umwandeln“ (mit Spaltenzahl) oder „Tabelle in Text konvertieren“: woran getrennt wird.
  - `__init__(parent, *, zu_tabelle, texte)`
  - `trenner()`
  - `spalten()`
  - `_zaehlen()`

### `vcl/qt/widgets/dialoge/einfuegen/wasserzeichen_fenster.py`

Fenster „Wasserzeichen“ nach der Vorlage: oben Bildwasserzeichen, darunter Textwasserzeichen, Transparenz, rechts die Vorschau

- `_titel(text, feld)`
- `_feld(w, breite)`
- `_lage_vorbelegen(fmt, hz, hm, vt, vm, a, winkel_vorgabe)` — Drehung, waagerechte und senkrechte Lage (Auswahl und mm) eines Bildes oder Textes aus den gespeicherten Angaben.
- **class `WasserzeichenDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, aktuell, page, ordner)`
  - `_lage_felder(g, kuerzel, partner)` — Format, Horizontal und Vertikal (je Liste und Abstand vom Rand).
  - `_vorbelegen(a)`
  - `_art(an, andere)`
  - `_bild_waehlen()`
  - `bild_laden(pfad)`
  - `_zustand(*_a)`
  - `_male(p, r)`
  - `ergebnis()` — Das eingestellte Wasserzeichen; None, wenn keine Art angekreuzt ist (oder kein Bild bzw. kein Text da ist).
  - `bereich()`

### `vcl/qt/widgets/dialoge/einfuegen/word_art_dialog.py`

Word art dialog: aus ``vcl.qt.widgets.dialoge.einfuegen.einfuegen_dialoge`` herausgelöst.

- **class `WordArtDialog`**(PanelFaehig, QDialog, VorschauMixin)
  - `__init__(parent, text, stil, farbe, vorlage)` — ``vorlage``: Nummer eines Galerie-Stils (``E.WORDART_VORLAGEN``); ohne sie gelten ``stil`` und ``farbe``.
  - `vorlage_nr()`
  - `bild()`
  - `aktualisieren(*_)`
- **class `WordArtDialog`**(PanelFaehig, QDialog, VorschauMixin)
  - `__init__(parent, text, stil, farbe, vorlage)` — ``vorlage``: Nummer eines Galerie-Stils (``E.WORDART_VORLAGEN``); ohne sie gelten ``stil`` und ``farbe``.
  - `vorlage_nr()`
  - `bild()`
  - `aktualisieren(*_)`

### `vcl/qt/widgets/dialoge/einfuegen/zeichenraster.py`

Zeichenraster: aus ``vcl.qt.widgets.dialoge.einfuegen.sonderzeichen`` herausgelöst.

- **class `Zeichenraster`**(QWidget) — Zeichen in Zellen, die sich der Breite anpassen: Spaltenzahl = Breite / Zelle, Höhe folgt der Zahl der Zeilen (``heightForWidth``).
  - `__init__(parent)`
  - `setze(zeichen, schrift)`
  - `zeichen()`
  - `waehle(code)`
  - `spalten()`
  - `hasHeightForWidth()`
  - `heightForWidth(breite)`
  - `sizeHint()`
  - `minimumSizeHint()`
  - `zelle_von(i)`
  - `paintEvent(_ev)`
  - `_index_bei(pos)`
  - `mousePressEvent(ev)`
  - `mouseDoubleClickEvent(ev)`
  - `_setze_index(i)`
  - `keyPressEvent(ev)`
  - `focusInEvent(ev)`
  - `focusOutEvent(ev)`

## `vcl/qt/widgets/dialoge/formatierung`

### `vcl/qt/widgets/dialoge/formatierung/__init__.py`

Text- und Objektformatierung.


### `vcl/qt/widgets/dialoge/formatierung/absatz_dialog.py`

Das Fenster „Absatz“ (Einzüge und Abstände, Zeilen- und Seitenumbruch) als Baustein.

- `aus_absatz(af, dokument)` — Die Werte eines wirksamen Absatzformats (Wörterbuch des Dokumentenmodells, siehe ``formatwerte.absatzformat``) für das Fenster (Gegenstück zu
- `werte_von(editor, absatz)` — Die Fensterwerte des Absatzes ``absatz`` im Dokument des Editors.
- `werte_an_marke(editor)` — Die Fensterwerte des Absatzes an der Schreibmarke.
- **class `AbsatzDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, werte, *, umfang)`
  - `setze(w)`
  - `_zeilenart(*_)`
  - `_neu()`
  - `werte()`
  - `_opt()`
  - `_tabstopps()`
  - `_male(p, rect)` — Vorhergehender Absatz (grau), der eigene mit Einzügen und Abständen, folgender Absatz (grau).

### `vcl/qt/widgets/dialoge/formatierung/auto_felder_mixin.py`

Bei „Automatische Füllung“ / „Automatische Linie“ die Felder zeigen, aber grau (nicht bedienbar), wie in der Vorlage.

- **class `AutoFelderMixin`**
  - `_felder_zeigen()`
  - `_auto_gruppe(gruppen, auto)`

### `vcl/qt/widgets/dialoge/formatierung/effekte_drei_mixin.py`

Effekte-Seite mit nur drei Abschnitten (Schatten, Leuchten, Weiche Kanten) — wie die Vorlage des Diagramms.

- **class `NurDreiEffekteMixin`**
  - `_seite_effekte(w)`
  - `alle_zu()`
  - `_teil_in_regler(name)`
  - `_fx_null_schatten()`
  - `_setze_effekte(w)`

### `vcl/qt/widgets/dialoge/formatierung/formatvorlage_dialog.py`

„Neue Formatvorlage“ als Baustein: Eigenschaften (Name, Typ, basiert auf, folgender Absatz), die Formatierungsleiste aus dem Band

- **class `FormatvorlageDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, *, start, vorlagen, name, basis, aendern, belegt, standard_tab_mm)` — ``aendern``: Name einer vorhandenen Vorlage — dann ist es das Fenster „Formatvorlage ändern“ (Name fest).
  - `_bauen_eigenschaften(v, name, namen)`
  - `_bauen_formatierung(v)` — Formatierung (dieselbe Leiste wie im Band) mit Vorschau.
  - `_bauen_fuss(v)` — Zur Vorlage hinzufügen, Format-Menü, Knöpfe.
  - `_anfangswerte(basis, start, namen)` — Beim Ändern einer vorhandenen Vorlage deren Werte übernehmen; liefert (Basis, Startwerte).
  - `_freier_name(wunsch)`
  - `_felder()`
  - `_neu(*_)`
  - `_male(p, rect)` — Vorhergehender Absatz (grau), Beispieltext in der Vorlage, folgender Absatz (grau).
  - `_basis_geaendert()` — Eine andere Basis: ihre Werte sind der neue Ausgangspunkt, was man vorher selbst geändert hat, bleibt dabei nicht stehen.
  - `_pruefen(*_)`
  - `_schriftart()` — Format ▸ Schriftart …: dasselbe Fenster wie im Band, mit allen Feldern; die Vorlage merkt sie sich.
  - `_absatz()` — Format ▸ Absatz …: dasselbe Fenster wie im Band, mit beiden Reitern; die Vorlage merkt sich alle Felder (auch Tabstopps und Umbruchregeln).
  - `_rahmen()` — Format ▸ Rahmen …: das Fenster „Rahmen und Schattierung“ ohne den Reiter Seitenrand (der gehört nicht zu einer Vorlage).
  - `_liste()` — Format ▸ Nummerierung …: dasselbe Fenster wie im Band; die Vorlage merkt sich die gewählte Liste.
  - `_effekte()` — Format ▸ Texteffekte …: Füllung (Farbe der Vorlage, Transparenz) und Kontur.
  - `_tabs()` — Format ▸ Tabstopps …: dasselbe Fenster wie im Absatz; die Vorlage merkt sich die Tabstopps.
  - `_verknuepfung()` — Format ▸ Verknüpfung …: die Tastenkombination, die die Vorlage auf den Absatz anwendet.
  - `_ok()`
  - `ergebnis()` — Name, Basis, folgender Absatz und alle Felder der Vorlage.

### `vcl/qt/widgets/dialoge/formatierung/kanten_flaeche.py`

Kanten flaeche: aus ``vcl.qt.widgets.dialoge.formatierung.rahmen_schattierung`` herausgelöst.

- **class `_KantenFlaeche`**(QWidget) — Die Vorschau mit den Kantenknöpfen um sich (oben, Mitte, unten links daneben; links und rechts darunter). Die Vorschau wächst mit
  - `__init__(vorschau, links, unten_l, unten_r)`
  - `_rand()`
  - `_vorschau_breite(breite)`
  - `_vorschau_hoehe(w)`
  - `hasHeightForWidth()`
  - `heightForWidth(breite)`
  - `sizeHint()`
  - `minimumSizeHint()`
  - `setMaximal(maximal)`
  - `resizeEvent(ev)`
  - `_lege()`

### `vcl/qt/widgets/dialoge/formatierung/objekt_format_panel.py`

Objekt format panel: aus ``vcl.qt.widgets.dialoge.formatierung.objektformat_panel`` herausgelöst.

- **class `ObjektFormatPanel`**(_DreiDUntereinander, TexteffektPanel)
  - `__init__(parent, werte)`
  - `optionen_waehlen(i)` — 0 = Formoptionen (Füllung und Linie, Effekte des Objekts), 1 = Textoptionen (Text im Objekt).
  - `setze_text(werte)` — Die Textoptionen mit den Werten des Textes im Objekt füllen (meldet nichts).
  - `text_werte()`
  - `_tab_icon(t, unterstrichen)` — Die Reiter-Symbole aus dem Katalog (gut sichtbar in beiden Designs): Farbeimer (Füllung und Linie) und Funken (Effekte).
  - `_zusatz_radios(abschnitt)` — Weitere Auswahlpunkte am Ende der Liste („fuell“ oder „linie“).
  - `_zusatz_felder(abschnitt, a)` — Weitere Felder am Ende des Abschnitts („fuell“ oder „linie“).
  - `_seite_fuellung(w)`
  - `_farbe_gewaehlt(c)` — „Keine Farbe“ in der Palette wählt die Füllungsart ohne Farbe (Keine bzw. Automatische Füllung).
  - `_k_breite()`
  - `_k_breite_setzen(pt)`
  - `fuellung_waehlen(art)` — Die Füllungsart wählen („verlauf“, „textur“, „muster“, „bild“ …); die Füllung gilt sofort, die Felder dazu sind bedienbar.
  - `_neu(*_)`
  - `_felder_zeigen()` — Nur die Felder zur gewählten Füllungs- und Linienart zeigen (Keine und Automatisch haben keine weiteren Felder).
  - `_setze_fuellung(w)`
  - `_werte_fuellung()`
  - `_seite_effekte(w)`
  - `_drehung_zuruecksetzen()`
  - `_weich_einschalten()`
  - `_weich_symbol(radius)` — Das Bildchen der Liste: ein Quadrat, dessen Rand mit der Größe weicher wird.
  - `_weich_menue()` — Voreinstellungen als Liste mit Bild und Text: Keine weichen Kanten · 1 · 2,5 · 5 · 10 · 25 · 50 Punkt.
  - `_setze_effekte(w)`
  - `_werte_effekte()`

### `vcl/qt/widgets/dialoge/formatierung/objektformat_panel.py`


### `vcl/qt/widgets/dialoge/formatierung/objektformat_panel_hilfen.py`

Objektformat panel hilfen: aus ``vcl.qt.widgets.dialoge.formatierung.objektformat_panel`` herausgelöst.

- **class `_Felder`**(QWidget) — Eine Gruppe von Feldern im ``FormularGitter`` (Beschriftung über dem Feld), die nur bei passender Füllungs- oder Linienart zu sehen ist.
  - `__init__()`
  - `zeile(text, widget)`
  - `breit(widget)`
- **class `_DreiDUntereinander`** — Für beide Seiten der Effekte (Objekt und Text): Zahlenfelder als Regler mit Wert darüber (ein Schrittfeld zeigt seine Zahl im dunklen Thema nicht)
  - `_schritt_feld(lo, hi, suffix, schritt, nk)`
  - `_seite_effekte(w)`
  - `_abschluss_menue(k)`
  - `_abschluss_setzen(k, art)`
  - `_abschluss_regler(k)` — Wer Breite oder Höhe bewegt, schaltet den Abschluss ein (Rund), wenn er aus war.
  - `_setze_effekte(w)`
  - `_werte_effekte()`
- **class `_TextPanel`**(_DreiDUntereinander, TexteffektPanel) — Die Textoptionen: das Panel der Texteffekte mit dem schmalen 3D-Format.

### `vcl/qt/widgets/dialoge/formatierung/polster_dialog.py`

Polster dialog: aus ``vcl.qt.widgets.dialoge.formatierung.rahmen_schattierung`` herausgelöst.

- **class `_PolsterDialog`**(QDialog) — „Optionen …“ am Absatzrahmen: Abstand des Rahmens vom Text, oben, unten, links und rechts (mit Einheit), dazu eine Vorschau.
  - `__init__(parent, werte, linie)`
  - `werte()`
  - `_male(p, rect)` — Ein Blatt mit Textzeilen; der Rahmen um den Absatz hat die eingestellten Abstände zum Text.

### `vcl/qt/widgets/dialoge/formatierung/rahmen_schattierung.py`

- `_kopf(text)` — Kleine Überschrift über einem Feld — der Baustein ``abschnittstitel``.
- **class `_AbstandDialog`**(QDialog) — „Optionen …“ am Seitenrand: Abstand des Rahmens vom Seitenrand.
  - `__init__(parent, mm)`
  - `wert()`

### `vcl/qt/widgets/dialoge/formatierung/rahmen_schattierung_dialog.py`

Rahmen schattierung dialog: aus ``vcl.qt.widgets.dialoge.formatierung.rahmen_schattierung`` herausgelöst.

- **class `RahmenSchattierungDialog`**(PanelFaehig, QDialog) — Das Fenster „Rahmen und Schattierung“. Die Reiter und ihre Werte stehen oben in der Beschreibung des Bausteins.
  - `__init__(parent, *, rahmen, fuell, muster, seitenrand, mit_seitenrand, fuer, innen_h, seite)`
  - `passe_an(breite, hoehe)` — Vorschau so groß, wie die Seitenleiste Platz hat (neben ihr stehen Farbe und Breite).
  - `rahmen()`
  - `schattierung()` — (Füllfarbe oder None, (Musterschlüssel, Musterfarbe) oder None).
  - `seitenrand()`

### `vcl/qt/widgets/dialoge/formatierung/rahmen_schattierung_hilfen.py`

Rahmen schattierung hilfen: aus ``vcl.qt.widgets.dialoge.formatierung.rahmen_schattierung`` herausgelöst.

- **class `_Vorschau`**(QWidget) — Blatt mit zwei Absätzen aus grauen Zeilen; zeigt Rahmen und Füllung und schaltet Kanten per Klick.
  - `__init__(kanten_klick)`
  - `sizeHint()`
  - `minimumSizeHint()`
  - `_feld()`
  - `paintEvent(_e)`
  - `_luecke(f)`
  - `mousePressEvent(e)`
- `_blatt_vorschau(p, rect)` — Das Blatt der Optionen-Fenster: oben weiß, nach unten vom Feld abgeschnitten, darauf ein Textblock (die erste Zeile eingerückt).

### `vcl/qt/widgets/dialoge/formatierung/rahmen_seite.py`

Rahmen seite: aus ``vcl.qt.widgets.dialoge.formatierung.rahmen_schattierung`` herausgelöst.

- `_einstellung_symbol(art, px)` — Kleines Blatt mit Textzeilen und dem Rahmen, den die Einstellung setzt.
- `_stil_symbol(art, groesse)` — Probe einer Linienart für die Liste „Formatvorlage“.
- `_breite_symbol(pt, groesse)`
- **class `_RahmenSeite`**(QWidget) — Einstellung · Linienart · Farbe · Breite · Vorschau mit Kantenknöpfen · Übernehmen für.
  - `__init__(linie, *, seitenrand, innen_h, fuer, abstand_mm)`
  - `_bauen_einstellung(g)` — Einstellung: eine Reihe Symbole (der Name steht im Tipp), bei Platzmangel in der nächsten Zeile weiter.
  - `_bauen_vorschau(g)` — Vorschau mit Kantenknöpfen (wächst mit der Breite).
  - `_bauen_farbe_breite_art(g, basis)`
  - `_bauen_linienart(g)`
  - `_bauen_fuer(g, fuer, linie)` — Übernehmen für, Optionen.
  - `_anfangswerte(basis)` — Anfangswerte, Verkabelung.
  - `linie_wert()`
  - `_setze_einstellung(art)`
  - `_kante(k, an)`
  - `_zeige_seiten()`
  - `_neu()`
  - `_abstand_vorschau()` — Der Abstand, den die Vorschau des Seitenrahmens zeigt (in mm).
  - `_optionen()`

### `vcl/qt/widgets/dialoge/formatierung/ruby_dialog.py`

Das Fenster „Phonetisches Leitzeichen“ als Baustein: der Text in Teilen (je eine Zeile), zu jedem Teil sein Leittext, dazu Ausrichtung, Abstand, Schrift und Größe.

- **class `RubyDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, teile, schrift)`
  - `_zeile_anhaengen(basis, ruby, wie, an)`
  - `_gewaehlt()`
  - `_gruppieren()`
  - `_mono()`
  - `_alle_weg()`
  - `_standard()`
  - `_alles()`
  - `_zeile_gewaehlt(r, _c, _vr, _vc)`
  - `_feld_geaendert(*_)`
  - `_malen(p, rect)`
  - `zeilen()`

### `vcl/qt/widgets/dialoge/formatierung/schattierung_seite.py`

Schattierung seite: aus ``vcl.qt.widgets.dialoge.formatierung.rahmen_schattierung`` herausgelöst.

- `_muster_symbol(schluessel, px)`
- **class `_SchattierungSeite`**(QWidget) — Ausfüllen (Farbe) · Muster (Art, Farbe) · Vorschau · Übernehmen für.
  - `__init__(fuell, muster, fuer)`
  - `werte()`
  - `_neu()`

### `vcl/qt/widgets/dialoge/formatierung/schreibweise_dialog.py`

Das Fenster „Groß-/Kleinschreibung“ als Baustein: eine der fünf Arten wählen.

- **class `SchreibweiseDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, art)`
  - `art()`

### `vcl/qt/widgets/dialoge/formatierung/schriftart_dialog.py`

Das Fenster „Schriftart“ (Karteireiter Schriftart und Zeichenabstand) als Baustein.

- `zeichen_waehlen(parent, zeichen)` — Das Schriftart-Fenster für Nummern und Vorlagen. → die gewählten Werte (alle Felder von ``ZEICHEN``) oder None bei „Abbrechen“.
- `_schrift_combo(thema)` — Schriftauswahl; ``thema``: Einträge wie „+Textkörper“ davor (die Vorgabe des Dokuments, hier: keine bestimmte Schrift).
- `_schnitt_combo()`
- `_ueberschrift(text)`
- **class `SchriftartDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, werte, *, umfang)`
  - `_schnitt_setzen(c, fett, kursiv)`
  - `_schnitt_lesen(t)`
  - `_groesse_lesen(t)`
  - `_groesse_setzen(c, g)`
  - `setze(w)`
  - `werte()`
  - `_texteffekte()`
  - `_standard()` — „Standard …“: diese Schrift gilt künftig für neue Dokumente (der Aufrufer speichert sie).
  - `_neu()`
  - `_male(p, rect)`

### `vcl/qt/widgets/dialoge/formatierung/seiten_optionen_dialog.py`

Seiten optionen dialog: aus ``vcl.qt.widgets.dialoge.formatierung.rahmen_schattierung`` herausgelöst.

- **class `_SeitenOptionenDialog`**(QDialog) — „Optionen …“ am Seitenrand: Abstand (vom Text oder vom Seitenrand), „Gemessen von“, die vier Optionen und eine Vorschau der Seite.
  - `__init__(parent, w, linie)`
  - `_messen(*_)`
  - `werte()`
  - `_male(p, rect)` — Ein Blatt mit Text; der Rahmen liegt je nach „Gemessen von“ um den Text oder am Blattrand.

### `vcl/qt/widgets/dialoge/formatierung/text_format.py`

Textformat-Bausteine: Schriftname, Größe, Fett, Kursiv, Ausrichtung, Zeilenabstand — so wie im Band (Start ▸ Schriftart, Absatz).

- `schrift_feld(combo, variante)` — Das Feld für den Schriftnamen (im Band mit Live-Vorschau, im Fenster ohne).
- `groesse_feld(combo, variante)` — Das Feld für die Schriftgröße: zum Tippen und mit der Liste der üblichen Größen.
- `text_knopf(symbol, tipp)` — F, K oder U als Knopf zum Ein-/Ausschalten, in dem Schnitt, den er bedeutet (wie im Band).
- `ausrichtung_knoepfe()` — Linksbündig, Zentriert, Rechtsbündig, Blocksatz — gleiche Symbole und Namen wie im Band; immer höchstens einer gewählt.
- `_zeilen_symbol(abstand)`
- `_abstand_symbol(mehr)`
- `_einzug_symbol(mehr)`
- **class `TextFormatLeiste`**(QWidget) — Zwei Zeilen wie im Band: Schrift, Größe, Fett, Kursiv · Ausrichtung (und mit ``absatz=True`` Zeilenabstand, Absatzabstand und
  - `__init__(parent, *, absatz)`
  - `_trenner()`
  - `_aktion(name, symbol, fn)`
  - `_ausrichtung(schl, an)`
  - `_zeilenabstand(f, an)`
  - `_zeige_zeilen()`
  - `_abstand(delta)`
  - `_einzug(delta)`
  - `werte()`
  - `setze(d)` — Alle Felder auf die Werte einer Vorlage stellen (ohne ``geaendert`` zu melden).
- `zu_zeichen(w)` — Die Werte eines Zeichenfensters als Änderung des Zeichenformats im Dokumentenmodell (Wörterbuch; ``None`` nimmt ein Merkmal weg).
- `aus_zeichen(z, standard_schrift, standard_groesse)` — Die Werte eines Zeichenformats des Dokumentenmodells (zum Vorbelegen eines Zeichenfensters).
- `zeichne_absaetze(p, rect, absaetze, mittig)` — Absätze (Absatzformat, Zeichenformat — beides Wörterbücher des Dokumentenmodells —, Text) in ein Rechteck zeichnen: die Vorschau der

### `vcl/qt/widgets/dialoge/formatierung/text_fuellarten_mixin.py`

Textfüllung der Diagramm-Textoptionen mit fünf Arten wie in der Vorlage: Keine Füllung · Einfarbige Füllung · Farbverlauf · Bild- oder Texturfüllung · Musterfüllung.

- **class `TextFuellartenMixin`**
  - `_text_fuellarten_bauen()`
  - `_pinsel_wahl(art)` — Ein Feld einer neuen Art wurde bedient: damit ist diese Art gewählt.
  - `_bild_waehlen()`
  - `_sichtbar()`
  - `_setze_fuellung(w)`
  - `werte()`

### `vcl/qt/widgets/dialoge/formatierung/texteffekt_dialog.py`

- **class `TexteffektDialog`**(PanelFaehig, QDialog) — Das Fenster „Texteffekte formatieren“: das Panel mit „OK“ (wie in der Vorlage; das Schließen-Kreuz bricht ab). Felder des Panels sind hier erreichbar.
  - `__init__(parent, werte)`
  - `passe_an(breite, hoehe)` — Die Seite nimmt die ganze Höhe der Seitenleiste: die Abschnitte rollen sonst in einem winzigen Streifen.
  - `__getattr__(name)`

### `vcl/qt/widgets/dialoge/formatierung/texteffekt_dialog_hilfen.py`

Texteffekt dialog hilfen: aus ``vcl.qt.widgets.dialoge.formatierung.texteffekt_dialog`` herausgelöst.

- `seitengitter(widget)` — Das ``FormularGitter`` der Seitenleiste „Formatierung“: Beschriftungen links, alle Felder in einer gleich breiten Spalte rechts.
- **class `_Pfeil`**(QToolButton) — Der Pfeil vor einer Abschnittsüberschrift: schaltet um wie ein Umschaltknopf (``setChecked``, ``toggled``), zeigt aber keinen Knopfrahmen.
  - `__init__()`
  - `isChecked()`
  - `setChecked(an)`
  - `toggle()`
- **class `Abschnitt`**(QWidget) — Aufklappbarer Abschnitt: Pfeil und Überschrift in Großbuchstaben links, optional ein Bedienelement rechts (z. B. die Voreinstellung).
  - `__init__(titel, rechts)`
  - `_umschalten(an)`
  - `kopffeld(widget, text)` — Das Menü des Abschnitts (Voreinstellung, Farbe) rechts im Kopf, in der Breite der Feldspalte darunter.
  - `zeile(text, widget)`
  - `auswahl(*radios)` — Auswahlpunkte (Füllungsart, Linienart) ordentlich untereinander, eine je Zeile.
  - `breit(widget)`

### `vcl/qt/widgets/dialoge/formatierung/texteffekt_panel.py`

Texteffekt panel: aus ``vcl.qt.widgets.dialoge.formatierung.texteffekt_dialog`` herausgelöst.

- `_linien_icon(art, form, groesse)` — Kachel der Linienauswahl: eine Linie in Strichart und Form.
- **class `TexteffektPanel`**(QWidget)
  - `__init__(parent, werte)`
  - `_scroll(seite)`
  - `_tab_icon(t, unterstrichen)`
  - `_seite_fuellung(w)`
  - `_kopffarbe(c)` — Die Farbe im Kopf der Textfüllung: „Keine Füllung“ oder eine einfarbige Füllung.
  - `_kopf_verlauf(farbe)` — „Graduelle Füllung“ im Farbmenü: Farbverlauf von hell nach dunkel in dieser Farbe.
  - `_linien_auswahl()`
  - `_linie_gewaehlt(schluessel)`
  - `_voreinstellungs_knopf(text)`
  - `_seite_effekte(w)`
  - `_schritt_feld(lo, hi, suffix, schritt, nk)` — Zahlenfeld mit Minus und Plus an den Seiten (wie die Größenfelder im 3D-Format der Vorlage).
  - `_zweier(*teile)`
  - `_d3_zuruecksetzen()`
  - `_menue_zeigen(m, knopf)`
  - `_schatten_auswahl()`
  - `_refl_auswahl()`
  - `_leucht_auswahl()`
  - `_material_auswahl()`
  - `_licht_auswahl()`
  - `_setze_material(material, licht)`
  - `_setze_teil(name, wert, text)` — Eine Voreinstellung übernehmen: die Regler zeigen ihre Werte.
  - `_teil_in_regler(name)`
  - `setze(w)` — Werte ins Panel schreiben (ohne ``geaendert`` zu melden).
  - `_setze(w)`
  - `_setze_fuellung(w)`
  - `_setze_effekte(w)`
  - `werte()`
  - `_werte_fuellung()` — (Werte der Füllung und Kontur, zusätzliche Schlüssel dazu: Verlauf, Konturverlauf, Konturform).
  - `_werte_effekte()` — Schatten, Reflektion, Leuchten und 3D mit den Werten der Regler (gemeinsam für Text und Objekte).
  - `_einschalten(name)` — Ein Regler eines Effekts wurde bewegt: der Effekt ist damit an (mit den Werten, die die Regler zeigen).
  - `_sichtbar()` — Nur die Felder zeigen, die zur gewählten Füllung und Linie gehören (spart Höhe in der Seitenleiste). Das Objekt-Panel baut die Seite selbst und hat sie nicht.
  - `_neu(*_)`
  - `_melden()`
  - `_male(p, rect)`

### `vcl/qt/widgets/dialoge/formatierung/textfeld_abschnitt.py`

Abschnitt „AUSRICHTUNG“ der Seite „Textfeld“ (Textoptionen eines Diagrammteils) — nach der Vorlage.

- `_still(x, wert, setter)`
- **class `TextfeldAbschnitt`**(Abschnitt)
  - `__init__(parent)`
  - `freigeben(raender, gerade)`
  - `setze(feld)` — Ohne Meldung.
  - `werte()`

### `vcl/qt/widgets/dialoge/formatierung/umschlossen_dialog.py`

Das Fenster „Eingeschlossene Zeichen“ als Baustein: Vorlage (Ohne, Text reduzieren, Symbol erweitern), Text und Form (Kreis, Quadrat, Dreieck, Raute).

- `form_bild(form, px, gross, text)` — Die Form als kleines Bild (für die Liste) oder, mit ``text``, als Beispiel für die Vorlage.
- `_vorlagenbild(vorlage)`
- **class `UmschlosseneZeichenDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, text, form, vorlage)`
  - `werte()`

## `vcl/qt/widgets/dialoge/ki`

### `vcl/qt/widgets/dialoge/ki/__init__.py`

Paket.


### `vcl/qt/widgets/dialoge/ki/dokumente_panel.py`

Dokumente panel: aus ``vcl.qt.widgets.dialoge.ki.ki_einstellungen_panels`` herausgelöst.

- **class `DokumentePanel`**(QWidget)
  - `__init__(konfig)`
  - `ordner()`
  - `_stand_zeigen()`
  - `_neu()`
  - `_weg()`
  - `_indexieren()`
  - `_fertig(b)`
  - `_werkzeug_eintragen()`
  - `uebernehmen()`

### `vcl/qt/widgets/dialoge/ki/einwilligungen_panel.py`

Einwilligungen panel: aus ``vcl.qt.widgets.dialoge.ki.ki_einstellungen_panels`` herausgelöst.

- **class `EinwilligungenPanel`**(QWidget) — Wer darf welchen Text bekommen: die gespeicherten Einwilligungen, einzeln oder alle widerrufbar. Ohne Einwilligung wird nichts gesendet.
  - `__init__(konfig)`
  - `fuellen()`
  - `_knoepfe(*_)`
  - `_widerrufen()`
  - `_alle()`

### `vcl/qt/widgets/dialoge/ki/ki_aktions_dialoge.py`

KI-Aktionsfenster: Schnelle KI-Aktion, Neuer Assistent, Alle Ergebnisse (Erstellen-Fenster nach dem Baukasten).

- **class `SchnelleAktionDialog`**(ErstellenFenster) — „Schnelle KI-Aktion erstellen“: eine einmalige KI-Aufgabe mit Name, Anweisung, Ergebnisart und Zugriff.
  - `__init__(fenster)`
  - `vorlage_gewaehlt(i)`
  - `werte()`
- **class `KIAssistentDialog`**(ErstellenFenster) — „Neuen Assistenten erstellen“: ein KI-Assistent, der fortlaufend arbeitet und auf Änderungen im Dokument reagiert.
  - `__init__(fenster)`
  - `vorlage_gewaehlt(i)`
  - `werte()`
- **class `ErgebnisseDialog`**(PanelFaehig, QDialog) — „Alle Ergebnisse anzeigen“: die KI-Antworten dieser Sitzung; Kopieren oder an der Schreibmarke einfügen.
  - `__init__(fenster)`
  - `_zeigen(i)`
  - `_einfuegen()`

### `vcl/qt/widgets/dialoge/ki/ki_dialoge.py`

KI-Konfiguration: Aufgaben-Modellzuweisung, Liste der KI-Modelle, „Eigenen Anbieter hinzufügen“.

- **class `KIEinstellungenDialog`**(PanelFaehig, QDialog) — Das eine Fenster für alles zur KI: verbundene Modelle, Modellzuweisung, MCP-Server und Websuche.
  - `__init__(fenster, start)`
  - `kompakt_machen()` — In der Seitenleiste: kurze Reiternamen (die langen stehen im Tipp), damit alle fünf nebeneinander passen.
  - `freischalten()` — Alle Reiter sind immer anklickbar; Sprache, MCP und Websuche brauchen kein Modell, die Zuweisung zeigt ohne Modell eine leere Auswahl.
  - `neues_modell()`
  - `_ok()`

### `vcl/qt/widgets/dialoge/ki/ki_einstellungen_panels_hilfen.py`

Ki einstellungen panels hilfen: aus ``vcl.qt.widgets.dialoge.ki.ki_einstellungen_panels`` herausgelöst.

- **class `_NetzLauf`**(QRunnable) — Ein Netzaufruf der Sprachpakete im Hintergrund; das Ergebnis kommt als Signal zurück.
  - `__init__(sender, funktion, *args)`
  - `run()`
- **class `_NetzSender`**(QObject)
- **class `OfflineSprachen`**(QWidget) — „Offline-Sprachen“: installierte Richtungen der lokalen Übersetzung und das Nachladen weiterer Sprachpakete (nur auf Klick, im Hintergrund).
  - `__init__()`
  - `aktualisieren()`
  - `_sperren(an)`
  - `_verfuegbare_holen()`
  - `_herunterladen(von, nach, name, mb)`
  - `_ergebnis(erg)`

### `vcl/qt/widgets/dialoge/ki/ki_modelle_dialoge.py`

- **class `ModellListeDialog`**(QDialog) — „Liste der KI-Modelle“ als eigenes Fenster (Optionen).
  - `__init__(fenster, konfig)`
- **class `KIKonfigurationDialog`**(QDialog) — Die Modellzuweisung als eigenes Fenster (nur noch für Altaufrufe; im Alltag öffnet „KI-Einstellungen“).
  - `__init__(fenster)`
  - `_ok()`

### `vcl/qt/widgets/dialoge/ki/ki_modelle_dialoge_hilfen.py`

Ki modelle dialoge hilfen: aus ``vcl.qt.widgets.dialoge.ki.ki_modelle_dialoge`` herausgelöst.

- **class `_Antwort`**(QObject)
- **class `AnbieterDialog`**(QDialog) — Neuer oder zu bearbeitender Anbieter: Name, Vorlage, URL, Schlüssel, Modell (Liste vom Anbieter), Fähigkeiten.
  - `__init__(fenster, konfig, bestehend)`
  - `kompakt_machen()` — In der Seitenleiste: der Titel steht schon im Kopf der Seite; die Fähigkeiten laufen als Fluss in die Breite.
  - `_vorlage_gewaehlt(i)`
  - `_modell_abfrage_ungueltig(*_args)` — Antworten für eine alte URL oder einen alten Schlüssel dürfen die aktuelle Modellliste nicht überschreiben.
  - `_holen(still)`
  - `_geholt(r)`
  - `_ok()`

### `vcl/qt/widgets/dialoge/ki/mcp_dialog.py`

Mcp dialog: aus ``vcl.qt.widgets.dialoge.ki.ki_einstellungen_panels`` herausgelöst.

- **class `McpDialog`**(QDialog) — Ein MCP-Server: Name, Startbefehl, ein/aus; „Testen“ startet ihn kurz und zeigt seine Werkzeuge.
  - `__init__(fenster, e)`
  - `_testen()`
  - `_ok()`
  - `werte()`

### `vcl/qt/widgets/dialoge/ki/mcp_liste.py`

Mcp liste: aus ``vcl.qt.widgets.dialoge.ki.ki_einstellungen_panels`` herausgelöst.

- **class `McpListe`**(QWidget) — Die eingetragenen MCP-Server: hinzufügen, bearbeiten, entfernen.
  - `__init__(fenster, konfig)`
  - `fuellen()`
  - `_aktuell()`
  - `_neu()`
  - `_bearbeiten()`
  - `_entfernen()`

### `vcl/qt/widgets/dialoge/ki/modell_liste.py`

Modell liste: aus ``vcl.qt.widgets.dialoge.ki.ki_modelle_dialoge`` herausgelöst.

- `_tags_text(a)`
- **class `ModellListe`**(QWidget) — Die Liste der verbundenen KI-Modelle: hinzufügen, bearbeiten, entfernen (im Fenster „KI-Einstellungen“ und als eigenes Fenster).
  - `__init__(fenster, konfig)`
  - `_fuellen()`
  - `_aktuell()`
  - `_neu()`
  - `_bearbeiten()`
  - `_entfernen()`

### `vcl/qt/widgets/dialoge/ki/modell_zuweisung.py`

Modell zuweisung: aus ``vcl.qt.widgets.dialoge.ki.ki_modelle_dialoge`` herausgelöst.

- `modell_passt(m, aufgabe)` — Lokale Übersetzung („argos:“) und „Automatisch“ („auto:“) gelten nur für ihre Aufgabe (``verwendungFuer``); Bildgenerierung hat ihre eigene Regel.
- `modell_felder_fuellen(combo, konfig, aufgabe, gewaehlt, standard)` — Die eine Stelle, die ein Modell-Auswahlfeld füllt (Modellzuweisung, Optionen, Chat): Eintrag „Standard“, dann alle passenden Modelle; Signale ruhen dabei.
- `modell_combo(konfig, aufgabe, gewaehlt)` — Die Auswahl „welches Modell für diese Aufgabe?“ — dieselbe in der Modellzuweisung und in den erweiterten Einstellungen des Chats.
- **class `ModellZuweisung`**(QWidget) — Je Aufgabe ein Modell: Chatbot, Zusammenfassen, Übersetzung, Textanalyse, Bildgenerierung.
  - `__init__(fenster)`
  - `aufbauen()`
  - `uebernehmen()`

### `vcl/qt/widgets/dialoge/ki/sprache_panel.py`

Sprache panel: aus ``vcl.qt.widgets.dialoge.ki.ki_einstellungen_panels`` herausgelöst.

- **class `SprachePanel`**(QWidget) — Die Sprachen der Schreibhilfe, nebeneinander: „Sprache für die Überprüfung“ (Sprache des Dokuments) und „Übersetzen nach“ (Ziel der KI-Übersetzung).
  - `__init__(fenster)`
  - `kompakt_machen()` — Die zwei Listen stehen schon untereinander (je sechs sichtbare Zeilen, der Rest rollt); nichts mehr umzubauen.
  - `uebernehmen()`

### `vcl/qt/widgets/dialoge/ki/websuche_panel.py`

Websuche panel: aus ``vcl.qt.widgets.dialoge.ki.ki_einstellungen_panels`` herausgelöst.

- **class `WebsuchePanel`**(QWidget) — Websuche für den KI-Chat: Anbieter, Adresse oder Schlüssel, Zahl der Treffer. Ein: die Frage geht an den Suchanbieter.
  - `__init__(konfig)`
  - `werte()`
  - `_testen()`
  - `uebernehmen()`

## `vcl/qt/widgets/dialoge/kopffuss`

### `vcl/qt/widgets/dialoge/kopffuss/__init__.py`

Paket.


### `vcl/qt/widgets/dialoge/kopffuss/optionen_dialog.py`

Fenster „Optionen für Kopf- und Fußzeile“ (Seitenleistenfenster): Erste Seite anders; Gerade und ungerade Seiten unterschiedlich. Nur Darstellung.

- **class `_Fenster`**(PanelFaehig, QDialog)
- `optionen_fragen(eltern, optionen)` — Zeigt das Fenster; gibt (erste Seite anders, gerade/ungerade) zurück oder ``None``, wenn es abgebrochen wurde.

## `vcl/qt/widgets/dialoge/lesen_hilfe`

### `vcl/qt/widgets/dialoge/lesen_hilfe/__init__.py`

Paket.


### `vcl/qt/widgets/dialoge/lesen_hilfe/hilfe_dialoge.py`

Hilfe: Handbuch, Tastenkürzel, Erweiterungen.

- **class `HilfeFenster`**(PanelFaehig, QDialog) — Hilfefenster (Handbuch, Tastenkürzel, Erweiterungen, Über): öffnet mit ``exec()`` in der Seitenleiste.
- **class `_Lesefeld`**(QTextBrowser) — Der Text des Handbuchs in einer ruhigen Spalte: sie beginnt links am Seitenrand wie jede Dashboard-Seite und wird nicht breiter als
  - `resizeEvent(e)`
  - `raender_setzen()` — Der Rand ist rundum gleich; nur rechts wächst er mit der Breite, damit die Zeilen lesbar kurz bleiben. Nach jedem neuen Text erneut nötig.
- `_hb_bloecke(d, grund2)` — Absätze und Überschriften: Abstände, Zeilenhöhe, Merkkästen.
- `_hb_tastenchips(d, grund2)` — Tastenchips und Wege (Schrift mit fester Breite).
- `_hb_tabellen(d, linie)` — Tabellen: kein Gitter, nur feine Linien zwischen den Zeilen; leere Kopfzeile fällt weg.
- `_handbuch_gestalten(b)` — Gibt dem Markdown-Text seine Gestalt: die Schrift der Oberfläche in der Größe der Dashboard-Seiten, Überschriften, Tabellen ohne Gitter,
- `_hb_seiten(text)` — Teilt das Handbuch an den Kapiteln in Seiten (Markdown je Seite). Die erste Seite ist der Vorspann vor dem ersten Kapitel.
- `handbuch_ansicht()` — Das Handbuch als Ansicht über die ganze Breite, aufgebaut wie die Optionen: links Suche und Gliederung, rechts der Text.
- `handbuch_inhalt(als_ansicht)` — Der Inhalt des Handbuchs (ohne Fenster): Gliederung, Suche und Text. Er liegt als Markdown in ressourcen/handbuch.md. Das Dashboard zeigt ihn als
- `handbuch(parent)` — Das Handbuch als Fenster (öffnet mit ``exec()`` in der Seitenleiste).
- `_fuss(d, v)` — Knopfzeile unten („Schließen“); in der Seitenleiste bleibt sie angeheftet.
- `_titel(text)`
- `_dialog(parent, titel, breite)`
- **class `_GemeinsameSpalte`**(QWidget) — Seite aus mehreren Karten: alle Beschriftungen sind so breit wie die längste — die Felder beginnen über die Karten hinweg an derselben Kante.
  - `__init__()`
  - `showEvent(e)`
- `tastenkuerzel_inhalt()` — Inhalt „Tastenkombinationen“, aufgebaut wie eine Optionenseite: je Gruppe eine Karte im Kachelraster, darin die Wirkungen mit ihrem Kürzel
- `tastenkuerzel(parent)`
- `_erweiterungen_liste()`
- `erweiterungen_inhalt()` — Inhalt „Erweiterungen“: jede Karte zeigt mit „DA“, ob der Teil schon geholt ist.
- `erweiterungen(parent)`
- `ueber_inhalt(version)` — Inhalt „Über Lunivo Writer“.
- `ueber(parent, version)`

### `vcl/qt/widgets/dialoge/lesen_hilfe/lesehilfe_dialog.py`

Lesehilfe: Papierton, Abstände, Zeilenfokus und Absatzfokus — wirkt nur auf die Anzeige, nicht auf das gespeicherte Dokument.

- **class `LesehilfeDialog`**(PanelFaehig, QDialog)
  - `__init__(fenster)`
  - `zeige(knopf)` — In der Seitenleiste öffnen (Standard); ohne Seitenleiste unter dem Knopf aufklappen.
  - `zeige_unter(knopf)` — Unter dem Knopf „Lesehilfe“ aufklappen (ohne ihn: wie ein gewöhnliches Fenster).
  - `anwenden()`
  - `reject()` — „Abbrechen“ stellt den Stand von vorher wieder her.

### `vcl/qt/widgets/dialoge/lesen_hilfe/silben_dialog.py`

Einstellungen für „Silben farbig“: alles, was jemand mit Legasthenie braucht, um es für sich passend zu machen.

- **class `SilbenDialog`**(PanelFaehig, QDialog)
  - `__init__(fenster)`
  - `_farbe_waehlen(i)`
  - `_knoepfe_faerben()`
  - `_zustand()`
  - `konfig()`
  - `anwenden()` — Wirkt sofort auf Vorschau und alle offenen Dokumente (Abbrechen stellt den alten Stand wieder her).
  - `_standard()`
  - `reject()`
- `_silbenformate(k)`
- **class `SilbenFarben`**(QSyntaxHighlighter) — Färbt die Silben im Anzeige-Layout des Dokuments ein; verändert weder Text noch Formatierung.
  - `__init__(doc, konfig, aktueller_block)`
  - `highlightBlock(text)`
  - `neu_konfigurieren(konfig)`

### `vcl/qt/widgets/dialoge/lesen_hilfe/welche_hilfe.py`

„Welche Hilfe wann“: die Stufen der Schreibhilfe von der Wellenlinie bis zur KI, die Etiketten der Funde und ein Weg durch einen Brief.

- `_etiketten()`
- **class `_Umbruch`**(QLabel) — Text, der umbricht und dabei immer die Höhe bekommt, die er braucht (verschachtelte Layouts reichen „Höhe bei Breite“ nicht sicher weiter).
  - `resizeEvent(ev)`
- `_text(text)`
- **class `HilfeWannDialog`**(PanelFaehig, QDialog)
  - `__init__(fenster)`
  - `_mit_trenner(z, trenner)`
  - `_zeile(stufe, titel, kuerzel, frage, rechts, aktion, trenner)` — Stufenzeile in drei festen Spalten: Nummer \| Text (Titel, Frage, Hinweis) \| Schalter rechts, immer oben bündig.
  - `_nachziehen(name, an)`

## `vcl/qt/widgets/dialoge/optionen_seiten`

### `vcl/qt/widgets/dialoge/optionen_seiten/__init__.py`

Paket.


### `vcl/qt/widgets/dialoge/optionen_seiten/ansicht.py`

Optionen: Ansicht und Darstellung.

- **class `AnsichtSeiten`** — Optionen: Ansicht und Darstellung. Baustein von ``OptionenAnsicht`` (siehe ``vcl/qt/widgets/dialoge/optionen.py``).
  - `_ansicht(titel)`
  - `_aussehen(p)` — Hell, Dunkel, Mint oder wie das System: vier große Schaltflächen, genau eine ist gewählt (kein ausgegrauter Zusatzschalter).
  - `_oberflaeche_wahl(p, f)`
  - `_darstellung(p, f)` — Schrift größer/kleiner, Weicher Kontrast, Größe der Symbole, Schrift der Bedienung.

### `vcl/qt/widgets/dialoge/optionen_seiten/befehle.py`

Optionen: Menüband, Schnellzugriff, Sicherheit.

- **class `BefehleSeiten`** — Optionen: Menüband, Schnellzugriff, Sicherheit. Baustein von ``OptionenAnsicht`` (siehe ``vcl/qt/widgets/dialoge/optionen.py``).
  - `_zwei_listen(p, links_kopf, rechts_kopf, hinzu, weg, kategorie)` — Gerüst der Vorlage: links „Befehle auswählen“ (Auswahl, Suche, Liste), in der Mitte Hinzufügen/Entfernen, rechts die Liste
  - `_schieben(liste, d)`
  - `_menueband(titel)`
  - `_schnellzugriff(titel)`
  - `_sicherheit(titel)`
  - `_verfolgen(titel)`

### `vcl/qt/widgets/dialoge/optionen_seiten/datei.py`

Optionen: Schreiben, Speichern, Drucken und PDF.

- **class `DateiSeiten`** — Optionen: Schreiben, Speichern, Drucken und PDF. Baustein von ``OptionenAnsicht`` (siehe ``vcl/qt/widgets/dialoge/optionen.py``).
  - `_schreiben(titel)` — Schrift für neuen Text, Prüfung, AutoKorrektur; im Einzelnen eingeklappt (alle AutoKorrektur-Fälle bleiben erhalten).
  - `_speichern(titel)`
  - `_zwischenstaende_loeschen()`
  - `_sicherungskopien_oeffnen()`
  - `_daten_sichern()`
  - `_daten_zurueckholen()`
  - `_drucken(titel)` — Drucken und PDF auf einer Seite: das Häufige sichtbar, der Rest eingeklappt.

### `vcl/qt/widgets/dialoge/optionen_seiten/gemeinsam.py`

Gemeinsame Werte der Bausteine.

- `erklaerung(name)` — Der Satz zu einer Einstellung (aus ressourcen/daten/optionen_erklaerungen.json); leer, wenn es keinen gibt.
- **class `_Seite`**(QWidget) — Eine Optionenseite: Gruppen mit Zeilen; Werte stehen sofort in den Einstellungen.
  - `__init__(fenster, titel, offen)`
  - `gruppe(name)`
  - `mehr(name)` — Eingeklappter Bereich am Ende einer Seite; ``unter`` legt Gruppen hinein.
  - `unter(e, name)`
  - `haken(f, key, text, std, wirkt)`
  - `_zeile(f, c, text)` — Haken in die Gruppe setzen; gibt es einen Erklärsatz, steht er immer sichtbar darunter (nicht nur als QuickInfo).
  - `auswahl(f, key, label, werte, std, wirkt)`
  - `wahl(f, key, label, eintraege, std, wirkt)` — Auswahl mit Anzeigetext und gespeichertem Wert (Text oder Ja/Nein).
  - `schalter(f, text, ist, umschalten)` — Haken, der den Zustand eines anderen Teils des Programms zeigt und schaltet (Navigationsbereich, Gitternetzlinien …).
  - `eingabe(key, platzhalter)`
  - `felder(f, eintraege, spalten)` — Eingabefelder im Raster, jedes mit seinem Platzhalter als Beschriftung.
  - `pfad(f, key, text, platzhalter, wirkt)` — Ordner-Zeile: Beschriftung, darunter Feld und „Wählen …“.
  - `stufen(f, key, label, eintraege, std, wirkt)` — Auswahl aus benannten Stufen („normal“, „weit“ …), die als Zahl gespeichert werden.
  - `zahl(f, key, label, lo, hi, std, einheit, dezimal, wirkt)`
  - `zeile(f, text)`
  - `hinweis(text)`
  - `aktion(text, knopf, aktion, name)` — Zeile mit Text und Knopf in der Gruppe, die zuletzt begonnen wurde.
  - `haken_aus(f, text, grund, an)` — Ein Haken, den es in der ersten Fassung gab und der hier noch nichts bewirkt: grau, mit Grund.
  - `abschluss()`
- **class `_Karte`**(FormularGitter) — Zeilen einer Gruppe (ein ``FormularGitter``). Jede Zeile — Haken, Auswahl, Zahl, Text — steht allein über die volle Breite, mit Linie zwischen den Zeilen.
  - `__init__(eltern)`
  - `_beschriftungsspalte()` — Alle Beschriftungen der Gruppe stehen in einer gemeinsamen Spalte (so breit wie die längste): die Felder beginnen an derselben Kante.
  - `addRow(*args)`
  - `aktion(text, knopf, aktion, name)` — Zeile aus Text und darunter einem Knopf („Den Text hören“ / „Stimme und Tempo …“).
  - `ende()` — Unterste Linie der letzten Haken-Zeile weg (die Karte hat selbst einen Rand). Ein einzelner Haken in der letzten Zeile nimmt die ganze Breite,

### `vcl/qt/widgets/dialoge/optionen_seiten/lesen.py`

Optionen: Leichter lesen, Sprache.

- **class `LesenSeiten`** — Optionen: Leichter lesen, Sprache. Baustein von ``OptionenAnsicht`` (siehe ``vcl/qt/widgets/dialoge/optionen.py``).
  - `_lesehilfe(titel)`
  - `_silbentrennung_haken(p, f)` — Haken „Silbentrennung“: gilt für das Dokument, das gerade offen ist (derselbe Schalter wie im Reiter Schreibhilfe).
  - `_lese_schriften(p, e)` — Die drei Schriften zum leichteren Lesen mit Probe; sagt, ob sie da sind.
  - `_uebersetzung_oeffnen()`

### `vcl/qt/widgets/dialoge/optionen_seiten/lunivo.py`

Optionen: KI, Gedächtnis, Erweitert.

- **class `LunivoSeiten`** — Optionen: KI, Gedächtnis, Erweitert. Baustein von ``OptionenAnsicht`` (siehe ``vcl/qt/widgets/dialoge/optionen.py``).
  - `_ki(titel)`
  - `_gedaechtnis(titel)`
  - `_erweitert(titel)`

### `vcl/qt/widgets/dialoge/optionen_seiten/name_ki.py`

Optionen: Name und KI, dazu die Werkzeug-Fenster (Menüband, Schnellzugriff, Kennwort, Änderungen verfolgen).

- **class `NameKiSeiten`** — Optionen: Name und KI. Baustein von ``OptionenAnsicht`` (siehe ``vcl/qt/widgets/dialoge/optionen.py``).
  - `_name_ki(titel)`
  - `_anpassen(key)` — Eines der Werkzeuge als Fenster zeigen; das Band wird danach neu gebaut, wenn es sich geändert hat.

## `vcl/qt/widgets/dialoge/sendungen`

### `vcl/qt/widgets/dialoge/sendungen/__init__.py`

Paket.


### `vcl/qt/widgets/dialoge/sendungen/dialog_hilfen.py`

Gemeinsame Bausteine der Sendungen-Dialoge: Hinweiszeile und Knopfzeile.

- `hinweis(text)`
- `ok_zeile(dlg, text_ok)`

### `vcl/qt/widgets/dialoge/sendungen/empfaenger_dialog.py`

Dialog „Seriendruckempfänger“: alle Sätze der Datenquelle als Tabelle, je Zeile ein Haken; „Alle“ und „Keine“.

- **class `EmpfaengerDialog`**(PanelFaehig, QDialog) — „Seriendruckempfänger“: alle Sätze der Datenquelle als Tabelle, je Zeile ein Haken; „Alle“ und „Keine“.
  - `__init__(parent, spalten, saetze, aktiv)`
  - `_alle(an)`
  - `ergebnis()`

### `vcl/qt/widgets/dialoge/sendungen/etiketten_dialog.py`

Dialog „Etiketten“: Bogen, Aufschrift und ob überall dasselbe steht.

- **class `EtikettenDialog`**(PanelFaehig, QDialog)
  - `__init__(parent)`

### `vcl/qt/widgets/dialoge/sendungen/feld_dialog.py`

Dialog „Seriendruckfeld einfügen“: die Spalten der Datenquelle; ohne Datenquelle ein Name zum Eintippen.

- **class `FeldDialog`**(PanelFaehig, QDialog) — „Seriendruckfeld einfügen“: die Spalten der Datenquelle; ohne Datenquelle ein Name zum Eintippen. „Einfügen“ meldet
  - `__init__(parent, spalten)`
  - `_melden()`

### `vcl/qt/widgets/dialoge/sendungen/regel_dialog.py`

Dialog „Regel“: Wenn das Feld den Wert hat, steht der erste Text da, sonst der zweite.

- **class `RegelDialog`**(PanelFaehig, QDialog)
  - `__init__(parent)`

### `vcl/qt/widgets/dialoge/sendungen/seriendruck_dialog.py`

Dialog „Seriendruck“: Empfängerliste eingeben oder aus einer Datei laden.

- **class `SeriendruckDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, felder, gespeichert)`
  - `_laden()`

### `vcl/qt/widgets/dialoge/sendungen/umschlag_dialog.py`

Dialog „Umschlag“: Format, Absender und Empfänger.

- **class `UmschlagDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, absender)`

### `vcl/qt/widgets/dialoge/sendungen/zuordnen_dialog.py`

Dialog „Übereinstimmende Felder festlegen“: zu jedem Feld im Text die Spalte der Datenquelle, aus der es seinen Wert bekommt.

- **class `ZuordnenDialog`**(PanelFaehig, QDialog) — „Übereinstimmende Felder festlegen“: zu jedem Feld im Text die Spalte der Datenquelle, aus der es seinen Wert bekommt.
  - `__init__(parent, felder, spalten, zuordnung)`
  - `ergebnis()`

## `vcl/qt/widgets/dialoge/ueberpruefen`

### `vcl/qt/widgets/dialoge/ueberpruefen/__init__.py`

Paket.


### `vcl/qt/widgets/dialoge/ueberpruefen/schutz_dialog.py`

Dialog „Bearbeitung einschränken“ (Seitenleiste): Dokumentschutz einstellen und „Schutz starten …“; steht ein Schutz, heißt der Knopf „Schutz beenden“.

- **class `SchutzDialog`**(PanelFaehig, QDialog) — „Bearbeitung einschränken“ in der Seitenleiste: Dokumentschutz einstellen und „Schutz starten …“; steht ein Schutz,
  - `__init__(parent, art)`
  - `_zustand(*_)`
  - `ergebnis()` — Die gewählte Art des Schutzes; None: kein Schutz (auch nach „Schutz beenden“).

### `vcl/qt/widgets/dialoge/ueberpruefen/woerter_dialog.py`

Dialog „Wörter zählen“: die Statistiken untereinander, Werte rechtsbündig; der Haken nimmt Fuß- und Endnoten dazu.

- **class `WoerterDialog`**(PanelFaehig, QDialog) — „Wörter zählen“: die Statistiken untereinander, Werte rechtsbündig; der Haken nimmt Fuß- und Endnoten dazu.
  - `__init__(parent, ohne, mit)`
  - `_zeigen(*_)`

## `vcl/qt/widgets/dialoge/verweise`

### `vcl/qt/widgets/dialoge/verweise/__init__.py`

Paket.


### `vcl/qt/widgets/dialoge/verweise/beschriftung_dialog.py`

Dialog „Beschriftung“ wie die Vorlage: Feld mit „Tabelle 1“ zum Weiterschreiben, Bezeichnung, Position (nur bei markiertem Objekt), „Bezeichnung nicht in der

- **class `BeschriftungDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, eigene, naechste, objekt, label)`
  - `_vorspann()` — Den Anfang „Tabelle 1“ im Feld erneuern, Geschriebenes dahinter behalten.
  - `_neu()`
  - `_loeschen()`
  - `_nummerierung()`
  - `ergebnis()`

### `vcl/qt/widgets/dialoge/verweise/dialog_hilfen.py`

Gemeinsame Bausteine der Verweise-Dialoge.

- `titel(text, feld)` — Beschriftung mit Tastenkürzel, die zum Feld springt.

### `vcl/qt/widgets/dialoge/verweise/indexeintrag_dialog.py`

Dialog „Indexeintrag festlegen“: Haupt- und Untereintrag mit Sortierung, Optionen (Querverweis „Siehe“, aktuelle Seite, Seitenbereich über eine

- **class `IndexeintragDialog`**(PanelFaehig, QDialog) — Haupt- und Untereintrag mit Sortierung, Optionen (Querverweis „Siehe“, aktuelle Seite, Seitenbereich über eine Textmarke),
  - `__init__(parent, vorschlag, marken, auswahl)`
  - `eintrag()`
  - `_melden(alle)`
  - `_auffrischen()`

### `vcl/qt/widgets/dialoge/verweise/inhaltsverzeichnis_dialog.py`

Dialog „Inhaltsverzeichnis“: links Füllzeichen, Ebenen anzeigen, Seitenzahlen anzeigen/rechtsbündig, Hyperlinks verwenden; rechts die Seitenansicht.

- **class `InhaltsverzeichnisDialog`**(PanelFaehig, QDialog) — Links Füllzeichen, Ebenen anzeigen, Seitenzahlen anzeigen/rechtsbündig, Hyperlinks verwenden; rechts die Seitenansicht.
  - `__init__(parent, opt)`
  - `kompakt_machen()` — In der Seitenleiste: die Seitenansicht unter den Einstellungen.
  - `ergebnis()`
  - `_auffrischen(*_)`
  - `_male(p, r)`

### `vcl/qt/widgets/dialoge/verweise/nummerierung_dialog.py`

Dialog „Beschriftungsnummerierung“: Schreibweise der Nummer. Kapitelnummern kennt Lunivo noch nicht (grau).

- **class `NummerierungDialog`**(PanelFaehig, QDialog) — „Beschriftungsnummerierung“: Schreibweise der Nummer. Kapitelnummern kennt Lunivo noch nicht (grau).
  - `__init__(parent, zahl)`
  - `zahl()`

### `vcl/qt/widgets/dialoge/verweise/quelle_dialog.py`

Dialog „Quelle“: Typ und Angaben einer Literaturquelle eingeben oder ändern.

- **class `QuelleDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, q)`
  - `ergebnis()`

### `vcl/qt/widgets/dialoge/verweise/quellen_dialog.py`

Dialog „Quellen verwalten“: Liste der Quellen mit Neu, Bearbeiten, Löschen und Zitat einfügen. Nur Darstellung; die Daten kommen vom Farmwork.

- **class `QuellenDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, verweise)`
  - `_fuellen()`
  - `_akt()`
  - `_neu()`
  - `_bearb()`
  - `_weg()`
  - `_zitat()`

### `vcl/qt/widgets/dialoge/verweise/querverweis_dialog.py`

Dialog „Querverweis“ wie die Vorlage: Verweistyp, Verweisen auf, „Als Hyperlink einfügen“, „Oben/unten einschließen“, die Liste „Für welche …“;

- **class `QuerverweisDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, ziele)`
  - `_art_gewaehlt(art)`
  - `_auffrischen()`
  - `ergebnis()`
  - `_melden()`

### `vcl/qt/widgets/dialoge/verweise/textmarke_dialog.py`

Dialog „Textmarke“: Namen eintragen, hinzufügen, löschen, hingehen. Nur Darstellung; alles Fachliche fragt der Dialog beim Farmwork.

- **class `TextmarkeDialog`**(PanelFaehig, QDialog)
  - `__init__(parent, verweise)`
  - `_fuellen()`
  - `_add()`
  - `_del()`
  - `_gehe()`

## `vcl/qt/widgets/dokumentansicht/ansicht`

### `vcl/qt/widgets/dokumentansicht/ansicht/__init__.py`

Paket.


### `vcl/qt/widgets/dokumentansicht/ansicht/absatz_symbol.py`

Absatz-Layout-Symbol: ein kleiner Knopf links neben dem Absatz der Schreibmarke (Absatzzeichen mit Pfeil). Sein Menü bietet

- `dunkel(symbol, px)` — Symbol in dunkler Tinte für die hellen Knöpfe auf dem Papier.
- **class `AbsatzSymbol`**(QObject)
  - `__init__(ed)`
  - `sichtbar_soll()`
  - `aktualisieren()`
  - `_zuruecksetzen()`
  - `_ausblenden()`

### `vcl/qt/widgets/dokumentansicht/ansicht/blasen_bedienung.py`

Sprechblasen im Seitenrand (Kommentare, verfolgte Änderungen) auf der Zeichenfläche: Lage, Zeichnen und Bedienung.

- **class `BlasenBedienung`**
  - `_blasen_init()`
  - `blasen_breite()`
  - `blasen_aktiv()`
  - `blasen_vorhanden()` — Sind Sprechblasen eingeschaltet und gibt es im Dokument mindestens eine? Nur dann braucht die Ansicht Platz neben dem Blatt.
  - `_blasen_schrift()`
  - `blasen_layout()` — [(Blase, Rechteck in der Ansicht, y der Textstelle, x des Textendes)] aller Blasen, je Blatt gestapelt. ``y`` ist die Mitte der Zeile, ``x`` das Ende der
  - `blasen_zeichnen(p)`
  - `_blatt_kante(r, rechts)`
  - `blase_bei(pos)`
  - `blasen_maus_druecken(ev)`
  - `blasen_doppelklick(ev)`

### `vcl/qt/widgets/dokumentansicht/ansicht/dokument_ansicht.py`

Die Dokument-Zeichenfläche: zeigt ein Dokument anhand seiner Kennung, mit Schreibmarke, Auswahl, Maus, Tastatur, Zoom und Scrollen.

- **class `DokumentAnsicht`**(EingabeTeil, ObjektBedienung, TabellenBedienung, BlasenBedienung, QWidget)
  - `__init__(kennung, beobachten, parent)` — ``kennung``: das Dokument im Framework. ``beobachten``: die Ansicht folgt den Änderungen des Dokuments (Editor); eine reine Vorschau tut das nicht.
  - `ergebnis()` — Das Layout zum jetzigen Stand des Dokuments (bei Änderung neu berechnet) als ``Layoutsicht``.
  - `_layout_verwerfen()`
  - `_modell_geaendert(_aenderung)`
  - `nach_aenderung()` — Nach einer Änderung über die Eingabe: Layout neu, Schreibmarke zeigen, Blinken zurücksetzen.
  - `nach_bewegung()`
  - `set_ansicht(**werte)` — Ansichtseinstellungen: ``textgrenzen``, ``gitter``, ``zeilenfokus``, ``papier`` (Farbe) sowie für das Layout ``buchstaben``, ``wort``,
  - `set_silben(einstellung)` — Lesehilfe „Silbenfarben“ (``SilbenEinstellung`` vom Framework oder ``None``): reine Anzeige, das Dokument bleibt unverändert.
  - `set_markup(an)`
  - `set_wellen(funde)`
  - `set_suchtreffer(treffer)`
  - `set_formatzeichen(absatz, leer)`
  - `setReadOnly(an)`
  - `isReadOnly()`
  - `seitenzahl()`
  - `set_zoom(faktor)`
  - `_blattmass(i)`
  - `set_seitenansicht(art)` — ``einzeln`` (Drucklayout), ``doppelt`` (zwei Seiten nebeneinander) oder ``web`` (eine endlose Seite in der Breite des Fensters).
  - `_web_breite()`
  - `_anordnung()` — (x, y, Breite, Höhe) jedes Blatts bei Zoom 1 im Blattraum: untereinander, bei zwei Seiten paarweise nebeneinander (x ab dem linken Rand des Blattraums).
  - `_groesse_setzen()`
  - `blatt(i)` — Das Blatt ``i`` in den Koordinaten der Ansicht (waagerecht in der Mitte).
  - `_naechstes_blatt(pos)`
  - `stelle(pos)` — Die Textstelle unter einem Punkt der Ansicht (auf dem nächstgelegenen Blatt).
  - `objekt_bei(pos)` — Das frei positionierte Objekt unter einem Punkt der Ansicht.
  - `cursor_flaeche()` — Die Schreibmarke in den Koordinaten der Ansicht.
  - `_sichtbar_machen()`
  - `_seitenbild(erg, i)` — Das Blatt ``i`` als fertiges Bild, gerendert vom Framework (ohne Qt); gemerkt, bis sich Layout, Zoom oder Papierfarbe ändern.
  - `_ueberlagerung()` — Was über dem Text liegt, als Angaben für das Framework (gezeichnet wird es nicht hier); → (Seite, Rechteck) der Schreibmarke oder ``None``.
  - `_ueberlagerungsbild(i, dpr)` — Die durchsichtige Ebene des Blattes ``i`` — vom Framework gerendert, bis sich ihr Inhalt, der Zoom oder das Layout ändert.
  - `paintEvent(ev)`
  - `_blinken()`
  - `focusInEvent(ev)`
  - `focusOutEvent(ev)`

### `vcl/qt/widgets/dokumentansicht/ansicht/eingabe.py`

Eingabe der Dokument-Ansicht: Tastatur, Maus, Eingabemethoden und Zwischenablage. Jede Änderung geht über die Bearbeitungssitzung;

- **class `EingabeTeil`**
  - `_befehl(befehl)` — Einen Befehl des Frameworks als eine Änderung ausführen: ``befehl()`` → ``False``, wenn der Kern ablehnt (das Dokument bleibt unverändert).
  - `einfuegen(text)`
  - `entfernen(rueckwaerts, wort)` — Die Auswahl löschen, sonst das Zeichen (oder Wort) vor bzw. hinter der Schreibmarke.
  - `rueckgaengig()`
  - `wiederholen()`
  - `zeichenformat_umschalten(name)` — Ein Ja/Nein-Zeichenmerkmal (fett, kursiv, unterstrichen …) an der Auswahl umschalten; bei gemischter Auswahl gilt das Format am Anfang.
  - `kopieren()`
  - `ausschneiden()`
  - `einsetzen()`
  - `alles_auswaehlen()`
  - `_gehen(ziel, auswaehlen)`
  - `bewegen(art, auswaehlen)` — Die Schreibmarke bewegen (``schreibmarke.BEWEGUNGEN``); mit ``auswaehlen`` bleibt der Anker stehen.
  - `tabelle_weiter(rueckwaerts)` — Tabulator in einer Tabelle: zur nächsten (vorigen) Zelle; hinter der letzten entsteht eine neue Zeile. ``False`` außerhalb von Tabellen.
  - `keyPressEvent(ev)`
  - `inputMethodEvent(ev)`
  - `inputMethodQuery(frage)`
  - `focusNextPrevChild(_weiter)`
  - `mousePressEvent(ev)`
  - `_klick_ziel(ziel, ev)` — Klick auf das Zeichen einer Note (öffnet sie), auf ein Formularfeld oder Strg+Klick auf eine Verknüpfung (folgt ihr); ``True``, wenn der Klick
  - `contextMenuEvent(ev)` — Rechtsklick: Auswahl an die Stelle setzen (außerhalb der Auswahl) bzw. das Objekt wählen, dann das Menü anfordern.
  - `mouseMoveEvent(ev)`
  - `mouseReleaseEvent(ev)`
  - `mouseDoubleClickEvent(ev)`
  - `wheelEvent(ev)`

### `vcl/qt/widgets/dokumentansicht/ansicht/lineal_h.py`

Lineal h: aus ``vcl.qt.widgets.dokumentansicht.ansicht.lineal`` herausgelöst.

- **class `LinealH`**(LinealTabs, _Lineal)
  - `_einzuege()`
  - `_x0()` — x des linken Blattrandes im Lineal.
  - `_marken()` — Name → x-Position (Bildpunkte) der ziehbaren Marken.
  - `paintEvent(ev)`
  - `_treffer(x, y)` — Die Marke unter der Maus. Die Dreiecke greifen nur in ihrer eigenen Höhe (oben die erste Zeile, unten die Einzüge); das Band
  - `mouseMoveEvent(ev)`
  - `_mm(x, name)`
  - `mousePressEvent(ev)`
  - `mouseReleaseEvent(ev)`

### `vcl/qt/widgets/dokumentansicht/ansicht/lineal_hilfen.py`

Lineal hilfen: aus ``vcl.qt.widgets.dokumentansicht.ansicht.lineal`` herausgelöst.

- **class `_Lineal`**(QWidget)
  - `__init__(tab)`
  - `_versatz()` — Wo der Editor (das Blatt) im Fenster steht — ändert sich beim Rollen.
  - `px(mm)`
  - `farben()` — Zurückhaltende Farben aus der Arbeitsfläche: ``aussen`` ist die Arbeitsfläche selbst (das Lineal hebt sich außerhalb des Blatts nicht ab),
  - `koerper_zeichnen(p, koerper, text, c)` — Der Körper des Lineals: nur so lang wie das Blatt, mit weichen Ecken; darin heller der Textbereich. Keine Kante, kein Balken über die ganze Fläche.
  - `stifte(c)` — Farben für Zahlen und Teilstriche: die Schrift des Themas, deutlich zurückgenommen.
  - `_schrift(p)`

### `vcl/qt/widgets/dokumentansicht/ansicht/lineal_hilfslinie.py`

Hilfslinie der Lineale: solange eine Marke am Lineal gezogen wird, zeigt eine gestrichelte Linie ihre Stelle quer über das Dokument.

- **class `Hilfslinie`**(QWidget)
  - `__init__(tab, senkrecht)`
  - `zeigen(wo)`
  - `weg()`
  - `paintEvent(ev)`

### `vcl/qt/widgets/dokumentansicht/ansicht/lineal_tabs.py`

Tabstopps im waagerechten Lineal: anzeigen, per Klick setzen, mit der Maus verschieben, nach unten herausziehen (löschen), Art wählen.

- `tab_zeichen(p, x, y, art, farbe)` — Das Zeichen eines Tabstopps mit dem Fuß bei (x, y): Winkel nach rechts (links), nach links (rechts), umgekehrtes T (zentriert), mit Punkt (dezimal).
- **class `LinealTabs`** — Zustand: ``_tab_art`` (Art des nächsten Stopps), beim Ziehen ``_tab_liste`` (Arbeitskopie), ``_tab_zieh`` (Nummer darin), ``_tab_weg`` (herausgezogen).
  - `tabs()` — Die Tabstopps des Absatzes an der Schreibmarke: [[Millimeter, Ausrichtung, Füllzeichen], …].
  - `_tab_stand()`
  - `_tab_fuss()`
  - `_wahlfeld()`
  - `tabs_zeichnen(p, m, c)` — Die Stopps auf dem Lineal und das Wahlfeld der Art; der gezogene Stopp in der Akzentfarbe, ein herausgezogener gar nicht.
  - `tab_treffer(x, y, m)` — Nummer des Stopps unter der Maus (untere Hälfte des Lineals) oder ``None``.
  - `tab_hinweis(x, y)`
  - `tab_druecken(x, y, m)` — Klick ins Lineal: Wahlfeld schaltet die Art weiter, ein Stopp wird gegriffen, eine freie Stelle im Textbereich bekommt einen neuen. → behandelt?
  - `tab_ziehen(x, y, m)` — Der gegriffene Stopp folgt der Maus innerhalb des Textbereichs; weit unter das Lineal gezogen ist er zum Löschen vorgemerkt.
  - `tab_loslassen()` — Das Ziehen beenden. → die neue Liste der Stopps, aufsteigend (ohne den herausgezogenen).

### `vcl/qt/widgets/dokumentansicht/ansicht/lineal_v.py`

Lineal v: aus ``vcl.qt.widgets.dokumentansicht.ansicht.lineal`` herausgelöst.

- **class `LinealV`**(_Lineal)
  - `_zieh_y()` — y der gezogenen Randgrenze im Lineal (vor der ersten Bewegung: die jetzige Grenze).
  - `_blatt()` — Nummer des Blattes, in dem die Schreibmarke steht — das Lineal richtet sich nach diesem Blatt.
  - `_o()` — y des oberen Blattrandes des aktuellen Blattes im Lineal.
  - `paintEvent(ev)`
  - `_treffer(y)`
  - `mouseMoveEvent(ev)`
  - `mousePressEvent(ev)`
  - `mouseReleaseEvent(ev)`

### `vcl/qt/widgets/dokumentansicht/ansicht/objekt_bedienung.py`

Objekte auf dem Blatt bedienen: auswählen, verschieben, in der Größe ändern, drehen und die Schaltflächen neben dem Objekt.

- **class `ObjektBedienung`**
  - `_objekt_init()`
  - `sitzung_objekt_rechteck(objekt_id)` — (Seitenindex, Rechteck in Seitenkoordinaten) eines frei positionierten Objekts.
  - `_auswahl_objekt()` — (Art, Id, Seite, Rechteck) des gewählten Objekts; Art ``frei`` oder ``inline``; ``None``, wenn keines gewählt ist.
  - `_rahmen(sel)`
  - `_ansicht_punkt(seite, x, y)`
  - `_seiten_punkt(pos)` — Ein Punkt der Ansicht in den Koordinaten des nächsten Blattes.
  - `_griffe(r)`
  - `_griffe_ansicht(sel)`
  - `griff_bei(pos, sel)` — Der Griff („nw“ … „se“ oder „rot“) des gewählten Objekts unter dem Punkt der Ansicht, sonst ``None``.
  - `knopf_liste(sel)` — [(Name, Symbol, Hinweis, Rechteck in der Ansicht)] der Schaltflächen neben dem gewählten Objekt.
  - `knopf_bei(pos, sel)`
  - `_rahmen_malen(p, r)` — Ein Rechteck als Linie in der Farbe des Auswahlrahmens.
  - `_flaeche_malen(p, r)` — Ein Rechteck als weiße Fläche ohne Linie.
  - `objekt_zeichnen(p, seite)` — Auswahlrahmen, Griffe und Drehgriff auf der Seite ``seite`` (Seitenkoordinaten, ``p`` ist auf das Blatt skaliert).
  - `teil_rahmen_zeichnen(p)` — Rahmen und Griffe um den gewählten Diagrammteil bzw. SmartArt-Knoten (in den Koordinaten der Ansicht, mit der Drehung des Objekts).
  - `objekt_abwahl_melden()` — Vor dem Abwählen des gewählten freien Objekts: der Editor wählt dessen Diagrammteil bzw. SmartArt-Knoten ab.
  - `knoepfe_zeichnen(p)` — Die Schaltflächen neben dem gewählten Objekt (in den Koordinaten der Ansicht).
  - `objekt_maus_druecken(ev)` — ``True``, wenn der Mausdruck ein Objekt, einen Griff oder eine Schaltfläche betraf.
  - `objekt_maus_bewegen(ev)`
  - `objekt_maus_loslassen(ev)`

### `vcl/qt/widgets/dokumentansicht/ansicht/tabellen_bedienung.py`

Tabellen auf dem Blatt bedienen: Griffe an der Tabelle, Spalten- und Zeilenränder ziehen, Tabelle zeichnen (Stift) und Linien löschen (Radiergummi).

- **class `TabellenBedienung`**
  - `_tabelle_init()`
  - `tabelle_taste_loeschen(rueckwaerts)` — Rücktaste bei ganz gewählter Tabelle und Entf nach der Wahl über den Verschiebegriff löschen die Tabelle als Ganzes; sonst ``False`` (Entf leert
  - `_zellplaetze(tid)` — [(Seite, Platz)] der Zellen der Tabelle (ohne wiederholte Kopfzeilen).
  - `_tabellen_rahmen(tid)` — (Seite, Rechteck der Tabelle in Seitenkoordinaten) auf der ersten Seite, auf der sie steht; sonst ``None``.
  - `_v(seite, x, y)`
  - `_ansicht_rect(seite, r)`
  - `tabellen_griffe()` — {Name: QRectF} der Griffe der Tabelle an der Schreibmarke in Koordinaten der Ansicht; leer ohne Tabelle.
  - `_spanne(zelle, breit)`
  - `_rand_bei(pos)` — (Art, Tabelle, Index) des Zellenrands unter dem Punkt der Ansicht; Art ``spalte`` oder ``zeile``; ``Index``: letzte Spalte links bzw. letzte Zeile
  - `tabellen_zeichnen(p)` — Griffe der Tabelle, die Vorschau beim Ziehen und die Stift-Vorschau (in Koordinaten der Ansicht).
  - `tabellen_maus_druecken(ev)`
  - `tabellen_maus_bewegen(ev)`
  - `tabellen_maus_loslassen(ev)`
  - `tabellen_modus_setzen(modus)` — ``"stift"``, ``"radierer"`` oder ``None`` (aus).
  - `_radieren(pos)` — Eine Zellenlinie unter dem Punkt löschen: die beiden Zellen daneben werden zu einer.

### `vcl/qt/widgets/dokumentansicht/ansicht/vorschau_ansicht.py`

Vorschau im Dokumentfenster: statt des Dokuments steht eine schreibgeschützte Zeichenfläche mit einer abgeleiteten Fassung da — der Brief eines

- `aktiv(tab, art)`
- `zeigen(tab, kennung, art)` — ``kennung``: ein Nebendokument des Frameworks; die Vorschau gibt es beim Beenden wieder frei.
- `beenden(tab)`

## `vcl/qt/widgets/dokumentansicht/bearbeitung`

### `vcl/qt/widgets/dokumentansicht/bearbeitung/__init__.py`

Paket.


### `vcl/qt/widgets/dokumentansicht/bearbeitung/freie_bilder_geometrie.py`

Maße und reine Geometrie der frei positionierten Bilder im Editor (Griffe, Rahmen, Anpassungsgriffe) — kein Zeichnen, keine Maus, kein Zustand.

- `griff_mitte(r, name)` — Mitte des Griffs ``name`` (acht Größengriffe oder ``rot``) am Rahmen ``r``.
- `abbilden(r, a, rr)` — Ein Rechteck in logischen Bildpunkten des Objekts (Breite ``b`` × Höhe ``h``) in Editor-Koordinaten (Zoom, Lage) umrechnen.
- `um_mitte_drehen(punkt, r, grad)` — Ein Punkt um die Mitte von ``r`` um ``grad`` Grad gedreht.
- `adj_lagen(r, a, vorlaeufig)` — Lage der Anpassungsgriffe (gelbe Raute) einer Form in Editor-Koordinaten: {"adj0": Punkt, …}; leer bei anderen Objekten.
- `drehwinkel(mitte, pos, raster)` — Der Winkel (Grad, 0 = oben) von der Mitte zur Maus; ``raster``: auf 15 Grad gerundet.
- `_kanten_verschieben(r, griff, dx, dy)`
- `groesse_rechteck(r, griff, dx, dy, frei)` — Das Rechteck ``r`` nach dem Ziehen am Griff ``griff`` um (``dx``, ``dy``); ohne ``frei`` bleibt das Seitenverhältnis erhalten.

### `vcl/qt/widgets/dokumentansicht/bearbeitung/freie_bilder_knoepfe.py`

Frei positionierte Bilder im Editor: die Schaltflächen neben dem gewählten Objekt und ihre Menüs — Layoutoptionen, Formstile, Füllung, Kontur,

- **class `FreieBilderKnoepfeMixin`**
  - `_frei_knopf(name, pos)`
  - `_frei_befehl_knopf(name, pos)` — Bild: Vergrößern (Ansicht mit Zoom) und Zuschneiden; Diagramm: Elemente, Stile, Einstellungen (Datenfenster) — jeweils der Befehl des Bandes.
  - `_frei_anker_menue(pos)` — Menü des Absatz-Symbols links vom Rahmen: Absatzformat zurücksetzen, Symbol ausblenden.
  - `_frei_anker_ausblenden()`
  - `_frei_absatz_zuruecksetzen()` — Der Absatz, an dem das Objekt hängt, bekommt Ausrichtung, Einzüge und Abstände zurück (das Objekt bleibt).
  - `_frei_wirken(**teile)`
  - `_frei_formstile(pos)`
  - `frei_formstile_menue(parent, ed)`
  - `_frei_formatierung(reiter)` — Zahnrad am Diagramm und Rechtsklick „Formatieren“: die Seitenleiste „Formatierung“ für das gewählte Objekt (Diagramm, SmartArt, Form, Bild …).
  - `_frei_effekte()` — „Weitere Effekte …“: die Seitenleiste „Formatierung“ mit den Effekten.
  - `_frei_fuell(pos)`
  - `frei_fuell_menue(parent, ed)`
  - `_frei_fuell_fenster(art)` — „Fülleffekte“, „Weitere Farbverläufe/Texturen/Muster“: die Seitenleiste „Formatierung“ auf „Füllung und Linie“ mit dieser Füllungsart.
  - `_frei_kontur(pos)`
  - `frei_kontur_menue(parent, ed)`
  - `_frei_linien_fenster()` — „Weitere Linien …“: die Seitenleiste „Formatierung“ auf dem Reiter „Füllung und Linie“ (Farbe, Breite, Strichart).
  - `bild_layout_popup(global_pos)`
  - `_frei_layout_popup(global_pos)`
  - `bild_layout_dialog()` — Das Fenster „Layout“ für das markierte Bild (frei oder im Text).

### `vcl/qt/widgets/dokumentansicht/bearbeitung/freie_bilder_knoten.py`

Frei positionierte Bilder im Editor: Teile eines Diagramms und Knoten eines SmartArt — Lage der Knoten, Teil bzw. Knoten per Klick wählen,

- **class `FreieBilderKnotenMixin`**
  - `_frei_sa_geo(a)` — Rechtecke der SmartArt-Knoten (logisch), zwischengemerkt, bis sich Knoten oder Größe ändern.
  - `_frei_knoten_rect(r)` — Der gewählte SmartArt-Knoten in Editor-Koordinaten (ohne Drehung) oder None.
  - `frei_teil_rahmen(r)` — (Drehwinkel, Mitte des Objekts, [(Rechteck, Griffpunkte)]) des gewählten Diagrammteils bzw. SmartArt-Knotens in Koordinaten der Ansicht;
  - `_frei_teil_griffe(x, achse)` — Die Griffpunkte am Rahmen eines Teils: an einer Achse die beiden Enden, am Zeichnungsbereich keine, sonst die acht des Rahmens.
  - `_frei_bildfeld_gewaehlt(a)` — Die Id des Knotens, dessen Bildfeld gewählt ist (Klick in das Bildfeld des gewählten Knotens), sonst None.
  - `_frei_bildfeld_rect(r, a)` — Das gewählte Bildfeld in Koordinaten der Ansicht oder None.
  - `_frei_sa_felder(a)` — (Bildfelder, Felder der Aufzählungspunkte) der SmartArt-Knoten (logisch), zwischengemerkt, bis sich Knoten oder Größe ändern.
  - `_frei_punktfeld(a)` — (Id, Rechteck logisch, Überschrift steht mit im Feld) des gewählten Felds mit Aufzählungspunkten (Klick in das Feld des gewählten Knotens)
  - `_frei_punktfeld_rect(r, a)` — Das gewählte Feld mit Aufzählungspunkten in Koordinaten der Ansicht oder None.
  - `_frei_punktfeld_edit_starten(text)` — Mehrzeiliges Eingabefeld über dem gewählten Feld mit Aufzählungspunkten: eine Zeile je Punkt (steht die Überschrift mit im Feld, ist sie
  - `frei_knoten_bild_waehlen()` — Das gewählte Bildfeld bekommt ein Bild aus einer Datei (Doppelklick oder Enter); ``False``, wenn kein Bildfeld gewählt ist.
  - `frei_bildfeld_gewaehlt()` — Ob das Bildfeld des gewählten SmartArt-Knotens gewählt ist (für das Rechtsklick-Menü).
  - `frei_knoten_hat_bild()` — Ob der Knoten des gewählten Bildfelds ein Bild hat.
  - `frei_knoten_bild_entfernen()` — Das Bild aus dem gewählten Bildfeld entfernen (der Platzhalter kommt zurück); ``False``, wenn dort keines ist.
  - `_frei_knoten_bild_taste(e)` — Taste bei gewähltem Bildfeld: Enter/F2 wählt ein Bild, Entf/Rücktaste entfernt das Bild des Knotens.
  - `frei_teil_tipp(e)` — Mausbewegung über dem gewählten Objekt (kein Griff, kein Knopf): Name des Diagrammteils als Tooltip.
  - `frei_knoten_taste(e)` — Taste bei gewähltem SmartArt-Knoten: Enter/F2 oder Tippen schreibt im Knoten; ``True``, wenn die Taste dazu gehört.
  - `_frei_teil_klick(pos, a)` — Ein Klick in das markierte Diagramm wählt den Teil darunter, in das markierte SmartArt den Knoten darunter.
  - `_frei_teilwahl_aufheben()` — Vor dem Abwählen des Objekts: den gewählten Diagrammteil bzw. SmartArt-Knoten wieder abwählen.
  - `_frei_teil_tipp(e, pos, griff)` — Beim Überfahren des markierten Diagramms steht der Name des Teils unter der Maus im Tooltip.
  - `_frei_knoten_feld(kn, ident, text)` — Das Eingabefeld über dem Knoten ``ident``: Knotentext, dahinter (oder statt seiner, mit „Tippen ersetzt die Auswahl“) die getippten Zeichen.
  - `frei_knoten_edit_starten(text)` — Ein Eingabefeld über dem gewählten SmartArt-Knoten (Doppelklick, Enter oder Tippen). ``text``: bereits getippte Zeichen werden hinter den
  - `_frei_knoten_edit_ende(verwerfen)` — Das Eingabefeld schließen und den Text in den Knoten übernehmen (``verwerfen``: nicht übernehmen).

### `vcl/qt/widgets/dokumentansicht/bearbeitung/freiform_bedienung.py`

Punkte einer Form bearbeiten mit der Maus (Zeichentools ▸ Form bearbeiten ▸ Punkte bearbeiten); Rechnen in ``editor/objekte/freiform.py``.

- `aktiv(ed)`
- `starten(ed)` — Die gewählte Form in eine Freiform umwandeln (falls nötig; ein Schritt für Rückgängig) und den Modus einschalten.
- `beenden(ed)`
- `_eintrag(ed)`
- `_punkte(ed, a)`
- **class `_Abb`** — Anteil (0..1) im Zeichenrechteck der Form ↔ Bildschirm (Editorkoordinaten) für ein Objekt (Zoom, Lage, Drehung).
  - `__init__(a, r)`
  - `zu_schirm(x, y)`
  - `zu_anteil(pos)`
- `_punkt_bei(punkte, abb, pos)` — Index des Punkts (oder Steuerpunkts) unter der Maus; Punkte gehen vor Steuerpunkten.
- `zeichnen(ed, p, r, a)` — Punkte (Quadrate), Steuerpunkte (Kreise mit Haltelinie) und den gewählten Punkt (gefüllt) der Form.
- `_speichern(ed, punkte)`
- `_vorschau(ed, key, a, punkte)` — Das Bild der Form mit den vorläufigen Punkten neu zeichnen — ohne Dokumentschritt.
- `_maus_press(ed, e, punkte, abb, pos)`
- `_maus_move(ed, e, key, a, abb, pos)`
- `_maus_release(ed, a)`
- `_maus_doppel(ed, punkte, abb, pos)`
- `maus(ed, e, art)` — True, wenn das Ereignis zum Bearbeiten der Punkte gehört (art: press, move, release, doppel).
- `taste(ed, e)` — Esc beendet den Modus, Entf/Rücktaste löscht den gewählten Punkt (nie die ganze Form).

### `vcl/qt/widgets/dokumentansicht/bearbeitung/kern_befehle.py`

Bandbefehle des Editors für Absatz, Liste, Rahmen, Tabulator, Formatvorlage, Abschnitt, Verknüpfung und Ersetzen im Text.

- **class `KernBefehle`** — Gemischt in ``KernEditor``: nutzt ``self.kennung`` und ``self.ansicht`` des Editors.
  - `set_outline(an)`
  - `ist_versteckt()`
  - `set_versteckt(an)`
  - `format_aufnehmen()` — Zeichen- und Absatzformat an der Schreibmarke für „Format übertragen“.
  - `format_uebertragen(probe)` — Das aufgenommene Format auf die Auswahl legen (Zeichen) — bei leerer Auswahl auf den Absatz.
  - `set_indents(links_mm, rechts_mm, erste_mm)`
  - `absatz_option(name)` — Eine Absatzoption (``editor/seite/absatzopt.py``) des Absatzes an der Schreibmarke.
  - `absatz_option_setzen(name, wert)`
  - `set_absatzopt(opt)`
  - `set_tabstopps(stopps)` — Tabstopps als Liste aus (Millimeter, Ausrichtung, Füllzeichen).
  - `standard_tab_mm()`
  - `set_standard_tab_mm(mm)`
  - `toggle_rtl()`
  - `absatzrahmen()`
  - `set_absatzrahmen(text)`
  - `absatzschatten()`
  - `set_absatzschatten(fuell, muster, musterfarbe)`
  - `liste_spec()` — Beschreibung der Liste am Absatz der Schreibmarke (für die Listenfenster), ``None`` ohne Liste.
  - `set_liste(spec)` — Wendet die Liste auf die Absätze der Auswahl an (``None``: Liste entfernen). Folgt sie unmittelbar auf eine gleiche Liste, zählt sie weiter.
  - `liste_neu_beginnen(start)`
  - `stil_aus_auswahl()` — Die Werte des Absatzes an der Schreibmarke als Vorgabe für „Neue Formatvorlage“ (aus dem Framework; die Liste ergänzt der Editor).
  - `stil_neu_anwenden(name)` — Nach dem Ändern einer Vorlage im Katalog: das Dokument übernimmt die neue Definition (über das Framework).
  - `stil_entfernen(name)`
  - `stil_tasten()` — Tastenkombinationen der Formatvorlagen (``taste`` im Katalog) auf der Zeichenfläche setzen.
  - `apply_design(text_schrift, kopf_schrift, farbe)` — Dokumentdesign (Entwurf ▸ Design): Schrift des Fließtextes, Schrift und Farbe der Überschriften — über die Formatvorlagen des Dokuments.
  - `abschnitt_einfuegen(art)`
  - `abschnitt_entfernen()`
  - `abschnitt_gehe(n)`
  - `seite_letzter_block()` — Der letzte Absatz des Haupttextes (für Seiten, die am Ende des Dokuments eingefügt werden).
  - `insert_link(href, text, tipp)` — Verknüpfung auf die Auswahl; ohne Auswahl und mit ``text`` wird der Text eingefügt, sonst gilt sie für das Wort an der Schreibmarke.
  - `note_loeschen(art, note_id)`
  - `rohtext()` — Der Text des Dokuments mit U+2029 zwischen den Absätzen (Stellen wie bei ``textCursor().position()``).
  - `replace_range(von, bis, neu, erwartet, markdown)` — Ersetzt [von, bis) des Rohtextes durch ``neu``; mit ``erwartet`` nur, wenn dort noch dieser Text steht. ``markdown``: Auszeichnungen
  - `_markdown_ersetzen(von, bis, neu)`
  - `ersetze_verfolgt(von, bis, neu, autor)` — Wie ``replace_range``, aber als nachverfolgte Änderung des Bearbeiters ``autor``.
  - `_zellen_der_auswahl()` — (Tabelle, [(Zeile, Spalte)]) der Zellen der Auswahl (sonst der Zelle der Schreibmarke); ``None`` außerhalb einer Tabelle.
  - `_absaetze_der_zelle(zelle)`
  - `tabelle_rahmen_umschalten()`
  - `tabelle_rahmen_an()`
  - `tabelle_ist_frei()` — Ob die Tabelle an der Schreibmarke frei platziert ist (am Verschiebegriff versetzt).
  - `tabelle_in_textfluss()` — Die frei platzierte Tabelle steht wieder im Textfluss, an der Stelle ihres Ankers.
  - `tabelle_rahmen_linie(linie)` — Rahmen der Tabelle aus einer ``Linie`` (``None`` = ohne Rahmen).
  - `tabelle_rahmen_lesen()`
  - `zell_fuellung()`
  - `tabelle_optionen()` — Kopfzeile, Streifen, erste Spalte und Vorlage der Tabelle an der Schreibmarke.
  - `tabelle_vorlage_anwenden(name, kopf, streifen, spalte)` — Wendet eine Tabellenvorlage (Füllungen, Fettdruck, Rahmen) auf die Zellen an; die Optionen bleiben an der Tabelle gespeichert.
  - `tabelle_option_umschalten(schluessel)`
  - `zell_senkrecht(wo)`
  - `zell_waagrecht(ausrichtung)`
  - `zell_richtung(richtung)`
  - `tabelle_gitternetz_an()`
  - `tabelle_gitternetz()`
  - `zellmasse()` — (Breite, Höhe) der Zelle an der Schreibmarke in Bildpunkten, wie sie das Layout setzt; ``None`` außerhalb einer Tabelle.
  - `spalte_breite_setzen(mm)`
  - `zeile_hoehe_setzen(mm)`
  - `_spaltenbreiten_gemessen(t)` — Breiten aller Spalten: die gesetzten, sonst die vom Layout gemessenen.
  - `tabelle_anpassen(art)` — ``inhalt``, ``fenster``, ``spalten_gleich``, ``zeilen_gleich``, ``fest``.
  - `installEventFilter(filter_)` — Ereignisfilter (Minileiste) gehören an die Zeichenfläche, auf der Tasten und Maus ankommen.
  - `canPaste()`
  - `mini_zeigen(pos)` — Minileiste über der Auswahl (nach dem Auswählen mit der Maus).
  - `kontextmenue_zeigen(pos)` — Das Rechtsklickmenü an der Stelle zeigen (Text, Tabelle oder gewähltes Objekt); die Schreibhilfe ergänzt Vorschläge, die Minileiste steht daneben.
  - `verknuepfung_folgen(ziel)` — Strg+Klick auf eine Verknüpfung: ``#Name`` springt zur Textmarke, sonst öffnet das System die Adresse.
  - `tabellen_verbinden()` — Belegt die Rückrufe der Zeichenfläche für die Tabellenbedienung.
  - `tabelle_ganz_waehlen(tid)` — Wählt die ganze Tabelle (von der ersten bis zur letzten Zelle) und zeigt die Minileiste.
  - `tabelle_maus_aendern(art, tid, wert)`
  - `_zeilenhoehe_gemessen(tid, zeile)`
  - `tabelle_zeichnen_an(stelle, zeilen, spalten, breite)` — Tabelle mit dem Stift gezeichnet: sie entsteht an der Stelle, an der das Ziehen begann, mit Tabellenraster (wie ``insert_table``) und der
  - `tabelle_zellen_vereinen(tid, a, b)` — Radiergummi: die Zellen ``a`` und ``b`` (Anker) werden zu einer Zelle verbunden, wenn sie ein Rechteck bilden.
  - `quellen()` — Die Literaturquellen des Dokuments (Kopie; ändern über ``quelle_hinzufuegen`` und ``quelle_entfernen``).
  - `zitierweise()`
  - `zitierweise(name)`
  - `quelle_hinzufuegen(q)`
  - `quelle_entfernen(tag)`
  - `seiten_von(offsets)` — Die angezeigten Seitenzahlen der Stellen im Rohtext (``"?"``, wenn eine Stelle nirgends steht).
  - `_formular_klick(pos)` — Klick auf ein Formularfeld (Kontrollkästchen, Auswahl, Datum, Text, Schaltfläche).
  - `abschnitt_seite(nr)` — Die Seiteneinrichtung des Abschnitts ``nr`` (ohne Angabe: an der Schreibmarke) als Kopie zum Ändern.
  - `abschnitt_seite_setzen(nr, seite)`
  - `abschnitte_anzahl()`
  - `abschnitt_beginn(nr)`
  - `abschnitt_beginn_setzen(nr, art)`
  - `seitenzahl_anwenden(w)` — Seitenzahl nach den Werten des Fensters: für das ganze Dokument, ab der aktuellen Seite (neuer Abschnitt) oder den aktuellen Abschnitt.
  - `seite_letzter_block()` — Der letzte Absatz des Haupttextes, der auf der Seite der Schreibmarke beginnt.
  - `leere_seite(quer)` — Ein neues, leeres Blatt hinter der Seite der Schreibmarke; der Text wird nicht geteilt. Hat das Blatt eine andere Ausrichtung als der
  - `note_text_setzen(art, note_id, text)` — Ändert den Text einer Fuß- oder Endnote (tippt das Feld „Noten“, ein Rückgängig-Schritt je Pause).
  - `_blatt(i)` — Lage des Blattes ``i`` in der Ansicht: ``x`` links, ``H`` Höhe, ``ml`` linker Rand und ``cw`` Textbreite (Bildpunkte der Ansicht).
  - `blatt_oben(i)`
  - `_blatt_bei_y(y)`
  - `cursorRect()`
  - `seitenzahl_zone(bereich, zone, ausr, muster, zahl)` — Seitenzahl in Kopf- oder Fußzeile (``zone``) für das Dokument, ab der aktuellen Seite (neuer Abschnitt) oder den aktuellen Abschnitt.
  - `gliederung_ebene(delta)` — Gliederungsansicht: Überschrift des Absatzes um ``delta`` Ebenen herauf- (−1) oder herabstufen (+1); Ebene 0 ist Fließtext.
  - `blasen_setzen(konfig, schrift)` — Einstellungen der Sprechblasen im Seitenrand (``sprechblasen.konfig_lesen``) übernehmen und neu setzen.
  - `_blase_aktion(art, kid, pos)`
  - `kommentar_bearbeiten(kid)` — Fragt den neuen Text des Kommentars und setzt ihn.
  - `tabelle_ohne_rahmen_waehlen()` — Markiert die nächste Tabelle ohne Rahmen hinter der Schreibmarke (am Ende geht es vorn weiter). → ``False``, wenn es keine gibt.
  - `aehnlich_formatiert()` — Alle Strecken (Stellen im Rohtext) mit derselben Zeichenformatierung wie das Zeichen an der Schreibmarke.
  - `naechstes_objekt_waehlen()` — Springt zum nächsten Objekt (im Text oder frei positioniert) hinter der Schreibmarke und wählt es (am Ende geht es vorn weiter).
- **class `_TabellenRef`** — Wie ``KernTabelle``, wenn die Tabelle nicht an der Schreibmarke steht (nur Id und Tabelle).
  - `__init__(tabelle)`

### `vcl/qt/widgets/dokumentansicht/bearbeitung/kern_cursor.py`

Kern cursor: aus ``vcl.qt.widgets.dokumentansicht.bearbeitung.kern_editor`` herausgelöst.

- **class `KernCursor`** — Ein Textzeiger mit den gebräuchlichen Aufrufen eines Qt-Textcursors, aber auf dem Dokumentmodell: Stellen sind Zeichenstellen im Rohtext
  - `__init__(editor)`
  - `_text()`
  - `_ende()`
  - `position()`
  - `anchor()`
  - `hasSelection()`
  - `selectionStart()`
  - `selectionEnd()`
  - `selectedText()`
  - `setPosition(pos, mode)`
  - `clearSelection()`
  - `atBlockEnd()`
  - `atBlockStart()`
  - `atStart()`
  - `atEnd()`
  - `_absatz_grenzen(pos)` — (Anfang, Ende) des Absatzes, in dem die Stelle liegt (Stellen im Rohtext).
  - `movePosition(op, mode, n)`
  - `select(art)`
  - `_uebernehmen()`
  - `insertText(text, _format)` — Fügt Text an dieser Stelle ein (eine Auswahl wird ersetzt); ein übergebenes Qt-Format bedeutet: ohne Zeichenformat des Umfelds.
  - `removeSelectedText()`
  - `beginEditBlock()`
  - `endEditBlock()`
  - `currentTable()` — Die Tabelle, in der die Schreibmarke steht (sonst ``None``).
  - `currentList()` — Die Liste des Absatzes an der Schreibmarke (sonst ``None``).

### `vcl/qt/widgets/dokumentansicht/bearbeitung/kern_editor.py`

- `_hex(farbe)` — ``QColor`` oder Farbtext als ``#rrggbb``; ungültig oder ``None``: ``None`` (Eigenschaft entfernen).
- **class `KernDokument`**(QObject) — Der Teil der Dokumentschnittstelle, den Fenster und Statusleiste abfragen (Änderungsstatus, Zeichenzahl, Signal bei Änderung).
  - `__init__(editor)`
  - `isModified()`
  - `setModified(an)`
  - `melde_status()` — Meldet ``modificationChanged``, wenn sich der Änderungsstatus seit der letzten Meldung geändert hat.
  - `revision()` — Zählt jede Änderung des Dokuments (auch Rückgängig und Wiederholen); gleiche Zahl heißt gleicher Inhalt.
  - `standardschrift()` — Familie und Größe (Punkt) der Grundschrift des Dokuments, so wie der Kern sie führt.
  - `toPlainText()`
  - `resource(_art, url)` — Das Bild einer Ressource (für die Bildfunktionen); ``None`` ohne eine solche.
  - `addResource(_art, url, bild)`
  - `blockCount()`
  - `characterCount()`
- **class `KernTabelle`** — Die Tabelle an der Schreibmarke: Id, Zeile und Spalte; Maße über Zeilen- und Spaltenzahl.
  - `__init__(tabelle, zeile, spalte)`
  - `rows()`
  - `columns()`
- **class `KernListe`** — Die Liste des Absatzes an der Schreibmarke; ``stil`` ist die Aufzählungs- oder Zahlenart (Name im Dokumentenmodell).
  - `__init__(definition, ebene)`
  - `stil()` — Art der Liste auf der Ebene des Absatzes: ``disc``, ``circle``, ``square``, ``dezimal``, ``klein``, ``gross`` …
- **class `KernEditor`**(KernBefehle, KernObjekte, FreieBilderKnoepfeMixin, FreieBilderKnotenMixin, QObject)
  - `__init__(kennung, parent)`
  - `_im_framework_bewegt(kennung)`
  - `_im_framework_geaendert(kennung)`
  - `_geaendert()`
  - `_bewegt()`
  - `_seite_melden()`
  - `document()`
  - `textCursor()`
  - `setTextCursor(c)` — Setzt Anker und Kopf der Auswahl auf die Stellen des Zeigers.
  - `widget()`
  - `setFocus()`
  - `viewport()`
  - `setReadOnly(an)`
  - `isReadOnly()`
  - `set_formatzeichen(absatz, leer)`
  - `opt(schluessel, standard)` — Eine Einstellung des Hauptfensters (``ui/…``, ``bearbeiten/…``); ohne Hauptfenster oder Eintrag der Standardwert.
  - `__getattr__(name)`
  - `zoom()`
  - `set_zoom(faktor)`
  - `current_page()`
  - `page_count()`
  - `word_count()`
  - `tabelle_an_marke()` — ``KernTabelle`` der Tabelle, in der die Schreibmarke steht (sonst ``None``).
  - `tabelle_sortieren(tabellen_id, spalte, aufsteigend)` — Sortiert die Zeilen der Tabelle nach einer Spalte (zentrale Bearbeitung ``tabelle_sortieren``).
  - `liste_an_marke()`
  - `_recount()`
  - `_kf()` — Der Kopf-/Fußzeilen-Bearbeiter, solange die Schreibmarke dort steht (dann wirken die Start-Werkzeuge auf die Zeile), sonst ``None``.
  - `position_im_text(pos)` — Die Zeichenstelle im Gesamttext (Absätze durch je ein Zeichen getrennt).
  - `noten()`
  - `kommentare()`
  - `_absatz_an_marke()`
  - `_zeichen()` — Das wirksame Zeichenformat an der Schreibmarke (am Anfang einer Auswahl: das erste Zeichen); im Kopf-/Fußfeld das Format der Zeile.
  - `zeichenformat()` — Das wirksame Zeichenformat an der Schreibmarke (Modellnamen, Wörterbuch).
  - `absatzformat()` — Das wirksame Absatzformat des Absatzes an der Schreibmarke (Modellnamen, Wörterbuch).
  - `current_style()`
  - `_zf(aenderung)`
  - `toggle_bold(an)`
  - `toggle_italic(an)`
  - `toggle_underline(an)`
  - `toggle_strike(an)`
  - `set_script(art)`
  - `set_font_family(familie)`
  - `set_font_size(pt)`
  - `grow_font(delta)`
  - `set_text_color(farbe)`
  - `set_highlight(farbe)`
  - `set_capitalization(art)` — Schreibweise der Buchstaben als Zeichenformat des Kerns: ``"kapitaelchen"``, ``"gross"`` (Großbuchstaben) oder ``"normal"``.
  - `set_letter_spacing(px)`
  - `clear_formatting()`
  - `change_case(art)` — Groß-/Kleinschreibung des markierten Textes ändern (``art``: „gross“, „klein“, „wortanfang“, „satzanfang“).
  - `_af(aenderung)`
  - `set_alignment(al)`
  - `change_indent(delta_mm)`
  - `_absatz_formatwert(name)`
  - `set_line_spacing(faktor)`
  - `set_line_height(art, wert)` — Zeilenabstand: ``faktor`` (Vielfaches), ``mindestens`` oder ``genau`` (Punkt).
  - `set_paragraph_spacing(davor_pt, danach_pt)`
  - `set_page_break_before(an)`
  - `apply_style(name)` — Formatvorlage ``name`` auf die Auswahl anwenden – das Framework holt sie aus dem Katalog ins Dokument.
  - `toggle_list(art, stil)`
  - `list_level(schritte)`
  - `insert_table(zeilen, spalten)`
  - `insert_page_break()`
  - `insert_column_break()`
  - `insertPlainText(text)`
  - `undo()`
  - `redo()`
  - `cut()`
  - `copy()`
  - `paste()`
  - `selectAll()`
  - `toPlainText()`
  - `abschnitt_nr()`
  - `abschnitt_seite()` — Die Seiteneinrichtung des Abschnitts an der Schreibmarke (eine Kopie zum Ändern).
  - `page()` — Die Seiteneinrichtung des Abschnitts an der Schreibmarke zum Lesen (zum Ändern: ``abschnitt_seite``); je Stand des Dokuments einmal geholt.
  - `_seite_ersetzen(index, seite)` — Die Seiteneinrichtung des Abschnitts ersetzen: ihre Felder gehen als Wörterbuch an das Framework.
  - `page_settings_changed(seite)`
  - `kopffuss_zeile_setzen(zeile, text, ausrichtung)` — Kopf- oder Fußzeile (``header``, ``footer``, ``first_header``, ``first_footer``) des Abschnitts an der Schreibmarke durch Text ersetzen.
  - `seitenzahl_einfuegen()` — Die Seitenzahl in die Fußzeile des Abschnitts an der Schreibmarke setzen.
  - `apply_page(seite)`
  - `set_zeilennummern(an, neu)`
  - `geruest_aufbauen(zeilen, benutzer, heute)` — Schreibt das Gerüst einer Dokumentvorlage in das (leere) Dokument: Absätze, Auszeichnungen und die Lücken « … » zum Ausfüllen.
  - `select_range(von, bis)` — Wählt die Stellen [von, bis) des Rohtextes (Absätze durch ein Zeichen getrennt) aus.
  - `ensureCursorVisible()`
  - `set_wellen(funde)` — Zeigt die Funde der Schreibhilfe als Wellenlinien unter dem Text.
  - `set_suchtreffer(treffer)` — Hebt die Fundstellen (Rohtext-Stellen) in der Zeichenfläche hervor; eine leere Liste nimmt sie weg.
  - `ersetze_roh(von, bis, neu, zeichen, absatz, vorlage)` — Ersetzt eine Fundstelle; die Schreibmarke steht danach hinter dem eingesetzten Text.
  - `alle_ersetzen_roh(auftrag, ersatz, von, bis, zeichen, absatz, vorlage, zwischenablage)`
  - `_bereiche_offsets(bereiche, wert)` — Die ``bereiche`` als Liste von {"von", "bis", "wert"} mit Stellen im Rohtext (Absätze durch ein Zeichen getrennt).
  - `_format_bei(pos)`
  - `_springe(bereiche, delta)` — Wählt den nächsten (``delta`` 1) oder vorigen (-1) Bereich hinter bzw. vor der Schreibmarke (mit Umlauf); ``None``, wenn es keinen gibt.
  - `_markup_vorgabe()` — Der Markup-Filter des Dokuments (Zustand im Framework).
  - `markup()`
  - `set_markup(an)` — Markup zeigen oder ausblenden: das Framework hält den Zustand, die Ansicht folgt auf dessen Meldung.
  - `_im_framework_anzeige(kennung)`
  - `verfolgen()`
  - `set_verfolgen(an)`
  - `bearbeiter_melden()` — Den Namen des Bearbeiters (Einstellungen) ans Framework geben: er steht an Änderungen und Kommentaren, die das Framework ausführt.
  - `vor_aenderung()` — Vor jeder Änderung: Bearbeiter und Zeit für nachverfolgte Änderungen und Kommentare setzen.
  - `kommentar_bereiche()`
  - `kommentar_neu(text)` — Kommentiert die Auswahl (ohne Auswahl das Wort an der Schreibmarke); gibt die Kommentar-Id zurück, ``None`` wenn es nicht geht.
  - `kommentar_text_setzen(kid, text)`
  - `kommentar_geloest(kid, geloest)`
  - `kommentar_loeschen(kid)`
  - `kommentare_alle_loeschen()`
  - `kommentar_springen(delta)`
  - `kommentar_am_cursor()`
  - `aenderungen()` — Die nachverfolgten Änderungen: {"von", "bis", "wert" ("ins"/"del"), "autor", "datum"}.
  - `aenderung_am_cursor()`
  - `aenderung_springen(delta)`
  - `aenderung_annehmen(b, annehmen)`
  - `alle_aenderungen(annehmen)`
  - `aenderung_sichtbar(b)` — Ob eine Änderung zum gewählten Markup gehört (Bearbeiter, Tag).
  - `angezeigte_aenderungen(annehmen)`
  - `noten_stellen()`
  - `note_neu(art, text)`
  - `note_springen(delta, art)`
  - `kopffuss()` — Der Bearbeiter für Kopf- und Fußzeile direkt auf der Seite (wird beim ersten Aufruf angelegt).
  - `felder_aktualisieren()` — Rechnet die Felder neu, deren Ergebnis das Dokument selbst bestimmt (Nummern der Beschriftungen).
  - `tabelle_aktion(art)` — Zeilen und Spalten einfügen und löschen, ganze Tabelle löschen — an der Zelle der Schreibmarke. ``False``, wenn keine Tabelle gewählt ist.
  - `zellen_im_bereich()` — (Tabelle, [(Zeile, Spalte)]) der Zellen, die die Auswahl überstreicht; ohne Auswahl die Zelle der Schreibmarke.
  - `zellen_verbinden()` — Verbindet die überstrichenen Zellen zu einer; ``False``, wenn nichts zu verbinden ist.
  - `zelle_teilen(spalten, zeilen)`
  - `tabelle_teilen()` — Teilt die Tabelle oberhalb der Zeile der Schreibmarke: Die Zeilen ab hier bilden eine neue Tabelle darunter.
  - `zellformat(aenderung)` — Wendet ein Zellformat auf die überstrichenen Zellen (sonst die der Schreibmarke) an.
  - `tabellenformat(aenderung)`
  - `_png(img)` — Die Bytes des Bildes fürs Dokument: ein Rasterbild aus einer Datei (JPEG, GIF …) bleibt im Original, sonst PNG.
  - `objekt_frei_einfuegen(art, daten, breite, hoehe, bild, alt)` — Legt ein frei positioniertes Objekt am Absatz der Schreibmarke an (ein Bild als Darstellung) und wählt es aus; → Id des Objekts.
  - `insert_image(pfad)` — Fügt ein Bild aus einer Datei wie ein Zeichen in den Text ein, auf die Inhaltsbreite begrenzt. Solange Kopf- oder Fußzeile bearbeitet wird,
  - `objekt_gewaehlt()` — Das gewählte frei positionierte Objekt (``FreiesObjekt``) oder ``None``.
  - `objekt_bild(objekt)` — Das Darstellungsbild eines Objekts (Ressource) als ``QImage``; ``None`` ohne Bilddaten.
  - `objekt_setzen(objekt_id, **felder)` — Ändert Felder eines frei positionierten Objekts (``daten``, ``breite``, ``hoehe``, ``bilddaten`` …) in einem Schritt.
  - `frei_daten_lesen(art)` — Die Daten des gewählten freien Objekts dieser Art (WordArt, Form, SmartArt …) oder ``None``.
  - `frei_daten_still(art, **kw)` — Daten des gewählten freien Objekts ändern, ohne das Bild neu zu zeichnen.
  - `frei_einfuegen(art, daten)` — Ein freies Objekt dieser Art mit diesen Daten einfügen und auswählen. → Id.
  - `web()`
  - `set_web(an)`
  - `set_gliederung(an)` — Gliederungsansicht: nur die Überschriften des Dokuments.
  - `set_marken(an)`
  - `set_gitter(an)`
  - `set_zeilenfokus(an)`
  - `set_lesehilfe(papier, buchstaben, wort)` — Lesehilfe: Blattfarbe sowie zusätzlicher Buchstaben- und Wortabstand (Bildpunkte).
  - `set_zeilenluft(faktor)`
  - `set_versteckt_zeigen(an)`
  - `setAcceptDrops(an)`
  - `set_silbenfarben(k)` — Lesehilfe „Silbenfarben“ (``k``: ``SilbenEinstellung`` vom Framework): reine Anzeige, das Dokument bleibt unverändert.
  - `set_lesefokus(groesser, zurueck)` — Lesehilfe: Alles außer dem Absatz der Schreibmarke tritt zurück (``zurueck`` kleiner als 1 = blasser).
  - `objekt_verschieben(objekt_id, seite, rect)` — Setzt ein frei positioniertes Objekt an das Rechteck ``rect`` (Seitenkoordinaten der Seite ``seite``): Es hängt danach am Absatz, der dort
  - `objekt_ebene(wohin)` — Stapelreihenfolge des gewählten Objekts: ``vorn``, ``hinten``, ``vor``, ``zurueck``.
  - `objekt_loeschen()`

### `vcl/qt/widgets/dokumentansicht/bearbeitung/kern_objekte.py`

Objekte im Editor: Auswahl, Angaben und Ändern von Bildern, Formen, Textfeldern, Diagrammen und SmartArt — frei positioniert oder im Text.

- **class `_BildFormat`** — Maße eines Bildes im Text (die Fenster fragen ``width()``, ``height()`` und ``name()``).
  - `__init__(o)`
  - `width()`
  - `height()`
  - `name()`
- **class `KernObjekte`** — Gemischt in ``KernEditor``.
  - `_frei_sel()`
  - `_frei_sel(wert)`
  - `inline_gewaehlt()` — Das Objekt im Text, das die Auswahl genau umfasst (ein Zeichen), sonst ``None``.
  - `objekt_ziel()` — Das Ziel der Bildbefehle: gewähltes freies Objekt oder gewähltes Objekt im Text; sonst ``None``.
  - `objekt_art()`
  - `bild_format()` — Maße des gewählten Bildes im Text (``None``, wenn die Auswahl kein solches Objekt ist).
  - `_bild_cursor()`
  - `_frei_liste()` — [(Schlüssel, Angabe, Bild, Rechteck in Koordinaten der Ansicht, hinten, Seite)] der frei positionierten Objekte in Dokumentreihenfolge.
  - `angabe_speichern(objekt_id, angabe)` — Schreibt die Angabe eines freien Objekts zurück (mit den Bildern, die ``addResource`` des Dokuments gesammelt hat) in einem Schritt.
  - `inline_aendern(objekt_id, **felder)` — Ändert ein Objekt im Text (Größe, Daten, Bild …); neue Bilder aus ``bild_ressource_neu`` kommen im selben Schritt ins Dokument.
  - `bild_setzen(width, height, alt, dekor)` — Größe, Alternativtext und „dekorativ“ des gewählten Bildes im Text.
  - `bild_im_text_einfuegen(img, alt, art, daten)` — Fügt ein Bild (Form, WordArt, Diagramm, Datei …) wie ein Zeichen an der Schreibmarke ein, auf die Inhaltsbreite begrenzt.
  - `inline_daten(art)` — Die Parameter des gewählten Objekts im Text (Kopie); mit ``art`` nur, wenn es von dieser Art ist.
  - `inline_neu_zeichnen(img, daten, breite, hoehe, alt)` — Das gewählte Objekt im Text bekommt ein neues Bild und neue Parameter (Breite bleibt, Höhe folgt dem Seitenverhältnis, wenn nichts angegeben ist).
  - `inline_objekte_der_auswahl()` — Die Objekte im Text, wenn die Auswahl nur aus Objekten (und Leerraum) besteht; sonst ``None``.
  - `bild_ressource(name)` — Das Bild einer Ressource (auch eines, das noch nicht gespeichert ist) oder ``None``.
  - `bild_ressource_neu(img, name)` — Legt ein Bild für die nächste Angabe bereit; → sein Name (er gehört dann in ``n`` bzw. ``fuell['n']`` der Angabe).
  - `objekt_inline_rechteck(objekt_id)` — (Seite, Rechteck) eines Objekts im Text in Seitenkoordinaten oder ``None``.
  - `inline_bei(ziel, punkt)` — Id des Objekts im Text, das an der Stelle ``ziel`` getroffen ist (Klick auf das Zeichen), sonst ``None``.
  - `inline_waehlen(objekt_id)`
  - `objekt_drehen(grad)`
  - `objekt_spiegeln(waagerecht)`
  - `objekt_umbruch(art)` — Textumbruch des gewählten Objekts: ``textfluss`` (im Text), ``quadrat``, ``eng``, ``durch``, ``oben_unten``, ``hinter``, ``vor``.
  - `objekte_verbinden()` — Belegt die Rückrufe der Zeichenfläche (Auswahl, Ziehen, Drehen, Schaltflächen, Doppelklick) mit den Operationen des Editors.
  - `_frei_treffer()` — [(Schlüssel, Angabe, Rechteck in der Ansicht, hinten, Seite)] — wie ``_frei_liste`` ohne Bild (für Diagramm-, SmartArt- und Freiformbedienung).
  - `_frei_angabe()` — Die Angabe des gewählten freien Objekts oder ``None``.
  - `_frei_abbilden(r, a, rr)`
  - `window()`
  - `teil_klick(pos)` — Klick in das gewählte Diagramm oder SmartArt: wählt den Teil bzw. Knoten darunter.
  - `freiform_ereignis(art, ev)` — Maus im Punktebearbeitungsmodus der Freiform (Zeichentools ▸ Form bearbeiten); ``True``, wenn das Ereignis dazu gehört.
  - `freiform_taste(ev)`
  - `freiform_zeichnen(p)`
  - `objekt_gedreht(objekt_id, winkel)`
  - `inline_groesse(objekt_id, breite, hoehe)`
  - `objekt_art_von(art, objekt_id)`
  - `objekt_doppelklick(objekt_id)` — Doppelklick auf ein freies Objekt: Text in Form, Textfeld und WordArt bearbeiten, sonst das Layoutfenster.
  - `zuschnitt_lesen(objekt_id)` — Der Zuschnitt (links, oben, rechts, unten) als Anteile des freien Objekts.
  - `objekt_zuschneiden(objekt_id, seite, rect, zu)` — Zuschneiden-Modus: die Kanten sind gezogen; das Objekt bekommt den neuen sichtbaren Ausschnitt und seine Lage (ein Schritt).

### `vcl/qt/widgets/dokumentansicht/bearbeitung/objekt_texteingabe.py`

Schreiben direkt im gewählten Objekt (WordArt oder Textfeld): ein Qt-Eingabefeld (``QTextEdit``) über dem Objekt.

- `_fmt_unter(cf, k, v)`
- `_fmt_hoch_tief(cf, k, v)`
- `_fmt_schrift(cf, k, v)`
- `_fmt_pt(cf, k, v)`
- `_format_aus_kw(kw)` — Zeichenformat für das Eingabefeld aus Schlüsseln der Texttools (nur die genannten).
- `_lauf_schnitt(cf, setze)` — Fett, kursiv, unterstrichen, durchgestrichen, hoch- und tiefgestellt.
- `_lauf_farben(cf, setze)` — Hervorhebung, Textfarbe (mit Deckkraft) und Kontur; leer = ausdrücklich keine.
- `_lauf_schrift(cf, setze)`
- `_lauf_aus_format(cf, basis)` — Die Zeichenschlüssel, die ein Format ausdrücklich setzt und die vom Objekt abweichen.
- `_basis(d, art)`
- `_widget_laeufe(w, d, art)` — Die Läufe aus dem Eingabefeld; ``None``, wenn der ganze Text ohne eigene Formate ist.
- `_edit_laden(ed)` — Das Eingabefeld mit den Läufen des Objekts füllen (Auswahl bleibt erhalten).
- `_edit_stil(ed)` — Schrift, Farbe und Ausrichtung des Eingabefeldes folgen den Parametern des Objekts (auch nach einem Knopf der Texttools).
- `edit_platzieren(ed)` — Das Eingabefeld deckt das Objekt (folgt dem Blatt beim Scrollen und Zoomen).
- `bearbeiten_starten(ed)` — Schreibt direkt im gewählten Objekt (WordArt oder Textfeld): ein Eingabefeld über dem Text. Eingabe, Markieren, Rückschritt und Enter
- `auswahl_daten(ed)` — Die Zeichenformate der Markierung (oder der Schreibmarke) im Eingabefeld — wirksame Werte, auch die des Objekts. Für den Zustand der
- `edit_uebernehmen(ed)` — Der eingegebene Text mit seinen Formaten kommt ins Objekt (ohne das Feld zu schließen).
- `bearbeiten_beenden(ed)`

## `vcl/qt/widgets/dokumentansicht/dokumentfenster`

### `vcl/qt/widgets/dokumentansicht/dokumentfenster/__init__.py`

Paket.


### `vcl/qt/widgets/dokumentansicht/dokumentfenster/dokument_bereich.py`

Ein geöffnetes Dokument: Zeichenfläche auf grauem Arbeitsgrund, Pfad, Meta, Wiederherstellungs-Kennung.

- **class `DocumentTab`**(QScrollArea)
  - `__init__(kennung, path, title)`
  - `set_layout(art)` — blatt/kern (Drucklayout) \| web (Weblayout, eine endlose Seite) \| doppelt (zwei Seiten nebeneinander).
  - `resizeEvent(ev)`
  - `_rand(seite, mm)`
  - `zeige_lineale(waagerecht, senkrecht)`
  - `_lineale_anordnen()` — Lineale in den Rand des Viewports legen; nur im Drucklayout.
  - `_lineal_v_links(sichtbar)` — Das senkrechte Lineal steht direkt links am Blatt; ist dort kein Platz (Blatt am Fensterrand), am linken Rand wie bisher.
  - `_lineale_neu_zeichnen(*_)`
  - `zoom_breite()` — Seitenbreite: die Seite füllt die Breite des Fensters.
  - `zoom_text()` — Textbreite: der Satzspiegel (Seite ohne linken und rechten Rand) füllt die Breite des Fensters.
  - `zoom_seite()` — Eine Seite: die ganze Seite ist sichtbar.
  - `page()`
  - `is_modified()`
  - `set_path(path)`

### `vcl/qt/widgets/dokumentansicht/dokumentfenster/dokument_reiter.py`

Dokumentreiter ganz oben (mit „+“) und der Stapel der Dokumente darunter.

- **class `DocTabs`**(QObject) — Wie ein QTabWidget, nur dass Reiterleiste und Inhalt getrennt eingebaut werden.
  - `__init__()`
  - `eventFilter(obj, ev)`
  - `_moved(von, nach)`
  - `_bar_changed(i)`
  - `addTab(w, title)`
  - `count()`
  - `widget(i)`
  - `currentIndex()`
  - `currentWidget()`
  - `setCurrentIndex(i)`
  - `setCurrentWidget(w)`
  - `setTabText(i, t)`
  - `setTabIcon(i, icon)`
  - `tabText(i)`
  - `setTabToolTip(i, t)`
  - `removeTab(i)`

### `vcl/qt/widgets/dokumentansicht/dokumentfenster/navigation.py`


### `vcl/qt/widgets/dokumentansicht/dokumentfenster/navigation_hilfen.py`

Navigation hilfen: aus ``vcl.qt.widgets.dokumentansicht.dokumentfenster.navigation`` herausgelöst.

- `_datum(iso)`
- **class `KommentarKarte`**(QFrame) — Ein Kommentar: Verfasser, Datum, Text und Zeigen / Bearbeiten / Gelöst / Löschen; beim Bearbeiten steht der Text in einem Eingabefeld.
  - `__init__(b, k, ed, aktualisieren, pt, bearbeiten, speichern, abbrechen, bearbeite_los)`

### `vcl/qt/widgets/dokumentansicht/dokumentfenster/navigation_panel.py`

Navigation panel: aus ``vcl.qt.widgets.dokumentansicht.dokumentfenster.navigation`` herausgelöst.

- **class `NavigationPanel`**(QWidget)
  - `__init__(get_editor, fenster)`
  - `zeige_tab(key)`
  - `aktuelle_seite()`
  - `showEvent(e)`
  - `hideEvent(e)`
  - `spaeter()`
  - `aktualisieren()`
  - `anzahl(key)` — Wie viele Einträge ein Feld gerade zeigt (für Tests und die Zähler).
  - `_bau_suche()`
  - `zusatz_ausfuehren(d)` — Ein Zusatzfenster (Stimme und Tempo …) in dieser Leiste zeigen: dieselbe Schnittstelle wie die rechte Seitenleiste.
  - `unterfenster(d)` — Ein Unterfenster (Schriftart, Absatz … für „Format“) als Seite hier in der linken Leiste zeigen — die rechte Seitenleiste bleibt zu.
  - `suche_zeigen(text, reiter, element)` — Das Feld öffnen, die Markierung (oder ``text``) einsetzen und in das Suchfeld springen; ``reiter``: Suchen, Ersetzen oder Gehe zu.
  - `_zaehlen()`
  - `_weiter(rueckwaerts)`
  - `_ersetzen_eins()`
  - `_ersetzen_alle()`
  - `_bau_kommentare()`
  - `_kommentar_schrift(key)` — Schriftgröße der Kommentare: in den Karten hier und in den Blasen am Seitenrand.
  - `kommentar_bearbeiten(kid)` — Den Kommentar in seiner Karte bearbeiten (Doppelklick auf die Blase oder „Bearbeiten“).
  - `_bearbeiten_speichern(kid, text)`
  - `_bearbeiten_abbrechen()`
  - `_sortieren(key)`
  - `_anzeigen(key)`
  - `_neu_zeigen()`
  - `_neu_schliessen()`
  - `_neu_speichern()`
  - `_kommentare()`
  - `_bau_ueberschriften()`
  - `_einstellung(key, std)`
  - `_merke(key, wert)`
  - `_schrift(key, speichern)`
  - `_umbrechen(an, speichern)`
  - `_ebene(n)` — Alles bis zur Ebene ``n`` aufklappen, tiefere Ebenen zuklappen.
  - `_ueberschriften()`
  - `_klick(item, _col)`
  - `_kartenfeld(r, leer_text)` — Ein Feld mit Karten in einer Rolle (ohne seitliches Rollen) und einem Hinweis für den leeren Zustand. → (Layout, Hinweis)
  - `_bau_aenderungen()`
  - `_befehl(name)`
  - `_verfolgen_zeigen()`
  - `_bau_noten()`
  - `_karte(titel, text, farbe, kopf_rechts)`
  - `_aenderungen_und_noten()`
  - `_aend_aktion(name, daten)`
  - `_bau_vorlesen()`

### `vcl/qt/widgets/dokumentansicht/dokumentfenster/suchen_feld.py`

„Suchen und Ersetzen“ in der linken Seitenleiste — aufgebaut wie das Fenster der Vorlage, aber als Feld neben dem Text:

- `_gleich(a, b)`
- `_format_text(f)` — „Format: Fett, Schriftart: Arial, Hervorgehoben“ — was als Bedingung an einem Feld hängt.
- `_linie()`
- **class `FormatvorlageWahl`**(QDialog) — Eine Formatvorlage aus der Liste wählen (für „Format ▸ Formatvorlage …“ beim Suchen und Ersetzen).
  - `__init__(parent, aktuell)`
  - `name()`
- **class `SuchenFeld`**(QWidget) — Inhalt des Feldes „Suchen und ersetzen“. ``unterfenster(dialog) -> bool`` zeigt ein Unterfenster in der linken Leiste (wie ``exec``).
  - `__init__(get_editor, unterfenster)`
  - `_feld()`
  - `_knopf(text, menue)`
  - `_sprung(symbol, tipp)` — Pfeilknopf neben dem Suchfeld (vorheriger/nächster Treffer) — quadratisch, so hoch wie das Feld.
  - `_titel(text, feld)`
  - `_bau_suchen()` — Aufbau von oben nach unten: was man sucht (Feld, Pfeile, Trefferzahl), was man einsetzt (nur Reiter Ersetzen), dann zwei
  - `eventFilter(obj, e)`
  - `keyPressEvent(e)`
  - `_bau_gehe_zu()`
  - `_element_gewaehlt(t)`
  - `gehe(richtung)`
  - `zeige(reiter, element)` — Reiter „Suchen“, „Ersetzen“ oder „Gehe zu“ zeigen; bei „Gehe zu“ optional das Element (Seite, Abschnitt …) wählen.
  - `_reiter(i)`
  - `_optionen_neu()`
  - `_format_zeilen_neu()`
  - `auftrag()`
  - `_bedingungen(f)` — Die Bedingungen an die Formatierung als (Schlüssel der passenden Zeichenformate, Ids der passenden Absätze); ``None``: keine Bedingung.
  - `_zeichen_bedingungen(f, ed)`
  - `_absatz_bedingungen(f, ed)`
  - `_ersatz_formate()` — Zeichenformat und Absatzformat (Wörterbücher des Dokumentenmodells) für „Ersetzen durch“ (aus „Format“ am Ersetzen-Feld).
  - `_bereich()`
  - `zaehlen()`
  - `weitersuchen(vorherige)` — „Weitersuchen“ (in der eingestellten Richtung) oder „Vorherige suchen“ (entgegen). Abwärts und Aufwärts halten am Ende an,
  - `_waehle(ed, t)`
  - `_merken(combo)`
  - `ersetzen_eins()`
  - `ersetzen_alle()`
  - `_hervorheben(an)`
  - `_suchen_in_fuellen()`
  - `_suchen_in(auswahl)` — Wie in der Vorlage: alle Treffer im gewählten Teil finden und zeigen; „Aktuelle Auswahl“ begrenzt auch die weitere Suche.
  - `_format_menue_fuellen()`
  - `_spezial_menue_fuellen()`
  - `_spezial(code)`
  - `_geaendert()`
  - `_format_schrift()`
  - `_format_absatz()`
  - `_format_tabs()`
  - `_format_stil()`
  - `_format_hervor()` — Wie in der Vorlage: erster Klick „Hervorgehoben“, zweiter „Nicht hervorgehoben“, dritter ohne Bedingung.
  - `_format_loeschen()`
- `_absatz_format(w)` — Die geänderten Absatzwerte als Absatzformat des Dokumentenmodells (für „Ersetzen durch“): nur, was im Fenster geändert wurde.

## `vcl/qt/widgets/dokumentansicht/kopffuss`

### `vcl/qt/widgets/dokumentansicht/kopffuss/__init__.py`

Kopf- und Fußzeile auf dem Blatt bearbeiten; Notenfeld.

- `__getattr__(name)`
- `__dir__()`

### `vcl/qt/widgets/dokumentansicht/kopffuss/absatz_knopf.py`

Das Absatz-Symbol links vom aktiven Feld (Kopf- oder Fußzeile auf dem Blatt): Absatzformat zurücksetzen, Symbol ausblenden.

- **class `KopfFussAbsatzKnopf`**(QWidget)
  - `__init__(eltern, bearbeiter)`
  - `_ausblenden()`

### `vcl/qt/widgets/dokumentansicht/kopffuss/bild_aktionen.py`

Bilder in Kopf- und Fußzeile: ein Bild aus einer Datei frei platziert in die Zeile legen, die gerade bearbeitet wird.

- **class `BildAktionenTeil`** — Baustein des ``KopfFussBearbeiter``: Bilder der Zeile.
  - `bild_einfuegen(pfad)` — Das Bild der Datei in die aktive Zeile legen (höchstens ``KOPFFUSS_BILD_HOEHE_MM`` hoch, Seitenverhältnis bleibt). ``False``: kein lesbares Bild.
  - `_bilder_zeigen()` — Solange die Zeile bearbeitet wird, liegen die Textfelder über dem Blatt: die Bilder der Kopf- und Fußzeile werden deshalb als Abbild
  - `_bilder_verbergen()`
  - `bilder(zone)` — Die Ids der Bilder in der Kopf- bzw. Fußzeile des Abschnitts an der Schreibmarke.

### `vcl/qt/widgets/dokumentansicht/kopffuss/blattknopf.py`

Ein Knopf, der auf dem Blatt liegt und eine Klappe öffnet – gebaut aus seiner Beschreibung (``writer.funktionen.kopffuss``) und dem Knopf-Baustein.

- `blattknopf(beschreibung)` — ``beschreibung``: ein ``BlattKnopf`` (Text, Symbol, Hinweis). Ein Klick öffnet sofort die Klappe, die der Aufrufer anhängt.

### `vcl/qt/widgets/dokumentansicht/kopffuss/etikett.py`

Das Etikett „Kopfzeile“ / „Fußzeile“ am Rand des Bereichs: eine dezente Pille in der Akzentfarbe des Blatts. Der Text kommt vom Bearbeiter.

- **class `KopfFussEtikett`**(QWidget)
  - `__init__(text, eltern)`
  - `text()`
  - `text_setzen(text)`
  - `sizeHint()`
  - `paintEvent(_ev)`

### `vcl/qt/widgets/dokumentansicht/kopffuss/klappen.py`

Die Klappen an den Knöpfen auf dem Blatt (Kopf- und Fußzeile): füllt ein Menü aus den Einträgen von ``writer`` (``blattklappen``) und

- `neu_aufbauen(m, bearbeiter)` — „Seitenzahl neu aufbauen“: Startwert der Seitennummerierung und „Nummerierung fortsetzen“.
- `zahlenformat(m, bearbeiter)` — „Seitenzahlenformat“: die Zahlenarten, die geltende mit Haken.
- `loeschen(m, bearbeiter)` — „Seitenzahl löschen“: wo die Seitenzahl entfernt wird.
- `absatz(m, aktionen)` — Die Klappe des Absatz-Symbols; ``aktionen``: Schlüssel des Eintrags → Aufruf.

### `vcl/qt/widgets/dokumentansicht/kopffuss/kopffuss_bearbeiter.py`

Kopf- und Fußzeile direkt auf der Seite bearbeiten (Einfügen ▸ Kopf- und Fußzeile, Doppelklick in den Seitenrand).

- **class `KopfFussBearbeiter`**(LageTeil, ZeilenformatTeil, SeitenzahlAktionenTeil, BildAktionenTeil, VerlaufTeil, QObject)
  - `__init__(editor)`
  - `feld()` — Das Feld des aktiven Bereichs (``zone``); ``None``, solange noch nie gestartet.
  - `_teile()`
  - `_teile_bauen()`
  - `starte(zone, blatt)`
  - `beende()`
  - `wechseln()` — Zwischen Kopf- und Fußzeile springen: die Schreibmarke geht ins andere Feld, Leiste und Absatz-Symbol ziehen mit.
  - `abschnitt_springen(schritt)` — Zur Kopf- bzw. Fußzeile des vorigen/nächsten Abschnitts; ``False``, wenn es keinen gibt.
  - `_fokus(zone)` — Klick oder Schreibmarke im anderen Bereich: er wird der aktive, Leiste und Absatz-Symbol ziehen dorthin.
  - `_cursor_blatt()`
  - `_blatt_zeilen()` — (Feldname Kopf, Feldname Fuß, angezeigte Seitenzahl, Ausrichtung Kopf, Ausrichtung Fuß) des bearbeiteten Blattes.
  - `_feldname(zone)`
  - `hf(seite, zone)` — Die Kopf- oder Fußzeile (Text, Ausrichtung, Zeichenformat) des bearbeiteten Blattes aus der Seiteneinrichtung.
  - `_laden()` — Beide Felder (Kopf und Fuß) des bearbeiteten Blattes füllen.
  - `_leiste_laden(seite)` — Die Leiste zeigt die Knöpfe, die zur aktiven Zeile passen: mit oder ohne Seitenzahl.
  - `_geaendert()`
  - `speichern()` — Den Text der Felder in die Seiteneinrichtung des Abschnitts schreiben (sofort; beim Tippen nach kurzer Pause).
  - `aendern(aendere, neu_laden)` — ``aendere(seite)`` auf die Einrichtung des aktuellen Abschnitts anwenden und speichern; danach die Felder neu füllen.
  - `tabstopp_einfuegen()`
  - `eventFilter(o, e)`

### `vcl/qt/widgets/dokumentansicht/kopffuss/kopffuss_feld.py`

Das Textfeld über dem Kopf- bzw. Fußbereich des Blattes: randlos, gestrichelter Rahmen, Papierfarben unabhängig vom Thema.

- **class `KopfFussFeld`**(QPlainTextEdit) — ``schliessen``: Esc gedrückt; ``fokus``: die Schreibmarke kam in dieses Feld (Zone).
  - `__init__(eltern, zone)`
  - `_feld_format(art)`
  - `felder_setzen(text, zahlen)` — Den Text ins Feld schreiben; jedes Feld erscheint als die Zahl aus ``zahlen`` (Schlüssel: Name des Feldes).
  - `text_lesen()` — Der Text, in dem jedes Feld wieder in seiner Schreibweise steht.
  - `basis_setzen(basis)` — Das Zeichenformat der ganzen Zeile setzen: jedes Textstück bekommt genau ``basis`` (auch weggenommene Eigenschaften wirken),
  - `_feld_bei(pos)` — (Anfang, Ende) des Feldes, das die Zeichen vor/hinter ``pos`` berührt – getrennt nach ``davor`` und ``dahinter``.
  - `focusInEvent(ev)`
  - `keyPressEvent(ev)`
  - `paintEvent(ev)`

### `vcl/qt/widgets/dokumentansicht/kopffuss/kopffuss_leiste.py`

Die Leiste neben dem Etikett des aktiven Bereichs (Kopf- oder Fußzeile auf dem Blatt).

- **class `KopfFussLeiste`**(QWidget) — ``bearbeiter``: der ``KopfFussBearbeiter``, den die Klappen aufrufen.
  - `__init__(eltern, bearbeiter)`
  - `zahl_zeigen(mit)` — Die Knöpfe zeigen, die zur Zeile passen: mit oder ohne Seitenzahl.

### `vcl/qt/widgets/dokumentansicht/kopffuss/lage.py`

Lage der Teile auf dem Blatt beim Bearbeiten von Kopf- und Fußzeile: Felder über Kopf- und Fußbereich, Linien, Etiketten, die Leiste neben

- `_oben(zone)` — Ob die Zone am oberen Blattrand liegt (die erste der beiden Zonen).
- **class `LageTeil`** — Baustein des ``KopfFussBearbeiter``: wo die Teile liegen.
  - `_rect(zone)` — Das Feld der Zone auf dem bearbeiteten Blatt, in den Koordinaten der Ansicht.
  - `_felder_legen()`
  - `_platzieren()`
  - `_leiste_legen(blatt)` — Die Leiste neben das Etikett des aktiven Bereichs; passt sie dort nicht aufs Blatt, unter (oben) bzw. über (unten) das Etikett.
  - `_ins_bild_holen()` — Den aktiven Bereich in den sichtbaren Ausschnitt rollen (die Fußzeile liegt meist unterhalb des Fensters).
  - `_zone_bei(pos)` — Der Kopf- oder Fußbereich unter einem Punkt der Ansicht: (Zone, Blatt) – der Streifen des Blattes über bzw. unter dem Text.

### `vcl/qt/widgets/dokumentansicht/kopffuss/linie.py`

Die gestrichelte Linie über die ganze Blattbreite, an der der Kopf- bzw. Fußbereich endet.

- **class `KopfFussLinie`**(QWidget)
  - `__init__(eltern)`
  - `paintEvent(_ev)`

### `vcl/qt/widgets/dokumentansicht/kopffuss/noten_feld.py`

Notenfeld unten im Fenster: hier schreibt man den Text einer Fuß- oder Endnote, direkt nach dem Einfügen oder nach einem Klick auf das Zeichen im Text.

- **class `_Eingabe`**(QPlainTextEdit)
  - `keyPressEvent(e)`
- **class `NotenFeld`**(PanelRahmen) — ``get_editor``: liefert den aktuellen Editor. Zeigt sich mit `oeffnen(art, id)`, schließt mit ✕, Esc oder `zumachen()`.
  - `__init__(get_editor)`
  - `oeffnen(art, nid)`
  - `_getippt()`
  - `zumachen()`

### `vcl/qt/widgets/dokumentansicht/kopffuss/seitenzahl_aktionen.py`

Aktionen der Knöpfe auf dem Blatt (Kopf- und Fußzeile): Seitenzahl einfügen, neu aufbauen, Zahlenart, löschen. Jede Aktion ruft einen Befehl

- **class `SeitenzahlAktionenTeil`** — Baustein des ``KopfFussBearbeiter``: was die Leiste auslöst.
  - `_neu_zeigen()`
  - `seitenzahl_einfuegen(ausrichtung, muster, zahlenart, bereich)` — Seitenzahl in die Zeile setzen, die gerade bearbeitet wird; ``bereich``: ganzes Dokument, ab der aktuellen Seite oder der Abschnitt.
  - `erste_nummer()` — Die Nummer, mit der die Seitennummerierung des Abschnitts beginnt.
  - `nummerierung_beginnt_neu()`
  - `start_setzen(nummer)` — Startwert der Seitennummerierung; ``0``: die Nummerierung des vorigen Abschnitts fortsetzen.
  - `seitenzahlenformat()`
  - `seitenzahlenformat_setzen(zahlenart)`
  - `seitenzahl_loeschen(art)` — Seitenzahl entfernen (Schlüssel aus ``blattklappen.LOESCHEN``). ``True``/``False``: geändert / gab keine; ``None``: so nicht darstellbar.
  - `_hinweis(text)`

### `vcl/qt/widgets/dokumentansicht/kopffuss/seitenzahl_panel.py`

Aufklappfeld „Seitenzahl einfügen“: Format, Position (Kacheln mit Seitenbildchen), „Übernehmen für“ und OK.

- **class `SeitenzahlPanel`**(MenueListe)
  - `__init__(eltern)`
  - `_kacheln(v)` — Je Position eine umschaltbare Kachel, in den Reihen der Beschreibung; genau eine ist gewählt.
  - `_bereiche(v)`
  - `ort_setzen(ort)` — Die Seitenbildchen der Kacheln für Kopf- oder Fußzeile zeichnen.
  - `_ok()`

### `vcl/qt/widgets/dokumentansicht/kopffuss/strich.py`

Der gestrichelte graue Strich, mit dem Feldrahmen, Linie und Etikett der Kopf- und Fußzeile auf dem Blatt gezeichnet werden.

- `strichstift()`

### `vcl/qt/widgets/dokumentansicht/kopffuss/verlauf.py`

Rückgängig und Wiederholen beim Bearbeiten von Kopf- und Fußzeile auf dem Blatt (Schnellzugriff oben, Start-Leiste): getippter Text im Feld und

- **class `VerlaufTeil`** — Baustein des ``KopfFussBearbeiter``: die Schritte der Bearbeitung.
  - `_verlauf_beginnen()`
  - `_textschritte_verwerfen()` — Der Text der Felder wurde neu gesetzt: ihre Tippschritte gibt es nicht mehr.
  - `_stand()`
  - `_merken(vorher)`
  - `_text_gemerkt(zone)`
  - `_stand_setzen(stand)`
  - `_text_schritt(feld, rueck)` — Rückgängig/Wiederholen im Feld, bis sich der Text ändert (Schriftschritte, die das Feld dazwischen merkt, zählen nicht).
  - `rueckgaengig()`
  - `wiederholen()`

### `vcl/qt/widgets/dokumentansicht/kopffuss/zeilenformat.py`

Ausrichtung und Zeichenformat der Zeile im Feld (Kopf- oder Fußzeile auf dem Blatt): setzt im Eingabefeld um, was die Seiteneinrichtung vorgibt,

- `basis_format(fmt, zoom)` — Das Zeichenformat der Zeile aus dem Format der Seiteneinrichtung; die Größe wird mit dem Zoom des Editors skaliert.
- **class `ZeilenformatTeil`** — Baustein des ``KopfFussBearbeiter``: Ausrichtung und Schrift der Zeile im Feld.
  - `_ausrichten(zone, ausrichtung)`
  - `_basis_anwenden(zone, zeile)`
  - `_zeile_ausrichten()` — Die wirksame Ausrichtung der aktiven Zeile aus dem Dokument ins Feld übernehmen.
  - `ausrichtung_setzen(ausrichtung)`
  - `_format_setzen(fmt)` — Das Zeichenformat der aktiven Zeile ersetzen (ein Schritt für Rückgängig) und im Feld zeigen.
  - `format_anwenden(aenderung)` — Eine Änderung der Start-Werkzeuge (Namen des Zeichenformats im Text) auf die aktive Zeile anwenden.
  - `format_loeschen()` — „Formatierung löschen“: Schrift, Größe, F/K/U, Farbe der aktiven Zeile zurück auf die Vorgabe (die Seitenzahl-Felder bleiben).
  - `format_lesen()` — Das Zeichenformat der aktiven Zeile mit den Namen der Start-Werkzeuge (für deren Schalterstellung).

## `vcl/qt/widgets/menues`

### `vcl/qt/widgets/menues/__init__.py`

Paket.


### `vcl/qt/widgets/menues/befehlsliste.py`

Befehle des Bandes: Aktionsname aus register.json → Funktion.

- **class `Befehle`**(AnsichtBandBefehle, BearbeitenBandBefehle, BildToolsBefehle, DateiBefehle, DiagrammBandBefehle, DiagrammToolsBefehle, EinfuegenBefehle, FormToolsBefehle, KIBefehle, UeberpruefenBandBefehle, KopfFussBandBefehle, KontextBefehle, PruefenBefehle, SeiteBefehle, SerienBefehle, SmartArtKnotenZustand, SmartArtToolsBefehle, TextBefehle, TextToolsBefehle, VerweiseBandBefehle) — Alle Befehle des Bandes. Die Grundfunktionen (Aktion suchen, ausführen, Zustand) stehen hier, die Befehle selbst in ``kern/befehle/*``.
  - `__init__(win)`
  - `ed()`
  - `_teile(name)` — 'w.setzePapier:["a4"]' → ('w_setzePapier', ['a4'])
  - `hat(name)`
  - `tun(name, knopf)`
  - `zustand(name)`
  - `kann(name)` — Ob der Befehl gerade geht (Befehl ``kann_<name>``); ``None``: keine eigene Bedingung.
  - `band_feld(name)` — Ein Eingabefeld fürs Band (Befehl ``feld_<name>``), z. B. die Nummer des Datensatzes im Seriendruck.
  - `symbolname(name)` — Symbol, das ein Knopf nach seiner letzten Wahl zeigt (Befehl ``symbolname_<name>``); ``None``: der Knopf behält seins.
  - `haken_wert(item)` — Haken eines Menüpunkts: Zustandsfrage des Menüeintrags (z. B. w.randVorgabeJetzt) gegen sein Argument.
  - `klappe(name)`
  - `_traege_klappe(bauer)` — Leeres Menü mit Platzhalterzeile; beim ersten Aufklappen wird es mit dem echten Inhalt gefüllt.
  - `_popup(menue)` — Menü an der Mausposition zeigen (eigene Stelle, damit Tests es abfangen können).
  - `fehlende(namen)`

## `vcl/qt/widgets/menues/backstage`

### `vcl/qt/widgets/menues/backstage/__init__.py`

Paket.


### `vcl/qt/widgets/menues/backstage/backstage.py`

Backstage-Ansicht des Reiters „Datei“: links die Befehlsliste, rechts die Seite zum gewählten Befehl.

- `symbol(name, px)`
- **class `_Zeile`**(QStyledItemDelegate) — Zeichnet die Trennlinien quer über die Liste und den kleinen Pfeil rechts bei Einträgen mit eigener Seite.
  - `paint(p, opt, idx)`
- **class `Backstage`**(QWidget)
  - `__init__(fenster)`
  - `oeffnen(seite, unter)` — ``unter``: bei „optionen“ die Seite der Optionen, die gleich offen sein soll (z. B. „ki“).
  - `_alle_seiten()`
  - `_seite_sicher(schl)` — Seiten werden erst beim ersten Zeigen gebaut (Lazy Loading); jedes Öffnen der Ansicht beginnt frisch.
  - `optionen_seite()` — Schlüssel der Optionenseite, die gerade offen ist (z. B. „ansicht“).
  - `_optionen()` — Platzhalter: die Optionen werden erst gebaut, wenn die Seite zum ersten Mal gezeigt wird.
  - `_optionen_zeigen()`
  - `_kopf_zurueck(text, aktion, breite)` — Kopfzeile einer Ansicht über die ganze Breite (Optionen, Handbuch): links der Pfeil-Knopf mit dem Namen der Ansicht als Rückweg.
  - `_ist_unterseite(schl)` — Eine Seite, die nicht direkt im Menü steht, sondern von einer anderen Seite aus geöffnet wird.
  - `_eltern(schl)` — Wohin der Pfeil einer Unterseite führt: zu der Seite, von der man kam; sonst zu der, zu der sie gehört; sonst in die Hauptansicht.
  - `_rueckweg(schl)` — Die Aktion des Pfeils im Titel einer Unterseite; Seiten aus dem Menü haben keinen (``None``).
  - `_zeigen(schl)`
  - `_aktiviert(it)` — Eingabetaste in der Liste; ein Mausklick meldet sich zugleich über ``itemClicked`` und darf nicht doppelt wirken.
  - `_gewaehlt(it)`
  - `_speicherort()`
  - `_seite(titel, zurueck)`
  - `_gruppe(v, text, hinweis)`
  - `_inhaltsseite(schluessel)` — Seiten, deren Inhalt ein Fachmodul liefert (z. B. die Hilfe): sie erscheinen im Dashboard selbst, nie in einer Seitenleiste.
  - `_aus_beschreibung(schluessel)` — Seiten, die nur aus Titel, Gruppen und Befehlsknöpfen bestehen (Hilfe, Speichern unter, Öffnen mit): Inhalt aus der Datendatei.
  - `_zuletzt()` — Rechts neben dem Menü: die zuletzt verwendeten Dateien (Name, Ordner, Datum; ✕ nimmt sie aus der Liste).
  - `_vorlage()` — Platzhalter: die Galerie mit den Vorschauen wird erst gebaut, wenn die Seite gezeigt wird.
  - `_vorlage_zeigen()`
  - `_drucken()` — Platzhalter: das Druckfenster samt Vorschau wird erst gebaut, wenn die Seite gezeigt wird.
  - `_pdf()` — Platzhalter für den eingebetteten PDF-Export, frisch je Öffnen des Datei-Menüs.
  - `_pdf_zeigen()`
  - `_bild()` — Platzhalter für den Bildexport in der rechten Menüspalte.
  - `_bild_zeigen()`
  - `_drucken_zeigen()`
  - `_schuetzen()`
  - `_info()`
  - `_info_allgemein(v, t)`
  - `_info_statistik(v, ed)`
  - `_info_eigenschaften(v, t)`
  - `_meta_setzen(t, schl, wert)`
  - `_zeile(v, name, feld)`

### `vcl/qt/widgets/menues/backstage/backstage_dokument.py`

Dokumentaktionen aus der Backstage-Ansicht.

- **class `BackstageDokumentBaustein`** — Umbenennen, Einfügen, Sperren und Kopf-/Fußzeilen eines Dokuments.
  - `rename_document()`
  - `toggle_sperre()` — Überprüfen ▸ Bearbeitung einschränken: Dokument schreibgeschützt (nur in dieser Sitzung).
  - `toggle_marks(on)`
  - `insert_table()`
  - `insert_image()`
  - `insert_link()`
  - `insert_date()`
  - `edit_header_footer(header)`
  - `kopffuss_starten(editor, header, blatt)` — Kopf- oder Fußzeile auf der Seite bearbeiten: Textfeld über dem Rand, Kontext-Reiter „Kopf- und Fußzeile“ eingeblendet und aktiv.
  - `_kopffuss_aus()`
  - `insert_page_number()`

### `vcl/qt/widgets/menues/backstage/backstage_fenster.py`

Weitere Fenster- und Seitenleistenaktionen der Backstage-Ansicht.

- **class `BackstageFensterBaustein`** — Baustein für Texteffekte und allgemeine Fensteraktionen.
  - `texteffekte_seitenleiste()` — Den Bereich „Texteffekte formatieren“ in der Seitenleiste öffnen; Änderungen gelten sofort für die Markierung.
  - `_effekt_sync()` — Folgt die Markierung einer anderen Formatierung, zeigt der offene Bereich „Texteffekte“ deren Werte.
  - `toggle_sidebar()`
  - `zum_band_springen()` — F10: aus dem Text zu den Reitern des Bandes (dann mit Tab und Pfeiltasten weiter), noch einmal F10: zurück in den Text.
  - `toggle_menubar()`
  - `find_dialog_show(reiter, element)` — Strg+F, Strg+H, Strg+G: „Suchen und ersetzen“ als Feld in der linken Seitenleiste (Reiter Suchen, Ersetzen oder Gehe zu).

### `vcl/qt/widgets/menues/backstage/backstage_navigation.py`

Navigation und Öffnen/Schließen der Backstage-Dateiansicht.

- **class `BackstageNavigationBaustein`** — Baustein für die Navigation der Backstage-Dateiansicht.
  - `_backstage_verbinden()`
  - `_menue_geklickt()` — ☰ Menü: öffnet die Datei-Ansicht, ein zweiter Klick schließt sie wieder.
  - `_ist_datei(i)`
  - `_reiter_gewechselt(i)`
  - `_reiter_angeklickt(i)`
  - `backstage_oeffnen(seite, unter)`
  - `backstage_zu()`
  - `backstage_schliessen()`
  - `show_main_menu()`

### `vcl/qt/widgets/menues/backstage/backstage_objektformat.py`

Objektformatierung in der Backstage-Seitenleiste.

- **class `BackstageObjektformatBaustein`** — Formatierungsseitenleisten für Bilder, SmartArt, Diagramme und weitere Objekte.
  - `_seitenleiste_oeffnen()` — Gemeinsam für alle Bereiche „Formatierung“: die Seitenleiste einblenden, falls sie zu ist.
  - `objektformat_seitenleiste(reiter, fuellung)` — Den Bereich „Formatierung“ für das markierte Bild in der Seitenleiste öffnen (Füllung und Linie, Effekte); Änderungen gelten sofort.
  - `formatierung_seitenleiste(reiter)` — Zahnrad am Diagramm und „Formatieren“ im Rechtsklick-Menü: die Seitenleiste „Formatierung“ passend zum gewählten Objekt.
  - `_smartart_werte(e)`
  - `smartartformat_seitenleiste()` — Seitenleiste „Formatierung“ für SmartArt (Rechtsklick): die Seitenleiste „Formatierung“ für den gewählten Knoten (ohne Auswahl: alle Knoten); Änderungen gelten sofort.
  - `smartartformat_folgen()` — Wählt der Benutzer einen anderen Knoten, zeigt der offene Bereich dessen Format.
  - `_diagramm_werte(e)` — Die Werte für die Seitenleiste „Formatierung“ des gewählten Diagrammteils (None ohne markiertes Diagramm).
  - `diagrammformat_seitenleiste()` — „Formatieren“ in den Diagrammtools: die Seitenleiste „Formatierung“ für den gewählten Diagrammteil öffnen; Änderungen gelten sofort.
  - `_format_folgen(schluessel, lesen)` — Gemeinsam für alle Bereiche „Formatierung“: ist er offen, zeigt er die Werte des neu gewählten Objekts (``lesen(editor)`` -> Werte oder None).
  - `diagrammformat_folgen()` — Wählt der Benutzer einen anderen Diagrammteil, zeigt der offene Bereich dessen Format.
  - `_objekt_text_verbinden()` — Die Textoptionen der Seitenleiste wirken auf den Text im gewählten WordArt oder Textfeld (``editor/objekte/frei_objekt.py``).
  - `_zeichen_masse(e)` — Höhe und Breite im Reiter Zeichentools (``bild_…``) und Bildtools (``bt_…``) mit dem markierten Bild abgleichen.
  - `_tabelle_masse(e)` — Zahlenfelder Höhe/Breite im Reiter Tabellentools (``tab_…``) mit der Zeile und Spalte der Schreibmarke abgleichen.
  - `objektformat_folgen()` — Wechsler der Seitenleiste „Formatierung“ bei neuer Auswahl: Ist ein Format-Bereich (Objekt, SmartArt, Diagramm) offen, zeigt der zur

### `vcl/qt/widgets/menues/backstage/backstage_seitenleisten.py`

Steuerung der linken und rechten Backstage-Seitenleisten.

- **class `BackstageSeitenleistenBaustein`** — Baustein für die linken und rechten Backstage-Seitenleisten.
  - `_leiste_links()` — Schmale Leiste links: Suchen, Kommentare, Überschriften, Änderungen, Noten, Vorlesen. Ein Klick öffnet das Feld, ein zweiter schließt es.
  - `leisten_beschriften()` — Option „Seitenleisten mit Text“: unter jedem Symbol der beiden Randleisten steht sein Name (breitere Leiste, kleinere Schrift).
  - `_links_klick(key)`
  - `_links_sync()`
  - `_leiste_rechts()` — Schmale Leiste rechts: Die vier Reiter der Schreibhilfe (Prüfen, Lesen, Schreiben, KI) und der KI-Chat schalten die Seitenleiste um.
  - `_rechts_klick(name)` — Ein Knopf der Leiste: öffnet die Seitenleiste auf dem Reiter; ein zweiter Klick auf denselben Reiter schließt sie wieder.
  - `_rechts_sync()`

### `vcl/qt/widgets/menues/backstage/backstage_steuerung.py`

Zusammensetzung der Backstage-Bausteine.

- **class `BackstageBaustein`**(BackstageObjektformatBaustein, BackstageDokumentBaustein, BackstageSeitenleistenBaustein, BackstageNavigationBaustein, BackstageFensterBaustein) — Datei-Ansicht (Backstage). Baustein von MainWindow.

## `vcl/qt/widgets/menues/dropdown`

### `vcl/qt/widgets/menues/dropdown/__init__.py`

Dropdown- und Menübausteine.

- `__getattr__(name)`
- `__dir__()`

### `vcl/qt/widgets/menues/dropdown/auswahlfeld.py`

- **class `_KuerzDelegate`**(QStyledItemDelegate) — Zeilenhöhe wie in den Menüs (Schrifthöhe + 2 × Abstand), Text mittig gekürzt.
  - `sizeHint(option, index)`
  - `paint(painter, option, index)`
- **class `Auswahlfeld`**(_Feldlaenge, QComboBox)
  - `__init__(parent, *, min_zeichen, popup_min)`
  - `als_menue_nach_oben(an, zusatz)` — Statt der Liste eine MenueListe über dem Feld anzeigen.
  - `_menue_zeigen()`
  - `showPopup()`
  - `hidePopup()`
  - `paintEvent(event)`

### `vcl/qt/widgets/menues/dropdown/auswahlfeld_hilfen.py`

Auswahlfeld hilfen: aus ``vcl.qt.widgets.menues.dropdown.auswahlfeld`` herausgelöst.

- `popup_begrenzen(combo, popup_min)` — Verbreitert das Popup-Fenster und hält es danach nach den gemeinsamen Öffnungsregeln (``popup_klemmen``) ganz im Bildschirm.

### `vcl/qt/widgets/menues/dropdown/dropdown_knopf.py`

Dropdown-Knopf: der Knopf mit Pfeil, der ein Menü öffnet (Stufe 4 der Dropdown-Pyramide).

- **class `_DropdownBasis`**
  - `groesse_rolle(rolle, variante)` — Die Größe des Knopfes aus der zentralen Tabelle ``DROPDOWN_KNOPF`` (Rolle × Layoutvariante: band, mini, kopf, dokument).
  - `gross(textbreite, kompakt)` — Großer Bandknopf (Text unter dem Symbol): Breite folgt dem Text, Höhe je Dichte (kompakt oder normal) aus ``mass.py``.
  - `band_zeile()` — Knopf in einer Bandzeile: Mindesthöhe der Kopf-Dropdowns (eine Quelle in ``mass.py``), damit die Zeilen fluchten.
  - `menue_setzen(menue, *, geteilt, gross, fuellend, besitzen)` — ``geteilt``: True = Symbol und Pfeil getrennt (``MenuButtonPopup``), False = ein Klick öffnet das Menü (``InstantPopup``), None = Modus bleibt.
- **class `DropdownKnopf`**(_DropdownBasis, QToolButton) — Werkzeugknopf, der ein Menü öffnet.
- **class `DropdownTaste`**(_DropdownBasis, QPushButton) — Taste mit Text, die ein Menü öffnet.
  - `__init__(*args, **kw)`

### `vcl/qt/widgets/menues/dropdown/feldlaenge.py`

Feldlaenge: aus ``vcl.qt.widgets.menues.dropdown.auswahlfeld`` herausgelöst.

- **class `_Feldlaenge`** — Gemeinsam für ``Auswahlfeld`` und ``Schriftauswahl``.
  - `zeichen(n)`
  - `rolle(rolle, variante, *, mindest)` — Breite aus ``DROPDOWN_BREITE`` (Rolle × Layoutvariante).
  - `an_inhalt()` — Das Feld ist so breit wie sein längster Eintrag.

### `vcl/qt/widgets/menues/dropdown/galerie_auswahl.py`

Galerie-Popup: Kacheln mit einer Textprobe in der jeweiligen Schrift und dem Namen darunter (Formatvorlagen, später Tabellen-

- **class `_Kachel`**(QWidget)
  - `__init__(schluessel, name, probe, schrift, farbe, groesse, aktuell, tipp)`
  - `enterEvent(e)`
  - `leaveEvent(e)`
  - `contextMenuEvent(e)`
  - `mouseReleaseEvent(e)`
  - `paintEvent(_e)`
- **class `GalerieAuswahl`**(MenueListe) — Meldet den Schlüssel der gewählten Kachel.
  - `__init__(parent, *, titel, spalten, kachel, zeilen_sichtbar)`
  - `kachel(schluessel, name, schrift, *, probe, farbe, aktuell, tipp)`
  - `aktion(text, fn, symbol, *, haken, aktiv)` — Zeile unter der Galerie (z. B. „Neue Formatvorlage …“); schließt das Popup und ruft ``fn``.
  - `_haken_symbol()`

### `vcl/qt/widgets/menues/dropdown/kopf_dropdown.py`

Dropdown im Kopf eines Abschnitts („FÜLLUNG ▾ [Feld ▾]“, „LINIE ▾ [Strich ▾]“ der Vorlage): ein weißes Feld mit dem aktuellen Ergebnis und kleinem

- `keine_symbol(groesse)` — Das Zeichen der Zeile „Keine …“: Quadrat mit rotem Schrägstrich.
- `keine_zeile(menue, text)` — Die klickbare Zeile „Keine …“ ganz oben im Popup (Zeichen + Text); sie meldet den Schlüssel ``""``.
- **class `KopfDropdown`**(QPushButton)
  - `__init__(fabrik, symbol, parent)`
  - `sizeHint()`
  - `setSymbol(symbol)`
  - `an(abschnitt)` — Rechts in den Kopf des ``Abschnitt`` setzen (hinter den Streckungsraum).
  - `_popup()`
  - `paintEvent(_e)` — Ein Feld wie die übrigen der Seitenleiste (Farbfeld „Automatisch“): Rahmen, Hintergrund und Rundung vom Thema, darin nur das Ergebnis und der Pfeil.

### `vcl/qt/widgets/menues/dropdown/kopf_menue_mixin.py`

Dropdowns in den Köpfen von „FÜLLUNG“ und „LINIE“ des Diagramm-Panels (Vorlage): Mixin vor ``ObjektFormatPanel``.

- `_hex(farbe)`
- **class `KopfMenueMixin`**
  - `_kopf_menues_bauen()`
  - `_fuell_voreinstellung(schluessel)`
  - `_linien_voreinstellung(schluessel)`
  - `_fuell_spec()`
  - `_fuell_schluessel()`
  - `_linien_spec()`
  - `_linien_schluessel()`
  - `_kopf_aktualisieren()`
  - `_felder_zeigen()`

### `vcl/qt/widgets/menues/dropdown/menue_liste.py`

Menü-Liste: Zeilen mit Symbol, Text, Tastenkürzel, Haken und Untermenü — überall dieselbe Gestalt.

- **class `MenueListe`**(PopupVerhalten, QMenu) — Ein Menü, das Zeilen einheitlich aufbaut. Nicht Mögliches bleibt grau sichtbar statt zu fehlen.
  - `eintrag(text, aktion, *, symbol, kuerzel, haken, aktiv, tip, daten, echt, gruppe)` — ``kuerzel`` (Text oder ``QKeySequence``) wird nur angezeigt; mit ``echt=True`` ist es ein wirkliches Tastenkürzel
  - `vorhanden(a)` — Eine schon bestehende Aktion (z. B. aus der Hauptfenster-Aktionstabelle) als Zeile übernehmen.
  - `einhaengen(text, menue, symbol)` — Ein fertiges Menü (z. B. ein Raster) als Untermenü-Zeile mit ``text`` einhängen.
  - `untermenue(text, symbol, aktiv, *, wert, tip)` — Untermenü-Zeile. ``wert``: aktueller Wert, rechts in der Zeile vor dem Pfeil (wie ein Kürzel). ``tip``: Hinweis, auch bei grauer Zeile.
  - `untermenue_einhaengen(sub, titel)` — Ein vorhandenes Menü (z. B. das Klappmenü eines anderen Knopfes) als Untermenü übernehmen; es gehört danach diesem Menü.
  - `widget(w)` — Ein eingebautes Bedienfeld (Raster, Reiter, Zeile) als einzige Zeile des Menüs oder zwischen anderen Zeilen.
  - `schalter(text, an, aktion, *, symbol)` — Zeile mit kleinem Kippschalter (z. B. „Websuche“). ``aktion(an)`` läuft beim Umschalten; zurückgegeben wird die ``SchalterZeile``
  - `kompakt()` — Layoutvariante „kompakt“ (schmalere Zeilen) — für das Tabellenmenü; die übrigen Menüs behalten das Standardmaß.
  - `standard(widget, parent)` — Das Standard-Kontextmenü eines Qt-Textfeldes (``createStandardContextMenu``) als Menüliste, mit deutschen Texten.
  - `in_leiste(leiste, titel)` — Ein Menü der Menüleiste (``QMenuBar``) mit dem Titel ``titel``.
  - `trenner()`
  - `aus_liste(zeilen, parent)` — Baut ein Menü aus einer Beschreibung: ``"-"`` = Trennlinie, sonst ein Wörterbuch mit text, aktion, symbol,
  - `_fuellen(zeilen)`

### `vcl/qt/widgets/menues/dropdown/menue_tafel.py`

Das ☰ Menü: links die Datei-Befehle, rechts der Inhalt (zuletzt verwendete Dateien oder die Punkte eines Untermenüs).

- `_menue_symbol(name)`
- `_datum(pfad)` — Änderungsdatum der Datei für die Liste „Zuletzt verwendet“ (leer, wenn es sie nicht mehr gibt).
- **class `MenueTafel`**(PopupVerhalten, QFrame)
  - `__init__(punkte, befehle, fenster)`
  - `eventFilter(obj, ev)`
  - `_leeren()`
  - `_zeige_zuletzt()`
  - `_zeige_unter(p)`
  - `_klick(p)`
  - `zeigen_unter(widget)`

### `vcl/qt/widgets/menues/dropdown/popup_lage.py`

Popup-Lage: das eine Öffnungsverhalten für alle aufklappenden Fenster (Menüs, Klapplisten, Popup-Fenster).

- `popup_bereich(anker, schirm_geometrie)` — Der Bereich, in dem ein von ``anker`` aufklappendes Fenster liegen darf: nächste Grenze oberhalb des Ankers (Eigenschaft
- `popup_klemmen(pop, anker)` — Die Öffnungsregeln für jedes aufklappende Fenster. True, wenn es verschoben wurde.
- **class `PopupVerhalten`** — Basis aller aufklappenden Fenster (Menüs, Galerien, Popup-Widgets): Wer von ihr erbt, öffnet sich nach denselben Regeln.
  - `popup_anker(anker)` — Das Fenster klappt unter ``anker`` auf, links bündig mit ihm – statt am Knopf, der es öffnet. Für Galerien: der Pfeil sitzt am
  - `_an_anker()`
  - `showEvent(ev)`

### `vcl/qt/widgets/menues/dropdown/schalter_zeile.py`

Schalter-Zeile für Menüs: Symbol, Text und kleiner Kippschalter (``KippSchalter``). Ein Klick auf die ganze Zeile schaltet um; das Menü bleibt offen.

- **class `SchalterZeile`**(QWidget)
  - `__init__(text, an, symbol, parent)`
  - `an()`
  - `an_setzen(an)` — Zustand von außen nachziehen, ohne ``umgeschaltet`` zu senden.
  - `mousePressEvent(e)`

### `vcl/qt/widgets/menues/dropdown/schriftauswahl.py`

Schriftauswahl: aus ``vcl.qt.widgets.menues.dropdown.auswahlfeld`` herausgelöst.

- **class `Schriftauswahl`**(_Feldlaenge, QFontComboBox) — Schriftart-Auswahl; behält die Schriftvorschau der Einträge.
  - `__init__(parent, *, min_zeichen, popup_min)`
  - `showPopup()`

### `vcl/qt/widgets/menues/dropdown/teil_menue.py`

Der Pfeil am Hauptreiter („DIAGRAMM OPTIONEN ▾“): öffnet die Liste der Teile des Diagramms, der aktuelle Teil trägt einen Haken.

- **class `TeilMenueKnopf`**(QToolButton)
  - `__init__(parent)`
  - `setze(teile, aktuell)`
  - `aktuell()`
  - `_menue()`
  - `_waehlen(schluessel)`
  - `_oeffnen()`

### `vcl/qt/widgets/menues/dropdown/text_kopf_menue_mixin.py`

Dropdowns in den Köpfen von „TEXTFÜLLUNG“ und „TEXTKONTUR“ der Textoptionen des Diagramms (Vorlage): Mixin vor ``TexteffektPanel``/``_TextPanel``.

- `text_fuell_menue(parent, aktuell)` — „Keine Füllung“, die Farbpalette und graduelle Füllung (Muster und Struktur gibt es beim Text nicht).
- `_text_bild(text, groesse)`
- **class `TextKopfMenueMixin`**
  - `_text_kopf_bauen()`
  - `_text_fuell_wahl(schluessel)`
  - `_text_fuell_schluessel()`
  - `_text_linien_schluessel()`
  - `_text_kopf_aktualisieren()`
  - `_neu(*a)`
  - `_setze_fuellung(w)`

### `vcl/qt/widgets/menues/dropdown/voreinstellung_menue.py`

Auswahl von Voreinstellungen als Popup mit Bildchen in Abschnitten (Schatten: Kein, Außen, Innen, Perspektive; Leuchten; Spiegelung;

- **class `VoreinstellungMenue`**(MenueListe)
  - `__init__(parent, *, keine, kachel)`
  - `_kopf(text)`
  - `_gitter(eintraege, spalten)`
  - `abschnitt(titel, eintraege, spalten)`
  - `_waehle(schluessel)`

### `vcl/qt/widgets/menues/dropdown/zeile.py`

Dropdown-Zeile: die eine Gestalt jeder Zeilentaste in aufklappenden Fenstern (Menütafel, Raster, Galerie, Bildmenüs).

- `dropdown_zeile(taste, *, hinweis)` — Macht ``taste`` zur Dropdown-Zeile; ``hinweis``: kleinere Schrift (Hinweis-Zeilen wie „Zuletzt geöffnet“).

## `vcl/qt/widgets/menues/dropdown/auswahl`

### `vcl/qt/widgets/menues/dropdown/auswahl/__init__.py`

Unterpaket ``auswahl`` von ``vcl.qt.widgets.menues.dropdown``.

- `__getattr__(name)`
- `__dir__()`

### `vcl/qt/widgets/menues/dropdown/auswahl/farb_feld.py`

Farb feld: aus ``vcl.qt.widgets.menues.dropdown.auswahl.farbpalette`` herausgelöst.

- **class `FarbFeld`**(QPushButton) — Knopf für Dialoge, der seine Farbe zeigt; ein Klick öffnet die Palette. ``farbe`` ist ein Hex-Text ('' = keine).
  - `__init__(farbe, titel, keine_text, parent, verlauf)`
  - `setFarbe(farbe)`
  - `_waehle()`
  - `_zeige_popup(pal)`
  - `_uebernehmen(c)`
  - `_zeige()` — Ruhig und sachlich: ein kleines Farbfeld mit Rand und der Name daneben — kein Knopf, der selbst bunt wird.

### `vcl/qt/widgets/menues/dropdown/auswahl/farb_knopf.py`

Farb knopf: aus ``vcl.qt.widgets.menues.dropdown.auswahl.farbpalette`` herausgelöst.

- **class `FarbKnopf`**(QToolButton) — Geteilter Knopf fürs Band: Klick auf das Symbol wendet die letzte Farbe an, der Pfeil klappt die Palette auf.
  - `__init__(symbol, text, farbe, *, keine_text, titel, parent)`
  - `menu_neu()`
  - `_gewaehlt(c)`
  - `_balken()`

### `vcl/qt/widgets/menues/dropdown/auswahl/farb_palette.py`

Farb palette: aus ``vcl.qt.widgets.menues.dropdown.auswahl.farbpalette`` herausgelöst.

- `weitere_farben_unter(parent, fertig, start, titel)` — Wie ``weitere_farben``, aber als Unterfenster: Liegt ``parent`` in einem ``FensterStapel``, öffnet sich „Farben“ als Seite im selben Fenster;
- **class `FarbPalette`**(MenueListe) — Popup mit „Keine Farbe“, Themenfarben (Grundfarben + Abstufungen), Standardfarben, zuletzt Benutzten, „Weitere Farben …“.
  - `__init__(parent, *, keine_text, start, titel, zuletzt, weitere, verlauf, verlauf_titel, weitere_text, automatisch, pipette, standard, reihen)`
  - `zusatz_eintrag(text, aktion)` — Ein weiterer Eintrag unter „Weitere Farben …“ (z. B. „Rahmen und Schattierung …“); schließt die Palette und ruft ``aktion``.
  - `_titel_zeile(text)`
  - `_keine_symbol()`
  - `_raster(zeilen)`
  - `waehle(farbe)` — Farbe übernehmen: merken, melden, Popup schließen.
  - `_pipette()` — „Pipette“: eine Farbe vom Bildschirm aufnehmen.
  - `_weitere()`

### `vcl/qt/widgets/menues/dropdown/auswahl/farbpalette.py`

- `weitere_farben(parent, start, titel)` — „Weitere Farben …“: das Fenster „Farben“ (Standard · Benutzerdefiniert · Erweitert). Gibt die Farbe zurück oder ``None`` bei Abbruch.
- `farb_symbol(farbe, groesse)`

### `vcl/qt/widgets/menues/dropdown/auswahl/farbpalette_hilfen.py`

Farbpalette hilfen: aus ``vcl.qt.widgets.menues.dropdown.auswahl.farbpalette`` herausgelöst.

- **class `_Kachel`**(QWidget) — Ein Farbfeld der Palette; meldet Überfahren und Klick an die Palette.
  - `__init__(palette, farbe, seite)`
  - `enterEvent(e)`
  - `leaveEvent(e)`
  - `mouseReleaseEvent(e)`
  - `paintEvent(e)`
- **class `_VerlaufKachel`**(_Kachel) — Kachel der Zeile „Graduelle Füllung“: ein Farbverlauf von hell nach dunkel in der Farbe; ein Klick meldet die Farbe als Verlauf.
  - `mouseReleaseEvent(e)`
  - `paintEvent(e)`
- **class `_BildKachel`**(_Kachel) — Kachel einer Bildreihe („Musterfüllung“, „Strukturfüllung“): zeigt ein Bild; ein Klick meldet ihren Schlüssel.
  - `__init__(palette, schluessel, bild, tipp, seite)`
  - `enterEvent(e)`
  - `leaveEvent(e)`
  - `mouseReleaseEvent(e)`
  - `paintEvent(e)`

### `vcl/qt/widgets/menues/dropdown/auswahl/rahmen_menue.py`

Das Rahmen-Menü (Unten, Oben, Links, Rechts, Kein, Alle, Außen, Innen): ein Dropdown-Baustein, erbt alles von ``MenueListe``.

- **class `RahmenMenue`**(MenueListe) — Das Rahmen-Menü (Unten, Oben, Links, Rechts, Kein, Alle, Außen, Innen). Meldet die gewählten Seiten.
  - `__init__(parent, *, innen, mehr_text, mehr)` — ``innen``: True = beide inneren Linien (Tabelle), ``"h"`` = nur die waagerechte (Absätze), False = keine.

### `vcl/qt/widgets/menues/dropdown/auswahl/raster_auswahl.py`

Kachel-Auswahl: ein Popup mit Bildchen im Raster und einem „Mehr …“-Fuß (Aufzählung, Vorlagen, Ränder, Deckblätter …).

- `_symbol(bild, groesse, blass)` — Aus QIcon, QPixmap oder einer Zeichenfunktion ``f(QPainter, QRectF)`` ein Symbol machen; ``blass``: für Graues (nicht möglich).
- `textkachel(text, pixel)` — Zeichenfunktion für eine Kachel, die nur ein Zeichen oder kurzes Wort zeigt (Symbole, Einheiten).
- `zeilenkachel(bild, titel, angaben, spalten, bild_breite, titel_fett)` — Zeichenfunktion für eine Listenzeile: links ein Bildchen (Zeichner), daneben der Titel fett und darunter die Angaben,
- **class `RasterAuswahl`**(MenueListe) — Meldet den Schlüssel der gewählten Kachel.
  - `__init__(parent, *, titel, spalten, groesse, beschriftet, hoehe_max)` — ``beschriftet``: der Name steht unter dem Bild (Seitenzahl-, Wasserzeichen-, Gleichungsgalerie), sonst nur im Tipp.
  - `_rollen_masse()`
  - `kachel(schluessel, beschriftung, bild, *, aktuell, aktiv)` — ``aktiv=False``: die Kachel bleibt sichtbar, aber grau (blass gezeichnet) und nicht wählbar.
  - `bild_setzen(schluessel, bild, beschriftung)` — Bild und Tipp einer vorhandenen Kachel wechseln (z. B. „zuletzt verwendet“ vor dem Aufklappen).
  - `abschnitt(titel)` — Neuer Abschnitt mit eigener Überschrift und eigenem Raster darunter (z. B. „Benutzerdefinierte Symbole:“).
  - `kacheln(eintraege, aktuell)` — ``eintraege``: Liste aus (schluessel, beschriftung, bild).
  - `fuss(text, aktion)` — Zeile unter dem Raster, z. B. „Weitere Aufzählungszeichen …“.
  - `trenner()` — Dünne Linie im Fuß (vor „Benutzerdefinierte Seitenränder …“ u. ä.).
  - `kopf(widget)` — Eine Leiste über den Kacheln (z. B. „Stil \| Hochformat \| Querformat“ bei den Deckblättern).
  - `leeren(groesse)` — Alle Kacheln entfernen (auf Wunsch mit neuer Kachelgröße), um sie neu zu füllen; Kopf und Fuß bleiben.
  - `neu_messen()` — Nach ``leeren`` und neuem Füllen bei offenem Menü: Größe an die neuen Kacheln anpassen.
  - `_klick(schluessel)`

### `vcl/qt/widgets/menues/dropdown/auswahl/strich_auswahl.py`

Auswahlfeld, das einen Strich zeigt (Kombinierter Typ, Strichtyp): im Feld die schwarze Strichvorschau, im Popup eine Zeile je Eintrag.

- **class `StrichAuswahl`**(QPushButton)
  - `__init__(eintraege, parent)`
  - `aktuell()`
  - `setze(schluessel)`
  - `_namen()`
  - `_zeichner(schluessel)`
  - `_bild(zeichner, groesse)`
  - `paintEvent(_e)`
  - `_popup()`
  - `_waehle(schluessel)`

### `vcl/qt/widgets/menues/dropdown/auswahl/symbol_auswahl.py`

Symbolwahl: ein Knopf mit dem gewählten Symbol und Pfeil, der ein kleines Raster aus dem vorhandenen Symbolsystem aufklappt.

- **class `SymbolAuswahl`**(RasterAuswahl) — Das Raster der Symbole (meldet den Schlüssel).
  - `__init__(parent, symbole, aktuell, spalten)`
- **class `SymbolWahl`**(DropdownTaste) — Taste mit Symbol und Pfeil; ein Klick öffnet das Raster.
  - `__init__(wert, parent, symbole)`
  - `wert()`
  - `setzen(schluessel, melden)`

### `vcl/qt/widgets/menues/dropdown/auswahl/zellen_raster.py`

Zellenraster: wie in der Vorlage die Tabelle einfügen — mit der Maus über Zellen fahren, „3 × 4“ lesen, klicken.

- **class `_Gitter`**(QWidget)
  - `__init__(raster, zeilen, spalten, zelle)`
  - `_zelle_bei(pos)`
  - `setze(z, s)`
  - `mouseMoveEvent(e)`
  - `leaveEvent(e)`
  - `mouseReleaseEvent(e)`
  - `paintEvent(e)`
- **class `ZellenRaster`**(MenueListe) — Meldet ``gewaehlt(zeilen, spalten)``. Darunter lassen sich mit ``fuss(...)`` weitere Einträge anhängen.
  - `__init__(parent, zeilen, spalten, *, leer_text)`
  - `_beschriften(z, s)`
  - `waehle(zeilen, spalten)`
  - `fuss(text, aktion)`

## `vcl/qt/widgets/menues/dropdown/objektmenues`

### `vcl/qt/widgets/menues/dropdown/objektmenues/__init__.py`

Unterpaket ``objektmenues`` von ``vcl.qt.widgets.menues.dropdown``. Tür des Pakets: Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `vcl/qt/widgets/menues/dropdown/objektmenues/bild_diagramm_menues.py`

Menüs und Galerien der Reiter „Bildtools“ und „Diagrammtools“ (nur Aussehen; jede Wahl ruft einen Befehl des Bandes).

- `_form_bild(name)`
- `_abschnittsleiste(text)`
- `zuschneiden_menue(b)` — Die Klappe „Zuschneiden“ nach der Vorlage; ``b`` ist der Befehlsbaustein (``bildZuschneidenForm/Skala/Zuruecksetzen``).
- `stil_bild(nr, groesse)` — Vorschau des Diagrammstils ``nr`` (``diagramm.STILE``): Grund, Raster und Schrift wie im fertigen Diagramm, mit drei Säulenreihen.
- `_stilname(nr)`
- `diagramm_stile_menue(b)` — Alle Diagrammstile als Kacheln (Name im Tipp); die Wahl ist ``diagrammStil``.
- `diagramm_stile_galerie(b)` — Die Galerie im Band: eine Kachel je Stil und das Menü mit allen (Aufbau wie ``galerie_ttFormstile``).

### `vcl/qt/widgets/menues/dropdown/objektmenues/diagramm_popups.py`

Popups der Schnellleiste am Diagramm und die Klappen der Diagrammtools — ein Baustein, damit Band und Schnellleiste dasselbe zeigen.

- `_dg(b)`
- `_kopfknopf(text, i, gruppe)`
- `_linie()`
- `_ueberschrift(text)`
- `layout_bild(nr, groesse)` — Strichbild eines Schnelllayouts aus dessen Einstellungen (``SCHNELLLAYOUTS[nr]``); gezeichnet vom gemeinsamen Sinnbild-Zeichner.
- `_farbzeile(farben, gewaehlt, klick)`
- **class `DiagrammPopup`**(MenueListe) — Ein Popup mit Reitern; ``art``: ``elemente``, ``stile`` oder ``filter``; ``reiter``: der zuerst gezeigte Reiter.
  - `__init__(b, art, reiter, parent, einzeln)` — ``einzeln``: nur die Seite ``reiter`` ohne Reiterkopf – so öffnet sie ein Knopf des Bandes, der genau für diese Seite steht.
  - `waehle(i)`
  - `neu_lesen()` — Beim Öffnen: den Reiter zeigen, den der Aufrufer wollte, mit frisch gelesenen Daten.
  - `_fuellen(i)`
  - `_seite_elemente()`
  - `_seite_schnelllayout()`
  - `_seite_vorlagen()`
  - `_seite_farben()`
  - `_seite_filter()`
  - `_seite_namen()` — Reiter „Name“: Reihen und Rubriken umbenennen; „Übernehmen“ schreibt über ``diagrammNamenSetzen`` in die Diagrammdaten.
  - `_namen_uebernehmen()`
  - `_hoehe()`
  - `_uebernehmen()`
- `elemente_popup(b, einzeln)`
- `schnelllayout_popup(b, einzeln)`
- `stile_popup(b, einzeln)`
- `farben_popup(b, einzeln)`
- `filter_popup(b)`
- `diagramm_bereich_feld(b)` — Auswahlfeld „Diagrammbereich“ der Diagrammtools: oben die Liste der Teile (zeigt den gewählten), darunter „Formatieren“ und

### `vcl/qt/widgets/menues/dropdown/objektmenues/diagramm_sinnbild.py`

Sinnbild eines Diagramms aus seinen Angaben: grau gezeichnetes Strichbild wie die Kacheln der Vorlage.

- `_variante(angaben, name, ersatz)` — Die einzeln aufgelöste Variante ``name``; ohne ``varianten`` gilt ``ersatz`` (der Schalter des ganzen Elements).
- `_titel_achsentitel(p, fl, angaben, el, w, h, mittel)` — Titelbalken und Achsentitel; verkleinern die Zeichenfläche ``fl`` (ein überlagerter Titel nimmt ihr nichts).
- `_legende(p, fl, pos, w, h, mittel)`
- `_achsenmarken_gitter(p, fl, angaben, el, hell)` — Zahlenmarken der senkrechten Achse und das Gitter: Hauptlinien durchgezogen, Hilfslinien gepunktet dazwischen.
- `_saeulen(p, fl, angaben, el, tab, n, farben)` — Die Beispielsäulen mit Datenbeschriftung (an der gewählten Lage), Fehlerindikatoren und den Marken der waagerechten Achse. → die Säulen.
- `_tabelle(p, tab, n, mittel)`
- `_trendlinie(p, fl, art, saeulen, dunkel)` — Die Trendlinie in ihrer Art: Gerade, bis zum Rand verlängerte Gerade (Prognose), Kurve (exponentiell), Zug durch die Mittel (gleitend).
- `sinnbild(angaben, groesse)` — Strichbild des Diagramms mit den Angaben ``angaben`` in der Größe ``groesse``: Titelbalken, Legende (Lage), Datenbeschriftungen,

### `vcl/qt/widgets/menues/dropdown/objektmenues/form_menues.py`

Menüs und Galerie des Reiters „Zeichentools“ für Formen: „Form bearbeiten“ und die Stilgalerie „Abc“ (nur Aussehen; jede Wahl ruft einen Befehl).

- `form_bearbeiten_menue(b)`
- `formstile_galerie(b)`
- `linien_galerie(b)` — Linien und Pfeile als Kacheln im Band (zwei Reihen, ``zeilen`` der Gruppe); Klick fügt die Linie ein (``formEinfuegen``).

### `vcl/qt/widgets/menues/dropdown/objektmenues/fuell_voreinstellungen.py`

Popup der Füllung im Kopf (Vorlage): „Keine Füllung“, Designfarben (10 × 6), Graduelle Füllung (10), Musterfüllung (5), Strukturfüllung (5).

- `graduell_paar(farbe)` — (dunkel, hell) der graduellen Füllung einer Grundfarbe.
- `_feld(farbe, groesse)`
- `_gekachelt(kachel, groesse)`
- `_muster_kachel(key, farbe)`
- `fuell_bild(spec, groesse)` — Das Ergebnis der Füllung als Bild der Größe ``groesse`` (leer = durchsichtig).
- **class `FuellPalette`**(FarbPalette) — Die Farbpalette des Programms als Popup der Füllung im Kopf; meldet den Schlüssel statt einer Farbe.
  - `__init__(parent, aktuell, **kw)`
- `fuell_menue(parent, aktuell)`

### `vcl/qt/widgets/menues/dropdown/objektmenues/layout_optionen.py`

Das kleine Popup „Layoutoptionen“ neben einem markierten Bild: Umbruchart per Klick, „Mit Text verschieben“ oder „Fester Text“, „Mehr anzeigen“.

- **class `LayoutOptionen`**(PopupVerhalten, QFrame)
  - `__init__(parent, art, mit_text)`
  - `_titel(text)`
  - `_klick(art)`
  - `setze(art)`
  - `zeigen_bei(pos)`

### `vcl/qt/widgets/menues/dropdown/objektmenues/layout_optionen_objekt.py`

Das Popup „Layoutoptionen“ eines freien Objekts nach der Vorlage: ✕ im Kopf, größere Kacheln, beide Radios leer bei SmartArt.

- **class `LayoutOptionenObjekt`**(LayoutOptionen)
  - `__init__(parent, art, mit_text)`
  - `_kopf_mit_schliessen()`
  - `_kacheln_gross()`
  - `verschieben_wahl()`
  - `verschieben_wahl(wahl)`

### `vcl/qt/widgets/menues/dropdown/objektmenues/linien_voreinstellungen.py`

Popup der Linie im Kopf (Vorlage): „Keine Linie“ und „Voreingestellte Linie“ — 8 Strichtypen (Zeilen) × 4 Formen (Spalten).

- `linien_schluessel(art, form, breite)`
- `linien_bild(spec, groesse)` — Eine Linie der Strichart/Form/Breite (pt) in Farbe über die Breite, mittig; ``art`` "keine" gibt ein leeres Bild.
- `linien_menue(parent, aktuell, arten)`

### `vcl/qt/widgets/menues/dropdown/objektmenues/objekt_menues.py`

Die Popups für ein markiertes Bild oder eine Form: Formstile, Füllung, Kontur (wie in der Vorlage).

- `_linien_symbol(art, breite, groesse)`
- `graduell_pixmap(dunkel, hell, w, h)`
- **class `FuellMenue`**(FarbPalette) — Füllung wie in der Vorlage: Keine Farbe · Thema-Farben · Standard-Farben · Farbverlauf · Automatisch · Weitere Füllfarben · Pipette ·
  - `__init__(parent, start)`
  - `_raster_untermenue(text, art, weitere, kacheln, groesse, spalten, gewaehlt)` — Ein Untermenü mit Kacheln (Graduell, Textur, Muster) und darunter „Weitere …“, das die Seitenleiste „Formatierung“ öffnet.
  - `_untermenue(text, icon)`
  - `_einsetzen(menue, inhalt)` — Das Raster steht als Inhalt des Untermenüs.
- **class `KonturMenue`**(FarbPalette) — Kontur wie in der Vorlage: Keine Linie · Thema-Farben · Standard-Farben · Farbverlauf · Weitere Linienfarben · Pipette · Linienart ▸ · Strichart ▸ · Pfeilart ▸.
  - `__init__(parent, start)`
- `formstil_werte(schluessel)` — Füllung und Kontur des Stils ``z{Zeile}{Spalte}`` für Bilder und Textfelder: {"fuell": …, "rand": …} (``None`` = keine). Die Werte kommen aus
- `formstil_zeichner(schluessel)` — Zeichnet die Kachel „Abc“ des Stils: Füllung (auch Verlauf), Rand und Schrift in passender Farbe.
- `formstile(parent)` — Das Popup „Formstile“: sechs Zeilen zu sieben Stilen; ``gewaehlt`` meldet ``z{Zeile}{Spalte}`` (Namen im Tipp). Darunter steht „Weitere Effekte …“.

### `vcl/qt/widgets/menues/dropdown/objektmenues/smartart_menues.py`

Menüs, Galerie und Miniaturen für SmartArt (Reiter „SmartArt-Design“, Schnellleiste am Knoten, Dialog „SmartArt-Grafik auswählen“).

- `_sa(b)`
- `_sym(name)`
- **class `_Auffrischend`**(MenueListe) — Ein Menü, das seine Zeilen bei jedem Öffnen neu bewertet (grau, Haken) — das Band baut ein Menü nur einmal.
  - `__init__(bau, parent)`
  - `_neu()`
- `form_menue(b)`
- `level_menue(b)`
- `hierarchie_menue(b, mit_rechts_links)` — Die Layoutvarianten des Organigramms; ``mit_rechts_links``: oben noch „Layout von rechts nach links“ (Schnellleiste am Knoten).
- `layout_menue(b)` — „Layout ändern“: die 15 Layouts des Katalogs mit ihren Anzeigenamen; das gewählte trägt einen Haken.
- `stil_bild(nr, groesse, blau)` — Zwei übereinanderstehende Kästen im Formenstil ``nr`` (``SA.STILE``: Flach, Einfach, Hell, Kräftig, 3D).
- `stile_menue(b)`
- `stile_galerie(b)`
- `_farben(grau)` — (Fläche, Rand, Strich für Text) — grau im Raster des Dialogs, blau in der großen Vorschau.
- `_kasten(p, r, fl, rand, strich, text, rund)`
- `_pfeil(p, a, b, col)`
- `_m_organigramm(p, W, H, c)`
- `_m_liste(p, W, H, c)`
- `_m_prozess(p, W, H, c)`
- `_m_zyklus(p, W, H, c)`
- `_m_pyramide(p, W, H, c)`
- `_m_spalten(p, W, H, c)`
- `_m_gruppen(p, W, H, c)`
- `_m_matrix(p, W, H, c)`
- `_m_chevron(p, W, H, c)`
- `_m_radial(p, W, H, c)`
- `_m_zielscheibe(p, W, H, c)`
- `_m_trichter(p, W, H, c)`
- `_m_zeitachse(p, W, H, c)`
- `_m_stufen(p, W, H, c)`
- `_zeile(p, x, y, w, col, punkt)` — Eine Aufzählungszeile: Punkt und Strich.
- `_m_punktliste(p, W, H, c)`
- `_m_balkenliste(p, W, H, c)`
- `_m_beschreibungsliste(p, W, H, c)`
- `_m_spaltenrahmen(p, W, H, c)`
- `_m_bildliste(p, W, H, c)`
- `_m_perspektive(p, W, H, c)`
- `_m_konvergenz(p, W, H, c)`
- `_m_kartenprozess(p, W, H, c)`
- `_m_kreisbeziehung(p, W, H, c)`
- `_m_segmentzyklus(p, W, H, c)`
- `zeichne_miniatur(p, r, schluessel, grau)` — Zeichnet die Miniatur des Layouts in ``r``.
- `miniatur(schluessel, grau, groesse)`

## `vcl/qt/widgets/objektwerkzeuge/diagramme`

### `vcl/qt/widgets/objektwerkzeuge/diagramme/__init__.py`

Diagramm- und SmartArt-Bausteine.


### `vcl/qt/widgets/objektwerkzeuge/diagramme/diagramm_format_bausteine.py`

Gemeinsame Kleinbausteine der Diagramm-Formatierung (Seitenleiste): Auswahllisten, Zeichner für Strichart und Kombinierten Typ, ``_AutoWert``.

- `_optionen_name(teil)`
- `_text_teil(teil)`
- `_combo(eintraege)`
- `_strich_zeichner(art)` — Zeichner für ``StrichAuswahl``: ein Strich der Strichart ``art`` über die Breite (schwarz).
- `_kombi_zeichner(form)` — Zeichner für ``StrichAuswahl``: eine Linie des kombinierten Typs ``form`` (Flächen aus ``textfx._kontur_pfade``).
- `_still(x, wert, setter)`
- **class `_AutoWert`**(QWidget) — Eine Zahl, die „Automatisch“ sein kann (Minimum, Maximum, Hauptintervall der Achse): Haken + Feld. ``wert()`` ist None bei Automatisch.
  - `__init__(vorgabe)`
  - `wert()`
  - `setze(w)`

### `vcl/qt/widgets/objektwerkzeuge/diagramme/diagramm_format_panel.py`

„Formatierung“ für einen Teil des Diagramms in der rechten Seitenleiste (nach der Vorlage).

- **class `DiagrammFormatPanel`**(DiagrammFormatWerteMixin, KopfMenueMixin, NurDreiEffekteMixin, AutoFelderMixin, ObjektFormatPanel)
  - `__init__(parent, werte)`
  - `_reiter_kurz()` — Kurze Reitertexte, damit sie bei 300 px lesbar bleiben; der volle Name steht als Tooltip (nur Texte).
  - `_zusatz_radios(abschnitt)`
  - `_zusatz_felder(abschnitt, a)`
  - `_pfeile_freigeben(an)`
  - `_bild_waehlen()`
  - `fuellung_waehlen(art)`
  - `_farbe_waehlen()`
  - `_k_breite()`
  - `_k_breite_setzen(pt)`
  - `_linie_waehlen()`
  - `_seite_fuellung(w)`
  - `_seite_optionen()`
  - `_achse_melden()`
  - `_reihe_melden()`
  - `_seite_eigenschaften()` — Nach der Vorlage nur „Alternativtext“ (Größe und Drehung stellt das Fenster „Layout“ des Objekts ein).
  - `_melde(**kw)`
  - `_melden()`

### `vcl/qt/widgets/objektwerkzeuge/diagramme/diagramm_format_werte.py`

Werte von ``DiagrammFormatPanel`` (Seitenleiste „Diagramm formatieren“): ``werte()`` lesen, ``setze()`` füllen, Teil einrichten.

- **class `DiagrammFormatWerteMixin`** — Werte des Panels lesen und setzen (Füllung, Linie, Optionen, Teil einrichten); ``DiagrammFormatPanel`` baut nur die Oberfläche.
  - `werte()` — Füllung, Linie und Effekte im Format des Teilformats (``None`` = entfernen).
  - `_fuell_wert()`
  - `_fuell_art(tr)` — Die Füllung der gewählten Art: Angaben, ``_OHNE`` (Bildfüllung ohne Bild) oder die Farbe (einfarbig ohne Transparenz).
  - `_bild_fuellung()`
  - `_linie_wert()`
  - `_pfeil_werte()` — Pfeile am Anfang und Ende der Linienreihe; die Vorgabe („keiner“, Größe 1) gilt als nicht gesetzt (None).
  - `_setze(w)`
  - `_setze_fuellung(w)`
  - `_setze_fuellfarben(art, d)`
  - `_setze_linienfelder(li)`
  - `setze(werte)` — Die Felder mit dem Format des Teils füllen; meldet nichts.
  - `_teile_zeigen(werte)` — Die Liste „Teil“ mit den Teilen des Diagramms (``werte["teile"]``, sonst nur der gewählte) und dem gewählten Eintrag.
  - `_hauptreiter_einrichten(teil)` — Die zwei Hauptreiter „<Teil>optionen“ und „Textoptionen“: Name, was wählbar ist, welcher offen steht.
  - `_teil_einrichten(werte)`
  - `_setze_optionen(werte, f)`

### `vcl/qt/widgets/objektwerkzeuge/diagramme/diagramm_text_panel.py`

Textoptionen eines Diagramm-Teils in der Seitenleiste: Textfüllung und -kontur, Schrift, Effekte, „Textfeld“ (``DiagrammTextPanel``).

- **class `DiagrammTextPanel`**(TextFuellartenMixin, TextKopfMenueMixin, _TextPanel) — Textfüllung und -kontur, Effekte (wie bei den Texteffekten) und „Textfeld“. ``werte()`` ist das Textformat des Teils (``diagramm_format``: ``text``).
  - `__init__(parent, werte)`
  - `_dreh_warp_bauen()`
  - `_dreh_zuruecksetzen()`
  - `_warp_bild(art, groesse)` — „abcde“ so verformt, wie der Text gezeichnet wird (derselbe ``pfad_verformen``).
  - `_warp_menue(parent)`
  - `_warp_setzen(art, melden)`
  - `_verbinde()`
  - `_setze(w)`
  - `_setze_dreh(e)`
  - `_setze_schrift(t)`
  - `_setze_feld_alt(f)` — „Textfeld“ ohne ``TextfeldAbschnitt`` (alter Aufbau, SmartArt).
  - `werte()`
  - `_effekt_werte(w)`
  - `_effekt_oder_standard(eff)` — Die Effekte oder None, wenn sie der Standard sind (einfarbige Füllung ohne alles).
  - `_feld_alt_werte()`

### `vcl/qt/widgets/objektwerkzeuge/diagramme/smartart_format_panel.py`

„Formatierung“ für SmartArt in der rechten Seitenleiste: Füllung und Linie, Effekte, Textoptionen — für den gewählten Knoten, ohne Auswahl für alle.

- **class `SmartArtTextPanel`**(DiagrammTextPanel)
- **class `SmartArtFormatPanel`**(DiagrammFormatPanel)
  - `__init__(parent, werte)`
  - `_nur_format()`
  - `_teil_einrichten(werte)`

### `vcl/qt/widgets/objektwerkzeuge/diagramme/smartart_stil_kacheln.py`

Stilkacheln im Band „SmartArt-Design“ nach der Vorlage: Organigramm-Motiv (ein Kasten oben, zwei unten, Linien) in den fünf Stilen.

- `stil_bild_org(nr, groesse, blau)`
- `stile_menue_org(b)`
- `stile_galerie_org(b)`

## `vcl/qt/widgets/ribbon`

### `vcl/qt/widgets/ribbon/__init__.py`

Paket.


### `vcl/qt/widgets/ribbon/band_bausteine.py`

Hilfswidgets und Kurztexte des Menübandes.

- **class `_GruppenTrenner`**(QWidget) — Abstand zwischen zwei Bandgruppen mit einem kurzen, blassen Strich in der Mitte: genau ein physischer Bildpunkt breit, nur ein Teil der Höhe
  - `__init__()`
  - `paintEvent(_ev)`
- **class `_BandSeite`**(QScrollArea) — Eine Seite des Bandes. Ist sie breiter als das Fenster, erscheinen am Rand Pfeile zum Blättern (‹ und ›), wie in der Vorlage Writer;
  - `__init__()`
  - `blaettern(richtung)`
  - `_pfeile_zeigen(*_)`
  - `_pfeile_legen()`
  - `resizeEvent(ev)`
  - `wheelEvent(ev)`
- `_kurz(name)`
- `_mit_kuerzel(name)` — Hinweistext eines Knopfes; steht der Name in der Kürzel-Tabelle (``oberflaeche/kuerzel.py``), kommt das Tastenkürzel dahinter.
- `_zweizeilig(text)`
- **class `_ReiterLeiste`**(UeberlaufLeiste)
  - `mouseDoubleClickEvent(ev)`
  - `ist_kontext(i)`
  - `tabSizeHint(i)`
  - `_luecke()`
  - `paintEvent(ev)`
- **class `_SperrKasten`**(QCheckBox) — Kontrollkästchen „Seitenverhältnis sperren“: Klick ruft ``bildSeitenverhaeltnis``; ``auffrischen`` holt den Zustand vom Bild.
  - `__init__(text, befehle)`
  - `_klick(an)`
  - `auffrischen()`
- **class `_FelderDict`**(dict) — Felder des Bandes: Reiter werden schrittweise gebaut; expliziter Zugriff auf ein fehlendes Feld baut alle Reiter.
  - `__init__(band)`
  - `__missing__(key)`
  - `get(key, default)`
  - `__contains__(key)`

### `vcl/qt/widgets/ribbon/band_gruppen.py`

Aufbau von Gruppen und Schaltflächen im Menüband.

- `_zeilen_teilen(eintraege)` — Die kleinen Einträge in Zeilen: ``//`` oder ein Zeilenumbruch beginnt eine neue (dann ``explizit``); sonst entscheidet das Gitter.
- **class `BandGruppenBaustein`** — Erzeugt die Gruppeninhalte und deren Schaltflächen-Anordnungen.
  - `_gruppe(g)`
  - `_knoepfe_geordnet(g, inhalt)` — Knöpfe in der Reihenfolge der Liste: große stehen allein, aufeinanderfolgende kleine bilden eine Spalte aus zwei Zeilen.
  - `_knoepfe_schrift(g, inhalt)` — Wie in der Vorlage: oben Schriftname und -größe, daneben die Größen-/Löschknöpfe; darunter die Zeichenformate.
  - `_knoepfe_tt_schrift(g, inhalt)` — Texttools: Schriftname und -größe oben (wirken auf das markierte WordArt/Textfeld), darunter die Zeichenformate — wie bei Start.
  - `_knoepfe_galerie(g, inhalt)` — Eine Galerie wie in der Vorlage: drei Kacheln zum Anklicken und daneben ein Pfeil mit der ganzen Auswahl (Befehl ``galerie_<name>``).
  - `_knoepfe_raender(g, inhalt)` — Der Rand-Knopf und daneben wie in der Vorlage die vier Maßfelder Oben/Unten/Links/Rechts (in der gewählten Maßeinheit).
  - `_knoepfe_masse(g, inhalt)` — Höhe und Breite des markierten Bildes (Zeichentools); „Seitenverhältnis sperren“ hält das Verhältnis beim Ändern.
  - `_knoepfe(g, inhalt)`
  - `_knoepfe_formatfelder(inhalt)` — Formatvorlage, Schriftart und Größe als Spalte vor den Knöpfen.
  - `_formatfelder()` — Die Felder Formatvorlage, Schriftart und Schriftgröße mit Live-Vorschau; sie stehen danach in ``felder`` (``stil``, ``font``, ``groesse``).
  - `_gitter_fuellen(gitter, explizit, zeilen, kleine)` — Die kleinen Knöpfe ins Gitter: explizit zeilenweise, sonst spaltenweise in zwei Zeilen.
  - `_knoepfe_gitter(eintraege, inhalt)` — Große Knöpfe nebeneinander, kleine im Gitter (zwei Zeilen oder explizite Zeilen).

### `vcl/qt/widgets/ribbon/band_knoepfe.py`

Erzeugung der Menüband-Knöpfe und ihrer Menüs.

- **class `BandKnopfBaustein`** — Baut einzelne Menüband-Knöpfe, Klappen und Menüeinträge.
  - `_knopf(e, gross)`
  - `_knopf_aktion(k, akt, name, sym, gross)` — Text, Tipp, Symbol und Größe des Symbols.
  - `_knopf_buchstabe(k, sym)` — Knöpfe ohne Symbol zeigen den Buchstaben (F fett, K kursiv, U unterstrichen).
  - `_knopf_darstellung(k, akt, e, gross)` — Textstellung und Größenrolle je nach Art des Knopfes.
  - `_knopf_menue(k, akt, e, gross)` — Menü oder Klappe des Knopfes. → (vorhanden?, Menü).
  - `_knopf_zustand(k, akt, e)` — Wechselsymbol und Schaltzustand (Haken) des Befehls.
  - `_klappe(name)` — Das Menü einer Klappe: erst die Bausteine der Oberfläche (``KLAPPEN``), sonst ``menue_<name>`` des Befehlsbausteins.
  - `_menue_fuellen(menu, items)`

### `vcl/qt/widgets/ribbon/band_leiste.py`

Das Band (Register): Reiter → Gruppen → Knöpfe, gebaut aus ressourcen/register.json.

- `lade_register()`
- **class `RegisterBand`**(BandSchnellzugriffBaustein, BandReiterBaustein, BandUebersichtBaustein, BandStartBaustein, BandRaenderBaustein, BandZustandBaustein, BandStileBaustein, BandKnopfBaustein, BandGruppenBaustein, QWidget) — Kopfzeile (☰, Schnellzugriff, Reiter) und darunter das Band des gewählten Reiters.
  - `__init__(befehle, daten, cfg, schnell, kompakt)`
  - `bandfehler()`
  - `_trenner()`
  - `gruppe_widget(g)` — Eine Gruppe als eigenständiges Widget (für die Seitenleiste).

### `vcl/qt/widgets/ribbon/band_raender.py`

Randvorgaben-Steuerung für das Menüband.

- **class `BandRaenderBaustein`** — Erzeugt die Auswahl der vordefinierten Seitenränder.
  - `_raender()`

### `vcl/qt/widgets/ribbon/band_reiter.py`

Reiter-, Seiten- und Kontextnavigation des Menübands.

- **class `BandReiterBaustein`** — Verwaltet Menüband-Reiter, Seitenaufbau und Kontextregister.
  - `_reiter_gewaehlt(i)`
  - `_seite_bauen(i)`
  - `_alle_bauen()`
  - `_im_leerlauf_bauen()` — Nach dem Anzeigen: je Durchlauf einen Reiter bauen, damit die Oberfläche dazwischen bedienbar bleibt.
  - `_reiter_geklickt(_i)`
  - `einklappen_umschalten()`
  - `_plan_angepasst()` — Reiter in der Reihenfolge der Struktur — ausgeblendete weglassen, eigene Reihenfolge beachten (Register anpassen).
  - `_reiter(r)`
  - `kontext(name, sichtbar, aktivieren)` — Kontext-Register (Tabellentools, Bildtools …) ein- oder ausblenden; ``aktivieren``: gleich öffnen.
  - `_start_index()`

### `vcl/qt/widgets/ribbon/band_schnellzugriff.py`

Schnellzugriffsleiste und schnelle KI-Aktionen des Menübands.

- **class `BandSchnellzugriffBaustein`** — Baut die Schnellzugriffsleiste und ihre KI-Aktionsknöpfe.
  - `_tausch_rechtsklick(k, sym)` — Rechtsklick auf einen Knopf: Fenster „Symbol austauschen“ mit der Zeichnung dieses Knopfes.
  - `_schnellzugriff()`
  - `ki_schnell(aktionen, ausfuehren)` — „Schnelle KI-Aktionen“ mit Zugriff „Schnellzugriff“: je ein Knopf hinter den übrigen der Schnellzugriffsleiste.

### `vcl/qt/widgets/ribbon/band_start.py`

Kompakte Arbeitsleiste des Reiters „Start“: eine Zeile aus den vorhandenen Knöpfen und Feldern.

- **class `_Arbeitsleiste`**(QWidget) — Eine Zeile aus Teilen (Knopf, Feld, Trenner) und am Ende „Mehr“. Was nicht ganz hineinpasst, wird von rechts her ausgeblendet.
  - `__init__()`
  - `teil(w)`
  - `abschliessen(mehr)`
  - `minimumSizeHint()`
  - `resizeEvent(ev)`
  - `_breite(w)` — Die Breite, die das Teil in der Zeile wirklich bekommt: sein Wunsch innerhalb seiner Mindest- und Höchstbreite.
  - `verteilen()` — So viele Teile zeigen, wie neben „Mehr“ ganz hineinpassen; ab dem ersten, das nicht passt, sind alle weiteren verborgen.
- **class `BandStartBaustein`** — Baut die Arbeitsleiste des Reiters „Start“ und hält das Menü „Mehr“ zum Sichtbaren passend.
  - `_start_bauen(zeile, r)`
  - `_mehr_abgleichen(aktionen, im_menue)` — Vor dem Öffnen von „Mehr“: die Zeilen eines Knopfes sind genau dann zu sehen, wenn der Knopf selbst ausgeblendet ist.

### `vcl/qt/widgets/ribbon/band_stile.py`

Galerie und Vorschau der Formatvorlagen im Menüband.

- `_kacheln(m, aktuell, mehr)` — Je Formatvorlage eine Kachel: in ihrer Schrift und Farbe, mit Hinweis; „Weitere Stile“ aus blendet die selten gebrauchten aus.
- **class `BandStileBaustein`** — Stellt die Formatvorlagen-Galerie und ihre Ereignisbehandlung bereit.
  - `_stile(spalten)`
  - `_stile_popup(unter)` — Alle Formatvorlagen als Galerie (Pfeil rechts neben der Reihe): Probe in der Vorlage, Name darunter; Überfahren zeigt live.
  - `stile_aktualisieren()` — Die Galerie neu füllen — die eingebauten Vorlagen und die selbst angelegten (editor/text/stile.py).
  - `eventFilter(obj, ev)`

### `vcl/qt/widgets/ribbon/band_uebersicht.py`

Gruppenübersicht und Gruppendetail eines Reiters im Menüband.

- **class `_Ansicht`** — Die Teile einer Reiterseite mit Übersicht; ``offen`` ist die gezeigte Gruppe (``None``: Gruppenübersicht).
- **class `BandUebersichtBaustein`** — Baut die Gruppenübersicht eines Reiters und wechselt zwischen Übersicht und Gruppendetail.
  - `_uebersicht_bauen(i, seite, zeile, r)` — Die Seite des Reiters ``i``: „Zurück“ mit dem Gruppennamen, die Gruppen-Icons und jede Gruppe mit ihren Befehlen (zunächst verborgen).
  - `_kachelgruppe(g, breite)` — Die Befehle der Gruppe als gleich breite Kacheln nebeneinander (Symbol oben, Text darunter) – dieselben Knöpfe mit Befehl, Klappe und Zustand.
  - `gruppe_zeigen(i, nummer)` — Im Reiter ``i`` die Gruppe ``nummer`` zeigen; ``None`` stellt die Gruppenübersicht wieder her. Am Dokument ändert sich nichts.
  - `offene_gruppe(i)` — Die im Reiter ``i`` gezeigte Gruppe (``None``: Gruppenübersicht oder Reiter ohne Übersicht).

### `vcl/qt/widgets/ribbon/band_zustand.py`

Zustandsaktualisierung für das Menüband.

- **class `BandZustandBaustein`** — Hält Knöpfe und Felder des Menübandes mit dem Dokumentzustand synchron.
  - `aktualisieren(hat_dokument)`
  - `_wechsler_auffrischen()` — Symbole der Wechsler (z. B. Ansicht) nach dem Zustand.
  - `_schalter_auffrischen()` — Angekreuzt, wenn der Zustand des Befehls gilt; ohne Signal, damit nichts ausgelöst wird.
  - `_knoepfe_auffrischen(hat_dokument)` — Knöpfe, die ein Dokument brauchen, und Knöpfe, deren Befehl im Augenblick nicht frei ist.
  - `_felder_auffrischen()`

### `vcl/qt/widgets/ribbon/menueleiste.py`

Menüleiste, gebaut aus register.json („menues“).

- `_taste(t)`
- `baue_menueleiste(mb, menues, befehle)` — Füllt die Menüleiste. → Anzahl der Menüpunkte ohne nativen Befehl.
- `_fenster_menue(m, befehle)`

### `vcl/qt/widgets/ribbon/werkzeugleisten.py`

Oberfläche „Symbolleisten“: ☰ Menü + obere Leiste (Datei/Dokument) + untere Leiste (Text) + Zusammenhangsleiste.

- **class `Symbolleisten`**(QWidget)
  - `__init__(befehle)`
  - `_zeile(v)`
  - `_trenner(h)`
  - `_fuellen(h, liste)`
  - `_knopf(sym, tip, akt, haken)`
  - `_abstand(box)`
  - `kontext(name, sichtbar, aktivieren)`
  - `_kontext_fuellen(plan)` — Die Kontext-Leiste leeren und mit den Knöpfen des Plans neu aufbauen (je Gruppe ein Trenner).
  - `_kontext_knopf(e)` — Der Knopf zu einem Eintrag des Plans: Befehlsknopf (``tun``) oder Aufklappknopf (``klappe`` mit Menü des Bands); sonst None.
  - `aktualisieren(hat_dokument)`

## `vcl/qt/widgets/ribbon/ansicht/aktionen`

### `vcl/qt/widgets/ribbon/ansicht/aktionen/__init__.py`

Paket.


### `vcl/qt/widgets/ribbon/ansicht/aktionen/hilfe_aktionen.py`

Aktionen der Hilfe-Knöpfe in der Ansicht: Handbuch, Tastenkürzel, Erweiterungen, Lesehilfe, Silbeneinstellungen. Nur Fenster öffnen.

- **class `HilfeAktionen`**
  - `handbuch(k)`
  - `tastenHilfe(k)`
  - `erweiterungen(k)`
  - `lesehilfe(k)`
  - `silbenEinstellen(k)`

### `vcl/qt/widgets/ribbon/ansicht/aktionen/oberflaeche_aktionen.py`

Aktionen zur Benutzeroberfläche in der Ansicht: Vorlagen, Menüleiste, Register und Schnellzugriff anpassen, Symbole tauschen, Leisten umschalten, zurücksetzen.

- **class `OberflaecheAktionen`**
  - `vorlagenWaehlen(k)`
  - `vorlagenOrdner(k)`
  - `menueleisteZeigen(k)`
  - `an_menueleisteZeigen()`
  - `registerAnpassen(k)`
  - `schnellzugriffAnpassen(k)`
  - `symbolTauschen(k, name)` — Symbol austauschen (Ansicht ▸ Oberfläche, Optionen — und Rechtsklick auf einen Knopf, dann mit dessen Symbol).
  - `benutzeroberflaeche(k)`
  - `leistenZeigen(k)`
  - `an_leistenZeigen()`
  - `vorlagenZurueck(k)`

### `vcl/qt/widgets/ribbon/ansicht/aktionen/zoom_aktionen.py`

Aktionen des Zooms: größer, kleiner, normal, Seitenbreite, ganze Seite, Zoomstufe wählen. Der Zoomwert liegt im Editor, die Befehle im Farmwork.

- **class `ZoomAktionen`**
  - `groesser(k)`
  - `kleiner(k)`
  - `normal(k)`
  - `zoomBreite(k)`
  - `zoomText(k)`
  - `zoomSeite(k)`
  - `zoomStufe(k)`

## `vcl/qt/widgets/ribbon/ansicht/band`

### `vcl/qt/widgets/ribbon/ansicht/band/__init__.py`

Paket.


### `vcl/qt/widgets/ribbon/ansicht/band/band_befehle.py`

Baustein „Ansicht, Fenster, Zoom“ für ``Befehle`` (siehe ``farmwork/befehle_alt/befehlsliste.py``): setzt die feinen Teile zusammen.

- **class `AnsichtBandBefehle`**(HilfeAktionen, OberflaecheAktionen, FensterAktionen, LayoutAktionen, AnsichtswahlAktionen, ZoomAktionen, LesenAktionen, AnsichtAnschluss)

## `vcl/qt/widgets/ribbon/bearbeiten/aktionen`

### `vcl/qt/widgets/ribbon/bearbeiten/aktionen/__init__.py`

Paket.


### `vcl/qt/widgets/ribbon/bearbeiten/aktionen/auswahl_aktionen.py`

Aktionen der Auswahl: alles markieren, Tabelle ohne Rahmen, ähnliche Formatierung, Auswahlbereich. Die Befehle liegen im Farmwork.

- **class `AuswahlAktionen`**
  - `allesMarkieren(k)`
  - `tabelleOhneRahmen(k)`
  - `aehnlicheFormatierung(k)`
  - `auswahlbereich(k)` — Der Bereich „Auswahl“: alle Bilder, Formen und Tabellen des Dokuments in einer Liste; ein Klick markiert das Objekt.

### `vcl/qt/widgets/ribbon/bearbeiten/aktionen/klappen.py`

Klappen (Pfeilmenüs) im Bereich „Bearbeiten“: Einfügen, Suchen oder Ersetzen, Auswählen.

- **class `BearbeitenKlappen`**
  - `menue_einfuegenKlappe()` — Wie in der Vorlage: mit Formatierung, passend zum Ziel formatiert, als unformatierter Text, „Inhalte einfügen …“ und
  - `menue_suchenKlappe()` — „Suchen oder ersetzen“: Suchen, Ersetzen, Gehe zu — alle im Feld der linken Seitenleiste.
  - `menue_auswaehlenKlappe()` — „Auswählen“ wie in der Vorlage.

### `vcl/qt/widgets/ribbon/bearbeiten/aktionen/zwischenablage_aktionen.py`

Aktionen der Zwischenablage: Einfügen (mit Formatierung, passend, unformatiert, Inhalte wählen), Ausschneiden, Kopieren. Die Zwischenablage liest die Oberfläche;

- **class `ZwischenablageAktionen`**
  - `einfuegen(k)`
  - `einfuegenOhne(k)`
  - `einfuegenUnformatiert(k)` — Nur der Text der Zwischenablage, ohne jede Formatierung (auch nicht die der Einfügestelle): Schrift und Größe des Dokuments.
  - `inhalteEinfuegen(k)` — „Inhalte einfügen …“: aus den Formaten der Zwischenablage eines wählen (mit Formatierung, nur Text, Bild).
  - `ausschneiden(k)`
  - `kopieren(k)`

## `vcl/qt/widgets/ribbon/bearbeiten/band`

### `vcl/qt/widgets/ribbon/bearbeiten/band/__init__.py`

Paket.


### `vcl/qt/widgets/ribbon/bearbeiten/band/band_befehle.py`

Baustein „Zwischenablage und Bearbeiten“ für ``Befehle`` (siehe ``farmwork/befehle_alt/befehlsliste.py``): setzt die feinen Teile zusammen.

- **class `BearbeitenBandBefehle`**(ZwischenablageAktionen, AuswahlAktionen, SuchAktionen, BearbeitenKlappen, BearbeitenAnschluss)

## `vcl/qt/widgets/ribbon/diagramm`

### `vcl/qt/widgets/ribbon/diagramm/__init__.py`

Bedienelemente der Funktion „Diagramm“ (nur Qt): Aktionen, Klappen und Anzeige-Port der Diagrammtools, zusammengesetzt für das Band.


## `vcl/qt/widgets/ribbon/diagramm/aktionen`

### `vcl/qt/widgets/ribbon/diagramm/aktionen/__init__.py`

Aktionen, Klappen und Anzeige-Port der Diagrammtools.

- `__getattr__(name)`
- `__dir__()`

### `vcl/qt/widgets/ribbon/diagramm/aktionen/aktionen.py`

Aktionen der Knöpfe im Reiter „Diagrammtools“: ruft die Befehle des Frameworks auf und stellt ihm das gewählte Diagramm bereit.

- **class `DiagrammAktionen`**
  - `_dg_anzeige()` — Das gewählte Diagramm des aktuellen Editors für das Framework (``None`` ohne Dokument).
  - `diagrammDatenBearbeiten(k)` — „Daten bearbeiten“: Rubriken und Datenreihen im Tabellenprogramm des Rechners öffnen (wie in der Vorlage); jedes Speichern dort
  - `diagrammDatenAuswaehlen(k)` — „Daten auswählen“: öffnet wie in der Vorlage dieselbe Tabelle wie „Daten bearbeiten“.
  - `_dg_daten_eingebaut()` — Die eingebaute Datentabelle (Rückfall ohne Tabellenprogramm und ohne gewähltes Diagramm: dort erscheint der Hinweis).
  - `diagrammTypSetzen(k, untertyp)` — Die Diagrammart direkt setzen (``diagrammTypSetzen:["ring"]``), für Typ-Knöpfe ohne Untertypen.

### `vcl/qt/widgets/ribbon/diagramm/aktionen/anzeige.py`

Der ``DiagrammPort`` der Oberfläche: gibt dem Framework die Daten des gewählten Diagramms und übernimmt dessen Änderungen.

- **class `DiagrammAnzeige`**
  - `__init__(editor, nach_aenderung)` — ``nach_aenderung``: läuft nach jeder übernommenen Änderung (das Band frischt seine Zustände auf).
  - `diagramm_daten()`
  - `diagramm_aendern(aenderung)`

### `vcl/qt/widgets/ribbon/diagramm/aktionen/klappen.py`

Klappen der Knöpfe im Reiter „Diagrammtools“: baut Menüs und Galerien aus den Datenbeschreibungen des Frameworks und den Dropdown-Bausteinen.

- `_typ_bild(untertyp, groesse)` — Das Bild eines Untertyps: das Diagramm selbst mit Beispieldaten, als Kachel ohne Beschriftung (wie im Fenster „Diagramm“).
- `_bild_zeichner(bild)` — Zeichenfunktion für ``zeilenkachel``: setzt das fertige Bild in das Feld der Zeile.
- **class `DiagrammKlappen`**
  - `menue_diagrammElement()`
  - `_dg_elemente_fuellen(m)` — Das Menü aus der Beschreibung des Frameworks neu aufbauen, damit Haken und Sinnbilder zum gewählten Diagramm passen.
  - `_dg_typ_galerie(symbol)` — Die Galerie des Typ-Knopfes ``symbol``: Abschnitte mit Überschrift, darunter die Untertypen als Bildkacheln. Die Bilder entstehen
- `_typ_klappen()` — Je Typ-Knopf des Reiters mit Klappe (``TYP_KNOEPFE``) eine Methode ``menue_<Klappe>``, die seine Galerie baut.

### `vcl/qt/widgets/ribbon/diagramm/aktionen/tabelle.py`

Diagrammdaten im Tabellenprogramm des Rechners bearbeiten: die vom Framework abgelegte Tabelle dort öffnen und jedes Speichern übernehmen.

- **class `DiagrammTabelle`**
  - `_dg_verbindungen()`
  - `_dg_verbindung(editor, objekt_id)`
  - `diagrammDatenExtern()` — Die Daten des gewählten Diagramms im Tabellenprogramm öffnen: eine bestehende Verbindung zeigt ihre Tabelle wieder, sonst legt das
  - `_dg_programm_oeffnen(pfad)`
  - `_dg_tabelle_oeffnen(pfad)` — Die neu abgelegte Tabelle im Tabellenprogramm öffnen und beobachten; ohne Tabellenprogramm die eingebaute Datentabelle zeigen.
  - `_dg_tabelle_gespeichert(verbindung)` — Nach dem Speichern im Tabellenprogramm: das Diagramm der Verbindung wählen und die Tabelle über das Framework übernehmen.
  - `_dg_verbindung_beenden(verbindung)`
  - `_dg_tabellen_schliessen()` — Beim Beenden des Programms: alle Verbindungen lösen und ihre Arbeitsdateien entfernen.

### `vcl/qt/widgets/ribbon/diagramm/aktionen/tabellenverbindung.py`

Die Verbindung eines Diagramms zu seiner Tabelle im Tabellenprogramm des Rechners: beobachtet die Arbeitsdatei und meldet jedes Speichern.

- **class `Tabellenverbindung`**(QObject)
  - `__init__(eltern, editor, objekt_id, pfad, gespeichert)` — ``gespeichert(verbindung)`` läuft nach jedem Speichern der Tabelle im Tabellenprogramm.
  - `_dateistand()`
  - `_geaendert(_pfad)`
  - `_pruefen()`
  - `beenden()` — Die Beobachtung einstellen (das Diagramm oder sein Dokument gibt es nicht mehr, oder das Programm endet).

## `vcl/qt/widgets/ribbon/diagramm/band`

### `vcl/qt/widgets/ribbon/diagramm/band/__init__.py`

Zusammensetzung der Diagrammtools für das Band.

- `__getattr__(name)`
- `__dir__()`

### `vcl/qt/widgets/ribbon/diagramm/band/band_befehle.py`

Baustein „Diagrammtools“ für ``Befehle`` (siehe ``vcl/qt/widgets/menues/befehlsliste.py``): setzt die feinen Teile zusammen.

- **class `DiagrammBandBefehle`**(DiagrammAktionen, DiagrammKlappen, DiagrammTabelle, DiagrammEreignisse, DiagrammAnschluss)

## `vcl/qt/widgets/ribbon/kopffuss/aktionen`

### `vcl/qt/widgets/ribbon/kopffuss/aktionen/__init__.py`

Paket.


### `vcl/qt/widgets/ribbon/kopffuss/aktionen/aktionen.py`

Aktionen der Knöpfe im Reiter „Kopf- und Fußzeile“: ruft die Befehle des Frameworks auf.

- **class `KopfFussAktionen`**
  - `kopfFussSchliessen(k)`
  - `kfWechseln(k)`
  - `kfVorige(k)`
  - `kfNaechste(k)`
  - `kfVerknuepfen(k)`
  - `kfTabstopp(k)`
  - `kfOptionen(k)` — Seitenleistenfenster: Erste Seite anders; Gerade und ungerade Seiten unterschiedlich.
  - `kopfVerknuepfen(k)`
  - `fussVerknuepfen(k)`
  - `ersteSeiteAnders(k)`
  - `geradeUngerade(k)` — „Gerade und ungerade Seiten sind unterschiedlich“: gerade Seiten bekommen eine eigene Kopf-/Fußzeile (zuerst eine Kopie der gewöhnlichen).

### `vcl/qt/widgets/ribbon/kopffuss/aktionen/klappen.py`

Klappen (Pfeilmenüs) der Knöpfe im Reiter „Kopf- und Fußzeile“: baut die Menüs aus den Datenbeschreibungen des Frameworks.

- **class `KopfFussKlappen`**
  - `_kf_menue(eintraege)`
  - `menue_kfGruppeKlappe()`
  - `menue_kopfzeileKlappe()`
  - `menue_fusszeileKlappe()`
  - `menue_kopfLinieKlappe()`
  - `menue_kfEinstellungenKlappe()`

## `vcl/qt/widgets/ribbon/kopffuss/band`

### `vcl/qt/widgets/ribbon/kopffuss/band/__init__.py`

Paket.


### `vcl/qt/widgets/ribbon/kopffuss/band/band_befehle.py`

Baustein „Kopf- und Fußzeile“ für ``Befehle`` (siehe ``framework/befehle_alt/befehlsliste.py``): setzt die feinen Teile zusammen.

- **class `KopfFussBandBefehle`**(KopfFussAktionen, KopfFussZustaende, KopfFussKlappen, KopfFussFelder, KopfFussEreignisse, KopfFussAnschluss)

## `vcl/qt/widgets/ribbon/kopffuss/felder`

### `vcl/qt/widgets/ribbon/kopffuss/felder/__init__.py`

Paket.


### `vcl/qt/widgets/ribbon/kopffuss/felder/abstandsfeld.py`

Höhenfeld „Kopfzeilenhöhe“ / „Fußzeilenhöhe“ im Band: Abstand des Kopf- oder Fußbereichs zum Blattrand. Nur Darstellung; Werte kommen vom Framework.

- **class `_Zeile`**(QWidget)
  - `showEvent(ev)`
- `abstandsfeld(name, symbol, lesen, schreiben)` — ``lesen`` liefert den Wert in mm (``None``: kein Dokument), ``schreiben`` übergibt eine Änderung an das Framework.

### `vcl/qt/widgets/ribbon/kopffuss/felder/felder.py`

Felder im Reiter „Kopf- und Fußzeile“: Kopfzeilenhöhe und Fußzeilenhöhe; Werte kommen vom Framework, gebaut wird mit ``abstandsfeld``.

- **class `KopfFussFelder`**
  - `_kf_abstandsfeld(zone, name, symbol)`
  - `feld_kopfHoehe()`
  - `feld_fussHoehe()`

## `vcl/qt/widgets/ribbon/ueberpruefen/aktionen`

### `vcl/qt/widgets/ribbon/ueberpruefen/aktionen/__init__.py`

Paket.


### `vcl/qt/widgets/ribbon/ueberpruefen/aktionen/klappen_markup.py`

Klappen (Pfeilmenüs) des Markups im Reiter „Überprüfen“: Markup anzeigen, Überprüfen (Bearbeiter, Zeiten, Fenster), Annehmen und Ablehnen.

- **class `MarkupKlappen`**
  - `_filter_setzen(**werte)`
  - `_bearbeiter_fuellen(m)`
  - `_zeiten_fuellen(m)`
  - `menue_markupKlappe()`
  - `menue_ueberpruefenKlappe()`
  - `_angezeigte(annehmen)`
  - `_entscheiden_menue(annehmen)`
  - `menue_annehmenKlappe()`
  - `menue_ablehnenKlappe()`

### `vcl/qt/widgets/ribbon/ueberpruefen/aktionen/klappen_pruefen.py`

Klappen (Pfeilmenüs) im Reiter „Überprüfen“: Rechtschreibprüfung, Kommentar löschen, Änderungen nachverfolgen, Vergleichen.

- **class `PruefenKlappen`**
  - `menue_rechtschreibKlappe()`
  - `menue_kommentarLoeschenKlappe()`
  - `menue_verfolgenKlappe()`
  - `menue_vergleichenKlappe()`

### `vcl/qt/widgets/ribbon/ueberpruefen/aktionen/kommentar_aktionen.py`

Aktionen der Kommentar-Knöpfe im Reiter „Überprüfen“: Eingabefeld öffnen, durchgehen, löschen. Die Befehle liegen im Farmwork.

- **class `KommentarAktionen`**
  - `_text_abfragen(titel, frage, vorgabe)`
  - `kommentar(k)` — Neuer Kommentar wie in der Vorlage: das Feld „Kommentare“ links öffnet sich mit dem Eingabefeld — Knopf und Seitenleiste
  - `kommentarWeiter(k)`
  - `kommentarZurueck(k)`
  - `kommentarWeg(k)`
  - `kommentareAlleWeg(k)`

### `vcl/qt/widgets/ribbon/ueberpruefen/aktionen/schutz_aktionen.py`

Aktionen zum Dokumentschutz (Überprüfen ▸ Bearbeitung einschränken): Seitenleistenfenster öffnen und den Schutz am Dokumentfenster setzen.

- **class `SchutzAktionen`**
  - `bearbeitungEinschraenken(k)` — Seitenleiste „Bearbeitung einschränken“: Schreibgeschützt, nur nachverfolgte Änderungen oder nur Kommentare.
  - `schutz_setzen(t, art)`

## `vcl/qt/widgets/ribbon/ueberpruefen/band`

### `vcl/qt/widgets/ribbon/ueberpruefen/band/__init__.py`

Paket.


### `vcl/qt/widgets/ribbon/ueberpruefen/band/anschluss.py`

Anschluss der Bedienelemente „Überprüfen“ an das Farmwork: liefert die Befehle des Farmworks für den aktuellen Editor, verbindet deren Meldungen mit der

- **class `UeberpruefenAnschluss`**
  - `_sym(name)` — Das Symbol eines Menüeintrags (auch von anderen Bausteinen der Befehle genutzt).
  - `_markup()`
  - `_anzeige()`
  - `_kennung()` — Kennung des Dokuments; vorher erfährt das Framework den aktuellen Bearbeiter (Name aus den Einstellungen).
  - `_ue_melder()`
  - `_ue_meldung(text, dauer_ms)`
  - `_kommentare()`
  - `_aenderungen()`
  - `_noten()`
  - `_schutz_wert()` — Der Dokumentschutz des aktuellen Dokumentfensters (``None``, ``lesen``, ``aenderungen``, ``kommentare``).
  - `_geschuetzt(*arten)` — Steht ein Dokumentschutz dieser Art (Überprüfen ▸ Bearbeitung einschränken), Hinweis in der Statusleiste und True.

### `vcl/qt/widgets/ribbon/ueberpruefen/band/band_befehle.py`

Baustein „Überprüfen“ für ``Befehle`` (siehe ``farmwork/befehle_alt/befehlsliste.py``): Kommentare, Noten, Änderungen, Markup, Anzeige und Schutz.

- **class `UeberpruefenBandBefehle`**(KommentarAktionen, AenderungsAktionen, NotenAktionen, AnzeigeAktionen, SchutzAktionen, UeberpruefenZustaende, PruefenKlappen, MarkupKlappen, UeberpruefenFelder, UeberpruefenAnschluss)

### `vcl/qt/widgets/ribbon/ueberpruefen/band/vorschau_adapter.py`

Setzt den ``VorschauPort`` des Farmworks mit der Vorschau-Ansicht des Dokumentfensters um (Original ohne Markup, Seriendruck-Vorschau).

- **class `VorschauAdapter`**
  - `__init__(tab)`
  - `zeigen(kennung, art)`
  - `aktiv(art)`
  - `beenden()`

## `vcl/qt/widgets/ribbon/ueberpruefen/felder`

### `vcl/qt/widgets/ribbon/ueberpruefen/felder/__init__.py`

Paket.


### `vcl/qt/widgets/ribbon/ueberpruefen/felder/felder.py`

Feld „Anzeige zur Überprüfung“ im Reiter: die Auswahl der Fassung und darunter das Markup-Menü.

- **class `UeberpruefenFelder`**
  - `feld_anzeige()` — Die Auswahl über „Markup anzeigen“ wie in der Vorlage: die Fassung, darunter das Markup-Menü.

## `vcl/qt/widgets/ribbon/verweise/aktionen`

### `vcl/qt/widgets/ribbon/verweise/aktionen/__init__.py`

Paket.


### `vcl/qt/widgets/ribbon/verweise/aktionen/aktionen.py`

Aktionen der Knöpfe im Reiter „Verweise“: öffnet die Dialoge und ruft die Befehle des Farmworks auf (Beschriftung, Verzeichnisse, Textmarke, Querverweis,

- **class `VerweiseAktionen`**
  - `beschriftung(k)` — Fenster „Beschriftung“: die Nummer steht schon im Feld („Tabelle 1“), dahinter schreibt man weiter. Eigene Bezeichnungen
  - `_verzeichnis(art, titel, leer)`
  - `abbildungsverzeichnis(k)`
  - `stichwortverzeichnis(k)`
  - `literaturverzeichnis(k)`
  - `textmarke(k)`
  - `querverweis(k)` — Fenster „Querverweis“: „Einfügen“ setzt den Verweis an die Schreibmarke, das Fenster bleibt offen.
  - `indexEintrag(k)` — Fenster „Indexeintrag festlegen“: „Markieren“ setzt den Eintrag an die Markierung, „Alles markieren“ an jede Stelle
  - `indexAktualisieren(k)`
  - `inhaltsverzeichnisAktualisieren(k)`
  - `inhaltsEbene(k, ebene)`
  - `_note_gehe(delta, art, titel)`
  - `fussnoteZurueck(k)`
  - `fussnoteWeiter(k)`
  - `endnoteZurueck(k)`
  - `endnoteWeiter(k)`
  - `quelleNeu(k)`
  - `quellenVerwalten(k)`
  - `zitat(k)`
  - `zitierweise(k)`

### `vcl/qt/widgets/ribbon/verweise/aktionen/klappen.py`

Klappen (Pfeilmenüs) der Knöpfe im Reiter „Verweise“: Klappe „Inhaltsverzeichnis“ mit der Gliederungsebene des Absatzes.

- **class `VerweiseKlappen`**
  - `menue_inhaltsverzeichnisKlappe()` — Ebene 1–9 und Textkörper wie in der Vorlage. In Lunivo trägt die Ebene die Formatvorlage „Überschrift N“

## `vcl/qt/widgets/ribbon/verweise/band`

### `vcl/qt/widgets/ribbon/verweise/band/__init__.py`

Paket.


### `vcl/qt/widgets/ribbon/verweise/band/band_befehle.py`

Baustein „Verweise“ für ``Befehle`` (siehe ``farmwork/befehle_alt/befehlsliste.py``): setzt die feinen Teile zusammen.

- **class `VerweiseBandBefehle`**(VerweiseAktionen, VerweiseKlappen, VerweiseAnschluss)

## `vcl/qt/widgets/seitenleisten`

### `vcl/qt/widgets/seitenleisten/__init__.py`

Paket.


### `vcl/qt/widgets/seitenleisten/ki_panel.py`

KI-Chat in der Seitenleiste (Bereich „KI“): nur Verdrahtung — Zustand und Logik liegen im Dienst (``dienst.chat_modell``), die Bausteine in ``oberflaeche/baukasten/chat_*.py``.

- **class `ChatPanel`**(QWidget) — KI-Chat: Kopf (Neues Gespräch, Verlauf, KI-Einstellungen, Schließen), darunter je nach Phase Leerzustand mit Chips oder Nachrichten, Eingabekasten (mit Befehlen, Modell, Fußzeile). Ohne verbundenes Modell steht der Hinweis „KI-Modell verbinden“ mit dem Weg zu den KI-Einstellungen, die Eingabe ist gesperrt.
  - `__init__(dienst, fenster)`
  - `_geaendert()` — KI-Einstellungen oder Modell geändert: Modellfeld, Chips und Zustand neu lesen.
  - `_kontext()` — Markierung oder Dokumentinhalt haben sich geändert: Chips neu, Ersetzen-Knöpfe nachziehen.
  - `zustand()` — Verbunden ja/nein, Phase und Beschäftigung bestimmen, was sichtbar und bedienbar ist.
  - `anzeige()` — Nachrichten aus ``dienst.chat_modell`` neu aufbauen.
  - `_ki_blasen(i, n)` — Eine KI-Antwort als getrennte Blasen: Notiz, Einleitung, Dokumenttext, Erklärung, Fundstellen/Kürzung. Ohne Trennung genau eine Blase.
  - `_zum_ende_scrollen()` — Scrollt nach dem Neuaufbau nach unten, sofern das Panel noch existiert.
  - `_teil_label_format(teil)` — Streaming-Text wie die fertige Antwort: mit Struktur als Markdown (Qt, ``ki_markdown``), sonst einfacher Text — nie Markup.
  - `_teil_zeigen()` — Streaming: nur das Textfeld der laufenden Antwort nachziehen — kein Neuaufbau aller Blasen.
  - `_verlauf_fuellen()`
  - `_gespraech(index)`
  - `_neu()`
  - `_einstellungen()`
  - `_melden(text)`
  - `_senden(text)`
  - `_bild(text)`

### `vcl/qt/widgets/seitenleisten/schreib_leerzustand.py`

Leerzustand der Schreibhilfe: ein dezentes Symbol, die Meldung („Noch nicht geprüft.“) und ein kurzer Hinweis – mittig im Ergebnisbereich statt

- **class `SchreibLeerzustand`**(QWidget) — ``titel`` ist die Meldung, ``hinweis`` der Satz darunter (darf leer sein). Das Feld ``titel`` trägt die Meldung als Beschriftung.
  - `__init__(titel, hinweis, symbol)`
  - `_bild_setzen()`
  - `changeEvent(e)`

### `vcl/qt/widgets/seitenleisten/schreib_panel.py`

Bereich „Schreibhilfe“ der Seitenleiste: die Karten für Funde, Vorschläge und Hinweise.

- `kurz(text)` — Lange gleiche Zeichenfolgen (viele Leerzeichen hintereinander) kurz zeigen: „␣×34“ — sonst wird die Karte breiter als die Seitenleiste.
- `farbe_je_art()`
- `_marken()`
- `marke(art, quelle)`
- **class `FundKarte`**(QFrame)
  - `__init__(fund, assistent, parent, dienst)`
  - `_vorschlag_holen()`
  - `_vorschlag_da(v)`
  - `_annehmen()`
  - `_verwerfen()`
  - `_zeigen()`
  - `_hoeren()`
  - `mousePressEvent(e)`
- **class `VorschlagKarte`**(QFrame)
  - `__init__(v, dienst, panel)`
  - `_lassen()`
  - `_einsetzen()`
  - `_weg()`
- **class `HinweisKarte`**(QFrame) — Antworten, die den Text nicht ersetzen sollen (Zusammenfassung, Analyse).
  - `__init__(titel, text, cent, fenster, panel)`
  - `_kopieren()`
  - `_ende()`
  - `_weg()`

### `vcl/qt/widgets/seitenleisten/seitenleiste.py`

Die Schreibhilfe-Seitenleiste: Prüfen, Wellen/Vorhersage/AutoKorr, Funde, „Für wen?“, KI-Knöpfe.

- `werk_reiter_stil()` — Stylesheet beim Aufruf formatiert, damit das Thema gilt.
- **class `SchreibhilfePanel`**(QWidget)
  - `sizeHint()`
  - `__init__(assistent, parent)`
  - `verbinde_ki(dienst, fenster)`
  - `_schalter_nachziehen(name, an)`
  - `_thema_nachziehen(name)`
  - `ki_aktualisieren(laeuft)` — Ohne Modell steht oben auf dem Reiter KI der Weg dorthin; die Zeilen selbst bleiben bedienbar (ein Klick führt in die KI-Einstellungen).
  - `_werk_bauen()` — Die Reiter Lesen, Schreiben und KI aus dem Katalog; der Reiter Prüfen sind die Funde plus die Wege dahin.
  - `werkbank_aktualisieren()`
  - `aktueller_reiter()`
  - `zeige_reiter(name)` — Einen Reiter der Werkbank öffnen (und die Seitenleiste auf die Schreibhilfe stellen).
  - `_ollama_pruefen()`
  - `_ollama_da(modelle)`
  - `zeige_vorschlaege(lst)`
  - `_funde_zeigen()` — Ergebnisse (Hinweise, Vorschläge, Übersetzung) erscheinen auf dem Reiter Prüfen — die Seitenleiste wird dafür geöffnet und umgestellt.
  - `zeige_hinweis(titel, text, cent)`
  - `_karten_leeren()`
  - `_leerzustand(titel, hinweis)` — Der Leerzustand des Ergebnisbereichs: Symbol, Meldung und kurzer Hinweis, mittig (``self.meldung`` ist die Beschriftung mit der Meldung).
  - `_leer(text)`
  - `_format_zustand()`
  - `format_panel(schluessel)`
  - `_bereiche_menue(eltern, menue_text)` — Das Menü am Titel „Formatierung ▾“: die Bereiche der Seitenleiste wie in der Vorlage (der eigene Bereich trägt den Haken).
  - `_sicherungen_zeigen()` — Der Ordner mit den Sicherungskopien (derselbe wie in den Optionen).
  - `_formatierung_host(panel_klasse, menue_text, werte)` — Der gemeinsame Rahmen der Bereiche „Formatierung“: Kopf mit „Formatierung ▾“, Anheften und Schließen, darunter das Panel.
  - `zeige_format(schluessel, werte, **verbindungen)` — Den Bereich „Formatierung“ für ``schluessel`` zeigen. ``verbindungen``: Signalname des Panels -> Empfänger (``None`` wird übergangen).
  - `format_sichtbar(schluessel)`
  - `aktualisiere_format(schluessel, werte)` — Die Werte des Panels an die Markierung anpassen (wenn der Benutzer gerade nicht darin bedient).
  - `zeige_texteffekte(werte, anwenden)`
  - `texteffekte_sichtbar()`
  - `aktualisiere_texteffekte(werte)`
  - `zeige_objektformat(werte, anwenden, reiter, bild_wunsch)` — ``reiter``: 0 = Füllung und Linie, 1 = Effekte.
  - `zeige_bildalternativtext(werte, anwenden)` — Alternativtext und „Als dekorativ markieren“ des gewählten Bildes (``werte``: {"alt", "dekor"}); Änderungen gelten sofort.
  - `objektformat_sichtbar()`
  - `aktualisiere_objektformat(werte)`
  - `zeige_diagrammformat(werte, anwenden, alt_anwenden, bild_wunsch, teil_wunsch, dekor_anwenden)`
  - `diagrammformat_sichtbar()`
  - `aktualisiere_diagrammformat(werte)`
  - `zeige_smartartformat(werte, anwenden, bild_wunsch)`
  - `zusatz_ausfuehren(d)` — Ein Zusatzfenster als Seite hier in der Seitenleiste zeigen, solange man es bearbeitet (wie ``d.exec()``). Die Breite bleibt.
  - `_unterfunktion_seite()` — Die Seite der offenen Unterfunktion: das Zusatzfenster, sonst der zuletzt geöffnete Bereich „Formatierung“ — oder None.
  - `unterfunktion_titel()` — Der Titel der offenen Unterfunktion (Zusatzfenster wie „Rahmen und Schattierung“ oder ein Bereich „Formatierung“) — leer, wenn keine offen ist.
  - `unterfunktion_sichtbar()` — Steht die offene Unterfunktion gerade vorn?
  - `unterfunktion_zeigen()` — Zur offenen Unterfunktion zurückkehren (nach einem Abstecher in einen anderen Bereich).
  - `unterfunktion_schliessen()` — Die offene Unterfunktion schließen, wie ihr Knopf „Schließen“ in der Titelzeile.
  - `_format_schliessen()` — Den Bereich „Formatierung“ schließen: zurück zur Schreibhilfe, der Knopf der Unterfunktion verschwindet.
  - `zeige_bereich(i)` — 0 = Schreibhilfe, 1 = KI-Chat.
  - `setze_bereiche()` — Den KI-Bereich bauen: nur der Chat (Verlauf, Eingabe) — alles andere steht im Reiter Schreibhilfe und im Fenster „KI-Einstellungen“.
  - `zeige(funde)`
  - `_alle()`
  - `welche_hilfe()`

## `vcl/qt/widgets/seitenleisten/chat`

### `vcl/qt/widgets/seitenleisten/chat/__init__.py`

Chat-Oberflächenbausteine.


### `vcl/qt/widgets/seitenleisten/chat/chat_anhang.py`

Bild-Anhang im KI-Chat: ``AnhangChip`` (über dem Textfeld) und (Vorschau ``miniatur`` steht in ``chat_blase``).

- `groesse_text(n)`
- `name_gekuerzt(pfad, zeichen)` — Dateiname, in der Mitte gekürzt, die Endung bleibt sichtbar.
- **class `AnhangChip`**(QFrame) — Zeile „Vorschau, Dateiname (gekürzt), Größe, ×“. ``entfernt`` kommt beim Klick auf ×.
  - `__init__(pfad, groesse)`

### `vcl/qt/widgets/seitenleisten/chat/chat_blase.py`

Nachrichten des KI-Chats: Nutzerblase, KI-Antwort und Fehlerkarte — nur Darstellung, jede Aktion ruft den Dienst (``dienst``).

- **class `SymbolKnopf`**(DropdownKnopf) — Flacher Symbolknopf (Chat): Symbol in Palettenfarbe, folgt dem Themenwechsel.
  - `__init__(symbol, tipp, funktion)`
  - `symbol_setzen(symbol, tipp, farbe)`
  - `_zeichnen()`
  - `changeEvent(e)`
- `miniatur(pfad, seite)` — Kleine Bildvorschau als Widget. Fehlt die Datei oder lässt sie sich nicht lesen, steht dort der Platzhalter „[Bild]“.
- `_text(text)`
- `antwort_label(text)` — Antwort der KI: mit Überschriften, Listen, Tabellen oder Hervorhebungen als Markdown (dieselben Regeln wie bei der Übernahme ins Dokument,
- **class `NutzerBlase`**(QWidget) — Eigene Nachricht: rechts, grau, bei Anhang mit Bild-Miniatur; darunter Kopieren und Mehr (Text noch einmal ins Eingabefeld nehmen).
  - `__init__(text, bilder)`
- **class `KiBlase`**(QWidget) — Antwort der KI mit Symbolzeile: Wiederholen, Kopieren, Einfügen, Ersetzen; Kosten klein dahinter.
  - `__init__(dienst, text, cent, index, *, dokument, titel)`
  - `_auszug(text)` — Die ersten ``CHAT_AUSZUG_ZEILEN`` Zeilen des neuen Dokumenttexts; der Rest ist mit „…“ ausgelassen.
  - `vergleich_oeffnen()` — Das Vergleichsfenster für diese Antwort anfordern (Signal ``vergleichOeffnen`` mit der Kennung; ohne Kennung nichts).
  - `kontext_neu()` — Zustand der Symbole aus ``dienst.bezug_gueltig`` neu lesen (bei ``kontextGeaendert``/``chatGeaendert``).
- **class `FehlerKarte`**(QWidget) — Fehler der KI: Titel, Text, Knopf „Wiederholen“; bei ``art`` „konfiguration“ der Weg zu den KI-Einstellungen, bei „zustimmung“ ein Hinweis.
  - `__init__(dienst, fehler)`

### `vcl/qt/widgets/seitenleisten/chat/chat_eingabe.py`

Eingabekasten des KI-Chats: Textfeld, darunter + (Bild), Befehle (Meine Aktionen), Modellwahl und der runde Senden-/Stopp-Knopf; Fußzeile mit Hinweis.

- **class `ChatEingabe`**(QPlainTextEdit) — Mehrzeiliges Eingabefeld: Enter schickt ab, Umschalt+Enter macht eine neue Zeile; wächst mit dem Text bis ``CHAT_EINGABE_MAX``. ``text()``/``setText()`` wie beim Einzeiler.
  - `__init__()`
  - `_hoehe()`
  - `keyPressEvent(e)`
  - `text()`
  - `setText(t)`
- **class `ChatEingabeKasten`**(QWidget)
  - `__init__(dienst)`
  - `text()`
  - `setText(t)`
  - `leeren()`
  - `anhang()` — Pfad des angehängten Bildes (oder ``None``).
  - `anhang_setzen(pfad, groesse)`
  - `anhang_entfernen()`
  - `_bild_waehlen()`
  - `_bild_nachziehen()` — „Lokales Bild“ ist grau mit dem Hinweis des Dienstes, wenn das Modell keine Bilder kann; ein vorhandener Anhang fällt dann mit Hinweis weg.
  - `zustand_setzen(frei, beschaeftigt)` — ``frei``: Modell verbunden (sonst alles gesperrt); ``beschaeftigt``: die KI arbeitet (Knopf wird zum Stopp).
  - `_zustand()`
  - `_symbole()`
  - `changeEvent(e)`
  - `eventFilter(o, e)`
  - `modelle_neu()` — Modellfeld aus der KI-Konfiguration füllen; „Standard“ zeigt den Namen des tatsächlich genutzten Modells.
  - `_modell_gewaehlt()`
  - `_websuche_gewaehlt(an)`
  - `_websuche_nachziehen()` — Der Schalter zeigt immer den Zustand der Konfiguration (auch nach Änderungen in den Einstellungen).
  - `_modell_zusatz(menue)` — Zeilen unter der Modellliste: Denktiefe und Berechtigungen, je mit dem aktuellen Wert rechts und einem Untermenü. Grau mit Hinweis, wenn nicht möglich.
  - `_werkzeugmodus_waehlen(modus)`
  - `_vorlagen_fuellen(menue)` — Untermenü „Vorlagen“: dieselben Anweisungen wie die Chips (Datenquelle ``chat_vorschlaege``); Klick füllt das Eingabefeld.
  - `_aktionen_fuellen()`
  - `_abschicken()`
  - `_knopf()`

### `vcl/qt/widgets/seitenleisten/chat/chat_leerzustand.py`

Leerzustand des KI-Chats: Symbol, Text „Ihr KI-Assistent für Dokumente“ und darunter die Vorschläge (Chips) passend zu Markierung und Dokument.

- **class `ChatLeerzustand`**(QWidget)
  - `__init__(dienst)`
  - `_bild()`
  - `changeEvent(e)`
  - `neu_aufbauen()` — Chips aus Markierung, Dokumentstand und Konfiguration neu bilden.

### `vcl/qt/widgets/seitenleisten/chat/chat_regler.py`

Reglerblock für den KI-Chat: Länge, Temperatur, Top P, Stoppfolgen, „Antwort direkt einfügen“ — als zugeklappter Abschnitt in den KI-Einstellungen.

- **class `ChatReglerBlock`**(QWidget)
  - `__init__(konfig)`
  - `umschalten(an)`

## `vcl/qt/widgets/seitenleisten/vorlagen`

### `vcl/qt/widgets/seitenleisten/vorlagen/__init__.py`

Vorlagenbausteine.


### `vcl/qt/widgets/seitenleisten/vorlagen/formatvorlagen_bereich.py`

Der Bereich „Formatvorlagen und Formatierung“ (Start ▸ Einstellungen) als Baustein — wie der Bereich der Vorlage in der rechten Seitenleiste:

- `vorlagen_namen(art, ed)` — Die Namen für die Liste: gültige (Katalog und eigene), verwendete (im Dokument) oder alle.
- `vorlagen_schrift(name, vorschau)` — Die Schrift, in der eine Vorlage in Listen erscheint (Größe gedämpft, damit die Liste ruhig bleibt).
- **class `_Absatzmarke`**(QStyledItemDelegate) — Zeile der Liste mit dem Zeichen ↵ rechts (Absatzvorlage), wie in der Vorlage; etwas Luft über und unter dem Namen.
  - `sizeHint(option, index)`
  - `paint(p, option, index)`
- **class `FormatvorlagenBereich`**(PanelFaehig, QDialog)
  - `__init__(parent, get_editor, anwenden, neu)`
  - `_stil_jetzt()`
  - `fuellen()`
  - `waehle(name)`
  - `_neu_vorlage()`
  - `_formatierung_loeschen()`

### `vcl/qt/widgets/seitenleisten/vorlagen/vorlagen_chips.py`

Zwei kleine Bausteine für Erstellen-Fenster (Schnelle KI-Aktion, KI-Assistent): Vorlagen-Chips und ein aufklappbarer Bereich.

- `_link(text)`
- **class `VorlagenChips`**(QWidget) — Chips zum Antippen; zuerst ``zuerst`` Stück, mit „Alle anzeigen“ alle. Meldet den Index des gewählten Chips.
  - `__init__(namen, zuerst, parent)`
  - `umschalten()`
- **class `AufklappBereich`**(QWidget) — Ein Link-Knopf „<Titel> anzeigen/ausblenden“ und darunter ein Bereich, der aufklappt (``layout_innen``).
  - `__init__(titel, parent)`
  - `umschalten(an)`

### `vcl/qt/widgets/seitenleisten/vorlagen/vorlagen_galerie.py`

Die Seite „Neu“: leeres Dokument direkt starten oder Standard- und eigene Vorlagen getrennt durchsuchen.

- `_blatt_bild(ausgabe)` — Erste Seite der Ausgabe ``ausgabe`` des Frameworks, auf Kachelbreite verkleinert (Layout und Rendering im Kern; Qt rastert nur).
- `_geruest_bild(muster, benutzer)`
- `_datei_bild(pfad)`
- **class `_Kachel`**(QToolButton) — Ein Blatt mit Name darunter; eine Rubrik zeigt zusätzlich ein Ordnerzeichen mit der Zahl ihrer Vorlagen.
  - `__init__(name, art, wert, schluessel, anzahl)`
  - `_platzhalter(symbol)`
  - `bild_setzen(pm)`
  - `_mit_ordnerzeichen(pm)` — Eine Rubrik: das erste Blatt, dahinter angedeutet weitere, vorn ein Schild mit der Zahl.
- **class `VorlagenGalerie`**(QWidget)
  - `__init__(settings, kann_speichern, benutzer, parent)`
  - `_daten_lesen()`
  - `_ziel()` — Wohin „Dieses Dokument als Vorlage behalten“ ablegt: in die geöffnete Rubrik, sonst in den Vorlagenordner.
  - `_stempel(p)`
  - `_datei_kachel(p, gruppe)`
  - `_geruest_kachel(m)`
  - `_bauen()`
  - `_naechstes_bild()`
  - `_bild_fuer(k)`
  - `rubrik_oeffnen(name)`
  - `_reiter_setzen(schl)`
  - `_sichtbar()`
  - `_anordnen(*_a)`
  - `resizeEvent(e)`
  - `_rubrik_anlegen()`
  - `_ordner_waehlen()`
  - `_ordner_oeffnen()`
  - `neu_lesen()` — Der Ordner wird bei jedem Öffnen der Seite neu gelesen.

## `vcl/qt/widgets/statusleiste`

### `vcl/qt/widgets/statusleiste/__init__.py`

Paket.


### `vcl/qt/widgets/statusleiste/ansichtswahl.py`

Ansichtswahl der Statusleiste: je Dokumentansicht ein Symbolknopf (Drucklayout, Gliederung, Lesemodus, Weblayout); genau einer ist gedrückt.

- **class `Ansichtswahl`**(QObject)
  - `__init__(eltern)`
  - `zeigen(kennung)` — Drückt den Knopf der geltenden Ansicht, ohne eine Aktion auszulösen.

### `vcl/qt/widgets/statusleiste/statusleiste.py`

Statusleiste: Meldung, Wörter/Zeichen, Seite; rechts Ansichtswahl, Einpassen, Zoom (Anzeige mit Klappe, − Regler +) und Vollbild.

- **class `StatusBar`**(QStatusBar)
  - `__init__(parent)`
  - `thema_zeigen(dunkel)`
  - `meldung(text)`
  - `zaehler(woerter, zeichen)`
  - `seite(aktuell, gesamt)`
  - `zoom_zeigen(faktor)`
  - `ansicht_zeigen(kennung, vollbild, augenschutz)` — Zeigt die geltende Dokumentansicht, den Vollbild-Zustand und den Augenschutz an den Knöpfen, ohne eine Aktion auszulösen.

### `vcl/qt/widgets/statusleiste/zoomklappe.py`

Zoom-Klappe der Statusleiste („Zoomfaktor“): feste Stufen, Seitenbreite, ganze Seite und ein Prozentfeld. Die Zeilen stehen Qt-frei in

- **class `ZoomKlappe`**(MenueListe)
  - `__init__(eltern)`
  - `_waehlen(wahl)`
  - `zeigen(prozent)` — Zeigt den geltenden Zoom: Haken an der passenden festen Stufe, Wert im Prozentfeld – ohne eine Wahl zu melden.

## `vcl/rendering/seitenlayout`

### `vcl/rendering/seitenlayout/__init__.py`

Qt-Adapter: Umrechnung von Geometrie (``geometrie.py``); Dokument, Zeichnen und Auswahl folgen in den späteren Phasen.


### `vcl/rendering/seitenlayout/pdf_ausgabe.py`

Die PDF-Ausgabe läuft ohne Qt über ``dienste.pdf_ausgabe`` (Kern-Renderer und ``core.layout.drucklayout.ausgabe.pdfziel``); dieser Name bleibt nur für ältere Aufrufer.


## `writer/anbindung`

### `writer/anbindung/__init__.py`

Anbindungen der Oberfläche an Dienste des Frameworks (je Dienst ein Paket mit eigener Tür).


## `writer/anbindung/absatzoptionen`

### `writer/anbindung/absatzoptionen/__init__.py`

Tür des Pakets ``writer.anbindung.absatzoptionen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/absatzoptionen/anbindung.py`

Anbindung der Oberfläche an ``core.formatierung.absatz.absatzoptionen`` über ``framework.anbindung.absatzoptionen``: Ergebnisse als eigene Kopie der Oberfläche.

- `vorgabe()`
- `aus_text(text)` — Die Absatzoptionen aus ihrer Textform (eigene Kopie).
- `als_text(optionen)` — Die Absatzoptionen als Text für das Absatzformat.

## `writer/anbindung/ansicht_einstellungen`

### `writer/anbindung/ansicht_einstellungen/__init__.py`

Tür des Pakets ``writer.anbindung.ansicht_einstellungen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/ansicht_einstellungen/anbindung.py`

Anbindung der Oberfläche an ``framework.befehle.ansicht.einstellungen``: Funktionen mit derselben Signatur, Werte als unveränderliche Kopie.

- `oberflaeche_zuruecksetzen(e)` — Register, Schnellzugriff, ausgetauschte Symbole und Oberflächenart auf die Vorgabe zurücksetzen.
- `symbolleisten_statt_register(e)`
- `thema(e)`
- `weich(e)`

## `writer/anbindung/autokorrektur`

### `writer/anbindung/autokorrektur/__init__.py`

Tür des Pakets ``writer.anbindung.autokorrektur``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/autokorrektur/anbindung.py`

Anbindung der Oberfläche an ``core.korrektur.rechtschreibung.autokorrektur`` über ``framework.anbindung.autokorrektur``: Ergebnisse als eigene Kopie der Oberfläche.

- `schalter()`

## `writer/anbindung/bausteine`

### `writer/anbindung/bausteine/__init__.py`

Tür des Pakets ``writer.anbindung.bausteine``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/bausteine/anbindung.py`

Textbausteine (AutoText) für die Oberfläche: Listen als eigene Kopien, Merken und Einfügen über das Framework anhand der Kennung.

- `laden()` — Die eigenen Textbausteine.
- `standard()` — Die mitgelieferten Textbausteine.
- `finde_kuerzel(kuerzel)`
- `hinzufuegen(kennung, name, kuerzel)` — Die Auswahl des Dokuments ``kennung`` als eigenen Baustein ``name`` speichern.
- `entfernen(name)`
- `einfuegen(kennung, baustein)` — Fügt den Baustein an der Schreibmarke des Dokuments ``kennung`` ein; ``False``, wenn der Kern ablehnt.

## `writer/anbindung/bildeffekte_daten`

### `writer/anbindung/bildeffekte_daten/__init__.py`

Tür des Pakets ``writer.anbindung.bildeffekte_daten``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/bildeffekte_daten/anbindung.py`

Anbindung der Oberfläche an ``core.objekte.formen.bildeffekte_daten`` über ``framework.anbindung.bildeffekte_daten``: Ergebnisse als eigene Kopie der Oberfläche.

- `px_pt()`
- `hat_abschluss(fx)`
- `tiefe_richtung(dreh)` — Einheitsvektor, in dem die Tiefe nach hinten läuft: schräg nach rechts unten, bei gedrehtem Objekt (3D-Drehung X/Y) entsprechend verschoben.
- `dreht(dreh)` — Dreht die 3D-Drehung das Bild tatsächlich (ein Winkel ungleich 0)?

## `writer/anbindung/bildformat`

### `writer/anbindung/bildformat/__init__.py`

Tür des Pakets ``writer.anbindung.bildformat``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/bildformat/anbindung.py`

Anbindung der Oberfläche an ``core.objekte.bilder.modell.bildformat`` über ``framework.anbindung.bildformat``: Ergebnisse als eigene Kopie der Oberfläche.

- `formate()`
- `max_entpackt_bytes()`
- `entpacken(blob, grenze)` — gzip-gepackte Bilddaten (SVGZ, EMZ, WMZ) entpacken, höchstens ``grenze`` Bytes; andere Daten bleiben unverändert.
- `format_erkennen(blob)` — Das Bildformat am Dateikopf (nicht an der Endung); None, wenn es keines der bekannten ist.
- `svg_masse(daten)` — Breite und Höhe eines SVG-Bildes.

## `writer/anbindung/datei_einstellungen`

### `writer/anbindung/datei_einstellungen/__init__.py`

Tür des Pakets ``writer.anbindung.datei_einstellungen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/datei_einstellungen/anbindung.py`

Anbindung der Oberfläche an ``framework.befehle.datei.einstellungen``: Funktionen mit derselben Signatur, Werte als unveränderliche Kopie.

- `letztes_dokument_oeffnen(e)`

## `writer/anbindung/dateiformate`

### `writer/anbindung/dateiformate/__init__.py`

Tür des Pakets ``writer.anbindung.dateiformate``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/dateiformate/anbindung.py`

Anbindung der Oberfläche an ``framework.dokumentverwaltung.dateizugriff.dateiformate``: Funktionen mit derselben Signatur, Werte als unveränderliche Kopie.

- `open_filter()`
- `pdf_filter()`
- `save_filters()`
- `ext(path)`

## `writer/anbindung/dateizugriff`

### `writer/anbindung/dateizugriff/__init__.py`

Tür des Pakets ``writer.anbindung.dateizugriff``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/dateizugriff/anbindung.py`

Dateizugriff für die Oberfläche: Stand und Sperren von Dateien, Sicherungsordner und der PDF-Export – alles über das Framework.

- `stand(path)` — (Änderungszeit in ns, Größe) der Datei oder None — zum Erkennen fremder Änderungen.
- `fremd_geoeffnet(path)` — Beschreibung des Programms, das die Datei laut Sperrdatei offen hat, sonst None.
- `sicherungs_ordner()`
- `pdf_wahl(**felder)` — Eine Exportwahl für die PDF-Ausgabe mit den angegebenen Feldern (alle übrigen mit ihren Vorgaben).
- `pdf_wahl_mit(wahl, **felder)` — Die Exportwahl mit geänderten Feldern (die Angabe selbst ist unveränderlich).
- `pdf_druckrechte()` — (Beschriftung, Wert) der Druckrechte einer geschützten PDF.
- `pdf_kennwort_fehler(wahl, bestaetigt_rechte, bestaetigt_oeffnen)` — Was an den Kennwörtern der Wahl nicht stimmt (leer: alles in Ordnung).
- `pdf_schreiben(kennung, pfad, wahl, titel, autor, aktuelle_seite)` — Das Dokument ``kennung`` nach der Wahl als PDF nach ``pfad`` schreiben; → Zahl der Seiten.

## `writer/anbindung/diagramm_format_daten`

### `writer/anbindung/diagramm_format_daten/__init__.py`

Tür des Pakets ``writer.anbindung.diagramm_format_daten``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/diagramm_format_daten/anbindung.py`

Anbindung der Oberfläche an ``core.diagramme.formatierung.diagramm_format_daten`` über ``framework.anbindung.diagramm_format_daten``: Ergebnisse als eigene Kopie der Oberfläche.

- `fx_nur_hinter()`
- `fx_schluessel()`
- `px_pt()`
- `effekt_von(t)`
- `feld_von(t, teil)` — Das Textfeld eines Teils mit Vorgaben; ``teil="titel"`` belegt die Ränder vor (``RAENDER_TITEL``), alle anderen Teile bleiben bei 0.
- `fuell_dict(f)` — Die Füllung als Wörterbuch (dasselbe Wörterbuch, wenn schon eines übergeben ist); None bei Automatisch und bei „Keine Füllung“.
- `linie_keine(linie)`

## `writer/anbindung/diagramm_stile_modell`

### `writer/anbindung/diagramm_stile_modell/__init__.py`

Tür des Pakets ``writer.anbindung.diagramm_stile_modell``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/diagramm_stile_modell/anbindung.py`

Anbindung der Oberfläche an ``core.diagramme.formatierung.diagramm_stile_modell`` über ``framework.anbindung.diagramm_stile_modell``: Ergebnisse als eigene Kopie der Oberfläche.

- `stile()`
- `stil_extra()`
- `stile_liste()` — Alle Formatvorlagen (Diagrammstile) für die Galerie: {nr, name, grund, schrift, raster, **Zusätze}.

## `writer/anbindung/diagramm_zusatz`

### `writer/anbindung/diagramm_zusatz/__init__.py`

Tür des Pakets ``writer.anbindung.diagramm_zusatz``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/diagramm_zusatz/anbindung.py`

Anbindung der Oberfläche an ``core.diagramme.daten.diagramm_zusatz`` über ``framework.anbindung.diagramm_zusatz``: Ergebnisse als eigene Kopie der Oberfläche.

- `elemente()`
- `element_namen()`
- `legenden_lagen()`
- `standard_elemente()`
- `element_menue()` — Das Menü „Diagrammelement hinzufügen“: je Element (Schlüssel, Name, ((Schlüssel der Wahl, Name), …)).
- `element_schalter()` — Elemente, deren Untermenü aus einzelnen Schaltern besteht.
- `element_stand(d, element)` — Was für ``element`` gilt: bei Schalter-Elementen {Schlüssel: an}, sonst der Schlüssel der geltenden Wahl.
- `element_waehlen(d, element, wahl)` — Die Daten des Diagramms, die eine Wahl im Menü ändert.
- `elemente_wirksam(d)` — Alle neun Elemente mit ihrem Wert: Wahrheitswerte, bei ``legende`` die Lage (``oben`` … ``rechts``) oder ``aus``.

## `writer/anbindung/diagrammtypen`

### `writer/anbindung/diagrammtypen/__init__.py`

Tür des Pakets ``writer.anbindung.diagrammtypen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/diagrammtypen/anbindung.py`

Anbindung der Oberfläche an ``core.layout.drucklayout.ausgabe.diagramm.diagrammtypen`` über ``framework.anbindung.diagrammtypen``: Ergebnisse als eigene Kopie der Oberfläche.

- `alt()`
- `beispiel_kategorien()`
- `beispiel_reihen()`
- `farben()`
- `kombi_typen()`
- `namen()`
- `typen()`
- `vorlagen()`
- `art(daten)` — Der Untertyp des Diagramms (feste Vorlagen und alte Namen aufgelöst).
- `beispiel(untertyp)` — Beispieldaten für die Vorschau nach Art des Untertyps: (Titel, Rubriken, Reihen).
- `hat_linien(u)` — Arten mit Linienreihen (Pfeile, Linienformat).
- `ist_kreis(u)` — Alle Kreisarten (Kreis, 3D-Kreis, Kreis/Balken von Kreis, Ring).
- `kombi_vorgabe(untertyp, anzahl)` — Belegung der Kombinationstabelle für eine fertige Kombination (die letzte Reihe ist Linie bzw. Säule).

## `writer/anbindung/dokument`

### `writer/anbindung/dokument/__init__.py`

Tür des Pakets ``writer.anbindung.dokument``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/dokument/anbindung.py`

Anbindung der Oberfläche an ``core.dokument.dokument`` über ``framework.anbindung.dokument``: Ergebnisse als eigene Kopie der Oberfläche.

- `aufzaehlungen()`
- `listen_ebenen()`

## `writer/anbindung/einfuegen_hilfen`

### `writer/anbindung/einfuegen_hilfen/__init__.py`

Tür des Pakets ``writer.anbindung.einfuegen_hilfen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/einfuegen_hilfen/anbindung.py`

Anbindung der Oberfläche an ``core.bearbeitung.einfuegen_hilfen`` über ``framework.anbindung.einfuegen_hilfen``: Ergebnisse als eigene Kopie der Oberfläche.

- `wordart_vorlagen()`

## `writer/anbindung/felder_text_kern`

### `writer/anbindung/felder_text_kern/__init__.py`

Tür des Pakets ``writer.anbindung.felder_text_kern``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/felder_text_kern/anbindung.py`

Anbindung der Oberfläche an ``core.dokument.felder_text_kern`` über ``framework.anbindung.felder_text_kern``: Ergebnisse als eigene Kopie der Oberfläche.

- `ohne_schalter(anweisung)`

## `writer/anbindung/formatwerte`

### `writer/anbindung/formatwerte/__init__.py`

Tür des Pakets ``writer.anbindung.formatwerte``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/formatwerte/anbindung.py`

Anbindung der Oberfläche an ``core.layout.drucklayout.formatwerte`` über ``framework.anbindung.formatwerte``: Ergebnisse als eigene Kopie der Oberfläche.

- `standard_familie()`
- `abstaende(a)`
- `einzuege(a)` — (links, rechts, erste Zeile zusätzlich).
- `richtung(a)` — „rtl“ oder „ltr“, wenn der Absatz die Schreibrichtung festlegt; sonst ``None`` (das erste starke Zeichen entscheidet).
- `tabfuellung(a)` — Position (Bildpunkte) → Füllzeichen der Tabstopps („Position:Schlüssel;…“).
- `zeilenabstand(a)`
- **class `Schriftangabe`**(NamedTuple) — Eine Schrift: Familie, Größe in Punkt, Gewicht (400 normal, 700 fett) und Kursiv.
- `schrift(z)` — Die Schrift eines Textstücks aus dem wirksamen Zeichenformat.
- `tabstopps(a)` — ((Position, Art, Trennzeichen), …) der Tabstopps des Absatzformats, aufsteigend.

## `writer/anbindung/formen_daten`

### `writer/anbindung/formen_daten/__init__.py`

Tür des Pakets ``writer.anbindung.formen_daten``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/formen_daten/anbindung.py`

Anbindung der Oberfläche an ``core.objekte.formen.formen_daten`` über ``framework.anbindung.formen_daten``: Ergebnisse als eigene Kopie der Oberfläche.

- `gruppen_abstand()`
- `standard()`
- `vorlagen()`
- `form_daten(o, breite, hoehe)`
- `fo_schluessel()` — Felder der Formbefehle → Schlüssel der Angabe des Objekts.
- `muster_an(schluessel, x, y)` — Ist das Bildelement (x, y) der 8 × 8-Kachel des Musters in der Musterfarbe?
- `form_daten_setzen(d, k, v)` — Bei einer Form: Farben der Form selbst in die Formdaten ``d`` schreiben, kein Kasten ums Bild.
- `kette_glieder(k, a, nach_id)` — Alle Felder einer Kette verknüpfter Textfelder ab ``(k, a)`` in Reihenfolge.
- `verknuepfbar(felder, von_key, nach_key)` — (Daten von ``von``, Daten von ``nach``) als Kopien mit Kennung, wenn die Verknüpfung erlaubt ist; sonst None.

## `writer/anbindung/formen_stile_daten`

### `writer/anbindung/formen_stile_daten/__init__.py`

Tür des Pakets ``writer.anbindung.formen_stile_daten``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/formen_stile_daten/anbindung.py`

Anbindung der Oberfläche an ``core.objekte.formen.formen_stile_daten`` über ``framework.anbindung.formen_stile_daten``: Ergebnisse als eigene Kopie der Oberfläche.

- `spalten()`
- `zeilen()`

## `writer/anbindung/frei_objekt_text_daten`

### `writer/anbindung/frei_objekt_text_daten/__init__.py`

Tür des Pakets ``writer.anbindung.frei_objekt_text_daten``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/frei_objekt_text_daten/anbindung.py`

Anbindung der Oberfläche an ``core.objekte.textfelder.modell.frei_objekt_text_daten`` über ``framework.anbindung.frei_objekt_text_daten``: Ergebnisse als eigene Kopie der Oberfläche.

- `arten()`
- `form_standard()`
- `standard_mass()`
- `textfeld_fuell()`
- `textfeld_rand()`
- `text_arten()`
- `laeufe_ab(laeufe, von, bis)` — Der Ausschnitt ``[von, bis)`` des Gesamttextes mit seinen Formaten.
- `laeufe_zusammen(laeufe)` — Benachbarte Läufe mit gleichem Format zu einem verbinden (leere fallen weg).
- `ss()` — Faktor, in dem Objekte gezeichnet werden (doppelte Auflösung: scharf auch bei Zoom).
- `gedreht(richtung)` — Läuft der Text nicht waagerecht?

## `writer/anbindung/freie_bilder_daten`

### `writer/anbindung/freie_bilder_daten/__init__.py`

Tür des Pakets ``writer.anbindung.freie_bilder_daten``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/freie_bilder_daten/anbindung.py`

Anbindung der Oberfläche an ``core.objekte.formen.freie_bilder_daten`` über ``framework.anbindung.freie_bilder_daten``: Ergebnisse als eigene Kopie der Oberfläche.

- `max_bildpunkte()`
- `schema()`
- `text_gerade(dreh, fx)` — „Text nicht drehen“: Form und Füllung gedreht, der Text bleibt aufrecht.
- `rechteck(anker, b, h, blatt_b, blatt_h, ml, mt, inhalt_b, inhalt_h, absatz_y, spalte_x, seite)` — Das Rechteck eines Objekts auf dem Blatt als ``(x, y, Breite, Höhe)``; ``anker``: (Bezug waagerecht, x, Ausrichtung, Bezug senkrecht, y, Ausrichtung).

## `writer/anbindung/fund`

### `writer/anbindung/fund/__init__.py`

Tür des Pakets ``writer.anbindung.fund``: öffentliche Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/fund/anbindung.py`

Funde der Schreibhilfe für die Oberfläche über ``framework.anbindung.fund``: Die Oberfläche arbeitet mit dem unveränderlichen Fund-Typ des

- `gelernt()` — Was die Schreibhilfe vom Benutzer gelernt hat (eigene Wörter, in Ruhe gelassene Funde).
- `fund(von, bis, alt, neu, grund, art, wort_ebene)` — Ein neuer Fund (zum Beispiel ein Vorschlag aus dem Wörterbuch).
- `finde_probleme(text, gelernt_daten, schalter)` — Alle Stellen des Textes, die auffällig sind.
- `verschieben(funde, pos, entfernt, hinzu)`
- `einsetzen(alt, von, bis, neue_relativ)`
- `markieren(funde, quelle, text_laenge)`
- `loesen(funde)`
- `abstimmen(funde, geprueft, in_ruhe, selbst, gegenprobe)`
- `uebernimm_schreibweise(original, verbesserung)`
- `wort_muster()` — Das Muster (regulärer Ausdruck), nach dem die Prüfung Wörter im Text findet.
- `wort_bekannt(wort)`
- `autokorrigiere(text, schalter)` — Die Autokorrektur auf den Text vor der Schreibmarke anwenden; ``schalter``: Name der Regelgruppe → an?
- `thema_aufnehmen(woerter)`

## `writer/anbindung/geometrie`

### `writer/anbindung/geometrie/__init__.py`

Tür des Pakets ``writer.anbindung.geometrie``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/geometrie/anbindung.py`

Anbindung der Oberfläche an ``core.layout.drucklayout.geometrie`` über ``framework.anbindung.geometrie``: Ergebnisse als eigene Kopie der Oberfläche.

- `blatt_abstand_px()`

## `writer/anbindung/grundformen`

### `writer/anbindung/grundformen/__init__.py`

Tür des Pakets ``writer.anbindung.grundformen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/grundformen/anbindung.py`

Anbindung der Oberfläche an ``core.geometrie.grundformen`` über ``framework.anbindung.grundformen``: Ergebnisse als eigene Kopie der Oberfläche.

- `formen()`

## `writer/anbindung/inkrement`

### `writer/anbindung/inkrement/__init__.py`

Tür des Pakets ``writer.anbindung.inkrement``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/inkrement/anbindung.py`

Anbindung der Oberfläche an ``core.korrektur.inkrement`` über ``framework.anbindung.inkrement``: Ergebnisse als eigene Kopie der Oberfläche.

- `lohnt(laenge, von, bis)`
- `pruefbereich(text, a, b, absaetze)` — Den geänderten Bereich auf ganze Absätze samt Sicherheitsbereich erweitern.
- `schmutz_abbilden(bereich, pos, entfernt, hinzu)` — Den bisher ungeprüften Bereich in die neuen Positionen umrechnen und um die neue Änderung erweitern.

## `writer/anbindung/ki_markdown`

### `writer/anbindung/ki_markdown/__init__.py`

Tür des Pakets ``writer.anbindung.ki_markdown``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/ki_markdown/anbindung.py`

Anbindung der Oberfläche an ``core.text.ki_markdown`` über ``framework.anbindung.ki_markdown``: Ergebnisse als eigene Kopie der Oberfläche.

- `hat_struktur(text)` — Wahr, wenn der Text Überschriften, Listen, Tabellen oder Hervorhebungen enthält. Sonst bleibt er einfacher Text (auch ohne Markdown-Deutung).
- `markdown_bloecke(text)` — Einfaches Markdown (Überschriften, Aufzählungen, Nummerierungen, Fett, Kursiv, Code) als Absatzliste:
- `normalisieren(text)` — Einheitliche Vorbereitung: einzelne Zeilenumbrüche werden harte Umbrüche (außer vor Listen, Tabellen, Überschriften, Codeblöcken);

## `writer/anbindung/kopffuss_menues`

### `writer/anbindung/kopffuss_menues/__init__.py`

Tür des Pakets ``writer.anbindung.kopffuss_menues``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/kopffuss_menues/anbindung.py`

Anbindung der Oberfläche an ``framework.befehle.kopffuss.menues``: Funktionen mit derselben Signatur, Werte als unveränderliche Kopie.

- `einstellungen()`
- `gruppe(bearbeitung_aktiv)`
- `linie()`
- `zone(zone_name)`

## `writer/anbindung/languagetool`

### `writer/anbindung/languagetool/__init__.py`

Tür des Pakets ``writer.anbindung.languagetool``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/languagetool/anbindung.py`

LanguageTool für die Oberfläche: reicht an die Anbindung des Frameworks weiter. Fehler des Dienstes kommen als ``Sprachpruefungsfehler`` an.

- **class `Sprachpruefungsfehler`**(Exception) — LanguageTool ist nicht erreichbar oder antwortet nicht — der Text ist für Anwender gedacht.
- `ordner()`
- `jar_finden()`
- `verfuegbar(port)`
- `pruefe(text, sprache, port)`

## `writer/anbindung/linie_daten`

### `writer/anbindung/linie_daten/__init__.py`

Tür des Pakets ``writer.anbindung.linie_daten``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/linie_daten/anbindung.py`

Anbindung der Oberfläche an ``core.objekte.formen.linie_daten`` über ``framework.anbindung.linie_daten``: Ergebnisse als eigene Kopie der Oberfläche.

- `alle_seiten()`
- `linienbreiten()`
- `objekt_striche()`

## `writer/anbindung/linien`

### `writer/anbindung/linien/__init__.py`

Tür des Pakets ``writer.anbindung.linien``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/linien/anbindung.py`

Anbindung der Oberfläche an ``core.layout.drucklayout.ausgabe.objekte.linien`` über ``framework.anbindung.linien``: Ergebnisse als eigene Kopie der Oberfläche.

- `stile()`

## `writer/anbindung/listen`

### `writer/anbindung/listen/__init__.py`

Tür des Pakets ``writer.anbindung.listen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/listen/anbindung.py`

Anbindung der Oberfläche an ``core.listen.aufzaehlungen.listen`` über ``framework.anbindung.listen``: Ergebnisse als eigene Kopie der Oberfläche.

- `nummerierungen()`
- `stile()`
- `liste(stil, praefix, suffix, start, zeichen, pos)` — ``pos``: eigene Position der Nummer (``ausr``, ``ausr_art``, ``tab``, ``einzug`` in mm) — dann zeichnet Lunivo die Nummer selbst.
- `marke(spec)` — Zeichenfolge für ``liste_zeichner`` (Vorschaubild) dieser Liste.
- `zeichen_filtern(w)` — Aus den Werten eines Schriftart-Fensters nur das, was für Nummern gilt und gesetzt ist.

## `writer/anbindung/listen_listen`

### `writer/anbindung/listen_listen/__init__.py`

Tür des Pakets ``writer.anbindung.listen_listen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/listen_listen/anbindung.py`

Anbindung der Oberfläche an ``core.listen.listen`` über ``framework.anbindung.listen_listen``: Ergebnisse als eigene Kopie der Oberfläche.

- `platzhalter()`
- `zeichen_der_aufzaehlung()`

## `writer/anbindung/mehrstufig`

### `writer/anbindung/mehrstufig/__init__.py`

Tür des Pakets ``writer.anbindung.mehrstufig``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/mehrstufig/anbindung.py`

Anbindung der Oberfläche an ``core.listen.mehrstufig.mehrstufig`` über ``framework.anbindung.mehrstufig``: Ergebnisse als eigene Kopie der Oberfläche.

- `ebenen()`
- `glyphen()`
- `platzhalter()`
- `vorlagen()`
- `aufzaehlung(zeichen)` — Aufzählung mit einem Zeichen (◆ ✤ ➤ ✓ ✧ …), das Lunivo selbst zeichnet; Ebenen wie bei einer Gliederung eingerückt.
- `ebene_aus(x)` — Eine Ebene aus einem Wörterbuch (JSON, Dialog) mit allen bekannten Feldern neu aufbauen.
- `ist_aufzaehlung(defn)` — Gliederung ohne einen einzigen Platzhalter für Nummern: eine Aufzählung mit eigenem Zeichen.
- `liste_als_text(spec)` — Eine Liste (einfach oder mehrstufig) als Text für eine Formatvorlage; ein leerer Text heißt: keine Liste.
- `liste_aus_text(text)` — Die Liste (einfach oder mehrstufig) aus dem Text einer Formatvorlage.
- `nummer_der_ebene(defn, zaehler, ebene_nr)` — Die Nummer als Text für einen Absatz der Ebene ``ebene_nr`` (1…9) bei diesen Zählerständen.
- `zaehlen(zaehler, defn, ebene_nr)` — Zählerstand nach einem Absatz der Ebene ``ebene_nr``: diese Ebene weiter, tiefere neu (``zaehler`` wird fortgeschrieben).

## `writer/anbindung/objekte`

### `writer/anbindung/objekte/__init__.py`

Tür des Pakets ``writer.anbindung.objekte``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/objekte/anbindung.py`

Anbindung der Oberfläche an ``core.layout.drucklayout.ausgabe.objekte.objekte`` über ``framework.anbindung.objekte``: Ergebnisse als eigene Kopie der Oberfläche.

- `dunkler(farbe, faktor)` — Abdunkeln wie ``QColor.darker``: der Hellwert (V) wird mit 100 / ``faktor`` multipliziert.
- `heller(farbe, faktor)` — Aufhellen wie ``QColor.lighter``: der Hellwert (V) wird mit ``faktor`` / 100 multipliziert; was über 255 hinausgeht, nimmt die Sättigung weg.

## `writer/anbindung/orte`

### `writer/anbindung/orte/__init__.py`

Tür des Pakets ``writer.anbindung.orte``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/orte/anbindung.py`

Anbindung der Oberfläche an ``framework.befehle.datei.orte``: Funktionen mit derselben Signatur, Werte als unveränderliche Kopie.

- `data_dir()` — Programmdaten des Benutzers; wird bei Bedarf angelegt.

## `writer/anbindung/pruefung`

### `writer/anbindung/pruefung/__init__.py`

Tür des Pakets ``writer.anbindung.pruefung``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/pruefung/anbindung.py`

Anbindung der Oberfläche an ``core.korrektur.rechtschreibung.pruefung`` über ``framework.anbindung.pruefung``: Ergebnisse als eigene Kopie der Oberfläche.

- `pruefer_namen()`

## `writer/anbindung/schriften`

### `writer/anbindung/schriften/__init__.py`

Tür des Pakets ``writer.anbindung.schriften``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/schriften/anbindung.py`

Schriften für die Oberfläche: die Schriftfamilien der Schriftdatenbank des Kerns, über ``framework.anbindung.schriften``.

- `familien()` — Die Namen aller Schriftfamilien, die der Kern setzen kann.
- `hat_familie(familie)`

## `writer/anbindung/seite`

### `writer/anbindung/seite/__init__.py`

Tür des Pakets ``writer.anbindung.seite``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/seite/anbindung.py`

Anbindung der Oberfläche an ``core.dokument.abschnitte.seite`` über ``framework.anbindung.seite``: Ergebnisse als eigene Kopie der Oberfläche.

- `paper_mm()`
- `standardmasse()` — Blattgröße und Ränder (mm) der Seiteneinrichtung eines neuen Dokuments.
- `papier_name(width_mm, height_mm)` — Der Name des Papierformats mit diesen Maßen (hoch oder quer) oder „Benutzerdefiniert“.
- `inhalt_px(width_mm, height_mm, margin_top_mm, margin_bottom_mm, margin_left_mm, margin_right_mm)` — (Breite, Höhe) der Textfläche einer Seite in Bildpunkten.

## `writer/anbindung/seitenrahmen`

### `writer/anbindung/seitenrahmen/__init__.py`

Tür des Pakets ``writer.anbindung.seitenrahmen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/seitenrahmen/anbindung.py`

Anbindung der Oberfläche an ``core.layout.drucklayout.ausgabe.seite.seitenrahmen`` über ``framework.anbindung.seitenrahmen``: Ergebnisse als eigene Kopie der Oberfläche.

- `abstaende_pt(b)` — (oben, unten, links, rechts) in pt.

## `writer/anbindung/seitenzahl`

### `writer/anbindung/seitenzahl/__init__.py`

Tür des Pakets ``writer.anbindung.seitenzahl``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/seitenzahl/anbindung.py`

Anbindung der Oberfläche an ``core.dokument.kopf_fusszeilen.seitenzahl`` über ``framework.anbindung.seitenzahl``: Ergebnisse als eigene Kopie der Oberfläche.

- `muster()`
- `positionen()`
- `trenner()`
- `vorgaben()`

## `writer/anbindung/sendungsformate`

### `writer/anbindung/sendungsformate/__init__.py`

Tür des Pakets ``writer.anbindung.sendungsformate``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/sendungsformate/anbindung.py`

Anbindung der Oberfläche an ``framework.serienbriefe.formate``: Funktionen mit derselben Signatur, Werte als unveränderliche Kopie.

- `etiketten_boegen()`
- `umschlag_formate()`

## `writer/anbindung/serienquelle`

### `writer/anbindung/serienquelle/__init__.py`

Tür des Pakets ``writer.anbindung.serienquelle``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/serienquelle/anbindung.py`

Anbindung der Oberfläche an ``framework.serienbriefe.datenquellen.serienquelle``: Funktionen mit derselben Signatur, Werte als unveränderliche Kopie.

- `quelle_lesen(pfad)` — Empfängerliste aus einer Textdatei (CSV mit ; oder , oder Tabulator; erste Zeile = Spaltennamen). → (Spalten, Sätze) oder None.
- `tabelle_lesen(roh)`
- `zugeordnet(satz, zuordnung)` — Satz mit den Namen der Felder im Text: ``zuordnung`` {Feld im Text: Spalte der Quelle}; ohne Eintrag gilt der gleiche Name.

## `writer/anbindung/statistik`

### `writer/anbindung/statistik/__init__.py`

Tür des Pakets ``writer.anbindung.statistik``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/statistik/anbindung.py`

Anbindung der Oberfläche an ``core.text.statistik`` über ``framework.anbindung.statistik``: Ergebnisse als eigene Kopie der Oberfläche.

- `zaehlen(texte, seiten)` — ``texte``: ein Eintrag je Absatz (auch Noten und Textfelder, wenn sie mitzählen sollen).

## `writer/anbindung/suche`

### `writer/anbindung/suche/__init__.py`

Tür des Pakets ``writer.anbindung.suche``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/suche/anbindung.py`

Anbindung der Oberfläche an ``core.suche.textsuche.suche`` über ``framework.anbindung.suche``: Ergebnisse als eigene Kopie der Oberfläche.

- `spezial()`
- `spezial_ersetzen()`

## `writer/anbindung/tabelle_text`

### `writer/anbindung/tabelle_text/__init__.py`

Tür des Pakets ``writer.anbindung.tabelle_text``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/tabelle_text/anbindung.py`

Anbindung der Oberfläche an ``core.tabellen.modell.tabelle_text`` über ``framework.anbindung.tabelle_text``: Ergebnisse als eigene Kopie der Oberfläche.

- `trenner()`
- `zellen(texte, trenner)` — Absätze in Zeilen und Zellen teilen. Bei „Absatzmarken“ wird jeder Absatz eine Zeile mit einer Zelle.

## `writer/anbindung/tabelleneigenschaften`

### `writer/anbindung/tabelleneigenschaften/__init__.py`

Tür des Pakets ``writer.anbindung.tabelleneigenschaften``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/tabelleneigenschaften/anbindung.py`

Anbindung der Oberfläche an ``core.tabellen.modell.tabelleneigenschaften`` über ``framework.anbindung.tabelleneigenschaften``: Ergebnisse als eigene Kopie der Oberfläche.

- `vorgabe()`

## `writer/anbindung/tabellenstil`

### `writer/anbindung/tabellenstil/__init__.py`

Tür des Pakets ``writer.anbindung.tabellenstil``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/tabellenstil/anbindung.py`

Anbindung der Oberfläche an ``core.tabellen.formatierung.tabellenstil`` über ``framework.anbindung.tabellenstil``: Ergebnisse als eigene Kopie der Oberfläche.

- `vorlagen()`
- `zeilengrund(r, kopf, kopf_fill, streifen_fill)` — Hintergrundfarbe der Zeile ``r``: Kopfzeile, jede zweite Zeile darunter als Streifen, sonst keine (leer).

## `writer/anbindung/tabfuell`

### `writer/anbindung/tabfuell/__init__.py`

Tür des Pakets ``writer.anbindung.tabfuell``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/tabfuell/anbindung.py`

Anbindung der Oberfläche an ``core.formatierung.absatz.tabfuell`` über ``framework.anbindung.tabfuell``: Ergebnisse als eigene Kopie der Oberfläche.

- `fuell()`

## `writer/anbindung/texteffekte`

### `writer/anbindung/texteffekte/__init__.py`

Tür des Pakets ``writer.anbindung.texteffekte``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/texteffekte/anbindung.py`

Anbindung der Oberfläche an ``core.layout.drucklayout.ausgabe.text.texteffekte`` über ``framework.anbindung.texteffekte``: Ergebnisse als eigene Kopie der Oberfläche.

- `pfad_verformen(ops, fx)` — Die Glyphenpfade nach ``warp`` (Transformieren) und ``text_3d`` (3D-Drehung um X, Y, Z mit Perspektive); ohne beides unverändert.

## `writer/anbindung/textfx_daten`

### `writer/anbindung/textfx_daten/__init__.py`

Tür des Pakets ``writer.anbindung.textfx_daten``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/textfx_daten/anbindung.py`

Anbindung der Oberfläche an ``core.objekte.wordart.textfx_daten`` über ``framework.anbindung.textfx_daten``: Ergebnisse als eigene Kopie der Oberfläche.

- `warp_formen()`
- `bahnen()` — Bahnen der Mehrfachlinien: (Abstand von der Mitte, Dicke) in Linienbreiten.
- `tiefe_faktor(mat, licht, t)` — Helligkeitsfaktor einer Tiefenschicht ``t`` (0..1) nach Material und Beleuchtung.

## `writer/anbindung/ueberpruefen_anzeige`

### `writer/anbindung/ueberpruefen_anzeige/__init__.py`

Tür des Pakets ``writer.anbindung.ueberpruefen_anzeige``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/ueberpruefen_anzeige/anbindung.py`

Anbindung der Oberfläche an ``framework.befehle.ueberpruefen.anzeige``: Funktionen mit derselben Signatur, Werte als unveränderliche Kopie.

- `anzeigen()`

## `writer/anbindung/ueberpruefen_einstellungen`

### `writer/anbindung/ueberpruefen_einstellungen/__init__.py`

Tür des Pakets ``writer.anbindung.ueberpruefen_einstellungen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/ueberpruefen_einstellungen/anbindung.py`

Anbindung der Oberfläche an ``framework.befehle.ueberpruefen.einstellungen``: Funktionen mit derselben Signatur, Werte als unveränderliche Kopie.

- `ballon_werte()`
- `ballons(e)`
- `ballons_setzen(e, wert)`

## `writer/anbindung/version`

### `writer/anbindung/version/__init__.py`

Tür des Pakets ``writer.anbindung.version``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/version/anbindung.py`

Anbindung der Oberfläche an ``framework.schnittstellen.version``: Funktionen mit derselben Signatur, Werte als unveränderliche Kopie.

- `version()`

## `writer/anbindung/verweise_konstanten`

### `writer/anbindung/verweise_konstanten/__init__.py`

Tür des Pakets ``writer.anbindung.verweise_konstanten``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/verweise_konstanten/anbindung.py`

Anbindung der Oberfläche an ``framework.befehle.verweise.konstanten``: Funktionen mit derselben Signatur, Werte als unveränderliche Kopie.

- `beschriftungs_bezeichnungen()`
- `fuellzeichen()`
- `inhaltsverzeichnis_fuell()`
- `inhaltsverzeichnis_vorgabe()`
- `nummerierungsformate()`
- `quellentypen()`
- `verweistypen()`
- `zitierweisen_namen()`
- `verweisen_auf(art)` — Die Möglichkeiten „Verweisen auf“ zu einem Verweistyp als (Schlüssel, Text).

## `writer/anbindung/verzeichnis`

### `writer/anbindung/verzeichnis/__init__.py`

Tür des Pakets ``writer.anbindung.verzeichnis``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/verzeichnis/anbindung.py`

Anbindung der Oberfläche an ``core.verzeichnisse.inhaltsverzeichnis.verzeichnis`` über ``framework.anbindung.verzeichnis``: Ergebnisse als eigene Kopie der Oberfläche.

- `toc_vorgabe()`

## `writer/anbindung/vorhersage`

### `writer/anbindung/vorhersage/__init__.py`

Tür des Pakets ``writer.anbindung.vorhersage``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/vorhersage/anbindung.py`

Anbindung der Oberfläche an ``core.korrektur.woerterbuecher.vorhersage`` über ``framework.anbindung.vorhersage``: Ergebnisse als eigene Kopie der Oberfläche.

- `empfaenger()`
- `faengt_an_mit(anfang, hoechstens, gelernt, thema)`
- `thema_woerter(name)`

## `writer/anbindung/vorlagen`

### `writer/anbindung/vorlagen/__init__.py`

Tür des Pakets ``writer.anbindung.vorlagen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/vorlagen/anbindung.py`

Anbindung der Oberfläche an ``core.dokument.vorlagen`` über ``framework.anbindung.vorlagen``: Ergebnisse als eigene Kopie der Oberfläche.

- `muster()`
- `rubriken(ordner)` — Der Vorlagenordner nach Rubriken: jeder Unterordner ist eine Rubrik (Name → Dateien); lose Dateien liegen im Ordner selbst.

## `writer/anbindung/vorlagenordner`

### `writer/anbindung/vorlagenordner/__init__.py`

Tür des Pakets ``writer.anbindung.vorlagenordner``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/vorlagenordner/anbindung.py`

Anbindung der Oberfläche an ``framework.befehle.ansicht.vorlagen``: Funktionen mit derselben Signatur, Werte als unveränderliche Kopie.

- `vorlagen_ordner(e)`
- `vorlagen_ordner_pfad(e)` — Der Vorlagenordner laut Einstellungen (ohne ihn anzulegen).

## `writer/anbindung/vorlesen`

### `writer/anbindung/vorlesen/__init__.py`

Tür des Pakets ``writer.anbindung.vorlesen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/vorlesen/anbindung.py`

Vorlesen für die Oberfläche: reicht an den Vorlesedienst des Frameworks weiter. Fehler des Dienstes kommen als ``Vorlesefehler`` an.

- **class `Vorlesefehler`**(Exception) — Das Vorlesen ist nicht möglich — der Text ist für Anwender gedacht.
- `einstellung_stimme()` — Schlüssel der Einstellung „Stimme“.
- `einstellung_tempo()` — Schlüssel der Einstellung „Tempo“.
- `tempo_grenzen()` — (kleinstes, größtes Tempo, Schritt) in Prozent: 0 = normal.
- `piper_programm()`
- `piper_stimmen()`
- `piper_da()`
- `verfuegbar()`
- `stimmen()`
- `beenden()`
- `vorlesetext(kennung, von, bis)` — Der Text des Dokuments ``kennung`` von ``von`` bis ``bis`` (Stellen im Rohtext) zum Vorlesen.
- `lies_vor(text, stimme, tempo)`

## `writer/anbindung/wiederherstellung`

### `writer/anbindung/wiederherstellung/__init__.py`

Tür des Pakets ``writer.anbindung.wiederherstellung``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/wiederherstellung/anbindung.py`

Anbindung der Oberfläche an ``framework.dokumentverwaltung.dokumentpflege.wiederherstellung``: Funktionen mit derselben Signatur, Werte als unveränderliche Kopie.

- `new_token()`
- `recovery_dir()`

## `writer/anbindung/wordartobjekt`

### `writer/anbindung/wordartobjekt/__init__.py`

Tür des Pakets ``writer.anbindung.wordartobjekt``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/wordartobjekt/anbindung.py`

Anbindung der Oberfläche an ``core.layout.drucklayout.ausgabe.text.wordartobjekt`` über ``framework.anbindung.wordartobjekt``: Ergebnisse als eigene Kopie der Oberfläche.

- `zeichen_schluessel()`
- `anzeige_laeufe(d)` — Die Läufe, die das Objekt zeigt: ``[{"t": Text, <Zeichenschlüssel>…}]`` (Schlüssel, die fehlen, gelten für das ganze Objekt).
- `laeufe_text(laeufe)`
- `zeilen_laeufe(laeufe)` — Läufe in Zeilen (Absätze) teilen.

## `writer/anbindung/zahlformat`

### `writer/anbindung/zahlformat/__init__.py`

Tür des Pakets ``writer.anbindung.zahlformat``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/zahlformat/anbindung.py`

Anbindung der Oberfläche an ``core.text.zahlformat`` über ``framework.anbindung.zahlformat``: Ergebnisse als eigene Kopie der Oberfläche.

- `typen()`
- `zahl_text(n, typ)` — Die Zahl im gewählten Typ; liegt sie außerhalb der Grenzen, ``ValueError``.

## `writer/anbindung/zeichenzusatz`

### `writer/anbindung/zeichenzusatz/__init__.py`

Tür des Pakets ``writer.anbindung.zeichenzusatz``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/zeichenzusatz/anbindung.py`

Anbindung der Oberfläche an ``core.formatierung.schrift.zeichenzusatz`` über ``framework.anbindung.zeichenzusatz``: Ergebnisse als eigene Kopie der Oberfläche.

- `ausrichtungen()`
- `formen()`
- `vorlagen()`
- `ruby_text(ruby, ausrichtung, abstand, groesse)`
- `umschlossen_text(form, vorlage)`

## `writer/anbindung/zeichnen`

### `writer/anbindung/zeichnen/__init__.py`

Tür des Pakets ``writer.anbindung.zeichnen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/zeichnen/anbindung.py`

Anbindung der Oberfläche an ``framework.zeichnen``: Zeichnungen des Kerns als fertiges Rasterbild (Fläche und Rechtecke als einfache Tupel).

- `blase(flaeche, autor, datum, farbe, text, r, schrift, farben)` — Eine Sprechblase wie eine Karte.
- `blasen_verbindung(flaeche, farbe, x_text, y_text, r, rechts)` — Linie vom Text zur Blase.
- `linie(flaeche, farbe, breite_pt, art, x1, y1, x2, y2, massstab)` — Eine einzelne Linie in ihrer Art.
- `rahmen(flaeche, farbe, breite_pt, art, seiten, r, massstab, innen_y)` — Die gemeinten Seiten eines Rechtecks in der Linienart.
- `unterstrich(flaeche, strecken, art, grundlinie, groesse, farbe)` — Unterstreichung in ihrer Art über die Strecken.
- `doppelt_durch(flaeche, r, grundlinie, groesse, farbe)` — Doppelt durchgestrichen.
- `betonung(flaeche, glyphen, art, grundlinie, groesse, farbe)` — Betonungszeichen über den Glyphen.
- `umschlossen(flaeche, kasten, wie, farbe, groesse)` — Umschlossenes Zeichen (Kreis, Quadrat …).
- `ruby(flaeche, x0, x1, grundlinie, groesse, ruby_, farbe)` — Ruby-Text über dem Grundtext.
- `wasserzeichen(flaeche, w, r)` — Das Wasserzeichen in ``r``.
- `deckblatt(flaeche, name, r, mit_text)` — Ein Deckblatt (mit oder ohne Beispieltext).
- `deckblatt_grafik(flaeche, name, r)` — Nur die Grafik eines Deckblatts.
- `platzhalter(flaeche, r)` — Platzhalter für ein fehlendes Bild.
- `svg(flaeche, daten, r)` — Ein SVG-Bild in ``r``; → (Bild, gelungen).
- `wordart_masse(text, schrift, pt)` — Breite und Höhe einer WordArt-Vorschau.
- `wordart(flaeche, text, nr, schrift, pt)` — WordArt nach einem der Stile der Galerie.
- `diagramm(flaeche, r, d, mit_geo)` — Das Diagramm ``d`` in ``r``; → (Bild, Rechtecke der Teile als ``(x, y, Breite, Höhe)``, bei mehreren Balken als Liste).
- `seitenrahmen_rechteck(b, raender_mm, seite)` — Das Rechteck des Seitenrahmens ``b`` auf einer Seite mit dem Rechteck ``seite``; ``raender_mm``: Seitenränder (links, oben, rechts, unten).
- `seitenrahmen(flaeche, b, raender_mm, seite)` — Den Seitenrahmen ``b`` auf eine Seite zeichnen (Linie in ihrer Art oder Kunstrahmen).
- `bild(flaeche, r, daten, ellipse, rand, dreh, fuell, fuellbild, fx)` — Ein Bild in ``r`` mit Füllung, Kontur, Drehung und Effekten.
- `text_mit_effekt(flaeche, text, mitte, schrift, farbe, fx, kontur)` — Text mit Effekt, um ``mitte`` zentriert; ``schrift``: (Familie, Größe in pt, Gewicht, kursiv); ``kontur``: (Farbe, Breite in Bildpunkten).
- `form(flaeche, ops, offen, ist_linie, vertikal, kasten, fuell, fuell_art, linie, strich, text)` — Eine Form aus ihrem Umriss ``ops`` im Rechteck ``kasten``: Füllung, Kontur und Text; ``vertikal``: Textfeld mit senkrecht laufendem Text.
- `formel(teile, pt, farbe)` — Die Formel aus ihren Stücken ``(Text, "normal" \| "hoch" \| "tief")`` als Bild.
- `wordart_stil(text, stil, schrift, pt, farbe, regenbogen)` — WordArt in einem der älteren Stile (Verlauf, Schatten, Umriss, Regenbogen, Welle); ``regenbogen``: die Farben des Regenbogenverlaufs.
- `datei_symbol(name, symbol, breite, farbe)` — Dateisymbol (``symbol``: Breite, Höhe, Bildpunkte als RGBA) mit dem Namen darunter.
- `smartart_beginnen(knoten, formate, format_alle)` — Ein neues SmartArt wird gezeichnet: Knoten, das Format je Knoten und das Format aller Knoten.
- `smartart_schrift(pt)` — Die Schrift des nächsten Textes: die Grundschrift des Dokuments in der Größe ``pt``.
- `smartart_schrift_uebernehmen(t)` — Die Schrift bekommt die Angaben des Textformats ``t`` (Name, Größe, fett, kursiv) über der aktuellen Schrift.
- `smartart_format_von(nr)` — Das Format des Knotens Nummer ``nr``: das des Knotens über dem von allen Knoten.
- `smartart_gruppen(pts)` — Oberste Ebene als Überschrift, alles Eingerückte darunter als Unterpunkte: [(Nr. der Überschrift, Text, [(Nr., Unterpunkt)])].
- `smartart_baum(pts)` — Die Wurzeln des Knotenbaums; jeder Knoten {i (Nr.), t (Text), e (Ebene), k (Kinder), a (Assistent)}.
- `smartart_text(flaeche, text, r, farbe, ausrichtung, umbruch)` — Den Text eines Kastens in der aktuellen Schrift setzen und zeichnen (senkrecht mittig).
- `textfeld_setzen(d, laeufe, b, h, standard_farbe, farbe_ueber)` — Den Text eines Textfelds in ein Feld ``b`` × ``h`` setzen; → Nummer des Satzes (mit ``textfeld_freigeben`` beenden).
- `textfeld_freigeben(nummer)`
- `textfeld_zeilen(nummer)` — Die Rechtecke ``(x, y, Breite, Höhe)`` der Textzeilen, die auf dem Feld stehen.
- `textfeld_hoehe(nummer)` — Obere Kante des Innenraums bis zur Unterkante der letzten Zeile auf dem Feld.
- `textfeld_farbe(nummer)`
- `textfeld_blatt(nummer)` — Breite und Höhe des gesetzten Feldes in Bildpunkten (96 dpi).
- `textfeld_bild(nummer, faktor)` — Der gesetzte Text des Feldes (durchsichtiger Grund) in der Auflösung ``faktor``.
- `textfeld_passt(d, laeufe, b, h, standard_farbe)` — Wie viele Zeichen der Läufe im Feld ``b`` × ``h`` stehen — für verknüpfte Textfelder.
- `wordart_objekt(d)` — Das WordArt-Objekt ``d`` als Bild in doppelter Auflösung; dazu (oben, Höhe) jeder Zeile in Bildpunkten des Bildes.
- `absaetze(flaeche, r, texte, mittig)` — Absätze (Absatzformat, Zeichenformat, Text) in das Rechteck ``r`` setzen und zeichnen: die Vorschau der Formatierungsfenster.

## `writer/anbindung/zusatz`

### `writer/anbindung/zusatz/__init__.py`

Tür des Pakets ``writer.anbindung.zusatz``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/anbindung/zusatz/anbindung.py`

Anbindung der Oberfläche an ``core.dokument.zusatz`` über ``framework.anbindung.zusatz``: Ergebnisse als eigene Kopie der Oberfläche.

- `ki_autor()`
- `kommentar_farbe(geloest)`
- `roemisch(n)`

## `writer/formatierungswerkzeuge`

### `writer/formatierungswerkzeuge/__init__.py`

Steuerung der Formatierungswerkzeuge (Absatz, Formatvorlagen, Schrift).


## `writer/formatierungswerkzeuge/schrift`

### `writer/formatierungswerkzeuge/schrift/__init__.py`

Steuerung der Schriftwerkzeuge (Silbenfarben).


### `writer/formatierungswerkzeuge/schrift/silbenfarben.py`

Silbenfarben: die Steuerung der Oberfläche. Reicht Abfragen und Befehle an das Framework weiter; die Oberfläche kennt weder Kern noch Speicher.

- `katalog()`
- `einstellung_lesen(e)`
- `einstellung_speichern(e, k)`
- `neue_einstellung(**felder)`
- `farben(k)`
- `silben(wort, sprache)`
- `fuer_den_druck(k)`

## `writer/funktionen/ansicht`

### `writer/funktionen/ansicht/__init__.py`

Tür des Pakets ``writer.funktionen.ansicht``: öffentliche Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/funktionen/ansicht/ausgabe.py`

Ausgabe eines Dokuments für Druck, Druckvorschau und Bildexport: Das Framework setzt das Dokument und hält die Ausgabe unter einer Nummer;

- `ausgabe_oeffnen(kennung, nur_formular, versteckt, blasen)` — Das Dokument ``kennung`` für die Ausgabe setzen; → Nummer der Ausgabe (``blasen``: ``BlasenEinstellung`` vom Framework oder ``None``).
- `ausgabe_aus_geruest(zeilen, benutzer, heute)` — Die Ausgabe eines neuen Dokuments mit dem Gerüst einer Dokumentvorlage; → Nummer der Ausgabe.
- `ausgabe_aus_datei(pfad)` — Die Ausgabe einer Datei (für das Vorschaubild einer Vorlage); → Nummer der Ausgabe.
- `ausgabe_schliessen(nummer)`
- `ausgabe_anzahl(nummer)`
- `ausgabe_seite_mm(nummer, index)` — Breite und Höhe der Seite ``index`` (ab 0) in Millimetern.
- `ausgabe_blasen(nummer, index)` — [(Blase, y der Textstelle auf dem Blatt)] der Sprechblasen neben der Seite ``index``.
- `ausgabe_seitenbild(nummer, index, faktor, wasserzeichen, wasserzeichen_farbe)` — Die Seite ``index`` in der Auflösung ``faktor`` als ``(Breite, Höhe, RGBA)``; ``wasserzeichen``: Text schräg und blass über der Seite.
- `ausgabe_als_pdf(nummer, ziel, seiten)` — Die Seiten ``seiten`` (ab 1) als Vektor-PDF nach ``ziel`` schreiben; → Zahl der geschriebenen Seiten.

### `writer/funktionen/ansicht/layout.py`

Das gesetzte Dokument für die Oberfläche: Das Framework rechnet und hält das Layout; hier entstehen daraus die Werte der Oberfläche

- **class `Platz`**(NamedTuple) — Ein Stück Seite: Absatzzeile, Tabellenzelle, Rahmen, freies Objekt, Note oder der Trennstrich über den Noten.
- **class `Seite`**(NamedTuple)
- **class `_Seiten`** — Die Seiten des Layouts; jede wird beim ersten Zugriff vom Framework geholt.
  - `__init__(kennung)`
  - `__len__()`
  - `__getitem__(i)`
  - `__iter__()`
- **class `Layoutsicht`** — Ein Stand des Layouts eines Dokuments: Seiten, Plätze, Objekte und Stellen als Werte der Oberfläche.
  - `__init__(kennung)`
  - `blattmasse()` — Je Seite (Breite und Höhe in Bildpunkten im Weblayout, sonst 0; Blattbreite und -höhe in mm oder ``None``; y der Blattoberkante im Blattraum).
  - `objekte()` — Id eines freien Objekts → (Seitenindex, Rechteck).
  - `reihenfolge()` — Ids der gesetzten Absätze in Lesereihenfolge.
  - `cursor(absatz_id, index)` — (Seite, Punkt) der oberen linken Ecke der Zeile, in der die Schreibmarke vor dem Zeichen ``index`` steht.
  - `treffer(seite, punkt)` — Die Textstelle für einen Punkt auf der Seite (die nächste Textzeile); ``None``, wenn die Seite keinen Text hat.
  - `objekt_bei(seite, punkt)` — Id des obersten freien Objekts an dem Punkt der Seite, sonst ``None``.
  - `seite_von(absatz_id)` — Der Index der Seite, auf der der Absatz beginnt.
- `berechnen(kennung)` — Das Layout zum jetzigen Stand des Dokuments (nur nach ``verwerfen`` neu gerechnet).
- `verwerfen(kennung)` — Das Dokument oder eine Option hat sich geändert: beim nächsten Zugriff wird neu gesetzt.
- `option_setzen(kennung, name, wert)` — Eine Option des Layouts der Ansicht; → ob sie sich geändert hat.
- `cursor_rechteck(kennung, stelle)` — (Seitenindex, Rechteck der Schreibmarke) an der Stelle oder ``None``, wenn der Absatz nicht gesetzt ist.
- `bewegen(kennung, stelle, art, x)` — Die Stelle nach der Bewegung ``art`` und der gemerkte x-Wert (Spalte bei „hoch“/„runter“).
- `wort_bei(kennung, stelle)` — Anfang und Ende des Wortes an der Stelle (für den Doppelklick).
- `silben_setzen(kennung, einstellung)` — Lesehilfe „Silbenfarben“ für das Layout der Ansicht (``einstellung``: ``SilbenEinstellung`` vom Framework); → ob sich die Option geändert hat.

### `writer/funktionen/ansicht/seitenbilder.py`

Die Bilder der Ansicht für die Oberfläche: Blatt, durchsichtige Ebene und Schreibmarke als fertige Bildpunkte ``(Breite, Höhe, RGBA)``.

- `seitenbild(kennung, index, faktor, papier)` — Das Blatt ``index`` in der Auflösung ``faktor`` (Zoom mal Bildschirmfaktor) auf der Papierfarbe ``papier``.
- `ueberlagerung_setzen(kennung, formatzeichen, auswahlfarbe, gitter, textgrenzen, lesefokus, zeilenfokus, papier, markup, autor_farben, wellen, treffer)` — Vor dem Zeichnen: was über dem Text liegt; → (Seite, Rechteck) der Schreibmarke oder ``None``.
- `ueberlagerung_stand(kennung, index, faktor)` — (Nummer, leer?) der durchsichtigen Ebene des Blattes: Die Nummer bleibt gleich, solange sich das Bild nicht ändert.
- `ueberlagerungsbild(kennung, index, faktor)` — Die durchsichtige Ebene des Blattes ``index`` in Geräte-Pixeln.
- `cursorbild(kennung, faktor, farbe)` — Die Schreibmarke als kleines Bild: (x, y, Bild) mit der Lage in Geräte-Pixeln des Blattes.

### `writer/funktionen/ansicht/sprechblasen.py`

Sprechblasen: die Steuerung der Oberfläche. Reicht Abfragen an das Framework weiter; die Oberfläche kennt den Kern nicht.

- `katalog()`
- `konfig_lesen(e)`
- `breite_mm(konfig)`
- `aktiv(konfig)`
- `blasen_px(schluessel)`
- `karten_pt(schluessel)`
- `blasen_schrift(px)`
- `sammeln(kennung, verwenden)`
- `messen(blase, breite, schrift)`
- `stapeln(anker_y, hoehen, unten, abstand)`
- `ortszeit(iso)`

### `writer/funktionen/ansicht/statusleiste.py`

Beschreibung der Bedienelemente rechts in der Statusleiste: die Dokumentansichten (Drucklayout, Gliederung, Lesemodus, Weblayout) und die Zeilen der

- **class `Ansichtsart`** — Eine Dokumentansicht der Statusleiste: Kennung für den Befehl, Name, Symbolname und Hinweistext.
- **class `Zoomwahl`** — Eine Zeile der Zoom-Klappe: ``art`` ist ``wert`` (fester Prozentwert), ``breite`` (Seitenbreite), ``text`` (Textbreite) oder ``seite`` (ganze Seite).

### `writer/funktionen/ansicht/vorschau.py`

Vorschau im Dokumentfenster: abgeleitete Fassungen eines Dokuments als Nebendokument des Frameworks; die Oberfläche kennt nur die Kennung.

- `vorschau_kopie(kennung)` — Eine unabhängige Kopie des Dokuments als Nebendokument; → dessen Kennung.
- `vorschau_brief(kennung, satz)` — Der Serienbrief des Dokuments für einen Datensatz (oder die Sätze eines Blattes) als Nebendokument; → dessen Kennung.
- `vorschau_schliessen(kennung)` — Das Nebendokument einer Vorschau wieder freigeben.

## `writer/funktionen/bearbeiten`

### `writer/funktionen/bearbeiten/__init__.py`

Tür des Pakets ``writer.funktionen.bearbeiten``. Aufrufer außerhalb des Pakets importieren nur von hier.


### `writer/funktionen/bearbeiten/abbilder.py`

Abbilder des Dokuments für die Oberfläche: Absatz, Tabelle, Objekt, Liste und Abfragen über das ganze Dokument als eigene Kopien

- `_eigen(wert)` — Das Abbild mit eigenen, veränderbaren Kopien seiner Wörterbücher und Listen.
- `dok_absatz(kennung, absatz_id)`
- `dok_absatz_an_marke(kennung)`
- `dok_absatzlaengen(kennung)` — (Id, Länge) aller Absätze in Dokumentreihenfolge.
- `dok_letzter_absatz(kennung)` — Die Id des letzten Absatzes des Dokuments.
- `dok_verwendete_vorlagen(kennung)` — Die Namen der Formatvorlagen, die Absätze des Dokuments tragen.
- `dok_sortierbare_absaetze(kennung)`
- `dok_dokumenttext(kennung)` — Der Text des Dokuments, Absätze durch Zeilenwechsel getrennt.
- `dok_standardformat(kennung)` — Das Grundformat des Dokuments (Schrift, Größe …).
- `dok_vorlage_vorhanden(kennung, name)`
- `dok_bereiche_mit(kennung, schluessel)` — Zusammenhängende Bereiche (je Absatz), deren Zeichenformat ``schluessel`` trägt; ein Bereich endet, wo sich dessen Wert ändert.
- `dok_aenderungsbereiche(kennung)` — Bereiche nachverfolgter Änderungen; ein Bereich endet, wo Art, Bearbeiter oder Zeit wechseln.
- `dok_notenbereiche(kennung)` — Die Stellen der Notenzeichen im Text.
- `dok_tabelle(kennung, tabellen_id)`
- `dok_tabelle_von(kennung, absatz_id)` — (Tabelle, Zeile, Spalte) der innersten Zelle, in der der Absatz steht – ``None`` im Fließtext.
- `dok_zellen_im_bereich(kennung)` — (Tabellen-Id, Zellen) der Zellen, die die Auswahl in einer Tabelle überstreicht – ``None`` außerhalb.
- `dok_objekt(kennung, objekt_id)` — Das frei positionierte Objekt mit der Id oder ``None``.
- `dok_objekte(kennung)` — Alle frei positionierten Objekte des Dokuments.
- `dok_inline(kennung, objekt_id)` — Das Objekt im Text mit der Id oder ``None``.
- `dok_objekt_position(kennung, objekt_id)` — Die Textstelle vor einem Objekt im Text; bei einem freien Objekt der Anfang seines Ankerabsatzes.
- `dok_ressource(kennung, name)` — Die Bilddaten einer Ressource des Dokuments.
- `dok_liste(kennung, liste_id)`
- `dok_noten(kennung)` — Art der Note → (Id → Text).
- `dok_kommentare(kennung)` — Id des Kommentars → Bearbeiter, Initialen, Zeit, Text und ob er erledigt ist.
- `dok_quellen(kennung)`
- `dok_eigenschaft(kennung, name)` — Eine Eigenschaft des Dokuments (zum Beispiel ``zitierweise``) oder ``None``.
- `dok_abschnitt_index(kennung, block_id)` — Der Abschnitt (Index), in dem der Absatz oder die Tabelle steht.
- `dok_abschnitte_anzahl(kennung)`
- `dok_abschnitt_beginn(kennung, index)`
- `dok_abschnitt_erster_absatz(kennung, index)` — Die Id des ersten Absatzes des Abschnitts; ``None``, wenn es den Abschnitt nicht gibt oder er keinen Absatz hat.

### `writer/funktionen/bearbeiten/abfragen.py`

Abfragen und Befehle des Editors über das ganze Dokument: ordnet sie den Framework-Befehlen zu.

- `rohtext(kennung)` — Der Text des Dokuments mit U+2029 zwischen den Absätzen.
- `tab_abstand(kennung)` — Der Standardabstand der Tabulatoren des Dokuments in Bildpunkten.
- `ueberschriftsebene_an_marke(kennung)` — Die Gliederungsebene des Absatzes an der Schreibmarke (0 = Fließtext).
- `tabellen_ohne_rahmen(kennung)` — (Stelle des Tabellenanfangs, Tabellen-Id) aller Tabellen ohne Rahmen, nach der Stelle geordnet.
- `aehnlich_formatiert(kennung)` — Alle Strecken (von, bis) mit derselben Zeichenformatierung wie das Zeichen an der Schreibmarke.
- `objekte_nach_stelle(kennung)` — (Stelle, Art, Id) aller Objekte – ``text`` oder ``frei`` – nach der Stelle geordnet.
- `seitenzahl_setzen(kennung, bereich, erster_absatz, abschnitt, ort, ausrichtung, muster, zahlformat, start, kapitel, mit_start)` — Seitenzahl in Kopf- oder Fußzeile für das Dokument, ab einem Absatz (neuer Abschnitt) oder einen Abschnitt.
- `objektliste(kennung)` — (Stelle, ``text`` \| ``frei``, Id, Objektart) aller Objekte: erst die im Text in Dokumentreihenfolge, dann die frei positionierten.
- `tabellenstellen(kennung)` — Die Stellen der Tabellenanfänge aller Tabellen (auch geschachtelter), aufsteigend.
- `barrierefreiheit_befund(kennung)` — Was die Prüfung der Barrierefreiheit im Dokument gezählt hat (unveränderliche Angaben des Frameworks).
- `ueberschriften(kennung)` — (Stelle des Absatzanfangs im Rohtext, Gliederungsebene, Text) aller Überschriften mit Text, in Dokumentreihenfolge.
- `seitenzahl_vorgabe_setzen(kennung, ort, ausrichtung)` — Seitenzahl nach einer Vorgabe der Galerie in Kopf- oder Fußzeile des Abschnitts an der Schreibmarke.
- `seitenzahlen_entfernen(kennung)` — Die Seitenzahlen aus Kopf- und Fußzeile des Abschnitts an der Schreibmarke nehmen; ``None``, wenn dort keine steht.
- `toc_optionen(kennung)` — Einstellungen des ersten Inhaltsverzeichnisses im Dokument (None, wenn es keines gibt).
- `silbentrennung_verfuegbar(sprache)` — Gibt es für die Sprache eine Silbentrennung?

### `writer/funktionen/bearbeiten/aenderungen.py`

Änderungen am Dokument für die Oberfläche: ordnet jede Bedienaktion ihrem Framework-Befehl zu (ein Schritt für Rückgängig; ``False`` oder

- `aenderung_text_einfuegen(kennung, text, format)` — Text an der Auswahl einfügen (ersetzt sie); ``format``: Zeichenformat des Textes.
- `aenderung_loeschen(kennung, bereich)` — Die Auswahl (oder den Bereich) löschen.
- `aenderung_loeschen_bis(kennung, ziel)` — Von der Schreibmarke bis ``ziel`` löschen.
- `aenderung_loeschen_von(kennung, anfang)` — Von ``anfang`` bis zur Schreibmarke löschen.
- `aenderung_zeichen_loeschen(kennung, vorwaerts)`
- `aenderung_ersetzen(kennung, text)` — Die Auswahl durch ``text`` ersetzen.
- `aenderung_fundstelle_ersetzen(kennung, von, bis, neu, zeichen, absatz, vorlage)` — Den Rohtext-Bereich durch ``neu`` ersetzen (mit Zeichen-/Absatzformat) und dem Absatz danach die Formatvorlage geben.
- `aenderung_ersetzen_verfolgt(kennung, von, bis, neu, autor)` — Den Rohtext-Bereich als nachverfolgte Änderung des Bearbeiters ``autor`` ersetzen.
- `aenderung_markdown_ersetzen(kennung, von, bis, bloecke, anfang)` — Den Rohtext-Bereich durch die Blöcke eines Markdown-Textes ersetzen (je Block Text, Vorlage, Liste, formatierte Läufe).
- `aenderung_feld_einfuegen(kennung, anweisung, ergebnis, format)`
- `aenderung_link_setzen(kennung, ziel, text, tipp)` — Verknüpfung auf die Auswahl; ohne Auswahl und mit ``text`` wird der Text eingefügt, sonst gilt sie für das Wort an der Schreibmarke.
- `aenderung_leittext_setzen(kennung, teile)` — Phonetisches Leitzeichen: die Auswahl durch die Textstücke mit ihrem Leittext ersetzen; je Stück (Basis, Leittext, Ausrichtung/Abstand/Größe).
- `aenderung_zeichenformat_anwenden(kennung, aenderung, bereich, ersetzen)`
- `aenderung_absatzformat_anwenden(kennung, aenderung, absatz_ids, ersetzen)`
- `aenderung_format_uebertragen(kennung, zeichen, absatz)` — Das aufgenommene Format auf die Auswahl legen (Zeichen) – bei leerer Auswahl auch auf den Absatz.
- `aenderung_design_anwenden(kennung, text_schrift, kopf_schrift, farbe)` — Dokumentdesign: Schrift des Fließtextes, Schrift und Farbe der Überschriften – über die Formatvorlagen des Dokuments.
- `aenderung_vorlage_loeschen(kennung, name)`
- `aenderung_umbruch_einfuegen(kennung, art)` — Den Absatz an der Schreibmarke teilen und davor umbrechen; ``art``: ``seite`` oder ``spalte``.
- `aenderung_absaetze_umstellen(kennung, absatz_ids, ordnung)`
- `aenderung_eigenschaft_setzen(kennung, name, wert)` — Eine Eigenschaft des Dokuments (zum Beispiel ``tab_abstand``, ``zitierweise``).
- `aenderung_liste_entfernen(kennung)`
- `aenderung_liste_anlegen_anwenden(kennung, ebenen)` — Eine neue Liste anlegen und auf die Auswahl legen.
- `aenderung_liste_neu_beginnen(kennung, absatz_id, start)`
- `aenderung_listenebene_aendern(kennung, schritte)`
- `aenderung_tabelle_einfuegen(kennung, zeilen, spalten, format, stelle)` — Eine Tabelle einfügen; mit ``stelle`` steht die Schreibmarke vorher dort (Tabelle zeichnen).
- `aenderung_textfeld_einfuegen(kennung, text, format)` — Ein Textfeld als einzellige Tabelle mit dem Tabellenformat ``format`` und dem Text darin.
- `aenderung_text_zu_tabelle(kennung, trenner, spalten)`
- `aenderung_tabelle_zu_text(kennung, tabellen_id, trenner, geschachtelt)`
- `aenderung_tabelle_loeschen(kennung, tabellen_id)`
- `aenderung_tabelle_sortieren(kennung, tabellen_id, spalte, aufsteigend)`
- `aenderung_tabelle_frei_setzen(kennung, tabellen_id, x, y, vor_absatz_id)` — Die Tabelle frei platzieren (obere linke Ecke ab der oberen linken Ecke des Satzspiegels); ihr Anker wandert vor den Absatz ``vor_absatz_id``.
- `aenderung_tabelle_skalieren(kennung, tabellen_id, faktor_breite, faktor_hoehe, breiten, hoehen)`
- `aenderung_tabellenformat_anwenden(kennung, tabellen_id, aenderung)`
- `aenderung_zellformat_anwenden(kennung, tabellen_id, aenderung, zellen)`
- `aenderung_zell_richtung(kennung, tabellen_id, zellen, absatz_ids, richtung)` — Textrichtung der Zellen und ihrer Absätze.
- `aenderung_spaltenbreiten_setzen(kennung, tabellen_id, breiten)`
- `aenderung_zeilenhoehen_setzen(kennung, tabellen_id, hoehen)` — Zeilenhöhen: Zeilenindex → Höhe.
- `aenderung_zeilen_gleich(kennung, tabellen_id, hoehe)`
- `aenderung_tabelle_an_inhalt(kennung, tabellen_id, spalten, zeilen)` — „An Inhalt anpassen“: Spaltenbreiten und Zeilenhöhen frei, Tabellenbreite automatisch.
- `aenderung_tabelle_an_fenster(kennung, tabellen_id, spalten, breite)` — „An Fenster anpassen“: gleich breite Spalten über die ganze Satzbreite ``breite``.
- `aenderung_zeilen_einfuegen(kennung, tabellen_id, index, anzahl)`
- `aenderung_spalten_einfuegen(kennung, tabellen_id, index)`
- `aenderung_zeilen_loeschen(kennung, tabellen_id, index)`
- `aenderung_spalten_loeschen(kennung, tabellen_id, index)`
- `aenderung_zellen_verbinden(kennung, tabellen_id, zeile, spalte, zeilen, spalten)`
- `aenderung_zelle_teilen(kennung, tabellen_id, zeile, spalte, zeilen, spalten)`
- `aenderung_tabellenvorlage_anwenden(kennung, tabellen_id, name, kopf, streifen, spalte, rahmenfarbe)` — Eine Tabellenvorlage (Füllungen, Fettdruck, Rahmen) auf die Zellen anwenden; die Optionen bleiben an der Tabelle gespeichert.
- `aenderung_objekt_einfuegen(kennung, art, breite, hoehe, bilddaten, daten, alt_text)` — Ein Objekt im Text an der Schreibmarke einfügen.
- `aenderung_objekt_frei_einfuegen(kennung, art, breite, hoehe, bilddaten, daten, alt_text)` — Ein frei positioniertes Objekt am Absatz der Schreibmarke anlegen; → seine Id.
- `aenderung_objekt_aendern(kennung, objekt_id, **felder)`
- `aenderung_inline_aendern(kennung, objekt_id, ressourcen, felder)` — Ein Objekt im Text ändern; neue Bilder (``ressourcen``) kommen im selben Schritt ins Dokument.
- `aenderung_objekt_entfernen(kennung, objekt_id)`
- `aenderung_objekt_ebene(kennung, objekt_id, wohin)`
- `aenderung_objekt_zu_inline(kennung, objekt_id)`
- `aenderung_objekt_zu_frei(kennung, objekt_id, umbruch)`
- `aenderung_kommentar_einfuegen(kennung, text, autor, initialen)`
- `aenderung_kommentar_aendern(kennung, kommentar_id, text, geloest)`
- `aenderung_kommentar_loeschen(kennung, kommentar_id)`
- `aenderung_aenderungen_entscheiden(kennung, annehmen, bereich)` — Nachverfolgte Änderungen im Bereich (ohne Angabe: alle) annehmen oder ablehnen.
- `aenderung_note_einfuegen(kennung, text, art)`
- `aenderung_note_aendern(kennung, art, note_id, text)`
- `aenderung_note_loeschen(kennung, art, note_id)`
- `aenderung_beschriftungen_nummerieren(kennung)`
- `aenderung_quelle_setzen(kennung, quelle)`
- `aenderung_quelle_loeschen(kennung, tag)`
- `aenderung_abschnitt_einfuegen(kennung, beginn)` — Einen Abschnittswechsel an der Schreibmarke einfügen; → Nummer des neuen Abschnitts.
- `aenderung_abschnitt_entfernen(kennung, index, behalte)`
- `aenderung_abschnitt_beginn_setzen(kennung, index, beginn)`
- `aenderung_seite_ersetzen(kennung, index, einrichtung)` — Die Seiteneinrichtung des Abschnitts ganz ersetzen; ``einrichtung``: ihre Felder als Wörterbuch (Kopf- und Fußzeilen ebenfalls als Wörterbuch).
- `aenderung_seite_setzen(kennung, index, **felder)` — Einzelne Felder der Seiteneinrichtung des Abschnitts setzen.
- `aenderung_leere_seite(kennung, letzter_absatz, blatt, einrichtung)`
- `aenderung_titelblatt_einfuegen(kennung, teile)` — Ein einfaches Deckblatt an den Anfang setzen: je Zeile (Text, Absatzformat, Zeichenformat); danach beginnt der Text auf einer neuen Seite.
- `aenderung_deckblatt_einfuegen(kennung, felder, deck, rest)`

### `writer/funktionen/bearbeiten/ergebnisse.py`

Abgeleitete Dokumente (Vergleich, Zusammenführung, Serienbrief) und die Wortstatistik: ordnet die Bedienung den Framework-Befehlen zu.

- `fassung_laden(pfad)` — Eine Datei als Fassung zum Vergleichen oder Zusammenführen laden; → ihre Nummer.
- `ergebnis_verwerfen(nummer)`
- `ergebnis_einsetzen(kennung, nummer)` — Das bereitgehaltene Dokument ``nummer`` als Inhalt des Dokuments ``kennung`` einsetzen.
- `dokumente_vergleichen(kennung, fassung, autor)` — → (Nummer des Ergebnisses mit nachverfolgten Änderungen, Statistik).
- `dokumente_zusammenfuehren(kennung, fassungen)` — → (Nummer des Ergebnisses, Statistik, Konflikte).
- `serienbrief_gruppen(kennung, saetze)` — Die Datensätze je Brief.
- `serienbrief_erzeugen(kennung, saetze)` — Alle Briefe in EIN Dokument: → (Nummer des Ergebnisses, Zahl der Briefe).
- `serienbriefe_speichern(kennung, ordner, name, saetze, meta)` — Jeden Brief als eigene DOCX-Datei in ``ordner`` schreiben; → Zahl der Briefe.
- `texte_des_dokuments(kennung)` — Die Texte der Absätze des Dokuments für die Wortstatistik.

### `writer/funktionen/bearbeiten/formatvorlagen.py`

Formatvorlagen: ordnet die Bedienung (Katalog, Band, Tastenkürzel) den Framework-Befehlen zu.

- `formatvorlage_anwenden(kennung, name)`
- `formatvorlage_abgleichen(kennung, name)`
- `tabs_als_text(stopps)`
- `tabs_aus_text(text)`
- `formatvorlage_aus_auswahl(kennung)`

### `writer/funktionen/bearbeiten/fremdtext.py`

Text aus einer Datei einfügen: ordnet die Bedienung den Framework-Befehlen zu.

- `fremdtext_laden(pfad)` — Eine Datei zum Einfügen laden; → (Nummer, Hinweise über Nicht-Übernommenes). Meldet ``Dateifehler``, wenn sie sich nicht lesen lässt.
- `fremdtext_verwerfen(nummer)`
- `fremdtext_einfuegen(kennung, nummer)` — Den Haupttext der geladenen Datei an der Schreibmarke einfügen; ``False``, wenn der Kern ablehnt.

### `writer/funktionen/bearbeiten/gehe_zu.py`

„Gehe zu“: ordnet die Bedienung des Reiters den Framework-Befehlen zu.

- `gehe_zu_elemente()`
- `gehe_zu_eingabe_titel(element)`
- `gehe_zu_hat_elemente(kennung, element)`
- `gehe_zu_element(kennung, element, eingabe, richtung)`

### `writer/funktionen/bearbeiten/listen.py`

Listen an der Schreibmarke: ordnet die Bedienung den Framework-Befehlen zu.

- `liste_spec(kennung)` — Beschreibung der Liste am Absatz der Schreibmarke (für die Listenfenster), ``None`` ohne Liste.
- `liste_setzen(kennung, spec)` — Wendet die Liste auf die Absätze der Auswahl an; ``False``, wenn der Kern ablehnt.

### `writer/funktionen/bearbeiten/seiteneinrichtung.py`

Kopf- und Fußzeile eines Abschnitts als Text setzen und die Seitenzahl einfügen: ordnet die Bedienung den Framework-Befehlen zu.

- `kopffuss_zeile_setzen(kennung, abschnitt, zeile, text, ausrichtung)` — Die Zeile (``header``, ``footer``, ``first_header`` oder ``first_footer``) des Abschnitts durch Text mit Ausrichtung ersetzen.
- `seitenzahl_einfuegen(kennung, abschnitt)` — Die Seitenzahl in die Fußzeile des Abschnitts setzen (leere Fußzeile: mittig; sonst angehängt).
- `kopffuss_blatt(kennung, abschnitt, blatt)` — Für das Bearbeiten auf der Seite: (Feldname der Kopfzeile, Feldname der Fußzeile, angezeigte Seitenzahl, Ausrichtung Kopf, Ausrichtung Fuß)
- `kopffuss_seitenzahl_loeschen(kennung, abschnitt, art, blatt)` — Seitenzahl entfernen (``dokument``, ``abschnitt``, ``aktuelle``, ``auf``, ``von``): ``True`` geändert, ``False`` es gab keine, ``None`` nicht darstellbar.
- `kopffuss_bild_einfuegen(kennung, abschnitt, zone, breite, hoehe, bilddaten)` — Ein Bild frei platziert in die Kopf- (``kopf``) oder Fußzeile (``fuss``) des Abschnitts legen; es steht auf jedem Blatt des Abschnitts. → Id des Objekts.
- `kopffuss_bilder(kennung, abschnitt, zone)` — Die Ids der Bilder in der Kopf- bzw. Fußzeile des Abschnitts.
- **class `Zeile`** — Eine Kopf- oder Fußzeile der Seiteneinrichtung der Oberfläche: Text, Ausrichtung, Zeichenformat und Textstücke.
  - `__init__(text, align, fmt, runs)`
  - `kopie(text, align)`
  - `is_empty()`
  - `als_felder()`
- **class `Seiteneinrichtung`** — Die Seiteneinrichtung eines Abschnitts als eigener Wert der Oberfläche (dieselben Felder wie im Dokument). Ändern wirkt erst, wenn die
  - `__init__(felder)`
  - `landscape()`
  - `set_orientation(landscape)`
  - `set_paper(name)`
  - `paper_name()`
  - `_inhalt()`
  - `content_width_px()`
  - `content_height_px()`
  - `als_felder()` — Die Felder als Wörterbuch für den Befehl an das Dokument (Kopf- und Fußzeilen ebenfalls als Wörterbuch).
  - `copy()`
- `seite_des_abschnitts(kennung, index)` — Die Seiteneinrichtung des Abschnitts ``index`` (höchstens der letzte) als eigene Kopie der Oberfläche.
- **class `Metadaten`**(dict) — Die Metadaten eines Dokuments für die Oberfläche: eine eigene Kopie, deren Änderungen sofort als Befehl an das Framework gehen.
  - `__init__(kennung)`
  - `__setitem__(name, wert)`
  - `__delitem__(name)`
  - `pop(name, *ersatz)`
  - `update(*quellen, **eintraege)`
  - `setdefault(name, ersatz)`
  - `clear()`
- `dokument_metadaten(kennung)` — Die Metadaten des Dokuments für die Oberfläche; Änderungen daran gehen sofort an das Framework.

### `writer/funktionen/bearbeiten/stellen.py`

Textstellen und Auswahl für die Ansicht: ordnet die Bedienung den Framework-Befehlen zu; Stellen als Werte der Oberfläche (``Stelle``, ``Bereich``).

- `auswahl(kennung)` — Die Auswahl (Anker und Kopf); ``leer``: nur die Schreibmarke.
- `auswahl_bereich(kennung)` — (Anfang, Ende) der Auswahl in Dokumentreihenfolge.
- `auswahl_setzen(kennung, anker, kopf)`
- `gehen(kennung, ziel, auswaehlen)` — Die Schreibmarke an ``ziel`` setzen; mit ``auswaehlen`` bleibt der Anker stehen.
- `alles_auswaehlen(kennung)`
- `zeichenformat_bei(kennung, stelle)` — Das Zeichenformat an der Stelle (eigene Kopie).
- `absatz_laenge(kennung, absatz_id)`
- `stelle_im_text(kennung, stelle)` — Die Stelle als Zeichenstelle im Rohtext (Absätze durch ein Zeichen getrennt).
- `stelle_von(kennung, im_text)` — Die Zeichenstelle im Rohtext als ``Stelle``.
- `objekt_vorhanden(kennung, objekt_id)`
- `tabellenzellen(kennung, absatz_id)` — Die Tabelle, in deren Zelle der Absatz steht: (Tabellen-Id, Zeilenzahl, sichtbare Zellen in Lesereihenfolge, Zelle des Absatzes).
- `sichtbare_zellen(kennung, tabellen_id)` — Die sichtbaren Zellen der Tabelle (ohne verbundene, verdeckte) in Lesereihenfolge.
- `zelle_anfang(kennung, tabellen_id, zeile, spalte)` — Die erste Textstelle der Zelle.
- `tabellenmasse(kennung, tabellen_id)` — (Zeilen, Spalten, (Zeile, Spalte) → (Zeilenspanne, Spaltenspanne)) der Tabelle.
- `ausschnitt_kopieren(kennung)` — Die Auswahl für die Zwischenablage: (reiner Text, Ausschnitt als JSON-Text); ``None`` ohne Auswahl.
- `ausschnitt_gueltig(inhalt)`
- `ausschnitt_einsetzen(kennung, inhalt)` — Den Ausschnitt an der Auswahl einfügen; ``False``, wenn der Kern ablehnt.
- `lauf_format_bei(kennung, stelle)` — Das eigene Format des Textstücks an der Stelle (leer am Absatzende).
- `wirksames_zeichenformat(kennung)` — Das wirksame Zeichenformat an der Schreibmarke (am Anfang einer Auswahl: das erste Zeichen).
- `wirksames_absatzformat(kennung)` — Das wirksame Absatzformat des Absatzes an der Schreibmarke.
- `absatz_formatwert(kennung, name)` — Ein Zahlenwert des wirksamen Absatzformats an der Schreibmarke (0, wenn er fehlt).
- `geruest_schreiben(kennung, zeilen, benutzer, heute)` — Schreibt das Gerüst einer Dokumentvorlage in das (leere) Dokument.
- `tabelle_teilen(kennung, tabellen_id, ab_zeile)` — Teilt die Tabelle oberhalb der Zeile ``ab_zeile``.
- `absatz_schriftgroesse(kennung)` — Die Schriftgröße (pt) des Absatzes an der Schreibmarke ohne eigenes Zeichenformat.
- `absatzformat_von(kennung, absatz_id)` — Das wirksame Absatzformat des Absatzes ``absatz_id`` (eigene Kopie).

### `writer/funktionen/bearbeiten/suche.py`

Suchen und Ersetzen für die Oberfläche: ordnet den Suchauftrag den Framework-Befehlen zu. Bedingungen an die Formatierung wertet die

- **class `Suchabsatz`**(NamedTuple)
- `suchangabe(text, *, gross, ganz, platzhalter, praefix, suffix, ohne_satzzeichen, ohne_leerzeichen, zeichen, absaetze)` — Der Suchauftrag; ``zeichen``/``absaetze``: Schlüssel der Zeichenformate und Ids der Absätze, die passen (``None``: keine Bedingung).
- `suche_zeichenformate(kennung)` — Die verschiedenen Zeichenformate der Textstücke des Dokuments als (Schlüssel, Format).
- `suche_absaetze(kennung)` — Die Absätze des Dokuments mit dem Namen ihrer Formatvorlage.
- `suche_gueltig(angabe)`
- `suche_treffer(kennung, angabe, von, bis)` — Alle Treffer im Bereich [von, bis) als (von, bis), Stellen im Rohtext.
- `suche_naechster(kennung, angabe, ab, rueckwaerts, von, bis, umlauf)`
- `suche_ersatz_text(angabe, ersatz, gefunden, zwischenablage)`
- `suche_alle_ersetzen(kennung, angabe, ersatz, von, bis, zeichen, absatz, zwischenablage)` — Alle Treffer im Bereich ersetzen, als ein Schritt für Rückgängig. → Zahl der Ersetzungen; -1, wenn der Kern ablehnt.

### `writer/funktionen/bearbeiten/verlauf.py`

Verlauf eines Dokuments für die Oberfläche: mehrere Befehle als ein Schritt, Rückgängig und Wiederholen, Live-Vorschau, Nachverfolgen und der

- `schritt(kennung, name)` — Alle Befehle im Block zählen als ein Schritt für Rückgängig; scheitert der Block, werden seine Änderungen zurückgenommen.
- `rueckgaengig(kennung)`
- `wiederholen(kennung)`
- `vorschau_beginnen(kennung)` — Den Stand vor einer Live-Vorschau merken.
- `vorschau_schritte(kennung)` — Wie viele Schritte seit ``vorschau_beginnen`` dazugekommen sind.
- `vorschau_beenden(kennung, schritte)` — Die Live-Vorschau zurücknehmen.
- `nachverfolgen(kennung)`
- `nachverfolgen_setzen(kennung, an)`
- `dokument_geaendert(kennung)`
- `als_gespeichert_merken(kennung)`
- `auswahl_text(kennung)`
- `textmarke_anspringen(kennung, name)`
- `bearbeiter_stempeln(kennung, autor)` — Vor einer Änderung: Bearbeiter und Zeit für nachverfolgte Änderungen und Kommentare setzen.
- `dokument_beobachten(kennung, empfaenger)` — ``empfaenger()`` nach jeder Änderung des Dokuments aufrufen; → Funktion zum Abmelden.

### `writer/funktionen/bearbeiten/wortextras.py`

Wort-Extras: ordnet die Menüeinträge der Oberfläche den Framework-Befehlen zu.

- `wortextras_menue()`
- `wortextra_ausfuehren(kennung, befehl)` — → Zahl der geänderten Stellen (0, wenn nichts geändert wurde oder das Dokument schreibgeschützt ist).

## `writer/funktionen/ki`

### `writer/funktionen/ki/__init__.py`

Tür des Pakets ``writer.funktionen.ki``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/funktionen/ki/ki_dienst.py`

KI-Dienst der Oberfläche (Chat, Aktionen, fortlaufende Assistenten): ordnet die Bedienung dem KI-Dienst des Frameworks zu.

- `ollama_marke()` — Vorsilbe der Modelle, die Ollama auf diesem Rechner ausführt.
- `eigen_marke()` — Vorsilbe der Modelle eigener Anbieter.
- `auto_marke()` — Vorsilbe der automatischen Modellwahl.
- `text_aktionen()` — (Schlüssel, Name) der Textaktionen.
- `mindestabstand()` — Sekunden zwischen zwei Anfragen fortlaufender Assistenten.
- `denkstufen()`
- `werkzeug_modi()`
- `chat_meldung(art)` — Meldungstext zum Übernehmen einer Chat-Antwort: ``editor``, ``geaendert``, ``keine_rezension``, ``kein_bezug``, ``ohne_markierung``,
- `ki_konfiguration(pfad)` — Die KI-Einstellungen aus der Datei ``pfad`` (``KIKonfig`` des Frameworks).
- `ki_anbinden(konfig, gelernt)` — Der KI-Dienst des Frameworks für diese Einstellungen (``KI``).
- `chat_verlauf()` — Ein leerer Chatverlauf (``ChatModell``).
- `assistenten_drossel()` — Mindestabstand und Höchstzahl je Stunde für fortlaufende Assistenten (``Drossel``).
- `als_geld(cent)`
- `ersetze_ergebnis(alt, neu)` — → (Ersetzungen (von, bis, Text) von hinten nach vorn, ganz, Absätze).
- `bezug_bauen(von, bis, markiert, revision, alt, kennung, ganz)`
- `bezug_angewendet()`
- `bezug_pruefen(bezug, revision_jetzt, kennung_jetzt)`
- `ersetz_schritte(alt, neu)`
- `vorher_der_nachricht(nachricht, bezug)`
- `vorschau_der_nachricht(nachricht, bezug)`
- `vorschau_einfuegen(neu)`
- `vorschau_stuecke(alt, neu)`
- `kern_von(nachricht)` — Der Kern einer Chat-Antwort (ohne Vorrede und Hinweise).
- `chat_vorschlaege(auswahl, leer, konfig)`
- `bild_pruefen(pfad)`
- `denkstufe(schluessel)`
- `verzoegerung_begrenzen(wert)`
- `absatz_geaendert(zuletzt, jetzt)`
- `eingabe_kuerzen(text)`
- `ergebnis_wirkt(alt, neu)`
- `trenne_begruendung(text)`

### `writer/funktionen/ki/ki_einstellungen.py`

KI-Einstellungen der Oberfläche (Optionen, Modelle, Aufgaben, Assistenten, Sprachen, Websuche, Dokumentsuche, MCP, Argos): ordnet die

- `argos_marke()` — Vorsilbe der Übersetzung mit Argos (offline).
- `aufgaben()` — (Schlüssel, Name) der KI-Aufgaben.
- `modelle_fest()` — (Modell, Beschreibung) der festen Claude-Modelle.
- `anbieter_tags()` — (Schlüssel, Name) der Fähigkeiten eines Anbieters.
- `anbieter_vorlagen()` — (Schlüssel, Name, Adresse) bekannter Anbieter.
- `sprachen()` — Zielsprachen der Übersetzung.
- `umfaenge()` — Was an einen Anbieter gehen darf (Schlüssel → Beschreibung).
- `assistent_ausloeser()` — Auslöser fortlaufender Assistenten.
- `assistent_umfaenge()` — Umfänge fortlaufender Assistenten.
- `fortlaufend_modi()` — Wirkungen fortlaufender Assistenten.
- `vorlagen_assistent()` — Vorlagen eigener Assistenten (Name, Anweisung, Wirkung, Erklärung).
- `verzoegerung_min()` — Kürzeste Ruhe (Sekunden) vor einem fortlaufenden Assistenten.
- `verzoegerung_max()` — Längste Ruhe (Sekunden).
- `verzoegerung_vorgabe()` — Vorgabe der Ruhe (Sekunden).
- `keep_alive_max()` — Höchste Haltezeit eines lokalen Modells (Minuten).
- `num_ctx_stufen()` — Stufen des Kontextfensters eines lokalen Modells.
- `websuche_anbieter()` — (Schlüssel, Name) der Anbieter der Websuche.
- `ist_lokale_url(url)`
- `anbieter_modelle(url, schluessel)` — Die Modelle, die ein Anbieter unter ``url`` meldet (Netz).
- `keep_alive_begrenzen(wert)`
- `num_ctx_begrenzen(wert)`
- `num_thread_begrenzen(wert)`
- `mcp_pruefen(befehl)` — Startet den MCP-Server ``befehl`` zur Probe. → (Namen seiner Werkzeuge, Fehlertext); der Fehlertext ist leer, wenn er erreichbar ist.
- `argos_installierte_richtungen()`
- `argos_verfuegbare_richtungen()`
- `argos_richtung_installieren(von, nach)`
- `websuche(einst, frage, zeit)`
- `dokumentindex_anzahl(pfad)` — (Dokumente, Abschnitte) im Dokumentindex unter ``pfad``.
- `dokumentindex_aktualisieren(pfad, ordner)` — Den Dokumentindex unter ``pfad`` aus ``ordner`` neu aufbauen; → Bericht.

### `writer/funktionen/ki/zettel.py`

Der Zettel für die KI: die Steuerung der Oberfläche. Reicht die Abfrage an das Framework weiter.

- `zettel_grenze()` — Wie viele Zeichen der Zettel für die KI höchstens hat.

## `writer/funktionen/kopffuss`

### `writer/funktionen/kopffuss/__init__.py`

Kopf- und Fußzeile auf dem Blatt bearbeiten: Qt-freie Beschreibung der Knöpfe, Klappen und Texte und die Übersetzung des Zeilenformats.


### `writer/funktionen/kopffuss/klappen.py`

Die Einträge der Klappen an den Knöpfen auf dem Blatt (Kopf- und Fußzeile) als Daten: (Schlüssel, Beschriftung).


### `writer/funktionen/kopffuss/leiste.py`

Die Knöpfe, die beim Bearbeiten von Kopf- und Fußzeile auf dem Blatt liegen, als Beschreibung: Schlüssel, Beschriftung, Symbol und wann sie

- **class `BlattKnopf`** — ``mit_seitenzahl``: der Knopf erscheint, wenn die Zeile eine Seitenzahl trägt (``True``) oder wenn sie keine trägt (``False``).

### `writer/funktionen/kopffuss/texte.py`

Beschriftungen und Hinweise der Bearbeitung von Kopf- und Fußzeile auf dem Blatt – die eine Stelle für diese Texte.

- `etikett(zone, gerade_ungerade, feldname)` — Das Etikett am Bereich: „Kopfzeile“ / „Fußzeile“, bei „Gerade und ungerade Seiten unterschiedlich“ mit dem Zusatz, für welche Seiten.

### `writer/funktionen/kopffuss/zeilenformat.py`

Zeichenformat einer Kopf- oder Fußzeile: übersetzt zwischen den Namen, mit denen die Start-Werkzeuge ein Zeichenformat ändern

- `aendern(fmt, aenderung)` — Das Format der Zeile nach einer Änderung der Start-Werkzeuge; ein leerer Wert nimmt die Eigenschaft weg. Unbekannte Namen bleiben ohne Wirkung.
- `als_zeichenformat(fmt, groesse_vorgabe_pt)` — Das Format der Zeile mit den Namen der Start-Werkzeuge (für deren Schalterstellung); ohne eigene Größe gilt ``groesse_vorgabe_pt``.

## `writer/funktionen/korrektur`

### `writer/funktionen/korrektur/vorschlaege.py`

Vorschläge für ein unbekanntes Wort: die Steuerung der Oberfläche. Reicht die Abfrage an das Framework weiter; die Oberfläche kennt den Kern nicht.

- `vorschlaege_fuer(wort, hoechstens, eigenes)`

## `writer/funktionen/objekte`

### `writer/funktionen/objekte/__init__.py`

Tür des Pakets ``writer.funktionen.objekte``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/funktionen/objekte/bildeffekte.py`

Bildeffekte: die Steuerung der Oberfläche. Reicht Abfragen an das Framework weiter; die Oberfläche kennt den Kern nicht.

- `bildeffekte_abschluesse()`
- `vorgabe()`

### `writer/funktionen/objekte/deckblatt.py`

Deckblätter: die Steuerung der Oberfläche. Reicht Abfragen an das Framework weiter; die Oberfläche kennt den Kern nicht.

- `deckblatt_namen()`
- `deckblatt_entfernen(kennung)`
- `deckblatt_felder(name, blatt_b, blatt_h, quer, oben_px, links_px, rechts_px)` — Die Textfelder der Gestaltung ``name`` für ein Blatt: je Feld (Text, Absatzformat, Zeichenformat) als eigene Kopien.
- `deckblatt_gruppe(name)` — Die Gruppe der Galerie, zu der die Gestaltung ``name`` gehört.

### `writer/funktionen/objekte/diagrammformat.py`

Format der Diagrammteile und Textfelder: die Steuerung der Oberfläche. Reicht Abfragen an das Framework weiter; die Oberfläche kennt den Kern nicht.

- `diagramm_vertikal_ausrichtungen()`
- `diagramm_strichtypen()`
- `diagramm_pfeile()`
- `diagramm_pfeil_groessen()`
- `strich_schluessel(art)`

### `writer/funktionen/objekte/formular.py`

Formularfelder: die Steuerung der Oberfläche. Reicht Abfragen und Befehle an das Framework weiter; die Oberfläche kennt den Kern nicht.

- `formular_aktionen()`
- `formular_datumsformat()`
- `formular_aktion_zuruecksetzen()`
- `formular_aktion_drucken()`
- `formular_aktion_pdf()`
- `meta(art, name, platzhalter, beschriftung, optionen, aufschrift, aktion)`
- `einfuegen(kennung, m, wert)`
- `feld_an(kennung, pos)`
- `ist_leer(kennung, pos)`
- `wert_von(kennung, v, e)`
- `ersetzen(kennung, v, e, m, text, leer)`
- `kasten_umschalten(kennung, v, e, m)`
- `alle_zuruecksetzen(kennung)`
- `nur_formulardaten(kennung)`

### `writer/funktionen/objekte/freie_objekte.py`

Freie Objekte (Textfeld, WordArt, Form, Bild): die Steuerung der Oberfläche. Reicht Abfragen an das Framework weiter; die Oberfläche kennt den Kern nicht.

- `textfeld_standard()`
- `wordart_standard()`
- `ist_verknuepft(kennung, schluessel)`
- `textfeld_hat_nachfolger(kennung, schluessel)`
- `ohne_hilfsangaben(schluessel)`

### `writer/funktionen/objekte/muster.py`

Muster der Schattierung und der Musterfüllung: die Steuerung der Oberfläche. Reicht Abfragen an das Framework weiter; die Oberfläche kennt den Kern nicht.

- `muster_vorlagen()`
- `name_von(schluessel)`

### `writer/funktionen/objekte/objektangaben.py`

Angaben der Objekte für die Bedienung: ordnet sie den Framework-Befehlen zu; die Oberfläche bekommt eigene Kopien und Ids, keine Objekte des Kerns.

- `objekt_angabe(kennung, objekt_id)` — Die Angabe des frei positionierten Objekts (eigene Kopie); ``None``, wenn es das Objekt nicht gibt.
- `objekt_angabe_speichern(kennung, objekt_id, angabe, bilder)` — Schreibt die Angabe eines freien Objekts zurück, mit den dafür bereitgelegten Bildern (Name → Daten), in einem Schritt.
- `inline_gewaehlt(kennung)` — Id des Objekts im Text, das die Auswahl genau umfasst (ein Zeichen), sonst ``None``.
- `inline_der_auswahl(kennung)` — Ids der Objekte im Text, wenn die Auswahl nur aus Objekten (und Leerraum) besteht; sonst ``None``.
- `inline_an(kennung, absatz_id, stellen)` — Ids der Objekte im Text des Absatzes, die an einer der Zeichenstellen stehen, in Textreihenfolge.
- `objekt_textfelder(kennung)` — Alle freien Textfelder des Dokuments: (Schlüssel, Angabe) in Dokumentreihenfolge, als eigene Kopien.

### `writer/funktionen/objekte/schnelltabelle.py`

Schnelltabellen: die Steuerung der Oberfläche. Reicht den Befehl an das Framework weiter; die Oberfläche kennt den Kern nicht.

- `schnelltabellen_namen()`
- `einfuegen(kennung, name)`

### `writer/funktionen/objekte/smartart.py`

SmartArt: die Steuerung der Oberfläche. Reicht Abfragen und Befehle an das Framework weiter und gibt der Oberfläche eigene, veränderbare Kopien der

- `format_schluessel()`
- `katalog()`
- `einfuegen_daten(daten)`
- `knoten_von(daten)`
- `text_aus_knoten(knoten)`
- `knotentext(knoten)`
- `knoten_index(knoten, ident)`
- `knoten_gewaehlt(daten)`
- `knoten_waehlbar(daten, ident)`
- `knoten_text(daten, ident)`
- `text_gegen_knoten(daten, neu)`
- `format_mischen(fmt, angaben)`
- `format_lesen(daten)`
- `kann(daten, was, richtung)`
- `form_einfuegen(knoten, ident, wie)`
- `level(knoten, ident, richtung)`
- `verschieben(knoten, ident, richtung)`
- `aufzaehlung(knoten, ident)`

### `writer/funktionen/objekte/tabellenzustand.py`

Tabellenzustand an der Schreibmarke: reicht die Abfrage der Minileiste an das Framework weiter.

- `tabelle_gewaehlt_zustaende()`
- `ganze_tabelle_gewaehlt(kennung)`
- `tabellen_zustand(kennung)`
- `tabellenmodus(kennung, rechtsklick, per_griff)`

### `writer/funktionen/objekte/vektorbilder.py`

Vektorbilder (EMF/WMF): reicht Erkennen, Größe und Rastern an das Framework weiter; die Oberfläche zeigt nur das fertige Bild.

- `ist_metafile_emf(blob)`
- `ist_metafile_wmf(blob)`
- `metafile_masse_px(blob)`
- `metafile_rgba(blob, breite_px, hoehe_px)`

### `writer/funktionen/objekte/wasserzeichen.py`

Wasserzeichen: die Steuerung der Oberfläche. Reicht Abfragen an das Framework weiter; die Oberfläche kennt den Kern nicht.

- `wasserzeichen_vorgaben()`
- `wasserzeichen_groessen()`
- `wasserzeichen_zooms()`
- `wasserzeichen_horizontal()`
- `wasserzeichen_vertikal()`
- `wasserzeichen_formate()`
- `wasserzeichen_standard_farbe()`
- `da(w)`

### `writer/funktionen/objekte/wordart.py`

WordArt und Texteffekte: die Steuerung der Oberfläche. Reicht Abfragen an das Framework weiter; die Oberfläche kennt den Kern nicht.

- `wordart_px()`
- `wordart_materialien()`
- `wordart_beleuchtungen()`
- `wordart_warp_formen()`
- `schatten_vorgaben()`
- `reflektion_vorgaben()`
- `leuchten_vorgaben()`
- `wordart_vorgaben()`
- `hat_effekt(fx)`
- `als_text(fx)`
- `aus_text(text)`

## `writer/hauptfenster`

### `writer/hauptfenster/__init__.py`

Tür des Pakets ``writer.hauptfenster``. Aufrufer außerhalb des Pakets importieren nur von hier.


### `writer/hauptfenster/dienste.py`

Dienste des Hauptfensters: Die Oberfläche lässt sich die Dienste des Frameworks (Einstellungen, Dokumentverwaltung, Anbieter der Korrektur) und

- `einstellungen()` — Die Einstellungen des Programms (JSON-Datei im Benutzerordner).
- `organisation()`
- `programmname()`
- `korrektur_anbieter(e)` — Der Anbieter der Korrektureinstellungen für die Schreibhilfe.
- `dokumentverwaltung(e)` — Die Dokumentverwaltung des Fensters (Laden, Speichern, zuletzt geöffnet, Wiederherstellung).
- `index_eintrag(haupt, unter, lesung, lesung_unter, siehe, marke, fett, kursiv)` — Ein Indexeintrag aus den Angaben des Fensters „Indexeintrag festlegen“.
- `entscheiden_zustand_leer()` — Der Zustand der Knöpfe „Annehmen/Ablehnen“ ohne Dokument.
- `dokument_speichern(verwaltung, kennung, pfad, abschnitt, meta, erwartet)` — Schreibt das Dokument ``kennung`` nach ``pfad``; → Hinweise über nicht Übernommenes. Meldet ``Dateifehler`` (``writer.werte``), wenn das nicht geht.

### `writer/hauptfenster/dokumente.py`

Steuerung der offenen Dokumente des Hauptfensters: ordnet die Bedienaktionen den Sitzungsbefehlen des Frameworks zu.

- `neu(grundschrift)`
- `oeffnen_datei(pfad, kennwort)` — Öffnet die Datei als neues Dokument. Meldet ``KennwortNoetig`` bzw. ``Dateifehler`` (``writer.werte``), wenn das nicht geht.
- `schliessen(kennung)`
- `aktivieren(kennung)`
- `bearbeiter_setzen(kennung, name)`
- `nur_lesen_setzen(kennung, an)`
- `layout_option_setzen(kennung, name, wert)` — Layout-Option der Ansicht (Lesehilfe, Web-Layout), damit Seitenzahlen im Framework wie auf dem Bildschirm zählen.
- `markup_setzen(kennung, an)` — Markup (Kommentare und Änderungen) zeigen oder ausblenden; die Ansicht folgt auf ``bei_anzeige``.
- `markup_an(kennung)`
- `markup_filter(kennung)`
- `bei_anzeige(empfaenger)` — Meldet ``empfaenger(kennung)`` an, sobald sich die Anzeige eines Dokuments geändert hat (Markup, Verfolgen); gibt die Abmeldung zurück.
- `bei_aenderung(empfaenger)` — Meldet ``empfaenger(kennung)`` an, sobald das Framework ein Dokument geändert hat; gibt die Abmeldung zurück.
- `bei_auswahl(empfaenger)` — Meldet ``empfaenger(kennung)`` an, sobald das Framework nur die Auswahl gesetzt hat (Sprung); gibt die Abmeldung zurück.

## `writer/kontextmenues`

### `writer/kontextmenues/__init__.py`

Kontextabhängige Reiter: Tabellen, Bilder/Formen, Kopf-/Fußzeile, Formulare.


### `writer/kontextmenues/bild_werkzeuge.py`

Kontext-Reiter „Bildtools“, „Zeichentools“ (alle freien Objekte außer Bildern: ``zeichen``) und „SmartArt-Design“.

- `_gruppieren_menue()` — Gruppieren ▾ wie in der Vorlage: beide Befehle im Menü (der Knopf selbst löst nichts aus).

### `writer/kontextmenues/tabellen_werkzeuge.py`

Kontext-Reiter „Tabellentools“ (erscheint, wenn die Schreibmarke in einer Tabelle steht).


### `writer/kontextmenues/text_werkzeuge.py`

Kontext-Reiter „Texttools“ nach der Vorlage (erscheint bei markiertem WordArt oder Textfeld, zusammen mit „Zeichentools“).


## `writer/referenzwerkzeuge`

### `writer/referenzwerkzeuge/__init__.py`

Tür des Pakets ``writer.referenzwerkzeuge`` (Funktion „Verweise“). Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`

### `writer/referenzwerkzeuge/feldergebnis.py`

Qt-freie Auswertung von Feldanweisungen: verteilt eine Feldanweisung auf die Feldhelfer der Oberfläche.

- `feld_ergebnis(anweisung, kontext, *, _FELD_ERGEBNIS, _ohne_schalter, _schalter, formel, zahl_formatieren)` — Das Feldergebnis jetzt. ``kontext`` aus ``kontext_sammeln`` (alle Angaben freiwillig).

### `writer/referenzwerkzeuge/verweise.py`

Verweise: liefert der Oberfläche die Befehle des Frameworks für ein Dokument (Kennung).

- `verweise_befehle(kennung, einstellungen, melder)`

## `writer/referenzwerkzeuge/band`

### `writer/referenzwerkzeuge/band/__init__.py`


### `writer/referenzwerkzeuge/band/anschluss.py`

Anschluss der Bedienelemente „Verweise“ an das Farmwork: liefert die Befehle des Farmworks für den aktuellen Editor und verbindet dessen Meldungen mit

- **class `VerweiseAnschluss`**
  - `_vw()` — Die Befehle des Farmworks für den aktuellen Editor (``None`` ohne Dokument).
  - `_vw_meldung(e)`

### `writer/referenzwerkzeuge/band/reiter.py`

Reiter „Verweise“ (in register.json „Referenzen“) in der Anordnung der Vorlage: TOC einfügen, Inhaltsverzeichnis

- `bauen(register)`

## `writer/serienbriefwerkzeuge`

### `writer/serienbriefwerkzeuge/__init__.py`

Tür des Pakets ``writer.serienbriefwerkzeuge``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/serienbriefwerkzeuge/sendungen.py`

Sendungen (Umschlag, Etiketten, Seriendruckfelder, Adressblock, Regel): ordnet die Bedienung den Framework-Befehlen zu. Die Oberfläche gibt

- `umschlag_aufbauen(kennung, format_name, absender, empfaenger)`
- `etiketten_aufbauen(kennung, bogen, text, gleich)`
- `seriendruckfeld_einfuegen(kennung, name)`
- `adressblock_einfuegen(kennung, was)`
- `seriendruckregel_einfuegen(kennung, feld, wert, dann, sonst)`
- `seriendruckfelder_hervorheben(kennung, an)`
- `naechster_datensatz_einfuegen(kennung)`
- `seriendruckfelder_im_text(kennung)`
- `zuordenbare_seriendruckfelder(kennung)`

## `writer/serienbriefwerkzeuge/band`

### `writer/serienbriefwerkzeuge/band/__init__.py`


### `writer/serienbriefwerkzeuge/band/kontext_reiter.py`

Kontext-Reiter „Mailings“ (Seriendruck) nach der Vorlage: erscheint über Verweise ▸ Seriendruck und bleibt, bis


### `writer/serienbriefwerkzeuge/band/reiter.py`

Reiter „Sendungen“ (nur nach „Register anpassen“ sichtbar): Serienbriefe. Die Formularfelder stehen nur im Reiter Einfügen (Gruppe Formulare).

- `bauen(register)`

## `writer/ueberpruefung`

### `writer/ueberpruefung/__init__.py`

Bedienelemente der Funktion „Überprüfen“ (nur Qt): Reiter, Band-Befehle für Kommentare, Noten und Änderungen, Dialoge (je Dialog eine Datei).


## `writer/ueberpruefung/aktionen`

### `writer/ueberpruefung/aktionen/__init__.py`


### `writer/ueberpruefung/aktionen/aenderungs_aktionen.py`

Aktionen und Zustände der Änderungs-Knöpfe im Reiter „Überprüfen“: verfolgen, Markup, durchgehen, annehmen, ablehnen. Die Befehle liegen im Farmwork.

- **class `AenderungsAktionen`**
  - `verfolgen(k)`
  - `an_verfolgen()`
  - `markupUmschalten(k)`
  - `an_markupUmschalten()`
  - `ueberarbeitungsbereich(k)`
  - `aenderungAnnehmen(k)`
  - `aenderungAblehnen(k)`
  - `_aend_am_cursor(annehmen)`
  - `aenderungWeiter(k)`
  - `aenderungZurueck(k)`
  - `aenderungenUebernehmen(k)`
  - `aenderungenVerwerfen(k)`

### `writer/ueberpruefung/aktionen/anzeige_aktionen.py`

Aktion der Anzeige zur Überprüfung: Endgültige Version mit/ohne Markup oder Original. Die Befehle liegen im Farmwork.

- **class `AnzeigeAktionen`**
  - `_anzeige_index()`
  - `ueberpruefenAnzeige(k, index)` — Was das Dokumentfenster zeigt: mit oder ohne Markup, oder das Original ohne die verfolgten Änderungen (schreibgeschützt).

### `writer/ueberpruefung/aktionen/noten_aktionen.py`

Aktionen der Noten-Knöpfe: Fuß- und Endnote einfügen, durchgehen, Notenfeld öffnen. Die Befehle liegen im Farmwork.

- **class `NotenAktionen`**
  - `_note(art, titel)` — Neue Note: das Zeichen kommt in den Text, unten öffnet sich das Notenfeld mit dem Cursor darin.
  - `fussnote(k)`
  - `endnote(k)`
  - `noteWeiter(k)`
  - `noteZurueck(k)`
  - `notenZeigen(k)`
  - `note_bearbeiten(art, nid)`

### `writer/ueberpruefung/aktionen/zustaende.py`

Zustände der Knöpfe im Reiter „Überprüfen“: ob ein Knopf geht (``kann_…``) oder gedrückt ist (``an_…``), gelesen vom Farmwork und vom Dokumentschutz.

- **class `UeberpruefenZustaende`**
  - `_hat_kommentare()`
  - `_hat_aenderungen()`
  - `_schutz()`
  - `_darf_aendern()` — Annehmen und Ablehnen: nicht, solange ein Dokumentschutz steht.
  - `an_bearbeitungEinschraenken()`

## `writer/ueberpruefung/band`

### `writer/ueberpruefung/band/__init__.py`


### `writer/ueberpruefung/band/reiter.py`

Reiter „Überprüfen“ nach Kays Vorlagen (ueberpruefen/01–10): Rechtschreibprüfung, Wörter zählen, Kommentare, Änderungen

- `bauen(register)`

## `writer/ueberpruefung/befehle`

### `writer/ueberpruefung/befehle/__init__.py`

Tür des Pakets ``writer.ueberpruefung.befehle``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/ueberpruefung/befehle/befehle.py`

Befehle der Funktion „Überprüfen“ für die Oberfläche: liefert die Framework-Befehle für ein Dokument (Kennung) und einen Melder, dessen

- `schutz_hinweis()` — Hinweis in der Statusleiste, wenn ein Dokumentschutz einen Befehl verhindert.
- `ist_geschuetzt(schutz, *arten)`
- `meldungen_an(empfaenger)` — Ein Melder für die Befehle: jede Meldung geht als (Text, Dauer in ms) an ``empfaenger``.
- `kommentare_befehle(kennung, melder)`
- `aenderungen_befehle(kennung, melder)`
- `noten_befehle(kennung)`
- `markup_befehle(kennung, einstellungen, melder)`
- `anzeige_befehle(kennung, vorschau)`

## `writer/ueberpruefung/korrektur`

### `writer/ueberpruefung/korrektur/__init__.py`

Bedienelemente der Funktion „Korrektur“ (nur Qt).


## `writer/ueberpruefung/korrektur/band`

### `writer/ueberpruefung/korrektur/band/__init__.py`


### `writer/ueberpruefung/korrektur/band/schreibhilfe_katalog.py`

Alle Funktionen der Schreibhilfe an einer Stelle: Wo sie in der Seitenleiste („Werkbank“) und im Band stehen und welcher Befehl dahinter hängt.

- **class `Funktion`**
- `fuer_reiter(reiter)`
- `fuer_gruppe(gruppe)`

## `writer/ueberpruefung/korrektur/einstellungen`

### `writer/ueberpruefung/korrektur/einstellungen/__init__.py`

Tür des Pakets ``writer.ueberpruefung.korrektur.einstellungen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/ueberpruefung/korrektur/einstellungen/sprache.py`

Sprache der Rechtschreib- und Grammatikprüfung (Einstellung): reicht an das Framework weiter.

- `pruefsprache(e)`
- `pruefsprache_setzen(e, kennung)`

## `writer/vorlagenkatalog`

### `writer/vorlagenkatalog/__init__.py`

Tür des Pakets ``writer.vorlagenkatalog``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/vorlagenkatalog/katalog.py`

Der Katalog der Formatvorlagen und die Designs für die Oberfläche: ordnet die Fenster und Bandbefehle dem Framework zu.

- `namen()`
- `eingebaute_namen()`
- `vorlage()` — Die Felder einer Vorlage mit ihren Vorgaben (eine Kopie).
- `definition(name)` — Die wirksamen Felder der Vorlage ``name`` (eine Kopie).
- `ist_eigen(name)`
- `eigene_angaben(name)` — Die selbst gesetzten Felder einer eigenen Vorlage (leer bei eingebauten; eine Kopie).
- `pruefe_name(name)`
- `anlegen(name, *, basis, folge, **felder)` — Legt eine eigene Vorlage an; → Grund, wenn es nicht geht.
- `aendern(name, **felder)`
- `loeschen(name)`
- `laden(text)`
- `laden_neu(text)`
- `als_json()`
- `als_json_neu()`
- `designs()` — Design → (Farbschema, Schriftpaar).
- `farbschemen()`
- `schriftpaare()`
- `effekte()`
- `ueberschrift_farbe(schema)`
- `design(name)`

## `writer/werkzeugleisten`

### `writer/werkzeugleisten/__init__.py`

Menüband: Reiterleiste, Gruppen, Knöpfe, Symbol-/Menüleisten.


### `writer/werkzeugleisten/plan.py`

Die Reiterleiste nach der Struktur „LUNIVO WRITER“: Datei, Start, Einfügen, Seitenlayout, Verweise, Überprüfen,

- `plan(register)` — Die Reiter in der Reihenfolge der Struktur; Kontext-Register stehen am Ende (zunächst verborgen).

## `writer/werkzeugleisten/ansicht`

### `writer/werkzeugleisten/ansicht/__init__.py`

Bedienelemente der Funktion „Ansicht“ (nur Qt).


## `writer/werkzeugleisten/ansicht/aktionen`

### `writer/werkzeugleisten/ansicht/aktionen/__init__.py`

Tür des Pakets ``writer.werkzeugleisten.ansicht.aktionen``: öffentliche Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/werkzeugleisten/ansicht/aktionen/ansichtswahl_aktionen.py`

Aktionen der Ansichtswahl in der Statusleiste: ordnet die gewählte Dokumentansicht (Drucklayout, Gliederung, Lesemodus, Weblayout) den vorhandenen

- **class `AnsichtswahlAktionen`**
  - `ansichtWaehlen(k, art)` — ``art``: ``blatt`` \| ``gliederung`` \| ``lesen`` \| ``web`` (Kennungen aus ``writer.funktionen.ansicht.ANSICHTSARTEN``).
  - `ansichtJetzt()` — Kennung der Ansicht, die im Augenblick gilt; zwei Seiten nebeneinander zählen zum Drucklayout.

### `writer/werkzeugleisten/ansicht/aktionen/fenster_aktionen.py`

Aktionen der Fenster-Knöpfe in der Ansicht: neues Fenster, Fenster anordnen, Fensterliste.

- **class `FensterAktionen`**
  - `neuesFenster(k)`
  - `fensterNebeneinander(k)`
  - `fensterUntereinander(k)`
  - `fensterKacheln(k)`
  - `fensterListe(k)`

### `writer/werkzeugleisten/ansicht/aktionen/layout_aktionen.py`

Aktionen der Dokumentansichten: Layout (Blatt, Entwurf …), Gliederung, Lineale, versteckter Text, Marken, Navigation. Einstellungen und Editor-Befehle liegen im Farmwork.

- **class `LayoutAktionen`**
  - `w_setzeLayout(k, art)`
  - `w_layoutJetzt(k)`
  - `gliederung(k)`
  - `an_gliederung()`
  - `augenschutz(k)` — Augenschutzmodus umschalten: das Blatt aller offenen Dokumente in sanftem Grün (nur Anzeige).
  - `an_augenschutz()`
  - `linealZeigen(k)`
  - `linealHochZeigen(k)`
  - `an_linealZeigen()`
  - `an_linealHochZeigen()`
  - `versteckteZeigen(k)`
  - `an_versteckteZeigen()`
  - `markenZeigen(k)`
  - `an_markenZeigen()`
  - `navigation(k)`
  - `an_navigation()`

### `writer/werkzeugleisten/ansicht/aktionen/lesen_aktionen.py`

Aktionen der Lesehilfen in der Ansicht: Text ausblenden und Silben farbig anzeigen. Schalter und Befehle liegen im Farmwork.

- **class `LesenAktionen`**
  - `ausblenden(k)` — Markierten Text als „ausgeblendet“ formatieren (Strg+Umschalt+H).
  - `an_ausblenden()`
  - `silbenfarben(k)`
  - `an_silbenfarben()`

### `writer/werkzeugleisten/ansicht/aktionen/lesestufen.py`

Die drei Lesestufen der Lesehilfe — gemeinsam für die Optionen und die rechte Seitenleiste.

- `aktuell(s)` — Name der Stufe, auf der die Einstellungen gerade stehen, oder „“ (eigene Einstellung).
- `setze(s, name)` — Schreibt die Werte der Stufe in die Einstellungen (angewendet wird mit ``MainWindow.lesehilfe_anwenden``).

## `writer/werkzeugleisten/ansicht/band`

### `writer/werkzeugleisten/ansicht/band/__init__.py`


### `writer/werkzeugleisten/ansicht/band/anschluss.py`

Anschluss der Bedienelemente „Ansicht“ an das Farmwork: liefert die Befehle des Farmworks für den aktuellen Editor und leitet dessen Meldungen in die

- **class `AnsichtAnschluss`**
  - `_ansicht()` — Die Befehle des Farmworks für den aktuellen Editor (``None`` ohne Dokument).
  - `_an_meldung(e)`

### `writer/werkzeugleisten/ansicht/band/reiter.py`

Reiter „Ansicht“ in der Anordnung der Vorlage: Dokumentansichten (Vollbild, Lesemodus, Drucklayout, Weblayout), Navigationsbereich

- `bauen(register)`
- `_mit_weitere(tab, gruppen, rest_knoepfe)` — Die übrigen Befehle als Gruppe „Weitere“ am Ende (nur, wenn es welche gibt).

## `writer/werkzeugleisten/bearbeiten`

### `writer/werkzeugleisten/bearbeiten/__init__.py`

Bedienelemente der Funktion „Bearbeiten“ (nur Qt): Zwischenablage, Auswahl, Suchen, Klappen.


## `writer/werkzeugleisten/bearbeiten/aktionen`

### `writer/werkzeugleisten/bearbeiten/aktionen/__init__.py`


### `writer/werkzeugleisten/bearbeiten/aktionen/such_aktionen.py`

Aktionen zum Suchen: Suchen und Ersetzen im Feld der linken Seitenleiste.

- **class `SuchAktionen`**
  - `suchen(k, *_)`
  - `ersetzen(k, *_)`

## `writer/werkzeugleisten/bearbeiten/band`

### `writer/werkzeugleisten/bearbeiten/band/__init__.py`


### `writer/werkzeugleisten/bearbeiten/band/anschluss.py`

Anschluss der Bedienelemente „Bearbeiten“ an das Farmwork: liefert die Befehle des Farmworks für den aktuellen Editor und leitet Meldungen in die Statusleiste.

- **class `BearbeitenAnschluss`**
  - `_bearbeiten()` — Die Befehle des Farmworks für den aktuellen Editor (``None`` ohne Dokument).
  - `_be_meldung(e)`

## `writer/werkzeugleisten/diagramm`

### `writer/werkzeugleisten/diagramm/__init__.py`

Bedienelemente der Funktion „Diagramm“ (Qt-frei): Reiter „Diagrammtools“, Anschluss ans Framework, Ereignisse.


## `writer/werkzeugleisten/diagramm/aktionen`

### `writer/werkzeugleisten/diagramm/aktionen/__init__.py`

Ereignisse der Diagrammtools.

- `__getattr__(name)`
- `__dir__()`

### `writer/werkzeugleisten/diagramm/aktionen/ereignisse.py`

Ereignisse des Frameworks für die Diagrammtools in der Oberfläche: Meldungen in die Statuszeile, die Seitenleiste „Formatierung“ öffnen.

- **class `DiagrammEreignisse`**
  - `_dg_meldung(e)`
  - `_dg_oeffnen(e)`

## `writer/werkzeugleisten/diagramm/band`

### `writer/werkzeugleisten/diagramm/band/__init__.py`

Reiter „Diagrammtools“ und sein Anschluss ans Framework.

- `__getattr__(name)`
- `__dir__()`

### `writer/werkzeugleisten/diagramm/band/anschluss.py`

Anschluss der Bedienelemente der Diagrammtools an das Framework: liefert die Befehle des Frameworks für das gewählte Diagramm und verbindet

- **class `DiagrammAnschluss`**
  - `_dfw(anzeige)` — Die Befehle des Frameworks für den aktuellen Editor (``None`` ohne Dokument); die Ereignisse landen in diesem Fenster.
  - `_dg_tabelle_entfernen(pfad)` — Die Arbeitsdatei einer beendeten Verbindung zum Tabellenprogramm entfernen.
  - `_dg_aktion(aktion)` — Die Aktion eines Menüeintrags oder einer Kachel ausführen (``element:legende:rechts``, ``typ:linie``, ``optionen:gitter``).

### `writer/werkzeugleisten/diagramm/band/kontext_reiter.py`

Kontext-Reiter „Diagrammtools“ nach der Vorlage (erscheint bei markiertem Diagramm, Kontext ``diagramm``).


## `writer/werkzeugleisten/gruppen`

### `writer/werkzeugleisten/gruppen/__init__.py`

Gruppenübersicht der Reiter (Gruppen-Icons vor den Befehlen einer Gruppe).


### `writer/werkzeugleisten/gruppen/gruppen_icons.py`

Gruppenübersicht eines Reiters: je Gruppe ein Eintrag (Name und Symbol) für das Gruppen-Icon.

- `hat_uebersicht(reiter)` — Ob der Reiter zuerst seine Gruppen als Icons zeigt.
- `_symbol(gruppe)` — Das Symbol der Gruppe: das eigene (``symbol``), sonst das ihres ersten Knopfes.
- `kacheln(gruppe)` — Die Gruppe für das Gruppendetail: jeder Knopf als große Kachel (Symbol oben, Text darunter), alle nebeneinander in der Reihenfolge der Gruppe.
- `uebersicht(reiter)` — Die Gruppen-Icons des Reiters in der Reihenfolge seiner Gruppen; ``kachel`` im Gruppeneintrag nennt eine eigene Beschriftung.

## `writer/werkzeugleisten/kopffuss`

### `writer/werkzeugleisten/kopffuss/__init__.py`

Bedienelemente der Funktion „Kopf- und Fußzeile“ (nur Qt): Reiter, Band-Befehle, Optionenfenster, Höhenfelder.


## `writer/werkzeugleisten/kopffuss/aktionen`

### `writer/werkzeugleisten/kopffuss/aktionen/__init__.py`


### `writer/werkzeugleisten/kopffuss/aktionen/ereignisse.py`

Ereignisse des Frameworks für „Kopf- und Fußzeile“ in der Oberfläche: Meldungen in die Statusleiste, Fenster und Dialoge öffnen.

- **class `KopfFussEreignisse`**
  - `_kf_meldung(e)`
  - `_kf_oeffnen(e)`
  - `_kf_start(zone)`

### `writer/werkzeugleisten/kopffuss/aktionen/zustaende.py`

Zustände der Knöpfe im Reiter „Kopf- und Fußzeile“: gedrückt (``an_…``) und möglich (``kann_…``), gelesen vom Framework.

- **class `KopfFussZustaende`**
  - `kann_kfVerknuepfen()` — Grau auf der ersten Seite/im ersten Abschnitt: dort gibt es keinen Vorgänger.
  - `an_kfVerknuepfen()`
  - `an_kopfVerknuepfen()`
  - `an_fussVerknuepfen()`
  - `an_geradeUngerade()`
  - `an_ersteSeiteAnders()`

## `writer/werkzeugleisten/kopffuss/band`

### `writer/werkzeugleisten/kopffuss/band/__init__.py`


### `writer/werkzeugleisten/kopffuss/band/anschluss.py`

Anschluss der Bedienelemente an das Framework: liefert die Befehle des Frameworks für den aktuellen Editor und verbindet dessen Ereignisse mit dem Fenster.

- **class `KopfFussAnschluss`**
  - `_fw()` — Die Befehle des Frameworks für den aktuellen Editor (``None`` ohne Dokument); die Ereignisse landen in diesem Fenster.
  - `_kf_aktion(aktion)`

### `writer/werkzeugleisten/kopffuss/band/kontext_reiter.py`

Kontext-Reiter „Kopf- und Fußzeile“ nach der Vorlage: Gruppen ohne Namen, Klappen für Kopfzeile, Fußzeile, Seitenzahl,


## `writer/werkzeugleisten/reiter`

### `writer/werkzeugleisten/reiter/__init__.py`

Die Reiter des Menübands (Datei, Start, Einfügen, Seitenlayout, Verweise, Überprüfen, Schreibhilfe, Ansicht).

- `__getattr__(name)`
- `__dir__()`

### `writer/werkzeugleisten/reiter/abschnitt_reiter.py`

Reiter „Abschnitt“ in der Anordnung der Vorlage.

- `bauen(register)`

### `writer/werkzeugleisten/reiter/baustein.py`

Baustein für die Reiterbeschreibungen: ein Knopf als Wörterbuch.

- `k(symbol, name, tun, gross, **kw)`
- `anordnen_knopf(art, name, **kw)` — Ein Knopf der Gruppe „Anordnen“ (``art``: drehen, gruppieren, ausrichten, umbruch, vorn, hinten, ebene, objekte, auswahlbereich); ``name`` und ``gross``/``text`` je Reiter.
- `anordnen_gruppe(*knoepfe)` — Die Gruppe „Anordnen“ der Kontext-Reiter.
- `alle(tab)` — Alle Knöpfe eines Reiters aus register.json nach Namen.
- `uebrige(tab, benutzt)` — Knöpfe des Reiters, die in der neuen Anordnung noch nicht vorkommen (damit keine Funktion verloren geht).

### `writer/werkzeugleisten/reiter/datei_reiter.py`

Reiter „Datei“ (die Backstage-Ansicht ersetzt das Band; die Gruppen bleiben als Vorlage für Menüs und Symbolleisten).

- `bauen(register)`

### `writer/werkzeugleisten/reiter/einfuegen_reiter.py`

Reiter „Einfügen“ in der Anordnung der Vorlagen (Ordner einfuegen/): Deckblatt, Leere Seite ▾, Umbrüche ▾, Tabelle ▾,

- `bauen(register)`

### `writer/werkzeugleisten/reiter/ki_reiter.py`

Reiter „Schreibhilfe“: Lesen, Prüfen, Beim Schreiben, Vorlesen, Sprache, Bausteine, KI und Anzeigen — jede Funktion einmal, jede mit eigenem Symbol.

- `_knoepfe(gruppe)` — Die Band-Knöpfe einer Gruppe: erst die kleinen, dann die großen.
- `_ki_knoepfe()` — KI: die vier Textbefehle (entwerfen, umformulieren, zusammenfassen, Text in Bild) stehen in einem Menü „Text mit KI“; Chat und Aktionen
- `_pruefen_menue(e)` — Das eine Prüfmenü: wann geprüft wird (F7), gründlich, mit KI (F8), Hilfen.
- `bauen(register)`

### `writer/werkzeugleisten/reiter/layout_reiter.py`

Reiter „Seitenlayout“ in der Anordnung der Vorlage: Designs, Ränder mit den vier Maßfeldern, Seite einrichten

- `bauen(register)`

### `writer/werkzeugleisten/reiter/start_leiste.py`

Kompakte Arbeitsleiste des Reiters „Start“: eine Zeile mit den häufigen Befehlen und zwei benannten Klappen „Zeichen“ und „Absatz“.

- `im_menue(knopf)` — Derselbe Knopf als Menüzeilen: sein Befehl, seine Klappe als Untermenü oder sein eigenes Menü.
- `_knoepfe(gruppe)`
- `_sammelknopf(name, nach_namen, nach_gruppe, benutzt)` — Mehrere Befehle des Reiters hinter einem Knopf der Zeile; bei „Zeichen“ und „Absatz“ am Ende das Fenster der Gruppe.
- `arbeitsleiste(gruppen)` — ``zeile``: die Einträge der Leiste (Knöpfe mit ``im_menue``, Felder, Trenner); ``mehr``: der Überlaufknopf für ausgeblendete Knöpfe;

### `writer/werkzeugleisten/reiter/start_reiter.py`

Reiter „Start“ in der Anordnung der Vorlage.

- `bauen(start)` — Reiter Start in der Anordnung der Vorlage: Zwischenablage (Einfügen, Ausschneiden/Kopieren, Format übertragen), Schriftart mit

## `writer/werte`

### `writer/werte/__init__.py`

Tür des Pakets ``writer.werte``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

- `__getattr__(name)`
- `__dir__()`

### `writer/werte/einheiten.py`

Maßeinheiten für die Oberfläche: Millimeter und Bildpunkte (96 dpi), über das Framework.

- `px_je_mm()` — Bildpunkte je Millimeter (96 dpi).
- `mm_zu_px(mm)`
- `px_zu_mm(px)`

### `writer/werte/farben.py`

Die Grundfarben des Programms für die Oberfläche: eine unveränderliche Kopie der Werte des Kerns (Name → Farbwert).

- `grundfarben()` — Name → Wert (Farbtext, ``None``, Folgen als Tupel, Tafeln als schreibgeschützte Wörterbücher) aller Grundfarben.

### `writer/werte/fehler.py`

Fehler, die die Oberfläche gemeldet bekommt: eigene Typen dieser Schicht (Fehler des Kerns und des Frameworks werden vorher gefangen und übersetzt).

- **class `Dateifehler`**(Exception) — Datei nicht lesbar oder nicht schreibbar — der Text ist für Anwender gedacht.
- **class `Bildfehler`**(ValueError) — Bilddatei nicht verwendbar; die Meldung ist für den Benutzer.
- **class `KennwortNoetig`**(Dateifehler) — Das Dokument ist verschlüsselt; ohne (richtiges) Kennwort lässt es sich nicht öffnen. ``falsch``: ein Kennwort war angegeben, stimmt aber nicht.
  - `__init__(falsch)`

### `writer/werte/geometrie.py`

Punkt und Rechteck der Oberfläche in Bildpunkten (96 dpi, Ursprung links oben, y wächst nach unten): eigene Werte, keine Objekte des Kerns.

- **class `Punkt`**(NamedTuple)
  - `translated(dx, dy)`
- **class `Rechteck`**(NamedTuple)
  - `left()`
  - `top()`
  - `right()`
  - `bottom()`
  - `contains(punkt)` — Liegt der Punkt im Rechteck? Links und oben gehören dazu, rechts und unten nicht.
  - `translated(dx, dy)`
  - `adjusted(left, top, right, bottom)` — Kanten verschieben (wie Qt): positive Werte rücken die Kante nach rechts bzw. unten.
- **class `Groesse`**(NamedTuple)
- **class `Raender`**(NamedTuple)
- **class `Vektorpfad`**(NamedTuple) — Ein Umriss als Pfadanweisungen ohne Qt: ``("M", x, y)``, ``("L", x, y)``, ``("C", x1, y1, x2, y2, x, y)``, ``("Q", …)``, ``("Z",)``,

### `writer/werte/stellen.py`

Textstelle und Bereich der Oberfläche: eigene Werte (Absatz-Id und Zeichenstelle), keine Objekte des Kerns.

- **class `Stelle`**(NamedTuple)
- **class `Bereich`**(NamedTuple)
  - `leer()`

### `writer/werte/werte.py`

Unveränderliche Werte für die Oberfläche: Was ``writer`` aus dem Framework weitergibt, geht als Kopie hinaus, nie als Objekt des Frameworks.

- `unveraenderlich(wert)` — Unveränderliche Kopie: Listen und Tupel als Tupel, Wörterbücher als schreibgeschützte Sicht, Mengen als ``frozenset``.
- `eigene_kopie(wert)` — Eigene, veränderbare Kopie der Oberfläche aus einem festen Wert des Frameworks (gleiche Gestalt wie im Kern).

