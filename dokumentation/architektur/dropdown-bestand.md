# Dropdown-Bestand

Alle Dropdown-Bausteine liegen im Paket `src/vcl/oberflaeche/widgets/menues/dropdown/`; Regeln und Pyramide stehen in `dokumentation/entwicklung/baukasten.md`.

## Klassen (Baustein → Basis → Datei)

| Klasse | Basis | Datei |
|---|---|---|
| `FlacheReiterLeiste` | QTabBar, ReiterDropdown | `vcl/oberflaeche/widgets/bausteine/interaktion/felder/menuefelder/flache_reiter_leiste.py` |
| `UeberlaufLeiste` | QTabBar, ReiterUeberlauf | `vcl/oberflaeche/widgets/bausteine/interaktion/felder/menuefelder/ueberlauf_leiste.py` |
| `VorschauCombo` | Auswahlfeld | `vcl/oberflaeche/widgets/bausteine/symbole/bauteile/leisten/live_vorschau.py` |
| `VorschauFontCombo` | Schriftauswahl | `vcl/oberflaeche/widgets/bausteine/symbole/bauteile/leisten/live_vorschau.py` |
| `SeitenzahlPanel` | MenueListe | `vcl/oberflaeche/widgets/dokumentansicht/kopffuss/seitenzahl_panel.py` |
| `FarbPalette` | MenueListe | `vcl/oberflaeche/widgets/menues/dropdown/auswahl/farben/farb_palette.py` |
| `RahmenMenue` | MenueListe | `vcl/oberflaeche/widgets/menues/dropdown/auswahl/rahmen/rahmen_menue.py` |
| `RasterAuswahl` | MenueListe | `vcl/oberflaeche/widgets/menues/dropdown/auswahl/raster_auswahl.py` |
| `SymbolWahl` | DropdownTaste | `vcl/oberflaeche/widgets/menues/dropdown/auswahl/symbol_auswahl.py` |
| `ZellenRaster` | MenueListe | `vcl/oberflaeche/widgets/menues/dropdown/auswahl/zellen_raster.py` |
| `Auswahlfeld` | QComboBox, _Feldlaenge | `vcl/oberflaeche/widgets/menues/dropdown/auswahlfeld.py` |
| `DropdownKnopf` | QToolButton, _DropdownBasis | `vcl/oberflaeche/widgets/menues/dropdown/dropdown_knopf.py` |
| `DropdownTaste` | QPushButton, _DropdownBasis | `vcl/oberflaeche/widgets/menues/dropdown/dropdown_knopf.py` |
| `GalerieAuswahl` | MenueListe | `vcl/oberflaeche/widgets/menues/dropdown/galerie_auswahl.py` |
| `MenueListe` | PopupVerhalten, QMenu | `vcl/oberflaeche/widgets/menues/dropdown/menue_liste.py` |
| `MenueTafel` | PopupVerhalten, QFrame | `vcl/oberflaeche/widgets/menues/dropdown/menue_tafel.py` |
| `DiagrammPopup` | MenueListe | `vcl/oberflaeche/widgets/menues/dropdown/objektmenues/diagramm_popups.py` |
| `LayoutOptionen` | PopupVerhalten, QFrame | `vcl/oberflaeche/widgets/menues/dropdown/objektmenues/layout_optionen.py` |
| `_Auffrischend` | MenueListe | `vcl/oberflaeche/widgets/menues/dropdown/objektmenues/smartart_menues.py` |
| `PopupVerhalten` |  | `vcl/oberflaeche/widgets/menues/dropdown/popup_lage.py` |
| `Schriftauswahl` | QFontComboBox, _Feldlaenge | `vcl/oberflaeche/widgets/menues/dropdown/schriftauswahl.py` |
| `VoreinstellungMenue` | MenueListe | `vcl/oberflaeche/widgets/menues/dropdown/voreinstellung_menue.py` |
| `_ReiterLeiste` | UeberlaufLeiste | `vcl/oberflaeche/widgets/ribbon/band_bausteine.py` |
| `SymbolKnopf` | DropdownKnopf | `vcl/oberflaeche/widgets/seitenleisten/chat/chat_blase.py` |
| `ZoomKlappe` | MenueListe | `vcl/oberflaeche/widgets/statusleiste/zoomklappe.py` |

## Verwendung von `MenueListe(…` außerhalb des Pakets (91 Stellen in 56 Dateien)

