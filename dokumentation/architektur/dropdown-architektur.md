# Dropdown-Architektur: Übersicht und Maßnahmen

Diese Übersicht beruht darauf, dass die Aufrufketten im Code tatsächlich nachverfolgt wurden, eine Textsuche allein reicht dafür nicht. Die genauen Stellenzahlen stehen in `dokumentation/architektur/dropdown-bestand.md`, das `werkzeuge/pruefungen/dropdown_bestand.py` erzeugt.

## 1. Die vier Stufen

Jede Stufe baut auf der vorherigen auf.

| Stufe | Quelle | Datei |
|---|---|---|
| 1 Öffnungsverhalten (Lage in Fenster und Bildschirm) | `PopupVerhalten`, `popup_klemmen` | `vcl/qt/widgets/menues/dropdown/popup_lage.py` |
| 2 Maße (Zeilenhöhe, Feldhöhe, Breiten, Kacheln) | Konstanten `DROPDOWN_*`, `PADDING_MENUE*` | `vcl/qt/widgets/bausteine/abstaende/mass.py` |
| 3 Aussehen (Farbe, Rand, Radius, Pfeil, Auswahl, Zeilen, Kacheln, Popup-Rahmen) | Themenregeln, Eigenschaften `variante`, `dropdownZeile`, `dropdownKachel`, `dropdownFenster`, `dropdownTitel`, `dropdownKopf`, `dropdownLink` | `vcl/qt/widgets/bausteine/farben/thema/thema.py` |
| 4 Bausteine | siehe Abschnitt 2 | `vcl/qt/widgets/menues/dropdown/` |

## 2. Komponenten, Basis, Quelle von Design und Konfiguration

| Baustein | Basis | Design aus | Maße aus |
|---|---|---|---|
| `MenueListe` (und alle Menüs, Untermenüs, Kontextmenüs) | `PopupVerhalten`, `QMenu` | Thema `QMenu…` | `PADDING_MENUE_GLOBAL`, `PADDING_MENUEEINTRAG_GLOBAL` |
| `MenueListe.kompakt()` | wie oben, Eigenschaft `variante="kompakt"` | Thema `QMenu[variante="kompakt"]` | `PADDING_MENUE_KOMPAKT`, `PADDING_MENUEEINTRAG_KOMPAKT` |
| `RasterAuswahl`, `GalerieAuswahl`, `FarbPalette`, `ZellenRaster`, `VoreinstellungMenue`, `RahmenMenue`, `DiagrammPopup`, `_Auffrischend` (SmartArt) | `MenueListe` | Thema (Zeilen: `dropdownZeile`, Kacheln: `dropdownKachel`) | `mass.py` |
| `MenueTafel`, `LayoutOptionen` | `PopupVerhalten`, `QFrame` | Thema `QFrame[dropdownFenster]` | `mass.py` |
| `Auswahlfeld`, `Schriftauswahl` (und `VorschauCombo`, `VorschauFontCombo` im Band) | `QComboBox`, `QFontComboBox` | Thema `QComboBox…` | `DROPDOWN_HOEHE`, Feldlänge per Rolle |
| `DropdownKnopf`, `DropdownTaste` | `QToolButton`, `QPushButton` | Thema `QToolButton::menu-*` | `DROPDOWN_HOEHE`, `DROPDOWN_PFEIL_ZONE` |
| `KopfDropdown` | `QToolButton` | eigenes Zeichnen mit `HOEHE_KOPFDROPDOWN` | `mass.py` |
| Überlaufmenü „•••“ (`FlacheReiterLeiste`, `_ReiterLeiste`) | `MenueListe` | Thema | `mass.py` |

Aufrufstellen: 91 × `MenueListe(`, 132 × `Auswahlfeld(`, 7 × `Schriftauswahl(`, 9 × `DropdownKnopf(`, 4 × `DropdownTaste(` außerhalb des Pakets (Band, Seitenleiste, Mini-Leiste, Dokument, Dialoge, Befehle). Außerhalb des Pakets wird kein rohes `QMenu`, keine `QComboBox` und kein `addMenu("Text")` angelegt. Darüber wacht der lokale Test `tests/oberflaeche/test_popup_lage.py`. Den aktuellen Bestand schreibt `werkzeuge/pruefungen/dropdown_bestand.py` nach [dropdown-bestand.md](dropdown-bestand.md).

## 3. Abweichungen und Stand

| Abweichung | Stand |
|---|---|
| Lokale Stylesheets im Paket (Zeilentasten, Kacheln, Popup-Rahmen, Titel, Links, `kompakt()`) | behoben, Themenregeln mit Eigenschaften; Wächter: kein `setStyleSheet` im Paket |
| Eigener Menü-Pfeil und Menü-Knopf der Mini-Leiste | behoben, Rahmen und Knopfabstand im Thema |
| Doppeltes `menu-indicator` in Seitenleiste, Kopf-/Fußzeile, Absatz-Symbol | behoben |
| Feste Zahlen für Kacheln, Raster, Farbfelder im Paket | behoben, in `mass.py` |
| Zwei Menü-Paddings ohne Erklärung (`PADDING_MENUE` / `_GLOBAL`) | geklärt: Standard und Variante „kompakt“, umbenannt |
| Liste des Auswahlfelds ohne Ecken- und Eintragsradius wie `QMenu` | behoben im Thema; Innenabstand bewusst offen (Listenhöhe in `popup_begrenzen` ist fest gerechnet) |
| Dokument-Leisten (Kopf-/Fußzeile, Tabellengriffe, Absatz-Symbol) mit eigenen Stylesheets | behoben: Eigenschaft `papierKnopf` und Regel `#kfLeiste QToolButton` im Thema (Papierfarben als Tokens) |
| Zeichenmaße in Zeichenroutinen (`galerie_auswahl.py`, Vorschaubild der Diagramme) | bewusst offen: keine Gestaltungsregeln, sondern Geometrie |
| Unterschiedliches Aussehen der Auswahlfelder (Bildschirmfotos) | im aktuellen Stand gemessen: alle `Auswahlfeld` im Fenster haben Höhe 36 und gleiche Pixel (dunkel, Mint). Wächter `test_auswahlfelder_sehen_ueberall_gleich_aus` prüft das in drei Themen und drei Zusammenhängen. Die Fotos stammen vermutlich von einem älteren Stand, sicher ist das aber nicht. |

## 4. Offen

Offen ist noch der Innenabstand der Auswahlfeld-Liste. Er hängt an der Rechnung für die Listenhöhe in `popup_begrenzen`. Die Maße in den Zeichenroutinen bleiben bewusst, wie sie sind, weil es dort um Geometrie geht und nicht um Gestaltungsregeln.