- `vcl/oberflaeche/fenster/befehle/hauptreiter/datei.py`: 1
- `vcl/oberflaeche/fenster/befehle/hauptreiter/einfuegen_objekte.py`: 5
- `vcl/oberflaeche/fenster/befehle/hauptreiter/ki.py`: 3
- `vcl/oberflaeche/fenster/befehle/hauptreiter/serien.py`: 1
- `vcl/oberflaeche/fenster/befehle/hauptreiter/text_absatz.py`: 1
- `vcl/oberflaeche/fenster/befehle/hauptreiter/textzeichen/dialoge.py`: 1
- `vcl/oberflaeche/fenster/befehle/hauptreiter/textzeichen/klappen.py`: 5
- `vcl/oberflaeche/fenster/befehle/kontextreiter/bildtools.py`: 1
- `vcl/oberflaeche/fenster/befehle/kontextreiter/diagrammtools.py`: 2
- `vcl/oberflaeche/fenster/befehle/kontextreiter/formtools.py`: 1
- `vcl/oberflaeche/fenster/befehle/kontextreiter/kontext.py`: 1
- `vcl/oberflaeche/fenster/befehle/kontextreiter/tabellen.py`: 1
- `vcl/oberflaeche/fenster/befehle/kontextreiter/tabellen_format.py`: 3
- `vcl/oberflaeche/fenster/befehle/kontextreiter/zeichentools.py`: 3
- `vcl/oberflaeche/fenster/dateien/dateien_reiter.py`: 1
- `vcl/oberflaeche/fenster/fenster/fenster_verwaltung.py`: 1
- `vcl/oberflaeche/widgets/bausteine/interaktion/felder/menuefelder/flache_reiter_leiste.py`: 1
- `vcl/oberflaeche/widgets/bausteine/interaktion/felder/menuefelder/flache_reiter_leiste_hilfen.py`: 1
- `vcl/oberflaeche/widgets/dialoge/dokument/eingabe_fenster.py`: 1
- `vcl/oberflaeche/widgets/dialoge/formatierung/objekt_format_panel.py`: 1
- `vcl/oberflaeche/widgets/dialoge/formatvorlagen/formatvorlage_dialog.py`: 1
- `vcl/oberflaeche/widgets/dialoge/optionen_seiten/befehle.py`: 1
- `vcl/oberflaeche/widgets/dokumentansicht/ansicht/absatz_symbol.py`: 1
- `vcl/oberflaeche/widgets/dokumentansicht/bearbeitung/editor_anmerkungen.py`: 1
- `vcl/oberflaeche/widgets/dokumentansicht/bearbeitung/freie_bilder_knoepfe.py`: 1
- `vcl/oberflaeche/widgets/dokumentansicht/dokumentfenster/navigation/aenderungen.py`: 1
- `vcl/oberflaeche/widgets/dokumentansicht/dokumentfenster/navigation/kommentare.py`: 1
- `vcl/oberflaeche/widgets/dokumentansicht/dokumentfenster/navigation/ueberschriften.py`: 1
- `vcl/oberflaeche/widgets/dokumentansicht/dokumentfenster/suchen_feld.py`: 4
- `vcl/oberflaeche/widgets/dokumentansicht/kopffuss/absatz_knopf.py`: 1
- `vcl/oberflaeche/widgets/dokumentansicht/kopffuss/kopffuss_leiste.py`: 1
- `vcl/oberflaeche/widgets/menues/befehle/befehlsliste.py`: 1
- `vcl/oberflaeche/widgets/menues/kontext/kontextmenue.py`: 2
- `vcl/oberflaeche/widgets/menues/kontext/mini_leiste.py`: 3
- `vcl/oberflaeche/widgets/ribbon/band_knoepfe.py`: 1
- `vcl/oberflaeche/widgets/ribbon/band_stile.py`: 1
- `vcl/oberflaeche/widgets/ribbon/bearbeiten/aktionen/klappen.py`: 3
- `vcl/oberflaeche/widgets/ribbon/diagramm/aktionen/klappen.py`: 1
- `vcl/oberflaeche/widgets/ribbon/einfuegen/aktionen/bausteine.py`: 1
- `vcl/oberflaeche/widgets/ribbon/einfuegen/aktionen/dateien.py`: 2
- `vcl/oberflaeche/widgets/ribbon/einfuegen/aktionen/seiten.py`: 2
- `vcl/oberflaeche/widgets/ribbon/einfuegen/aktionen/textfelder.py`: 1
- `vcl/oberflaeche/widgets/ribbon/kopffuss/aktionen/klappen.py`: 1
- `vcl/oberflaeche/widgets/ribbon/seitenlayout/aktionen/aktionen.py`: 1
- `vcl/oberflaeche/widgets/ribbon/seitenlayout/aktionen/klappen.py`: 3
- `vcl/oberflaeche/widgets/ribbon/texttools/aktionen/absatz.py`: 1
- `vcl/oberflaeche/widgets/ribbon/texttools/aktionen/schrift.py`: 2
- `vcl/oberflaeche/widgets/ribbon/texttools/aktionen/stile.py`: 1
- `vcl/oberflaeche/widgets/ribbon/texttools/aktionen/verknuepfung.py`: 2
- `vcl/oberflaeche/widgets/ribbon/ueberpruefen/aktionen/klappen_markup.py`: 3
- `vcl/oberflaeche/widgets/ribbon/ueberpruefen/aktionen/klappen_pruefen.py`: 4
- `vcl/oberflaeche/widgets/ribbon/verweise/aktionen/klappen.py`: 1
- `vcl/oberflaeche/widgets/seitenleisten/chat/chat_blase.py`: 1
- `vcl/oberflaeche/widgets/seitenleisten/chat/chat_eingabe.py`: 2
- `vcl/oberflaeche/widgets/seitenleisten/panel/ki_panel.py`: 1
- `vcl/oberflaeche/widgets/seitenleisten/panel/seitenleiste.py`: 1

## Verwendung von `Auswahlfeld(…` außerhalb des Pakets (132 Stellen in 66 Dateien)

- `vcl/oberflaeche/widgets/bausteine/interaktion/felder/menuefelder/mass_feld.py`: 1
- `vcl/oberflaeche/widgets/bausteine/interaktion/felder/menuefelder/regler.py`: 1
- `vcl/oberflaeche/widgets/bausteine/rahmen/linien/linien.py`: 2
- `vcl/oberflaeche/widgets/dialoge/dokument/druck_dialog.py`: 3
- `vcl/oberflaeche/widgets/dialoge/dokument/druckvorschau.py`: 1
- `vcl/oberflaeche/widgets/dialoge/dokument/layout_dialog.py`: 1
- `vcl/oberflaeche/widgets/dialoge/dokument/pdf_export.py`: 1
- `vcl/oberflaeche/widgets/dialoge/dokument/positionen.py`: 1
- `vcl/oberflaeche/widgets/dialoge/dokument/sortieren_dialog.py`: 3
- `vcl/oberflaeche/widgets/dialoge/dokument/speichern_fenster.py`: 2
- `vcl/oberflaeche/widgets/dialoge/einfuegen/datum_dialog.py`: 2
- `vcl/oberflaeche/widgets/dialoge/einfuegen/diagramm_fenster.py`: 1
- `vcl/oberflaeche/widgets/dialoge/einfuegen/einfuegen_dialoge.py`: 2
- `vcl/oberflaeche/widgets/dialoge/einfuegen/felder_dialog.py`: 1
- `vcl/oberflaeche/widgets/dialoge/einfuegen/form_dialog.py`: 2
- `vcl/oberflaeche/widgets/dialoge/einfuegen/formular_dialog.py`: 1
- `vcl/oberflaeche/widgets/dialoge/einfuegen/hyperlink_dialog.py`: 1
- `vcl/oberflaeche/widgets/dialoge/einfuegen/seitenzahl_dialog.py`: 4
- `vcl/oberflaeche/widgets/dialoge/einfuegen/smart_art_dialog.py`: 2
- `vcl/oberflaeche/widgets/dialoge/einfuegen/sonderzeichen_dialog.py`: 2
- `vcl/oberflaeche/widgets/dialoge/einfuegen/wasserzeichen_fenster.py`: 6
- `vcl/oberflaeche/widgets/dialoge/einfuegen/word_art_dialog.py`: 4
- `vcl/oberflaeche/widgets/dialoge/formatierung/absatz_dialog.py`: 5
- `vcl/oberflaeche/widgets/dialoge/formatierung/objekt_format_panel.py`: 2
- `vcl/oberflaeche/widgets/dialoge/formatierung/rahmen_seite.py`: 3
- `vcl/oberflaeche/widgets/dialoge/formatierung/ruby_dialog.py`: 1
- `vcl/oberflaeche/widgets/dialoge/formatierung/schattierung_seite.py`: 2
- `vcl/oberflaeche/widgets/dialoge/formatierung/schriftart_dialog.py`: 6
- `vcl/oberflaeche/widgets/dialoge/formatierung/seiten_optionen_dialog.py`: 1
- `vcl/oberflaeche/widgets/dialoge/formatierung/text_format.py`: 1
- `vcl/oberflaeche/widgets/dialoge/formatierung/text_fuellarten_mixin.py`: 2
- `vcl/oberflaeche/widgets/dialoge/formatierung/texteffekt_panel.py`: 2
- `vcl/oberflaeche/widgets/dialoge/formatierung/textfeld_abschnitt.py`: 2
- `vcl/oberflaeche/widgets/dialoge/formatvorlagen/formatvorlage_dialog.py`: 3
- `vcl/oberflaeche/widgets/dialoge/ki/ki_aktions_dialoge.py`: 5
- `vcl/oberflaeche/widgets/dialoge/ki/ki_modelle_dialoge_hilfen.py`: 2
- `vcl/oberflaeche/widgets/dialoge/ki/modell_zuweisung.py`: 1
- `vcl/oberflaeche/widgets/dialoge/ki/websuche_panel.py`: 1
- `vcl/oberflaeche/widgets/dialoge/lesen_hilfe/lesehilfe_dialog.py`: 1
- `vcl/oberflaeche/widgets/dialoge/lesen_hilfe/silben_dialog.py`: 2
- `vcl/oberflaeche/widgets/dialoge/listen/gliederung_anpassen_dialog.py`: 4
- `vcl/oberflaeche/widgets/dialoge/listen/liste_dialog_hilfen.py`: 1
- `vcl/oberflaeche/widgets/dialoge/optionen_seiten/befehle.py`: 1
- `vcl/oberflaeche/widgets/dialoge/optionen_seiten/datei.py`: 1
- `vcl/oberflaeche/widgets/dialoge/optionen_seiten/gemeinsam.py`: 3
- `vcl/oberflaeche/widgets/dialoge/optionen_seiten/ki_seite.py`: 3
- `vcl/oberflaeche/widgets/dialoge/seite/dokument_dialoge.py`: 3
- `vcl/oberflaeche/widgets/dialoge/sendungen/etiketten_dialog.py`: 2
- `vcl/oberflaeche/widgets/dialoge/sendungen/umschlag_dialog.py`: 1
- `vcl/oberflaeche/widgets/dialoge/sendungen/zuordnen_dialog.py`: 1
- `vcl/oberflaeche/widgets/dialoge/tabellen/tabellen_eigenschaften_dialog.py`: 3
- `vcl/oberflaeche/widgets/dialoge/verweise/beschriftung_dialog.py`: 2
- `vcl/oberflaeche/widgets/dialoge/verweise/indexeintrag_dialog.py`: 1
- `vcl/oberflaeche/widgets/dialoge/verweise/inhaltsverzeichnis_dialog.py`: 1
- `vcl/oberflaeche/widgets/dialoge/verweise/nummerierung_dialog.py`: 1
- `vcl/oberflaeche/widgets/dialoge/verweise/quelle_dialog.py`: 1
- `vcl/oberflaeche/widgets/dialoge/verweise/querverweis_dialog.py`: 2
- `vcl/oberflaeche/widgets/dokumentansicht/dokumentfenster/suchen_feld.py`: 2
- `vcl/oberflaeche/widgets/menues/kontext/mini_leiste.py`: 2
- `vcl/oberflaeche/widgets/objektwerkzeuge/bild/bild_export.py`: 2
- `vcl/oberflaeche/widgets/objektwerkzeuge/diagramme/diagramm_format_bausteine.py`: 1
- `vcl/oberflaeche/widgets/ribbon/ueberpruefen/felder/felder.py`: 1
- `vcl/oberflaeche/widgets/ribbon/werkzeugleisten.py`: 3
- `vcl/oberflaeche/widgets/seitenleisten/chat/chat_eingabe.py`: 1
- `vcl/oberflaeche/widgets/seitenleisten/panel/seitenleiste.py`: 1
- `vcl/oberflaeche/widgets/seitenleisten/vorlagen/formatvorlagen_bereich.py`: 2

## Verwendung von `Schriftauswahl(…` außerhalb des Pakets (7 Stellen in 7 Dateien)

- `vcl/oberflaeche/widgets/dialoge/einfuegen/wasserzeichen_fenster.py`: 1
- `vcl/oberflaeche/widgets/dialoge/formatierung/ruby_dialog.py`: 1
- `vcl/oberflaeche/widgets/dialoge/formatierung/schriftart_dialog.py`: 1
- `vcl/oberflaeche/widgets/dialoge/formatierung/text_format.py`: 1
- `vcl/oberflaeche/widgets/objektwerkzeuge/diagramme/diagramm_text_panel.py`: 1
- `vcl/oberflaeche/widgets/ribbon/band_gruppen.py`: 1
- `vcl/oberflaeche/widgets/ribbon/werkzeugleisten.py`: 1

## Verwendung von `DropdownKnopf(…` außerhalb des Pakets (9 Stellen in 8 Dateien)

- `vcl/oberflaeche/widgets/bausteine/zustaende/geruest/aufbau/panel_rahmen.py`: 1
- `vcl/oberflaeche/widgets/dokumentansicht/ansicht/absatz_symbol.py`: 1
- `vcl/oberflaeche/widgets/menues/kontext/mini_leiste.py`: 2
- `vcl/oberflaeche/widgets/ribbon/band_gruppen.py`: 1
- `vcl/oberflaeche/widgets/ribbon/band_knoepfe.py`: 1
- `vcl/oberflaeche/widgets/ribbon/ueberpruefen/felder/felder.py`: 1
- `vcl/oberflaeche/widgets/ribbon/werkzeugleisten.py`: 1
- `vcl/oberflaeche/widgets/seitenleisten/panel/schreibhilfe/format.py`: 1

## Verwendung von `DropdownTaste(…` außerhalb des Pakets (4 Stellen in 4 Dateien)

- `vcl/oberflaeche/widgets/bausteine/interaktion/felder/menuefelder/flache_reiter_leiste.py`: 1
- `vcl/oberflaeche/widgets/dialoge/formatvorlagen/formatvorlage_dialog.py`: 1
- `vcl/oberflaeche/widgets/dialoge/optionen_seiten/befehle.py`: 1
- `vcl/oberflaeche/widgets/dokumentansicht/dokumentfenster/suchen_feld.py`: 1

## Verwendung von `menue_setzen(…` außerhalb des Pakets (19 Stellen in 17 Dateien)

- `vcl/oberflaeche/widgets/bausteine/interaktion/felder/menuefelder/flache_reiter_leiste.py`: 1
- `vcl/oberflaeche/widgets/bausteine/zustaende/geruest/aufbau/panel_rahmen.py`: 1
- `vcl/oberflaeche/widgets/dialoge/formatvorlagen/formatvorlage_dialog.py`: 1
- `vcl/oberflaeche/widgets/dialoge/optionen_seiten/befehle.py`: 1
- `vcl/oberflaeche/widgets/dokumentansicht/ansicht/absatz_symbol.py`: 1
- `vcl/oberflaeche/widgets/dokumentansicht/dokumentfenster/suchen_feld.py`: 1
- `vcl/oberflaeche/widgets/menues/dropdown/auswahl/symbol_auswahl.py`: 1
- `vcl/oberflaeche/widgets/menues/dropdown/dropdown_knopf.py`: 1
- `vcl/oberflaeche/widgets/menues/kontext/mini_leiste.py`: 2
- `vcl/oberflaeche/widgets/ribbon/band_gruppen.py`: 1
- `vcl/oberflaeche/widgets/ribbon/band_knoepfe.py`: 1
- `vcl/oberflaeche/widgets/ribbon/ueberpruefen/felder/felder.py`: 1
- `vcl/oberflaeche/widgets/ribbon/werkzeugleisten.py`: 1
- `vcl/oberflaeche/widgets/seitenleisten/chat/chat_blase.py`: 1
- `vcl/oberflaeche/widgets/seitenleisten/chat/chat_eingabe.py`: 2
- `vcl/oberflaeche/widgets/seitenleisten/panel/ki_panel.py`: 1
- `vcl/oberflaeche/widgets/seitenleisten/panel/schreibhilfe/format.py`: 1
