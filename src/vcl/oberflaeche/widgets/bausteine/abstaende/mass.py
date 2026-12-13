"""Zentrale Maße der gemeinsamen Bausteine und Fenster — benannte Konstanten nach Rolle, damit gleiche Werte nur einmal stehen.

Fensterteile (dialoge/, hauptfenster/, backstage.py) und Baukasten holen Radien, Symbolgrößen, Höhen, Breiten, Ränder und Abstände von hier."""
from __future__ import annotations

RADIUS_KLEIN = 4     # kleine Elemente
RADIUS_MITTEL = 8    # Zeilen, kompakte Karten
RADIUS_KARTE = 10    # Karte
RADIUS_CHIP = 11     # Auswahl-Chip, grüner Schalter-Chip

ICON_KLEIN = 14      # Aufklapp-Pfeile
ICON_NORMAL = 16     # Symbol in Panel-Knöpfen
ICON_GROSS = 18      # große Symbole
SYMBOL_RASTERFAKTOR = 2   # gezeichnete Symbole in doppelter Auflösung rastern: bei Bildschirmskalierung (z. B. 120 %) scharf statt hochgezogen

# Eckenradien (Fortsetzung)
RADIUS_MARKE = 3
RADIUS_EINTRAG = 5
RADIUS_FELD = 6
RADIUS_STUFE = 13
RADIUS_PILLE = 15
RADIUS_KAPSEL = 13   # „an/aus“-Kapsel (halbe Höhe)

# Symbolgrößen (Fortsetzung)
ICON_MITTEL = 22
ICON_LISTE = 24
ICON_KNOPF_GROSS = 28
ICON_KACHEL = 32
ICON_ASSISTENT = 26   # KI-Plus in der rechten Schiene
ICON_VORSCHAU = 40    # Symbole in der Auswahl-Vorschau

HOEHE_ZEILE_SONDER = 27     # Zeile in den Sonderzeichen-Listen
HOEHE_ZELLE_SONDER = 30     # Zelle des Sonderzeichen-Rasters

# Schriftgrößen in pt (Stylesheets)
SCHRIFT_KLEIN = 8
SCHRIFT_HINWEIS = 9
SCHRIFT_LISTE = 11
SCHRIFT_UEBERSCHRIFT_KLEIN = 14
SCHRIFT_VORSCHAU = 15
SCHRIFT_UEBERSCHRIFT = 17
SCHRIFT_UEBERSETZUNG = {"klein": SCHRIFT_HINWEIS, "normal": SCHRIFT_LISTE, "gross": SCHRIFT_VORSCHAU}   # Textfelder der Übersetzung (⋯ ▸ Schriftgröße)

# Dashboard-Seiten (Datei-Ansicht, Optionen, Speichern-Fenster): großflächige Seiten, die größer gesetzt werden als die engen Seitenleisten
SCHRIFT_DASHBOARD_TEXT = 13        # Grundschrift der ganzen Seite (Beschriftungen, Felder, Knöpfe)
SCHRIFT_DASHBOARD_HINWEIS = 12     # Erklärzeilen unter Einstellungen
SCHRIFT_DASHBOARD_KLEIN = 11       # Gruppentitel der Kacheln, Plaketten
SCHRIFT_DASHBOARD_LISTE = 13       # Navigationslisten
SCHRIFT_DASHBOARD_TITEL = 20       # Seitenüberschrift
SCHRIFT_DASHBOARD_TITEL_KLEIN = 15 # Kopf „Optionen“, Titel im Speichern-Fenster

# Höhen (Felder, Knöpfe, Listen, Textbereiche)
HOEHE_FELD = 32
HOEHE_KNOPF = 34
HOEHE_KNOPF_GROSS = 36
BREITE_FELD_ZAHL = 80                # Feld mit einer Zahl (Datensatznummer im Band)
GROESSE_OBJEKTKACHEL_INNEN = 39      # Seitenlänge der Objektkachel im Menü „Deckblatt“ (Kante abzüglich Linie)
HOEHE_KNOPF_HOCH = 40
HOEHE_WAHLKARTE = 48
HOEHE_ZEILE_ZULETZT = 56
HOEHE_TEXT_KURZ = 60
HOEHE_TEXT_MITTEL = 80
HOEHE_TEXT_NORMAL = 90
HOEHE_EINGABE_TEXT = 110
HOEHE_VORSCHAU_KLEIN = 120
HOEHE_BEREICH_MITTEL = 150
HOEHE_LISTE_KURZ = 160
HOEHE_LISTE_MITTEL = 180
HOEHE_LISTE_ZIEL = 190
HOEHE_LISTE_HOCH = 200
HOEHE_LISTE_ANBIETER = 240
HOEHE_LISTE_BEFEHLE = 250
HOEHE_LISTE_REITER = 260
PANEL_HOEHE_ABZUG = 20      # Seitenleistenfenster in voller Höhe: abzüglich Knopfzeile
HOEHE_LISTE_KNOEPFE = 280
HOEHE_VORSCHAU_DIAGRAMM = 330
HOEHE_LESEFELD = 360

# Breiten
BREITE_NUMMER = 20
BREITE_KNOPF_PFEIL = 34
BREITE_KNOPF_KLEIN = 36
BREITE_SCHIENE = 48
BREITE_REGLER_MIN = 60
BREITE_SCHIENE_BESCHRIFTET = 80
BREITE_LISTE_ARTEN = 180
BREITE_NAMENSFELD = 190
BREITE_NAVIGATION_OPTIONEN = 250
BREITE_NAVIGATION_BACKSTAGE = 310
BREITE_LEISTE_NAVIGATION = 232       # Navigation einer Arbeitsfläche (Profil in ``zustaende/rollen.FLAECHEN``): bevorzugte Breite …
BREITE_LEISTE_NAVIGATION_MIN = 176   # … und so schmal darf sie bei wenig Platz werden
BREITE_LEISTE_INSPEKTOR = 320        # Inspektor einer Arbeitsfläche (Angaben zur Auswahl): bevorzugte Breite …
BREITE_LEISTE_INSPEKTOR_MIN = 240    # … und so schmal darf er werden
BREITE_AB_INSPEKTOR_DANEBEN = 680    # ab dieser Breite von Inhalt und Inspektor steht der Inspektor neben dem Inhalt, darunter unter ihm
BREITE_SEITENVORSCHAU = 210          # größte Breite einer Seitenvorschau; das Bild wird für diese Breite gesetzt
SEITENVERHAELTNIS_BLATT = (297, 210) # Höhe zu Breite eines Blattes (A4): Seitenvorschau ohne Bild
GROESSE_KACHEL_AKTION = (165, 112)   # Kachel mit großem Symbol und Text darunter (Schnellaktion)
GROESSE_KACHEL_DOKUMENT = (165, 132) # Kachel eines Dokuments (Symbol, Name, Datum)
HOEHE_LISTENZEILE = 42               # auswählbare Zeile einer Dokumentliste
ICON_KACHEL_GROSS = 56               # Symbol einer Kachel
ICON_LISTENZEILE = 28                # Symbol einer Listenzeile
PADDING_KACHEL = '8px'               # Innenabstand einer Kachel
BREITE_FELD_BACKSTAGE = 320
BREITE_SEITE_MIN = 520

BREITE_KACHEL_VORSCHAU = 64   # Vorschaukachel (Einfügen)

# Feste Größen (Breite, Höhe)
GROESSE_STUFE = (26, 26)
GROESSE_KNOPF_QUADRAT = (34, 34)
GROESSE_KNOPF_SCHIENE = (38, 38)
GROESSE_PLAKETTE = (40, 26)
GROESSE_SYMBOL_JETZT = (40, 40)
GROESSE_KNOPF_SILBE = (44, 26)
GROESSE_KNOPF_KACHEL = (52, 52)
GROESSE_SCHALTER = (56, 30)
GROESSE_KNOPF_SCHIENE_TEXT = (72, 54)
GROESSE_VORSCHAU_QUADRAT = (96, 96)
GROESSE_KNOPF_MIN = (100, 34)
PADDING_KNOPF_DASHBOARD_H = 14   # seitlicher Innenabstand aller Knöpfe der Dashboard-Seiten (senkrecht 0: die Höhe ist HOEHE_KNOPF)
BREITE_KNOPF_AKTION = 260   # Aktionsknöpfe der Dashboard-Seiten (Fertig, Exportieren, Zurück zum Dokument …): alle gleich breit
GROESSE_KACHEL_FOTO = (126, 76)   # Außenmaß einer Foto-Kachel (SmartArt)

# Zuschläge zu berechneten Größen
ZUGABE_KNOPF = 12
ZUGABE_RAHMEN = 2
ZUGABE_LISTE_ARTEN = 6
ZUGABE_KACHEL = 10
ZUGABE_LISTE = 8
ZUGABE_LISTE_SONDER = 4
ZUGABE_LISTE_KOPF = 24

# Ränder (links, oben, rechts, unten)  —  setContentsMargins(*RAND_…)
RAND_ABSCHNITT = (0, 6, 0, 8)   # Abschnitt einer Optionsseite
RAND_BACKSTAGE_SEITE = (44, 36, 44, 24)   # Seite der Backstage
RAND_BOX = (8, 8, 8, 8)   # Box mit gleichmäßigem Rand
RAND_BOX_KOMPAKT = (8, 6, 8, 6)   # kompakte Box
RAND_DIALOG_KI = (12, 12, 12, 8)   # Seite Name und KI
RAND_ERWEITERUNG_KARTE = (12, 10, 14, 10)   # Karte der Erweiterungen
RAND_FUSS_BACKSTAGE = (14, 8, 14, 12)   # Fußzeile der Backstage
RAND_DRUCK_STEUERUNG = (RAND_FUSS_BACKSTAGE[0], 0, RAND_FUSS_BACKSTAGE[2], 0)   # Steuerspalte des Druckmenüs: dieselben Seitenkanten wie Blattnavigation und Knopfzeile
RAND_FUSS_RECHTS = (24, 10, 24, 14)   # Fuß rechts (Backstage)
RAND_GITTER = (4, 4, 4, 4)   # Gitter mit kleinem Rand
RAND_HILFE_DIALOG = (24, 22, 24, 18)   # Hilfedialog
RAND_HILFE_FUSS = (12, 0, 12, 10)   # Fußleiste im Hilfefenster
RAND_HILFE_SEITE = (12, 0, 12, 0)   # Seitenränder im Hilfefenster
RAND_KARTE_ZEILE = (12, 10, 12, 10)   # Karte/Seite mit Innenrand
RAND_KEIN = (0, 0, 0, 0)   # kein Rand
RAND_KOPF_LINKS = (14, 10, 14, 10)   # Kopf der linken Fläche (Backstage)
RAND_PANEL_KOPF = (14, 8, 8, 8)   # Kopfzeile eines Seitenleistenfensters
RAND_PANEL_INHALT = RAND_KOPF_LINKS   # Inhalt eines Seitenleistenfensters: derselbe Innenrand wie Kopf und Knopfzeile
RAND_LISTENKOPF = (0, 10, 0, 10)   # Kopf der Backstage-Liste
RAND_OBEN_KLEIN = (0, 4, 0, 0)   # kleiner Abstand oben
RAND_OBEN_SEITE = (0, 8, 0, 0)   # Abstand über dem Seiteninhalt
RAND_PANEL_KLEIN = (6, 6, 6, 6)   # kleines Panel
RAND_INSPEKTOR = (14, 6, 14, 6)   # Inspektor einer Arbeitsfläche (Dokumentdetails): Text mit Luft zum seitlichen Rand
RAND_SCHIENE = (4, 8, 4, 8)   # Schiene links in der Datei-Ansicht
RAND_SEITE_TITEL = (24, 16, 24, 16)   # Optionsseite mit Titel
RAND_UNTEN = (0, 0, 0, 8)   # Abstand unten
RAND_ZEILE = (0, 4, 0, 4)   # Zeile/Gruppe mit Luft oben und unten
RAND_OPTIONEN_GRUPPE = (9, 9, 9, 9)   # Innenrand einer Optionen-Gruppe (Stilvorgabe des früheren Formulars)
RAND_ZEILE_BACKSTAGE = (22, 14, 22, 14)   # Zeile in der Backstage
RAND_ZEILE_ENG = (0, 2, 0, 2)   # enge Zeile
RAND_ZEILE_KARTE = (12, 8, 12, 8)   # Karte mit Texten (Hilfe)
RAND_ZEILE_LOCKER = (0, 6, 0, 6)   # Zeile, großzügiger
RAND_ZEILE_PAAR = (0, 2, 0, 6)   # Zeile mit Wertepaar
RAND_ZEILE_SPALTEN = (0, 4, 0, 6)   # Zeile mit Spalten
RAND_ZULETZT_ZEILE = (52, 6, 12, 6)   # Zeile der Zuletzt-Liste
RAND_LISTENZEILE = (12, 0, 4, 0)   # Inhalt einer auswählbaren Listenzeile: seitlich Luft, senkrecht mittig in ``HOEHE_LISTENZEILE``

# Abstände zwischen Elementen (Layout.setSpacing)
ABSTAND_KEIN = 0
ABSTAND_ENG = 2
ABSTAND_ZEILE = 3
ABSTAND_KLEIN = 4
ABSTAND_NORMAL = 6
ABSTAND_MITTEL = 8
ABSTAND_GROSS = 10
ABSTAND_BLOCK = 12
ABSTAND_UNTER_REITER = ABSTAND_BLOCK   # Abstand zwischen Reiterleiste und Inhalt — in allen Fenstern und Seitenleisten gleich
ABSTAND_SPALTE = 14
ABSTAND_PAAR = 18
ABSTAND_SPALTEN = 24

# Fenstergrößen, Raster und weitere Maße der Fenster (Breite, Höhe) bzw. Einzelwerte
BREITE_FELD_ORT = 380
BREITE_FELD_ZEICHENCODE = 120
BREITE_SEITENLEISTE = 300
BREITE_KACHEL_MIN = 460   # schmalste Kachel eines Kachelrasters; wie viele nebeneinander passen, folgt aus der Fensterbreite
SPALTEN_KACHELN_MAX = 1   # Dashboard-Seiten: eine Spalte über die volle Breite (ein höherer Wert ordnet Kacheln nebeneinander)
BREITE_VORSCHAU_DIAGRAMM = 620
BREITE_VORSCHAU_DIAGRAMM_SCHMAL = 390
BREITE_ZEILENHINWEIS = 10   # Breitenangabe im Größenhinweis von Listenzeilen (die Liste bestimmt die Breite)
GROESSE_BILD_DIAGRAMM = (84, 64)
GROESSE_BILD_DIAGRAMM_SCHMAL = (70, 54)
GROESSE_FENSTER_ANBIETER = (444, 560)
GROESSE_FENSTER_AUSWAHL = (520, 520)
GROESSE_FENSTER_EINFUEGEN_GROSS = (840, 600)
GROESSE_FENSTER_HANDBUCH = (460, 780)
GROESSE_FENSTER_KI = (620, 520)
GROESSE_FENSTER_MCP = (444, 360)
GROESSE_FENSTER_NAME_KI = (920, 660)
GROESSE_FENSTER_OPTIONEN = (1000, 680)
GROESSE_FENSTER_SENDUNG = (560, 420)
GROESSE_FENSTER_SERIENBRIEF = (720, 440)
GROESSE_FENSTER_SONDERZEICHEN = (444, 560)
GROESSE_FENSTER_TABELLE = (520, 360)
GROESSE_FENSTER_VERWEIS = (560, 420)
GROESSE_FENSTER_VORLAGEN = (560, 460)
GROESSE_MINIATUR_LAYOUT = (360, 240)
GROESSE_RASTER_DATEIEN = (140, 26)
GROESSE_RASTER_SYMBOLE = (90, 70)
HOEHE_ABSTAND_LISTE = 54
HOEHE_LISTE_AUSWAHL = 130
HOEHE_NAVIGATION_HILFE = 210
BREITE_NAVIGATION_HILFE = 290   # Themenliste links im breiten Handbuch
HOEHE_TRENNER_LISTE = 16
HOEHE_ZEILE_ABSCHNITT = 30
HOEHE_ZEILE_ERWEITERUNG_KOPF = 52

# Eckenradien nach Rolle
RADIUS_LEISTENKNOPF = 2   # Eckenrundung flacher Werkzeugknöpfe (Tabellengriffe, Kopf-/Fußzeilen-Leiste)
RADIUS_RUNDE_OPTION = 7   # Auswahlkreis der Optionsknöpfe im Kopf-/Fußzeilen-Panel
RADIUS_ZAHLENFELD_KLEIN = 2   # Zahlenfeld der Seitenzahl-Zeile (Kopf-/Fußzeile)
RADIUS_REGLER_RINNE = 2   # Rinne der Schieberegler
RADIUS_REGLER_GRIFF = 7   # Griff der Schieberegler (rund)

# Symbolgrößen nach Rolle
ICON_TEXTFORMATLEISTE = 20   # Symbole der Textformat-Leiste (Zeilenabstand, Einzug, Aktionen)
ICON_FORMENLISTE = 20   # Symbole der Formenliste im Dialog „Umschlossene Zeichen“
ICON_FREIBILD_BEDIENUNG = 20   # Bedienknöpfe auf freien Bildern
ICON_SPEICHERN_KACHEL = 40   # Symbole der Kachelansicht im Speichern-Fenster
ICON_SPEICHERN_WERKZEUG = 20   # Werkzeugknöpfe im Speichern-Fenster
ICON_SPEICHERN_ORT = 20   # Symbole der Orte-Liste im Speichern-Fenster
ICON_PFADTRENNER = 12   # Pfeil zwischen den Pfadteilen im Speichern-Fenster
ICON_VORLAGE_PLATZHALTER = 56   # Platzhalter-Symbol einer leeren Vorlagenkachel
ICON_SCHWEBKNOPF = 26   # Symbol des schwebenden Knopfs
ICON_TAB_GEAENDERT = 10   # Änderungspunkt im Tab-Titel

# Schriftgrößen in pt nach Rolle
SCHRIFT_BANDGRUPPE_TITEL = 9   # Gruppenbeschriftung im Band
SCHRIFT_LESEENDEKNOPF = 12   # Beschriftung des Lesemodus-Beenden-Knopfs
SCHRIFT_BANDKNOPF = 16   # Beschriftung der Bandknöpfe

# Höhen nach Rolle
HOEHE_NOTENFELD = 84   # Eingabefeld der Notenzeile
HOEHE_EINGABEFELD = 30   # Eingabefeld im Eingabefenster
HOEHE_LESEENDE_KNOPF = 30   # Lesemodus-Beenden-Knopf in der Statusleiste
HOEHE_LINIENZEILE = 30   # Zeile mit Linienart-Auswahl
BREITE_LINIENZEILE_MIT_TEXT = 190   # Mindestbreite der Linienzeile mit Text links
BREITE_LINIENZEILE_OHNE_TEXT = 150   # Mindestbreite der Linienzeile ohne Text
HOEHE_TABSTOPP_LISTE = 130   # Höhe der beiden Listen im Fenster Tabstopps (Tabstopps, zu löschende Tabstopps)
HOEHE_POPUP_SEITE = 340   # Bildlauffläche der Seiten in den Diagramm-Popups (Farben, Vorlagen)
HOEHE_SUCHOPTION = 28   # Optionsfelder der Suchleiste
HOEHE_THEMAKNOPF = 24   # Themenknopf in der Statusleiste
HOEHE_LISTENZEILEN_KNOPF = 22   # Mindesthöhe von Knöpfen in Listenzeilen (Stylesheet)
HOEHE_TRENNLINIE_MAX = 1   # Höchsthöhe waagerechter Trennlinien (Stylesheet)
HOEHE_BANDREITER_KNOPF = 24   # Mindesthöhe der Knöpfe in der Bandreiter-Leiste (Stylesheet)
HOEHE_LISTENVORSCHAU = 84   # Vorschaufläche im Listen-Dialog
HOEHE_BAND_GRUPPENKNOPF = 62   # Gruppenknopf im Band: Höhe
HOEHE_BAND_GRUPPENKNOPF_KOMPAKT = 56   # Gruppenknopf im Band: Höhe, kompakt

# Breiten nach Rolle
BREITE_AB_ZWEISPALTER = 760   # Ab dieser Breite stehen die zwei Spalten eines Zweispalters nebeneinander
BREITE_ABSTANDSFELD = 100   # Abstandsfeld der Symbolleiste
BREITE_BEREICHSLISTE_POPUP = 330   # Mindestbreite der Bereichsliste im Diagramm-Popup
BREITE_EINHEITENAUSWAHL = 46   # Einheitenauswahl neben dem Maßfeld
BREITE_SCHRIFTAUSWAHL_LEISTE = 160   # Schriftauswahl in der Symbolleiste
BREITE_SCHRIFTGROESSE_MINILEISTE = 66   # Schriftgrößenauswahl der Mini-Leiste (Platz für „10.5“ neben der Pfeilzone)
BREITE_GRUPPENTRENNER = 17   # Abstand zwischen Bandgruppen; in seiner Mitte steht der kurze, blasse Trennstrich
BREITE_GALERIE_HINWEIS_MIN = 120   # Mindestbreite des Hinweistexts am Fuß der Vorlagengalerie
BREITE_MASSFELD_BAND = 64   # Maßfeld im Band
BREITE_RANDFELD_BAND = 72   # Randfeld im Band
BREITE_DRUCKVORSCHAU_SYMBOLKNOPF = 32   # Symbolknopf der Druckvorschau
BREITE_KOPFDROPDOWN = 64   # Mindestbreite des Kopf-Auswahlknopfs
BREITE_ZOOMANZEIGE = 52   # Zoomanzeige in der Statusleiste
BREITE_MEHRKNOPF = 16   # Mehr-Knopf der Bandgruppe
BREITE_MENUETAFEL = 330   # Breite der Menütafel
BREITE_SEITENZAHL_FELD = 64   # Startnummernfeld der Seitenzahl-Zeile
BREITE_MINILEISTE_KNOPF = 26   # Mindestbreite der Mini-Leisten-Knöpfe
BREITE_ORDNERNAME_DIALOG = 440   # Mindestbreite der Abfrage „Ordnername“
BREITE_AUFKLAPPPFEIL = 18   # Aufklapp-Pfeil der Bandknöpfe
BREITE_SCHMAL_BESCHRIFTUNG = 40   # Mindestbreite der Beschriftung in schmalen Zeilen
BREITE_SCHREIBHILFE_MIN = 300   # Mindestbreite der Schreibhilfe-Seitenleiste
BREITE_SCHREIBHILFE_MAX = 420   # Höchstbreite der Schreibhilfe-Seitenleiste
BREITE_SCHRIFTAUSWAHL_MINILEISTE = 128   # Schriftauswahl der Mini-Leiste
BREITE_SPEICHERN_KNOPF = 120   # Mindestbreite der Speichern-/Abbrechen-Knöpfe
BREITE_FORMATVORLAGE_BAND = 150   # Formatvorlagenfeld im Band
BREITE_VORLAGEN_AKTUALISIEREN = 84   # Knopf „Formatvorlagen aktualisieren“ im Band
BREITE_FORMATVORLAGE_LEISTE = 130   # Formatvorlagenfeld der Symbolleiste
BREITE_VORLAGENSUCHE = 420   # Suchfeld der Vorlagengalerie
BREITE_FUNKTIONSSYMBOL = 22   # Symbolspalte der Funktionszeile
BREITE_FELDKNOPF_MIN = 72   # Mindestbreite der Feldknöpfe (Stylesheet)
BREITE_BANDREITER_KNOPF = 24   # Mindestbreite der Knöpfe in der Bandreiter-Leiste (Stylesheet)
BREITE_UMBRUCHTEXT_MIN = 40   # Mindestbreite umbrechender Texte in schmalen Zeilen
BREITE_VERFOLGEN_KNOPF = 64   # Knopf „Änderungen verfolgen“
BREITE_LISTENVORSCHAU = 200   # Vorschaufläche im Listen-Dialog
BREITE_DRUCKVORSCHAU_ZOOMKNOPF = 30   # Zoomknopf der Druckvorschau
BREITE_ZOOM_REGLER = 120   # Zoomregler der Statusleiste
BREITE_EINGABEFENSTER = 300   # Breite des Eingabefensters
BREITE_BAND_GRUPPENKNOPF = 84   # Gruppenknopf im Band: Breite

# Feste Größen nach Rolle (Breite, Höhe): Fenster, Knöpfe, Kacheln, Bilder
GROESSE_FENSTER_ABSATZ = (574, 560)   # Fenstergröße Absatz
GROESSE_RAHMENART_BILD = (150, 16)   # Linienart-Bilder der Rahmenartenliste
GROESSE_LINIENART_AUSWAHL_BILD = (44, 14)   # Bild in der Linienart-Auswahl
GROESSE_LINIENBREITE_BILD = (40, 12)   # Linienbreite-Bilder der Auswahl
GROESSE_FENSTER_DRUCKEN = (444, 820)   # Fenstergröße Drucken
GROESSE_FENSTER_DRUCKVORSCHAU = (1100, 800)   # Fenstergröße Druckvorschau
GROESSE_EINFUEGKNOPF = (92, 80)   # Einfügeknopf im Kopf-/Fußzeilen-Panel
GROESSE_EINFUEGKNOPF_BILD = (40, 50)   # Bild des Einfügeknopfs
GROESSE_FARBFLAECHE = (285, 215)   # Farbfläche des Farbwählers
GROESSE_FENSTER_FORMATVORLAGE = (614, 520)   # Fenstergröße Formatvorlage
GROESSE_EBENENZEILE = (30, 28)   # Zeile der Ebenenliste im Gliederungs-Dialog
GROESSE_FENSTER_GLIEDERUNG_ANPASSEN = (718, 348)   # Fenstergröße Gliederung anpassen
GROESSE_GRUPPEN_STARTER = (14, 14)   # Dialogstarter-Knopf der Bandgruppe
GROESSE_SPEICHERN_KACHEL = (110, 90)   # Rasterzelle der Kachelansicht im Speichern-Fenster
SPALTEN_FLIESSLISTE = 3   # gleich breite Spalten der fortlaufenden Dateiliste (Hyperlink-Fenster)
GROESSE_EXPORTKARTE = (124, 120)   # Vorschaukarte im Bildexport
GROESSE_PANELKNOPF = (30, 30)   # Knopf im Kopf von Seitenpanels
GROESSE_SPEICHERN_WERKZEUGKNOPF = (36, 34)   # Werkzeugknopf im Speichern-Fenster
GROESSE_WINKELKNOPF = (36, 36)   # Knopf des Winkelfelds
GROESSE_SCHLIESSEN_KNOPF = (28, 28)   # Schließen-Knopf im Panelkopf
GROESSE_TEXTEFFEKT_LINIENART_BILD = (86, 14)   # Linienart-Bilder im Texteffekt-Fenster
GROESSE_FARBREGLER = (26, 215)   # Helligkeitsleiste des Farbwählers
GROESSE_LESEENDEKNOPF = (240, 48)   # Lesemodus-Beenden-Knopf
GROESSE_FENSTER_LISTE = (694, 435)   # Fenstergröße Nummerierung und Aufzählung
GROESSE_FENSTER_NUMMERIERUNG_ANPASSEN = (359, 403)   # Fenstergröße Nummerierung anpassen
GROESSE_ORDNERNAME_KNOPF = (120, 36)   # Knöpfe der Abfrage „Ordnername“
GROESSE_FENSTER_RAHMENABSTAND = (345, 328)   # Fenstergröße Rahmen-Abstände (Polster)
GROESSE_FARBPROBE = (72, 56)   # Farbprobe im Farbwähler
GROESSE_FENSTER_RAHMEN_SCHATTIERUNG = (783, 481)   # Fenstergröße Rahmen und Schattierung
GROESSE_RAHMENSEITE_KNOPF = (40, 38)   # Kantenknopf der Rahmenseite
GROESSE_FARBRING = (270, 250)   # Farbring des Farbwählers
GROESSE_FENSTER_PHONETISCH = (430, 420)   # Fenstergröße Phonetische Hilfe
GROESSE_FENSTER_SCHRIFTART = (504, 560)   # Fenstergröße Schriftart
GROESSE_SCHWEBKNOPF = (48, 48)   # Schwebender Knopf
GROESSE_FENSTER_SEITENRAND = (635, 478)   # Fenstergröße Seitenrand-Optionen
GROESSE_SCHNELLLAYOUT_KNOPF = (100, 92)   # Knopf der Schnelllayout-Auswahl
GROESSE_SCHNELLLAYOUT_BILD = (92, 84)   # Bild im Schnelllayout-Knopf
GROESSE_DIAGRAMMTYP_KACHEL = (64, 48)   # Kachel eines Untertyps in der Galerie eines Typ-Knopfes der Diagrammtools
SPALTEN_DIAGRAMMTYP = 3                 # so viele Untertypen stehen in der Galerie nebeneinander
GROESSE_ELEMENT_ZEILE = (300, 50)      # Zeile einer Variante im Menü „Diagrammelement hinzufügen“ (Sinnbild und Name)
BREITE_ELEMENT_SINNBILD = 46            # Breite des Sinnbilds in dieser Zeile
ICON_ELEMENT_MENUE = 16                 # Sinnbild vor dem Namen eines Elements im Menü „Diagrammelement hinzufügen“
GROESSE_FENSTER_SPEICHERN = (1040, 660)   # Fenstergröße Speichern
BREITE_SPEICHERN_SPALTEN = (150, 170, 100)   # Dateiliste im Speichern-Fenster: Geändert, Typ, Größe
GROESSE_TABELLENKNOPF_MINILEISTE = (50, 54)   # Tabellenknöpfe der Mini-Leiste
GROESSE_FENSTER_TABSTOPP = (550, 340)   # Fenstergröße Tabstopps
GROESSE_FENSTER_TASTENKOMBINATION = (311, 122)   # Fenstergröße Tastenkombination
BREITE_TEILMENUEKNOPF = 36   # Knopf „Diagrammteil wählen“: Breite (die Höhe ist DROPDOWN_HOEHE)
GROESSE_FENSTER_TEXTEFFEKT = (422, 558)   # Fenstergröße Texteffekt
GROESSE_UMSCHLOSSEN_VORLAGENBILD = (56, 40)   # Vorlagenbild im Dialog „Umschlossene Zeichen“
GROESSE_UNTERSTREICHUNG_BILD = (70, 14)   # Unterstreichungsbild der Schriftart-Auswahl (zunächst)
GROESSE_UNTERSTREICHUNG_BILD_HOCH = (70, 16)   # Unterstreichungsbild der Schriftart-Auswahl (endgültig)
GROESSE_RAHMENVORSCHAU = (190, 130)   # Vorschau im Rahmen-Dialog
GROESSE_ABSCHLUSS_KACHEL = (40, 40)   # Kachel im Menü „Abschluss“
GROESSE_LINIENART_BILD = (56, 14)   # Standardbild einer Linienart
GROESSE_STRICHART_MENUEBILD = (120, 16)   # Strichart-Bild im Objektmenü
GROESSE_SMARTART_STIL_BAND = (70, 48)   # Stilkachel im Band
GROESSE_SMARTART_LAYOUT_MINIATUR = (28, 20)   # Miniatur eines SmartArt-Layouts
GROESSE_LINIENBREITE_BILD_STANDARD = (74, 12)   # Standardbild einer Linienbreite
GROESSE_FORMSTIL_KACHEL = (50, 34)   # Formstil-Kachel
GROESSE_WORDART_BAND_KACHEL = (40, GROESSE_FORMSTIL_KACHEL[1])   # WordArt-Kachel der Schnellwahl im Band (Texttools): so hoch wie die Formstil-Kachel, beide Galerien stehen gleich hoch
RAND_WORDART_BAND_KACHEL = 3   # Rand um das „A“ in dieser Kachel
GROESSE_FORMBILD_KACHEL = (28, 28)   # Formbild im Bild-Menü
GROESSE_VERLAUF_KACHEL = (34, 24)   # Verlaufskachel
GROESSE_TEXTUR_MUSTER_KACHEL = (30, 30)   # Textur- und Musterkachel
GROESSE_MUSTER_KACHEL = (18, 18)   # Musterkachel der Füllvorgaben
GROESSE_FUELLVORGABE_KACHEL = (16, 16)   # Füllvorgabe-Kachel
GROESSE_GALERIE_KACHEL = (121, 45)   # Kachel der Galerieauswahl (Name in der Schrift der Vorlage, Maß wie WPS)
GROESSE_VORGABEMENUE_RAND = (10, 8)   # Zuschlag zur Kachel des Voreinstellungsmenüs
GROESSE_FENSTER_STAPEL = (830, 670)   # Größe des Fensterstapels
GROESSE_FORMLINIE_KACHEL = (26, 22)   # Linienkachel im Formenmenü
GROESSE_KACHELFELD_STANDARD = (44, 44)   # Standardkachel des Kachelfelds
GROESSE_LAYOUTOPTIONEN_KACHEL = (40, 40)   # Kachel der Layoutoptionen
GROESSE_SPALTENRASTER_KACHEL = (46, 32)   # Kachel des Spaltenrasters im Objektmenü
GROESSE_RASTER_STANDARD_KACHEL = (56, 56)   # Standardkachel der Rasterauswahl
GROESSE_SMARTART_MINIATUR = (64, 48)   # Standardminiatur im SmartArt-Menü
GROESSE_RASTERKACHEL_RAND = (10, 10)   # Zuschlag zur Kachel der Rasterauswahl
GROESSE_BANDKNOPF_ICON_KLEIN = (21, 21)   # Kleines Symbol der Bandknöpfe
GROESSE_STRICHART_MENUESYMBOL = (16, 16)   # Symbol des Menüs „Strichart“
GROESSE_OBJEKTLAYOUT_KACHEL = (50, 50)   # Kachel der Objekt-Layoutoptionen
GROESSE_OBJEKTKLAPPE = (280, 480)   # Einheitsmaß jeder Klappe der Schnellleiste neben einem Objekt im Dokument (Diagramm, Form, Bild, SmartArt): schmal wie die Vorlage, so hoch, dass Füllung, Kontur, Diagrammstile und -filter nicht rollen; alle gleich breit und hoch, nur sehr lange Listen rollen
SPALTEN_SCHNELLLAYOUT_KLAPPE = 4   # Schnelllayouts je Zeile in der Klappe mit Einheitsmaß
SPALTEN_FORMSTIL_KLAPPE = 2   # Formstile je Zeile in der Klappe mit Einheitsmaß: die sechs Stile einer Themenfarbe als große Kacheln wie in der Vorlage
SPALTEN_DIAGRAMM_FARBPUNKTE = 6   # Farbpunkte je Zeile unter den Diagrammstilen: die zwölf Farbschemata in zwei Zeilen
SPALTEN_WORDART_KLAPPE = 5   # WordArt-Vorlagen je Zeile in der Klappe des Bandes: die fünfzehn Vorlagen in drei vollen Zeilen
SPALTEN_SMARTART_KLAPPE = 3   # SmartArt-Formenstile je Zeile in der Klappe mit Einheitsmaß: die fünf Stile in zwei Zeilen
GROESSE_SMARTART_FARBSERIE = (68, 46)   # Kachel der Klappe „Farbserie“ wie in der Vorlage
SPALTEN_SMARTART_FARBSERIE = 5   # fünf Abwandlungen je Themenfarbe in einer Zeile
HOEHE_SMARTART_FARBSERIE = 620   # ab dieser Höhe rollt die Klappe „Farbserie“
ZEILEN_SMARTART_FARBSERIE = 4   # Balkenreihen im Kachelbild der Farbserie
ANTEIL_SMARTART_FARBSERIE = 0.62   # Breite des gefüllten Balkens im Kachelbild (Anteil an der Reihe)
RAND_SMARTART_FARBSERIE = 4   # Innenrand des Kachelbilds der Farbserie
ABSTAND_SMARTART_FARBSERIE = 3   # Abstand der Balken im Kachelbild der Farbserie
SPALTEN_SMARTART_FARBPUNKTE = 7   # Farbpunkte je Zeile unter den SmartArt-Stilen: oben Design- und mehrfarbige Serien, unten die Themenfarben
GROESSE_WORDART_KLAPPE_KACHEL = (57, 76)   # WordArt-Kachel in der Klappe des Bandes: hoch wie das „A“; fünf füllen dieselbe Breite wie die Diagrammstile (rund 350 px)
PT_WORDART_KACHEL = 80   # Schriftgröße, in der das „A“ einer WordArt-Kachel gezeichnet und dann auf die Kachel verkleinert wird
GROESSE_FORMSTIL_KLAPPE_KACHEL = (162, 72)   # Formstil-Kachel in der Klappe des Bandes: etwa anderthalbmal so groß wie im Dokument, nicht wuchtiger; flach wie in der Vorlage; in der Klappe mit Einheitsmaß im Dokument zählt nur das Seitenverhältnis (die Breite füllt die Zeile)
GROESSE_LINIENVORGABE_KACHEL = (100, 26)   # Linienvorgabe-Kachel
GROESSE_LISTENSTIL_KACHEL = (144, 102)   # Listenstil-Kachel
GROESSE_RAHMENKANTEN_MIN = (60, 44)   # Mindestgröße der Rahmenkanten-Vorschau
GROESSE_SMARTART_STIL_POPUP = (105, 72)   # SmartArt-Stilkachel in der Klappe des Bandes: etwa anderthalbmal so groß wie im Dokument; in der Klappe mit Einheitsmaß im Dokument zählt nur das Seitenverhältnis
GROESSE_STILKACHEL_RAND = (14, 12)   # Zuschlag zur Stilkachel im Popup
GROESSE_KOPFDROPDOWN_WUNSCH = (88, 30)   # Wunschgröße des Kopf-Auswahlknopfs
GROESSE_RAHMENKANTEN_WUNSCH = (220, 160)   # Wunschgröße der Rahmenkanten-Vorschau
GROESSE_DIAGRAMMSTIL_KACHEL = (88, 56)   # Diagrammstil-Kachel
GROESSE_SMARTART_STIL_GALERIE = (56, 34)   # Stilkachel der SmartArt-Galerie
GROESSE_DIAGRAMMSTIL_POPUP = (102, 60)   # Stilkachel der Diagrammstil-Klappe im Band: etwa anderthalbmal so groß wie im Dokument (dort füllen die Kacheln das Einheitsmaß, es zählt nur das Seitenverhältnis)
DIAGRAMMTABELLE_RUHE_MS = 500            # so lange nach der letzten Änderung der Tabellendatei wartet Lunivo, bevor es sie einliest (Speichern in mehreren Schritten)
SPALTEN_DIAGRAMMSTIL = 3               # so viele Stilkacheln stehen im Diagramm-Popup nebeneinander (wie in der Vorlage; dann rollt nichts)
GROESSE_SMARTART_STIL_MENUE = (46, 40)   # Stilkachel im SmartArt-Menü
GROESSE_STRICHART_KACHEL = (150, 22)   # Strichart-Kachel
GROESSE_KOPFDROPDOWN_SYMBOL = (64, 16)   # Symbol des Kopf-Auswahlknopfs
GROESSE_VORGABEMENUE_KACHEL = (52, 40)   # Standardkachel des Voreinstellungsmenüs
GROESSE_VORLAGE_KACHEL = (186, 243)   # Vorlagenkachel
GROESSE_TEXTVERFORMUNG_KACHEL = (48, 36)   # Textverformungs-Kachel
SCHRIFT_TEXTVERFORMUNG_KACHEL_PT = 30.0    # Schriftgröße des Beispieltextes „abcde“ in der Textverformungs-Kachel (wird auf die Kachel eingepasst)
FAMILIE_TEXTVERFORMUNG_KACHEL = "sans-serif"   # Schrift des Beispieltextes in der Textverformungs-Kachel

# Ränder nach Rolle (links, oben, rechts, unten)
RAND_EXPORT_ABSCHNITT = (0, 8, 0, 8)   # Abschnitt der PDF-Export-Ansicht
RAND_DIALOG_GRUPPE = (0, 6, 0, 2)   # Gruppenfeld (Gruppenrahmen) in Dialogen
RAND_DRUCK_SPALTEN = (0, 14, 0, 0)   # Randspalten des Drucken-Fensters (breit)
RAND_DRUCKVORSCHAU_SEITEN = (20, 20, 20, 20)   # Seitenbereich der Druckvorschau
RAND_MINILEISTE = (3, 3, 3, 3)   # Außenrand der Mini-Leiste
RAND_EXPORT_BILD = (16, 20, 16, 16)   # Bildexport-Ansicht
RAND_FORMATSEITE = (0, 10, 0, 6)   # Seiten der Formatpanels (Diagramm, Texteffekt, Füllung)
RAND_DOKUMENTREITER = (6, 3, 6, 8)   # Leiste der Dokumentreiter
RAND_DOKUMENTFLAECHE = (12, 12, 12, 12)   # Dokumentfläche
RAND_FENSTER_DRUCKEN = (0, 0, 0, 12)   # Drucken-Fenster
RAND_DRUCK_SEITE = (16, 6, 16, 12)   # Seiten (Drucker, Programm, Standard) im Drucken-Fenster
RAND_EINFUEGEN_PANEL = (10, 8, 10, 10)   # Einfügen-Panel der Kopf-/Fußzeile
RAND_FENSTERSTAPEL_KOPF = (10, 6, 10, 6)   # Kopf des Fensterstapels
RAND_FORMATIERUNG_SEITENLEISTE = (20, 8, 20, 12)   # Formatierungsbereich der Seitenleiste
RAND_FUNDKARTE = (14, 12, 12, 12)   # Fundstellen-Karte der Schreibhilfe
RAND_FUNKTIONSZEILE = (8, 3, 8, 3)   # Zeile der Funktionsliste
RAND_POPUP_FUSS = (0, 2, 0, 0)   # Fußzeile der Diagramm-Popups
RAND_DRUCK_FUSS = (14, 8, 14, 0)   # Fußbereich des Drucken-Fensters
RAND_RASTER_FUSS = (0, 0, 0, 4)   # Fußbereich der Rasterauswahl
RAND_VORLAGEN_FUSS = (0, 8, 0, 12)   # Fußzeile der Vorlagengalerie
RAND_TEXTEFFEKT_GITTER = (0, 0, 0, 6)   # Gitter im Texteffekt-Fenster
RAND_KARTE_NAVIGATION = (10, 8, 10, 8)   # Karten der Navigation (Kommentare, Überschriften)
RAND_BANDGALERIE = (3, 3, 3, 3)   # Galerie im Band

# Reiter „Tabellenstil“
GROESSE_TABELLENSTIL_KACHEL = (58, 40)   # Stilkachel in der Galerie des Bandes
GROESSE_TABELLENSTIL_VORSCHAU = (96, 54)   # Stilkachel im Popup „Voreingestellter Stil“
GROESSE_THEMENFARBE = (24, 24)   # runder Knopf einer Themenfarbe
GROESSE_DIAGONALE_KACHEL = (104, 56)   # Kachel der multidiagonalen Zellformatvorlage
BREITE_TABELLENSTIL_LINIENART = 150   # Auswahl der Linienart im Reiter „Tabellenstil“
BREITE_TABELLENSTIL_STAERKE = 115   # Auswahl der Linienstärke daneben der Farbknopf
KACHELN_TABELLENSTIL_BAND = 6   # sichtbare Stile in der Galerie
SPALTEN_TABELLENSTILE = 4   # Stile je Zeile im Popup
SPALTEN_TABELLENSTIL_HAKEN = 3   # Haken „Schattierungsfüllung“ je Zeile
SPALTEN_DIAGONALEN = 4   # Muster je Zeile im Fenster der Zelldiagonalen
ZELLEN_TABELLENSTIL_VORSCHAU = 5   # Zeilen und Spalten der Beispieltabelle einer Stilkachel
RAND_TABELLENSTIL_BILD = 3   # Rand um die Beispieltabelle im Kachelbild
RAND_DIAGONALE_BILD = 6   # Rand um die Beispielzelle im Diagonalbild
RAND_THEMENFARBE = 2   # Rand um den Farbkreis
ANTEIL_TABELLENSTIL_STRICH = 0.25   # Abstand des Textstrichs zum Zellrand (Anteil der Zellbreite)
BILDPUNKTE_JE_PUNKT = 96 / 72   # Linienstärke in pt als Bildpunkte in den Vorschaubildern
RAND_MENUE_KOPF = (6, 4, 6, 4)   # Kopf der Bild-/Diagramm-Menüs
RAND_POPUP_KOPF = (6, 2, 6, 0)   # Kopf der Diagramm-Popups
RAND_LAYOUTOPTIONEN = (10, 8, 10, 8)   # Fenster Layoutoptionen
RAND_SEITENLEISTE_TABS = (10, 8, 10, 0)   # Reiterleiste der Seitenleiste
RAND_FENSTER_LISTE = (10, 10, 10, 10)   # Fenster Nummerierung und Aufzählung
RAND_SEITENZAHL_ZEILE = (8, 4, 8, 4)   # Seitenzahl-Zeile der Kopf-/Fußzeile
RAND_ORDNERNAME_DIALOG = (24, 20, 24, 20)   # Abfrage „Ordnername“
RAND_EXPORT_WEITERE = (8, 2, 0, 2)   # Weitere Einstellungen der PDF-Export-Ansicht
RAND_SPEICHERN_PFAD = (4, 1, 4, 1)   # Pfadleiste im Speichern-Fenster
RAND_PFADTRENNER = (2, 0, 2, 0)   # Pfeil zwischen Pfadteilen
RAND_RAHMEN_SEITE = (10, 8, 10, 6)   # Seite „Rahmen“
RAND_BANDREITER = (6, 2, 6, 0)   # Reiterkopf des Bands
RAND_EXPORT_FENSTER = (16, 20, 16, 16)   # Fensterrand der PDF-Export-Ansicht
RAND_SCHATTIERUNG_SEITE = (10, 10, 10, 10)   # Seite „Schattierung“
RAND_EXPORT_SCHUTZ = (0, 2, 0, 4)   # Schutzbereich der PDF-Export-Ansicht
RAND_FARBWAEHLER_SEITE = (6, 8, 6, 6)   # Seite des Farbwählers
RAND_SEITENBILDER = (16, 16, 16, 16)   # Seitenbilder-Ansicht
RAND_EXPORT_SEITENZEILE = (25, 0, 0, 0)   # Seitenbereichszeile der PDF-Export-Ansicht
RAND_POPUP_SEITE = (8, 4, 8, 6)   # Seiten der Diagramm-Popups (Farben, Filter, Namen, Vorlagen)
RAND_POPUP_FILTERGRUPPE = (18, 0, 0, 4)   # Gruppe der Filterseite
RAND_ZUSATZPANEL_SEITE = (12, 8, 12, 10)   # Seite des Zusatzpanels
RAND_SPEICHERN_LINKS = (18, 22, 12, 12)   # Linke Spalte des Speichern-Fensters
RAND_SPEICHERN_RECHTS = (16, 14, 16, 16)   # Rechte Spalte des Speichern-Fensters
RAND_ETIKETT = (6, 2, 6, 2)   # Etiketten im Kopf-/Fußzeilen-Panel
RAND_STATUSLEISTE = (10, 0, 10, 0)   # Statusleiste
RAND_POPUP_UNTERTEXT = (26, 0, 0, 2)   # Untertext eingerückter Popup-Einträge
RAND_SYMBOLLEISTE = (6, 2, 6, 2)   # Symbolleisten
RAND_BANDHALTER = (2, 4, 2, 4)   # Halter mehrerer Felder in einer Bandgruppe (Überprüfen: Anzeige, Markup)
RAND_MENUEKOPF = (2, 0, 2, 4)   # Kopfzeile über den Kacheln eines Auswahlmenüs (Deckblätter)
RAND_FARBWAEHLER_TRANSPARENZ = (6, 0, 6, 0)   # Transparenzzeile des Farbwählers
RAND_VORLAGENGALERIE = (36, 28, 36, 0)   # Vorlagengalerie
RAND_VORSCHLAGKARTE = (10, 6, 8, 6)   # Vorschlagskarte der Schreibhilfe
RAND_SCHREIBHILFE_BANNER = (0, 0, 0, 6)   # KI-Banner der Seitenleiste
RAND_ZELLENRASTER = (8, 6, 8, 8)   # Zellenraster
RAND_ZUSCHNEIDEN_KACHELN = (6, 0, 6, 0)   # Kachelgitter des Zuschneiden-Menüs
RAND_ZUSCHNEIDEN_LISTE = (6, 4, 6, 4)   # Liste des Zuschneiden-Menüs

# Abstände zwischen Elementen nach Rolle
ABSTAND_EXPORT_ABSCHNITT = 5   # Elemente im Exportabschnitt
ABSTAND_DRUCKVORSCHAU_SEITEN = 16   # Seiten der Druckvorschau
ABSTAND_DICHT = 1   # Dichte Stapelung (1 px) in Band und Popups
ABSTAND_KARTENZEILE = 5   # Knöpfe in der Kartenzeile der Navigation
ABSTAND_SEITENBILDER = 16   # Seitenbilder

# Innenabstände in Stylesheets nach Rolle
PADDING_ABSCHNITTSBAND = '5px 8px'   # Titelband eines Abschnitts
PADDING_SCHALTER_CHIP = '3px 12px'   # Schalter-Chip
PADDING_PLAKETTE = '3px'   # Plakette (Badge) im Startbereich
PADDING_GRUPPENTITEL = '0 8px 0 0'   # Titel der Gruppenrahmen im Zusatzpanel
PADDING_HANDBUCH_NAVIGATION = '6px 4px'   # Navigationsliste des Handbuchs
PADDING_HILFE_CHIP = '3px 10px'   # Chip im Hilfe-Auswahldialog
PADDING_HINWEIS = '8px'   # Hinweistexte (Leer-, Prüf- und Statushinweise)
PADDING_MARKE = '2px 8px'   # Beschriftungsmarke (Chip)
PADDING_MENUEEINTRAG_KOMPAKT = '5px 14px 5px 6px'   # Eintrag der Menü-Variante „kompakt“ (Tabellenmenü)
PADDING_VORGABEMENUE_KOPF = '3px 2px'   # Kopfzeile des Voreinstellungsmenüs
PADDING_KOPFFUSS_ABSATZKNOPF = '2px 6px'   # Absatzknöpfe der Kopf-/Fußzeilen-Leiste
PADDING_LINKS_MENUESYMBOL = '2px'   # Symbol im Menüeintrag (links)
PADDING_LINKS_BACKSTAGE_LISTE = '18px'   # Einzug der Backstage-Listeneinträge (links)
PADDING_LINKS_OPTIONEN_HINWEIS = '26px'   # Einzug des Optionen-Hinweises (links)
PADDING_LINKS_SPEICHERN_ORT = '10px'   # Einzug der Orte-Liste (links)
PADDING_LESEENDEKNOPF = '8px 24px'   # Lesemodus-Beenden-Knopf
PADDING_HANDBUCH_EINTRAG = '4px 10px'   # Eintrag der Handbuch-Navigation
PADDING_KI_ANBIETER_EINTRAG = '11px 14px'   # Anbieter-Eintrag im KI-Dialog
PADDING_KI_LISTENEINTRAG = '6px 12px'   # Listeneintrag im KI-Dialog
PADDING_MENUE_KOMPAKT = '3px'   # Menü-Variante „kompakt“ (Tabellenmenü)
PADDING_ZAHLENFELD_KOPFFUSS = '1px 2px'   # Zahlenfeld der Seitenzahl-Zeile
PADDING_POPUP_LINKKNOPF = '0 6px'   # Unterstrichener Mehr-Knopf der Popups
PADDING_STARTKNOPF_LINK = '4px 0'   # Textknopf im Startbereich
PADDING_NAVIGATION_KNOPF = '4px 8px'   # Zeilenknopf der Navigation
PADDING_SEITENLEISTE_REITER = '4px 6px'   # Reiterknopf der Seitenleiste
PADDING_RECHTS_MENUEKNOPF = '12px'   # Rechter Rand von Knöpfen mit Menü (Stylesheet)
PADDING_SEITENLEISTE_WARNUNG = '5px 0'   # Warnhinweis der Seitenleiste
PADDING_LESEENDE_STATUS = '4px 16px'   # Lesemodus-Knopf der Statusleiste
PADDING_NAVIGATION_EINTRAG = '8px 10px'   # Datei-Eintrag der Backstage bzw. Navigationseintrag der Optionen
PADDING_BACKSTAGE_ZURUECK = '4px 6px'   # Zurück-Knopf der Backstage
PADDING_BACKSTAGE_KNOPF = '9px 12px'   # Aktionsknopf der Backstage
PADDING_OPTIONEN_GRUPPE = '8px 10px 8px 10px'   # Gruppenrahmen der Optionen
PADDING_OPTIONEN_ERKLAERUNG = '12px 24px'   # Erklärung der Optionen
PADDING_OPTIONEN_VORSCHAU = '16px 20px'   # Vorschau der Optionen
PADDING_OPTIONEN_WAHL = '8px 14px'   # Wahlknopf der Optionen
PADDING_SPEICHERN_TITEL = '4px 6px 14px 6px'   # Titel des Speichern-Fensters
PADDING_SPEICHERN_PFADKNOPF = '2px 4px'   # Pfadknöpfe des Speichern-Fensters
PADDING_SPEICHERN_DATEIZEILE = '4px 2px'   # Zeile der Dateiliste
PADDING_ZUSATZ_REITER = '5px 10px'   # Reiter des Zusatzpanels
PADDING_WERKZEUGKNOPF_GLOBAL = '2px'   # Werkzeugknöpfe und Schließen-Knöpfe (Stylesheet)
PADDING_KNOPF_GLOBAL = '5px 14px'   # Druckknöpfe (Stylesheet)
PADDING_REITER_GLOBAL = '6px 12px 7px 12px'   # Reiter (Stylesheet)
PADDING_BANDREITER = '7px 14px 6px 14px'   # Reiter des Bands als Pille (Stylesheet); senkrecht in der Summe so viel wie früher mit dem Unterstrich
PADDING_BANDREITER_KOMPAKT = '5px 10px 4px 10px'   # Reiter des Bands, kompakt
PADDING_DOKUMENTREITER = '7px 14px'   # Reiter der Dokumente
PADDING_LISTENZEILE_GLOBAL = '4px 6px'   # Listenzeilen-Knöpfe und Kurzinfos (Stylesheet)
PADDING_FELDKNOPF = '3px 10px'   # Feldknöpfe (Stylesheet)
PADDING_EINGABEFELD_GLOBAL = '3px 6px'   # Eingabefelder (Stylesheet)
PADDING_MENUE_GLOBAL = '5px'   # Menüs (Stylesheet)
# Dropdown-Pyramide, Stufe „Größe“: EINE Quelle für Menüs und Auswahllisten (so kompakt wie möglich: Schrifthöhe + 2 × Abstand)
DROPDOWN_HOEHE = 30    # Höhe JEDES Auswahlfelds und jeder Dropdown-Taste (eine Quelle; Aufrufer setzen keine Höhe)
DROPDOWN_ZEILE_PAD_V = ABSTAND_KLEIN      # senkrechter Abstand einer Zeile in Menüs und aufklappenden Listen (aus der Abstandsleiter, keine eigene Zahl)
DROPDOWN_ZEILE_PADDING = f'{DROPDOWN_ZEILE_PAD_V}px {ABSTAND_MITTEL}px'    # Abstand JEDER Zeilen-/Eintragstaste in aufklappenden Fenstern (eine Quelle statt sieben)
DROPDOWN_MAX_ZEILEN = 12      # so viele Zeilen sind sichtbar, danach rollt die Liste
POPUP_RAND = ABSTAND_MITTEL    # Mindestabstand eines aufklappenden Fensters zum Rand seines Bereichs (Seitenleiste, Fenster, Bildschirm)
DROPDOWN_BREITE_MIN = 8 * ABSTAND_SPALTEN    # Mindestbreite aller aufklappenden Menüs, damit sie gleich breit wirken (wächst nur, wenn der Inhalt mehr braucht)
DROPDOWN_ZEICHEN_SCHMAL = 1   # Feldlänge in Zeichen nach Rolle (Auswahlfeld.zeichen): schmales Feld, das nachgibt
DROPDOWN_ZEICHEN_ZAHL = 3     # kurze Zahl oder Einheit
DROPDOWN_ZEICHEN_KURZ = 6
DROPDOWN_ZEICHEN_MITTEL = 8
DROPDOWN_ZEICHEN_LANG = 10
BREITE_ANZEIGEAUSWAHL_BAND = 220   # Auswahl „Anzeige“ im Band (Überprüfen)
DROPDOWN_PFEIL_ZONE = ABSTAND_BLOCK    # Pfeil-Bereich eines Dropdown-Knopfs: kommt zum Symbolquadrat bzw. zur Beschriftung eines großen Knopfs dazu
DROPDOWN_MIN_ZEICHEN = 18     # Mindestlänge des Feldes in Zeichen (die Feldbreite folgt sonst dem Layout)
DROPDOWN_SCHRIFT_POPUP_BREITE = 400  # Mindestbreite der aufklappenden Schriftartenliste
SCHRIFT_SCHRIFTKLAPPE = 12           # Schriftnamen der Schriftklappe (Punkt), jeder in seinem eigenen Schriftbild
PADDING_MENUEEINTRAG_GLOBAL = f'{DROPDOWN_ZEILE_PAD_V}px 26px {DROPDOWN_ZEILE_PAD_V}px {ABSTAND_BLOCK}px'   # Menüeinträge (Stylesheet)
PADDING_OPTIONSKNOPF_GLOBAL = '3px 0'   # Optionsknöpfe (Stylesheet)
PADDING_GRUPPENTITEL_GLOBAL = '0 4px'   # Gruppentitel (Stylesheet)
PADDING_BAUMEINTRAG_GLOBAL = '4px'   # Einträge von Baum- und Listenansichten (Stylesheet)
PADDING_LAYOUTOPTIONEN_TITEL = '3px 6px'   # Titel der Layoutoptionen
PADDING_ABSCHNITT_KNOPF = '4px 6px'   # Knöpfe der Abschnittsköpfe
PADDING_BACKSTAGE_STEUERKNOPF = '4px 12px'   # Knöpfe der Backstage-Steuerung
PADDING_EDITOR_KNOPF = '2px 6px'   # Knöpfe im Dokumenteditor
PADDING_KOPFFUSS_WERKZEUG = '1px 4px'   # Werkzeugknöpfe der Kopf-/Fußzeilen-Leiste
PADDING_MINILEISTE_KNOPF = '3px'   # Knöpfe der Mini-Leiste
PFEIL_MINILEISTE = 16   # Menüpfeil der Mini-Leisten-Knöpfe: Bildgröße und Breite der Pfeilzone (px; deutlicher als im Band)
PADDING_BANDKNOPF = '0 3px'   # Bandknöpfe
PADDING_GRUPPE_OBEN = '8px'   # Oberer Innenabstand von Gruppenrahmen
PADDING_PALETTE_TITEL_OBEN = '2px'   # Oberer Abstand der Palettentitel
PADDING_LESEN_VORSCHAU = '16px 20px'   # Vorschau im Lesemodus
PADDING_TASTENKUERZEL = '0 5px'   # Tastenkürzel-Marke im Hilfe-Dialog

# Außenabstände in Stylesheets nach Rolle
MARGIN_RECHTS_ZUSATZ_REITER = '2px'   # Abstand zwischen den Reitern des Zusatzpanels
MARGIN_RECHTS_REITER = '2px'   # Abstand zwischen Reitern (Stylesheet)
MARGIN_NAVIGATION_EINTRAG = '1px 8px 1px 0'   # Abstand der Navigationseinträge in den Optionen
MARGIN_MENUETRENNER = '5px 8px'   # Trennlinien in Menüs
MARGIN_SCROLLBALKEN_GRIFF = '2px'   # Griff der Bildlaufleisten
MARGIN_BANDREITER = '0 2px'   # Reiter des Bands
MARGIN_REITER_KOMPAKT = '0 1px'   # Kompakte Reiter (Band, Dokumente)
MARGIN_OBEN_GRUPPE_ZUSATZ = '10px'   # Oberer Abstand der Gruppenrahmen im Zusatzpanel
MARGIN_OBEN_OPTIONEN_GRUPPE = '26px'   # Oberer Abstand der Gruppenrahmen in den Optionen
MARGIN_OBEN_GRUPPE = '12px'   # Oberer Abstand der Gruppenrahmen (Stylesheet)

# Seitenleisten-Panels: EINE Breite für alle Felder links und rechts (Kommentare, Gliederung, Schreibhilfe, KI, Formatierung …)
BREITE_SEITENLEISTE_PANEL = 340

# Kleiner Gruppentitel über Kacheln/Rastern/Paletten (Pixel, wie bisher in Galerie, Raster und Farbpalette)
SCHRIFT_GRUPPENTITEL_PX = 11

# Aktionsknöpfe in Reihe (Prüfen · KI-Korrektur · Vorschläge): Mindestbreite je Knopf, damit alle drei in die Seitenleiste in einer Zeile passen
BREITE_AKTIONSKNOPF_MIN = 100

# Maße der aufklappenden Raster, Galerien und Paletten (Dropdown-Paket): eine Quelle, Aufrufer setzen keine eigenen Zahlen
DROPDOWN_KACHEL = 36            # Seitenlänge einer Formkachel (Knöpfe nicht schmaler als 36 px)
DROPDOWN_FORMEN_SPALTEN = 12    # Formen je Zeile wie in der Vorlage (Kachel bleibt 36 px, das Fenster wird breiter)
DROPDOWN_KACHEL_ABSTAND = 2     # Abstand zwischen Kacheln im Formen-Raster
DROPDOWN_ROLLRAND = 12          # Zuschlag für Rand der Bildlauffläche der Formenliste
HOEHE_FORMENMENUE = 330         # Höhe der Bildlauffläche im Bild-/Formenmenü
DROPDOWN_RASTERZELLE = 23       # Zelle des Tabellen-Einfüge-Rasters
DROPDOWN_KALENDERTAG = 28       # Seitenlänge eines Tages im Kalender der Datumsklappen (Datumsfeld, „Datum und Uhrzeit“)
DROPDOWN_KALENDER_WOCHEN = 6    # Wochenzeilen dieses Kalenders: immer gleich viele, damit die Klappe beim Blättern nicht springt
DROPDOWN_FARBKACHEL = 18        # Seitenlänge einer Farbkachel in der Palette

# Breite eines Dropdown-Feldes nach Rolle und Layoutvariante (eine Quelle; Aufrufer rufen ``Auswahlfeld.rolle(rolle, variante)``)
DROPDOWN_BREITE_SCHRIFT_BAND = 130           # Schriftname im Band
DROPDOWN_BREITE_GROESSE_BAND = 62            # Schriftgröße im Band
DROPDOWN_BREITE_GROESSE_DIALOG = 70          # Schriftgröße im Fenster
CHAT_MODELL_BREITE = 90          # Mindestbreite des Modellfelds im Eingabekasten
DROPDOWN_BREITE = {
    ("modell", "chat"): CHAT_MODELL_BREITE,       # Modellfeld im Eingabekasten des KI-Chats (Mindestbreite)
    ("schrift", "band"): DROPDOWN_BREITE_SCHRIFT_BAND, ("schrift", "leiste"): BREITE_SCHRIFTAUSWAHL_LEISTE, ("schrift", "mini"): BREITE_SCHRIFTAUSWAHL_MINILEISTE,
    ("groesse", "band"): DROPDOWN_BREITE_GROESSE_BAND, ("groesse", "leiste"): BREITE_REGLER_MIN, ("groesse", "mini"): BREITE_SCHRIFTGROESSE_MINILEISTE,
    ("groesse", "dialog"): DROPDOWN_BREITE_GROESSE_DIALOG,
    ("formatvorlage", "band"): BREITE_FORMATVORLAGE_BAND, ("formatvorlage", "leiste"): BREITE_FORMATVORLAGE_LEISTE,
    ("abstand", "leiste"): BREITE_ABSTANDSFELD, ("einheit", "feld"): BREITE_EINHEITENAUSWAHL, ("anzeige", "band"): BREITE_ANZEIGEAUSWAHL_BAND,
}

# Größen von Dropdown-Knöpfen nach Rolle und Layoutvariante (eine Quelle; Aufrufer rufen ``DropdownKnopf.groesse_rolle(rolle, variante)``)
# Wert: (Breite oder None, Höhe oder None, fest?) — fest = setFixedSize, sonst Mindestgröße
DROPDOWN_GRIFF = 20                 # Griff-Knopf auf dem Dokument (Absatz-Layout, Tabellengriffe)
DROPDOWN_GROSS_BREITE_MIN = {False: 72, True: 72}     # großer Bandknopf (Text unter dem Symbol): Mindestbreite je Dichte (kompakt?) – ein Raster für alle Reiter
DROPDOWN_GROSS_BREITE_ZUGABE = {False: 10, True: 6}   # Zuschlag zur Textbreite
DROPDOWN_GROSS_HOEHE = {False: 68, True: 66}          # Höhe
DROPDOWN_KNOPF = {
    ("panel", "kopf"): (GROESSE_PANELKNOPF[0], GROESSE_PANELKNOPF[1], True),
    ("griff", "dokument"): (DROPDOWN_GRIFF, DROPDOWN_GRIFF, True),
    ("mehr", "band"): (BREITE_MEHRKNOPF, None, True),
    ("zeile", "band"): (None, DROPDOWN_HOEHE, False),               # Dropdown-Knopf in einer Bandzeile: so hoch wie jedes Dropdown
    ("symbol", "band"): (DROPDOWN_HOEHE, DROPDOWN_HOEHE, True),                          # Symbol- oder Buchstabenknopf: ein Quadrat, so breit wie hoch
    ("menue", "band"): (DROPDOWN_HOEHE + DROPDOWN_PFEIL_ZONE, DROPDOWN_HOEHE, True),    # dasselbe Quadrat mit der Pfeilzone daneben
    ("knopf", "mini"): (BREITE_MINILEISTE_KNOPF, None, False),
    ("tabelle", "mini"): (GROESSE_TABELLENKNOPF_MINILEISTE[0], GROESSE_TABELLENKNOPF_MINILEISTE[1], False),
}

# Einrückungen beim Zeichnen von Dropdown-Kacheln (px; eine Quelle, keine Zahlen in den Zeichenroutinen)
DROPDOWN_INNEN_GALERIE = 1      # Rand der Galerie-Kachel
DROPDOWN_INNEN_FARBE = 1.5      # Rand der Farbkachel
DROPDOWN_INNEN_FORM = 3         # Rand des Formbildes und der Strichart-Kachel
DROPDOWN_INNEN_OBJEKT = 2       # Rand der Objekt-Kachel
DROPDOWN_INNEN_KOPF = 7         # seitlicher Rand im Kopf-Dropdown
DROPDOWN_LINIE_HALB = 0.5      # halbe Strichbreite: Rahmen einer 1-px-Linie liegt mittig auf dem Pixel

# KI-Chat (Eingabekasten, Blasen, Leerzustand) — Maße nur hier
RADIUS_EINGABEKASTEN = 12        # Eingabekasten des Chats
CHAT_SENDEN = 36                 # runder Senden-/Stopp-Knopf
CHAT_KNOPF = 36                  # Symbolknöpfe in Blasen und im Eingabekasten
CHAT_EINGABE_MIN = 56            # Mindesthöhe des Textfelds im Eingabekasten
CHAT_EINGABE_MAX = 140           # darüber rollt das Textfeld
CHAT_LEER_ICON = 48              # Symbol im Leerzustand
CHAT_MINIATUR = 72               # Bildvorschau in der Nutzerblase (längste Seite)
CHAT_VORSCHAU_MAX = 150          # Änderungsvorschau in der Chat-Antwort: höher wächst sie nicht, dann rollt sie
CHAT_AUSZUG_ZEILEN = 4           # Auszug des neuen Dokumenttexts in der Chat-Karte: so viele Zeilen, der Rest ist ausgelassen
CHAT_NUTZER_LEER = 1             # Nutzerblase: Anteil des freien Platzes links ...
CHAT_NUTZER_BLASE = 12           # ... und der Blase selbst (breit, die Seitenleiste wird genutzt)
RAND_CHAT = (6, 6, 6, 6)         # Rand des Chat-Inhalts in der Seitenleiste (schmaler als PANEL_INHALT_RAND, nur für den Chat)
AENDERUNG_FELD_MIN = 110         # Vorher/Nachher-Fenster: Mindesthöhe je Feld, darunter rollt die Seite
AENDERUNG_DECKKRAFT = 70         # Hintergrund entfernter/neuer Stücke (0–255)
CHAT_ANHANG_MINIATUR = 28        # Bildvorschau im Anhang-Chip über dem Textfeld
CHAT_ANHANG_ZEICHEN = 22         # Dateiname im Anhang-Chip: so viele Zeichen, dann gekürzt

# Chat: Chips, Kippschalter, Menüzeile mit Schalter
BREITE_RASTERZELLE_CHIP = 40     # Spaltenbreite des Chip-Rasters: jeder Chip belegt so viele dieser Spalten, wie sein Text braucht
CHAT_CHIP_HOEHE = 26             # flache Vorschlags-Pille (Vorlage: dünner Rand, kleine Schrift)
KIPP_BREITE = 28                 # kleiner Kippschalter (Schalter-Zeile im Menü)
KIPP_HOEHE = 16
KIPP_KNOPF_RAND = 2              # Abstand des runden Knopfs zum Rand der Schiene

GROESSE_SYMBOLWAHL = (56, 36)   # Knopf der Symbolwahl (Symbol + Pfeil) neben dem Namensfeld
GROESSE_SYMBOLWAHL_KACHEL = (36, 36)   # Kachel im Aufklappraster der Symbolwahl
GEWICHT_SYMBOL_NAME = (1, 5)   # Breitenverhältnis Symbolwahl : Namensfeld in Erstellen-Fenstern
NAME_MAX_ZEICHEN = 40   # längster Name einer Aktion / eines Assistenten
REITER_DROPDOWN_RAND = 2          # Abstand oben/unten um das Dropdown, das eine zu schmale Reiterleiste ersetzt

# Höhenfelder im Band („Kopfzeilenhöhe“, „Fußzeilenhöhe“): Zahlfeld mit kleinen Auf-/Ab-Knöpfen
BREITE_ZAHLFELD_BAND = 72         # Mindestbreite des Zahlfeldes
HOEHE_ZAHLFELD_BAND = 22          # Höhe des Zahlfeldes und seiner Knöpfe
GROESSE_ZAHLFELD_KNOPF = (22, 22)
ICON_ZAHLFELD = 16                # Symbol vor dem Zahlfeld

# Vorschau im Fenster „Inhaltsverzeichnis“
SCHRIFT_VORSCHAU_VERZEICHNIS = 13   # Pixelgröße der gemalten Beispielzeilen

# Verzeichnisvorschau (Baustein) und Meldung nach „Automatisch markieren“
EINZUG_VORSCHAU_VERZEICHNIS = 10    # Einzug je Ebene der gemalten Beispielzeilen
ABSTAND_VORSCHAU_VERZEICHNIS = 6    # Abstand zwischen den gemalten Beispielzeilen und -spalten
INDEX_HINWEIS_MS = 6000             # Dauer der Meldung nach „Automatisch markieren“ in der Statusleiste
VERZEICHNIS_HINWEIS_MS = 6000       # Dauer der Meldung „keine Überschriften“ nach dem Fenster „Inhaltsverzeichnis“
HOEHE_VORSCHAU_VERZEICHNIS = 250    # Baustein „Verzeichnisvorschau“: Höhe des Blatts mit den Beispielzeilen

# Zeichenstile: Stiftbreiten und Eckenradien für Vorschauen, Bildchen und Griffe (Werte exakt wie bisher an den Stellen; fast gleiche Werte stehen
# bewusst getrennt – Kandidaten zum Vereinheitlichen: 1,2 / 1,3 / 1,4 / 1,5 sowie 2 / 3 / 4 / 5)
QWIDGETSIZE_MAX = 16777215          # größte Breite/Höhe, die Qt kennt (hebt eine gesetzte Obergrenze auf)
STIFT_BILDCHEN = 1.2                # Rand und Linien in Bildchen, Vorschauen und Griffen
STIFT_BILDCHEN_LINIE = 1.3          # Linien der Textumbruch- und Objektbildchen
STIFT_SYMBOL = 1.4                  # Linien der Sinnbilder im Exportdialog und im Kopf-Dropdown
STIFT_AUSWAHL = 1.5                 # Auswahlumriss und gestrichelte Tabellenränder
STIFT_BETONT = 2                    # betonte Linie (Auswahlpunkte, Rahmen im Bildschirmfoto)
STIFT_KREIS = 2.5                   # Ring um den gewählten Farbpunkt
STIFT_STARK = 3                     # kräftige Linie der Listenvorschau
STIFT_VORGABE_KONTUR = 1.1          # Rand des „A“ im Kachelbild der Texteffekte
STIFT_LINIE_MIN = 0.6               # dünnste Linie, die noch gezeichnet wird (Linienobjekt)
RAND_SPALTE_OBEN = 36               # Abstand der Spaltenkarte vom oberen Bildrand (Smartart „Spaltenliste“)
RAND_SPALTE_ABZUG = 44              # Höhe, die oben und unten von der Spaltenkarte abgezogen wird
ABSTAND_STAPEL = 10                # Versatz je Ebene im gestapelten Smartart-Bild
HOEHE_STAPEL = 70                   # Höhe einer Ebene im gestapelten Smartart-Bild
ANTEIL_SCHRIFT_KACHEL = 0.62        # Schrifthöhe im Kachelbild einer Voreinstellung (Anteil der Kachelhöhe)
ANTEIL_SCHRIFT_KACHEL_GROSS = 0.7   # Schrifthöhe im Kachelbild einer WordArt-Vorlage (Anteil der Kachelhöhe)
ANTEIL_SCHRIFT_BUCHSTABENSYMBOL = 0.9   # Buchstabe als großes Band-Symbol (F, K, U, x², x₂ im Gruppendetail): Schriftgröße als Anteil der Symbolgröße, so hoch wie die gezeichneten Symbole daneben
STAERKE_BILDEFFEKT_DUNKEL = 0.7     # Stärke der dunklen Kante beim Relief
STAERKE_BILDEFFEKT_HELL = 0.8       # Stärke der hellen Kante beim Relief
STAERKE_BILDEFFEKT_RAND = 0.3       # Stärke der Abdunklung am unteren Rand beim Relief
RADIUS_ZEICHNUNG_FEIN = 1.5         # Titelbalken im Diagrammbildchen
RADIUS_ZEICHNUNG_KLEIN = 2          # kleine Felder in Bildchen
RADIUS_ZEICHNUNG = 3                # Kacheln und Knöpfe in Bildchen
RADIUS_ZEICHNUNG_MITTEL = 4         # Galerie-Auswahl
RADIUS_ZEICHNUNG_GROSS = 5          # Objekt-Kachel, Farbwähler-Rahmen, Objekt-Schaltfläche
RADIUS_ZEICHNUNG_KACHEL = 6         # Beschriftungsband der Vorlagenkachel
# Schriftgrößen der gemalten Vorschauen (Pixel) und Textproben (Punkte)
SCHRIFT_GALERIE_BESCHRIFTUNG_PT = 8.5
SCHRIFT_GALERIE_ABZUG_PT = 0.5
SCHRIFT_RASTER_ZAHL_PX = 13
SCHRIFT_RUBY_VORSCHAU_PX = 22
SCHRIFT_TEXTEFFEKT_VORSCHAU_PX = 36
SCHRIFT_WASSERZEICHEN_VORSCHAU_PX = 40
SCHRIFT_TEXTVERFORMUNG_PFAD_PT = 40   # Punktgröße des Pfades „abcde“, der in der Textverformungs-Kachel verformt wird
SCHRIFT_LISTE_KLEIN_PX = 10
SCHRIFT_LISTE_BEISPIEL_PX = 16
SCHRIFT_LISTE_ZAHL_PX = 13
SCHRIFT_LISTE_TITEL_PT = 18
SCHRIFT_BANDSTIL_PT = 8
SCHRIFT_ANSICHT_PROBE_PT = 12
SCHRIFT_PAPIERTON_NAME_PT = 13
SCHRIFT_SONDERZEICHEN_PX = 17
SCHRIFT_HILFE_SERIF_PT = 12.5
SCHRIFT_HILFE_ABSCHNITT_PT = 8
# Handbuch (Lesetext der Hilfe): Schrift und Größen folgen den Dashboard-Seiten; die übrigen Werte standen früher als Zahlen im Hilfemodul
SCHRIFT_HANDBUCH_TEXT_PT = SCHRIFT_DASHBOARD_TEXT                       # Fließtext: Grundschrift der Dashboard-Seiten
SCHRIFT_HANDBUCH_UEBERSCHRIFT_PT = {1: SCHRIFT_DASHBOARD_TITEL, 2: SCHRIFT_UEBERSCHRIFT, 3: SCHRIFT_DASHBOARD_TITEL_KLEIN}   # je Überschriftenebene
SCHRIFT_HANDBUCH_TASTE_PT = SCHRIFT_DASHBOARD_KLEIN                     # Tastenchips und Wege (Schrift mit fester Breite)
ABSTAND_HANDBUCH_UEBER_UEBERSCHRIFT = {1: 6, 2: 34, 3: 20}              # je Überschriftenebene
ABSTAND_HANDBUCH_UEBER_UEBERSCHRIFT_SONST = 14
ABSTAND_HANDBUCH_UNTER_UEBERSCHRIFT = {1: 4, 2: 10, 3: 6}
ABSTAND_HANDBUCH_UNTER_UEBERSCHRIFT_SONST = 6
ABSTAND_HANDBUCH_ABSATZ = 10                                            # unter einem Absatz
ZEILENHOEHE_HANDBUCH_PROZENT = 128.0
RAND_HANDBUCH_MERKKASTEN = (10, 4, 6, 4)                                # links, oben, rechts, unten
RAND_HANDBUCH_TEXT = 28                                                 # Rand um den Lesetext
RAND_HANDBUCH_TEXT_SCHMAL = 12                                          # … in einem schmalen Fenster
BREITE_HANDBUCH_SCHMAL = 520                                            # bis zu dieser Breite gilt der schmale Rand
BREITE_HANDBUCH_SPALTE = 780                                            # breiter wird die Lesespalte nicht
POLSTER_HANDBUCH_TABELLENZELLE = 9
ABSTAND_HANDBUCH_TABELLE = (6, 14)                                      # über und unter einer Tabelle
BREITE_HANDBUCH_TABELLE_PROZENT = 100
BREITE_HANDBUCH_TABELLENSPALTEN_PROZENT = (34, 66)                      # Tabelle mit zwei Spalten: Weg links, Erklärung rechts
DECKKRAFT_HANDBUCH_LINIE = 90                                           # Trennlinien der Tabellen (von 255)
DECKKRAFT_HANDBUCH_KASTEN = 18                                          # Grund der Merkkästen und Tastenchips (von 255)
VERSATZ_HANDBUCH_SPRUNG = 8                                             # so viel Luft bleibt über der angesprungenen Überschrift
SCHRIFT_HILFE_TITEL_PLUS_PT = 3
SCHRIFT_LINEAL_PX = 11
SCHRIFT_UEBERSCHRIFT_PLUS_PT = 2    # Überschrift in Dialogen: so viel größer als der Text
SCHRIFT_GRUPPENKOPF_FAKTOR = 0.85   # Gruppenköpfe in Listen: Anteil der Textgröße
SCHRIFT_DIAGRAMMNAME_FAKTOR = 1.35  # Name der Diagrammart: Vielfaches der Textgröße
SCHRIFT_EINFUEGEN_VORSCHAU_PT = 12  # Textprobe im Einfügen-Fenster
# Zugaben und Teiler von Größen, die aus Inhalt berechnet werden
GALERIE_KACHEL_LUECKE, GALERIE_RAND_BREIT, GALERIE_RAND_UNTEN = 2, 18, 4
RASTER_ROLLE_ZUGABE = 2
DROPDOWN_KACHEL_ABZUG_FLACH, DROPDOWN_KACHEL_ABZUG_ZEILE = 4, 6
FARBWAEHLER_ZUGABE_HOCH, FARBWAEHLER_ZUGABE_LINKS, FARBWAEHLER_ZUGABE_RECHTS = 14, 6, 8
VORLAGENKACHEL_ZUGABE_BREIT, VORLAGENKACHEL_ZUGABE_HOCH = 12, 44
LISTE_KACHEL_ZUGABE, LISTE_KACHELN_REIHEN = 8, 2
BANDGRUPPE_KNOPF_ZUGABE = 8
BANDGRUPPE_ABSTAND = 3
BANDGRUPPE_RAND_KOMPAKT, BANDGRUPPE_RAND_NORMAL, BANDGRUPPE_RAND_OBEN = 1, 3, 2
BANDSTIL_SPALTENBREITE, BANDSTIL_ZUGABE_BREIT, BANDSTIL_ZUGABE_HOCH = 85, 4, 2
KACHEL_SEITENVERHAELTNIS = (3, 4)    # Höhe zu Breite der Kacheln im Einfügen-Fenster
EINFUEGEN_TYP_ZEILEN, EINFUEGEN_LISTE_ZEILEN = 5, 9
SONDERZEICHEN_ZELLEN_REIHEN, SONDERZEICHEN_SONDER_ZEILEN, SONDERZEICHEN_KOPF_ZEILEN = 5, 12, 8
SONDERZEICHEN_ZELLEN_SPALTEN = 8          # Fenster „Symbol“: Wunschbreite des Zeichenrasters in Zellen
SONDERZEICHEN_BILDSPALTE = 56             # Bildspalte der Liste „Sonderzeichen“
SONDERZEICHEN_SYMBOLSPALTE_MIN, SONDERZEICHEN_SYMBOLSPALTE_ANTEIL = 60, 0.45   # Spalte „Benutzerdefinierte Symbole“: kleinste Breite, Anteil an der Liste
GEWICHTE_SONDERZEICHEN_CODE = (1, 2)      # „Zeichencode“ und „Von“ nebeneinander
SYMBOLKLAPPE_SPALTEN, GROESSE_SYMBOLKLAPPE_KACHEL = 12, (24, 24)   # Klappe „Symbol“: Kacheln je Zeile und Kachelgröße
SUCHEN_KNOPF_ZUGABE, SUCHEN_ELEMENTE_ZUGABE = 2, 8
# Kopf- und Fußzeile direkt auf dem Blatt bearbeiten (Felder über dem Kopf- und Fußbereich)
KOPFFUSS_FELD_HOEHE_MM = 10          # Höhe des Textfeldes
KOPFFUSS_FUSS_VON_UNTEN_MM = 18      # Fußzeile: Oberkante des Feldes über der unteren Blattkante
KOPFFUSS_LINIE_ABSTAND = 6           # gestrichelte Linie unter dem Kopf- bzw. über dem Fußfeld
KOPFFUSS_LINIE_HOEHE = 3             # Höhe der Fläche, in deren Mitte die Linie liegt
KOPFFUSS_ETIKETT_ABSTAND = 4         # Etikett „Kopfzeile“/„Fußzeile“ neben der Linie
KOPFFUSS_ETIKETT_RAND = (10, 3)      # Innenrand des Etiketts als Pille (waagerecht, senkrecht)
KOPFFUSS_SCHRIFT_PX = 13             # Schriftgröße der Zeile bei 100 % (wie die Seite sie zeichnet)
KOPFFUSS_SCHRIFT_PX_MIN = 6          # kleinste Schrift im Feld bei starkem Verkleinern
KOPFFUSS_SCHRIFT_PT = 10.0           # dieselbe Größe in Punkt (Vorgabe ohne eigene Schriftgröße)
KOPFFUSS_SPEICHERN_MS = 200          # Pause nach dem Tippen, bevor der Text in die Seiteneinrichtung geht
KOPFFUSS_LEISTE_ABSTAND = 6          # Leiste mit den Seitenzahl-Knöpfen neben dem Etikett
KOPFFUSS_KACHEL = (92, 80)           # Kachel einer Position im Feld „Seitenzahl einfügen“ (Breite, Höhe)
KOPFFUSS_KACHEL_BILD = (40, 50)      # Seitenbildchen auf der Kachel
SEITENZAHL_KACHEL = (92, 96)         # Seitenbildchen in der Galerie „Seitenzahl ▾“ (Breite, Höhe)
SEITENZAHL_SPALTEN = 5               # Kacheln je Reihe dieser Galerie
KOPFZEILEN_LINIE_KACHEL = (120, 14)  # Strichbild im Menü „Kopfzeilen ▾“
KOPFZEILEN_GALERIE_HOEHE = 620       # ab dieser Höhe rollt die Linienliste, damit sie unter dem Band aufklappt
KOPFFUSS_NUMMER_MAX = 99999        # größter Startwert der Seitennummerierung
KOPFFUSS_HINWEIS_MS = 4000           # Dauer eines Hinweises in der Statusleiste
DECKBLATT_HINWEIS_MS = 6000          # Dauer des Hinweises nach dem Einfügen eines Deckblatts
DECKBLATT_SPALTEN = 4                # Seitenbilder je Zeile der Deckblatt-Galerie
DECKBLATT_KACHEL = (130, 184)        # Seitenbild eines Deckblatts in der Galerie (Breite, Höhe)
DECKBLATT_GALERIE_HOEHE = 640        # ab dieser Höhe rollt die Deckblatt-Galerie (einschließlich ihrer Fußzeile)
WASSERZEICHEN_GALERIE_HOEHE = 620    # ab dieser Höhe rollt die Wasserzeichen-Galerie, damit sie unter dem Band aufklappt
HOEHE_SEITENKLAPPE_ZEILE = 52        # Zeile der Klappen „Ränder“, „Ausrichtung“, „Größe“, „Spalten“ und „Textrichtung“: überall gleich hoch, damit das Blattbild überall gleich groß ist
BREITE_SEITENKLAPPE_BILD = 44        # Feld des Blattbilds links in diesen Zeilen (quadratisch: Hoch- und Querformat gleich groß)
BREITE_SEITENKLAPPE_RAENDER, BREITE_SEITENKLAPPE_GROESSE, BREITE_SEITENKLAPPE_SCHMAL = 320, 240, 170   # Zeilenbreite: „Ränder“, „Größe“, „Ausrichtung“ und „Spalten“
BREITE_SEITENKLAPPE_TEXTRICHTUNG = 330   # Zeilenbreite der Klappe „Textrichtung“ (lange Namen)
ZEILENTAKT_SEITENBILDCHEN = 4        # Abstand der angedeuteten Textzeilen im Blattbild dieser Klappen
LUECKE_SPALTEN_SEITENBILDCHEN = 3    # Lücke zwischen den Textspalten im Blattbild der Klappe „Spalten“
ANTEIL_KLAPPE_UMSCHLAGBILDCHEN = 0.5 # Spitze der Verschlussklappe im Umschlagbild der Klappe „Größe“ (Anteil der Höhe)
KOPFFUSS_BILD_HOEHE_MM = 12          # größte Höhe eines Bildes beim Einfügen in Kopf- oder Fußzeile (danach frei veränderbar)

# Feinschliff der Oberfläche: Flächen als Karten, Reiter als Pillen, weiche Knöpfe, Blattschatten, Lineale an der Seite
RADIUS_WERKZEUGKNOPF = 7             # Werkzeugknöpfe in Band und Leisten
RADIUS_BANDKARTE = 13                # die abgerundete Fläche des Bandes
RADIUS_BANDREITER = 10               # Reiter des Bandes als Pille (auch der Kontext-Reiter)
MARGIN_BANDKARTE = '4px 8px'         # Luft um die Bandkarte – innerhalb der festen Bandhöhe, nie zusätzlich
BANDTRENNER_ANTEIL = 0.6             # Länge des Trennstrichs zwischen Bandgruppen als Anteil der Gruppenhöhe
BANDTRENNER_MISCHUNG = 0.22          # so viel Mittelfarbe mischt der Trennstrich in den Bandgrund (blass)
BLATTSCHATTEN_WEITE = 12             # weicher Schatten um das Blatt: Ausdehnung in Bildpunkten
BLATTSCHATTEN_VERSATZ = 2            # Versatz des Schattens nach unten
RAND_SEITENKARTE = 6                 # Luft um die Karte aus Seitenleiste und Symbolleiste rechts
RADIUS_SEITENKARTE = 12              # ihre Eckenrundung
RADIUS_LINEAL = 4                    # Eckenrundung der Lineale
LINEAL_ABSTAND = 6                   # Abstand des senkrechten Lineals zum linken Blattrand
LINEAL_ALPHA_ZAHL, LINEAL_ALPHA_STRICH = 150, 90     # Deckkraft der Zahlen und Teilstriche (zurückhaltend)
LINEAL_MARKE_HALB, LINEAL_MARKE_SPITZE, LINEAL_MARKE_RAND = 5, 7, 1.5   # Dreiecksmarke am Lineal: halbe Breite, Länge bis zur Spitze, Abstand zur Linealkante
LINEAL_FANG = 6                      # so nahe (Bildpunkte) muss die Maus an einer Marke sein
LINEAL_TAB_ARM, LINEAL_TAB_PUNKT = 6, 1.5            # Tabstopp-Zeichen im Lineal: Länge seiner Striche, Radius des Dezimalpunkts
STIFT_LINEAL_TAB = 2                 # Strichbreite des Tabstopp-Zeichens
LINEAL_TAB_WEG = 14                  # so weit (Bildpunkte) unter das Lineal gezogen, wird ein Tabstopp gelöscht
RADIUS_BLATTPILLE = 10               # Pillen auf dem Blatt (Etikett und Knöpfe der Kopf- und Fußzeile)
PADDING_BLATTPILLE = '2px 10px'      # ihr Innenabstand
LEERZUSTAND_ICON = 40                # Symbol im Leerzustand der Schreibhilfe

# Maße, die zuvor als Zahlen in den Funktionsdateien standen
PROZENT_GANZ = 100                           # Teiler einer Angabe in Prozent
BEIDSEITIG = 2                               # ein Rand zählt auf beiden Seiten (oben und unten, links und rechts)
PX_JE_ZOLL, PT_JE_ZOLL = 96, 72              # Bildpunkte und Punkt je Zoll (Umrechnung Punkt → Bildpunkte)
SCHRIFT_OBERFLAECHE_MIN_PT = 6.0             # kleinste Schrift der Oberfläche beim Verkleinern der Ansicht
GROESSE_PROGRAMMFENSTER = (1380, 860)        # Programmfenster beim Start (höchstens so groß wie der Bildschirm)
FARBWAEHLER_ZUSATZZEILEN = 2                 # Zeilen des Farbwählers unter den Farbkacheln
SCHRIFT_LISTENSYMBOL_MIN_PX, ANTEIL_SCHRIFT_LISTENSYMBOL = 8, 0.75                    # Zeichen im Listensymbol: kleinste Schrift, Anteil der Zeilenhöhe
SCHRIFT_SEITENZAHL_BILDCHEN_MIN_PX, ANTEIL_SCHRIFT_SEITENZAHL_BILDCHEN = 7, 0.9       # Seitenzahl im Seitenbildchen
SCHRIFT_WASSERZEICHEN_BILDCHEN_MIN_PX, ANTEIL_SCHRIFT_WASSERZEICHEN_BILDCHEN = 6, 0.3  # Wasserzeichen im Seitenbildchen: kleinste Schrift, größter Anteil der Blatthöhe
ANTEIL_STIFT_PLUS_BILDCHEN = 0.16            # Strichbreite des Pluszeichens im Seitenbildchen (Anteil seiner Breite)
SCHRIFT_PLUS_BILDCHEN_MIN_PX, ANTEIL_SCHRIFT_PLUS_BILDCHEN = 8, 0.13                  # Beschriftung unter dem Pluszeichen
SCHRIFT_TEXTRICHTUNG_BILDCHEN_MIN_PX, ANTEIL_SCHRIFT_TEXTRICHTUNG_BILDCHEN = 7, 0.3   # Text im Bildchen der Textrichtung
STIFT_UMBRUCHZEILE_MIN, ANTEIL_STIFT_UMBRUCHZEILE = 1.2, 0.7                          # Textzeile im Umbruchsymbol: dünnste Linie, Anteil der Zeilenhöhe
EINGABELISTE_ZUGABE_HOCH, HOEHE_EINGABELISTE_LEER = 8, 40                             # Liste im Eingabefenster: Zugabe zur Zeilensumme, Höhe ohne Einträge
SCHRIFT_EBENENBILD_MIN_PX, ANTEIL_SCHRIFT_EBENENBILD = 8, 0.62                        # Nummer im Ebenenbild „Gliederung anpassen“
STIFT_EBENENLINIE = 3                        # Textlinie im Ebenenbild „Gliederung anpassen“
HOEHE_RAHMENARTEN_SEITENRAND, HOEHE_RAHMENARTEN = 46, 104                             # Liste der Linienarten: beim Seitenrand niedriger (dort steht zusätzlich „Art:“)
SCHRIFT_RUBY_VORSCHAU_MIN_PX, FAKTOR_SCHRIFT_RUBY_VORSCHAU = 6, 1.6                   # Lautschrift in der Vorschau
HOEHE_TEXTEFFEKT_MIN, HOEHE_TEXTEFFEKT_KNOPFZEILE = 300, 20                           # Texteffekt-Fenster: Mindesthöhe, Abzug für die Knopfzeile
ANTEIL_SCHRIFT_UMSCHLOSSEN_GROSS, ANTEIL_SCHRIFT_UMSCHLOSSEN = 0.42, 0.5              # Zeichen im Bild „umschlossenes Zeichen“ (Form vergrößert / Zeichen verkleinert)
SCHRIFT_KNOTENFELD_MIN_PX, ANTEIL_SCHRIFT_KNOTENFELD = 8, 0.3                         # Eingabefeld eines Knotens im freien Bild
SCHRIFT_OBJEKTTEXT_MIN_PX = 6                # kleinste Schrift beim Tippen im Objekt
SCHRIFT_WORDART_VORGABE_PT, SCHRIFT_OBJEKTTEXT_VORGABE_PT = 36, 11                    # Schriftgröße ohne eigene Angabe: WordArt, übrige Textobjekte
SCHRIFT_KOMMENTARDATUM_MIN_PT, SCHRIFT_KOMMENTARDATUM_ABZUG_PT = 8.0, 3               # Datum auf der Kommentarkarte: kleinste Schrift, Abzug von der Textgröße
SCHRIFT_SCHIENE_MIN_PT, SCHRIFT_SCHIENE_FAKTOR = 7.0, 0.85                            # Beschriftung der Knöpfe in der Schiene
STIFT_FARBKACHEL_GEWAEHLT = 2                # Rand der gewählten Farb-, Verlaufs- und Bildkachel
SCHRIFT_RASTER_TEXT_MIN_PX, SCHRIFT_RASTER_TEXT_ABZUG_PX = 9, 5                       # mehrstelliger Text auf einer Rasterkachel
RASTER_KACHEL_ZUGABE, RASTER_BESCHRIFTUNG_ZUGABE = (10, 10), 4                        # Rasterkachel mit Beschriftung: Zugabe um das Bild, Zugabe unter der Schriftzeile
STIFT_GALERIE_AKTUELL = 1.4                  # Rand der aktuellen Galeriekachel
HOEHE_DIAGRAMMSTAPEL_MIN = 60                # niedrigste Seite des Diagramm-Popups
HOEHE_DIAGRAMMLISTE_MAX, HOEHE_DIAGRAMMLISTE_MIN, DIAGRAMMLISTE_ZUGABE_HOCH = 300, 120, 4   # rollende Listen im Diagramm-Popup (Filter, Namen)
STIFT_FORMSTIL_MAX, ANTEIL_STIFT_FORMSTIL = 2.5, 0.6                                  # Linie im Bildchen eines Formstils: breiteste Linie, Anteil der Strichstärke
SCHRIFT_VORLAGENKACHEL_MAX_PT, SCHRIFT_VORLAGENKACHEL_MIN_PT = 15.0, 9.0              # Schrift einer Formatvorlage in Kachel und Liste
SCHRIFT_VORLAGENKACHEL_VORGABE_PT, FAKTOR_SCHRIFT_VORLAGENKACHEL = 10, 0.8            # … Größe ohne eigene Angabe, Verkleinerung gegenüber dem Dokument
HOEHE_UMSCHLAG_EMPFAENGER = 110                       # Seitenleiste „Umschläge“: Feld der Empfängeranschrift
HOEHE_UMSCHLAG_ABSENDER = 80                          # … Feld der Absenderanschrift
HOEHE_UMSCHLAG_VORSCHAU, HOEHE_UMSCHLAG_VORSCHAU_KLEIN = 120, 100                      # … Vorschau und Einzug in der Leiste, Vorschau in den Umschlagoptionen
GROESSE_ZUFUHR_BILD, GROESSE_ZUFUHR_KNOPF = (28, 40), (44, 52)                         # Zufuhrmethode: Bild und Knopf darum
STIFT_UMSCHLAG = 1                                    # Linien der Umschlagbilder
TEILER_UMSCHLAG_MARKE, TEILER_UMSCHLAG_MARKE_OBEN, TEILER_UMSCHLAG_MARKE_RAND = 7, 20, 5    # Briefmarke im Umschlagbild: Größe, Abstand oben, Abstand rechts (Umschlaghöhe geteilt durch)
TEILER_EINZUG_PFEIL_BREITE, TEILER_EINZUG_PFEIL_HOEHE = 5, 10                              # Pfeil im Einzugsbild: halbe Breite, Höhe (Bildbreite bzw. -höhe geteilt durch)
ICON_PFEIL_TITEL = 12                                 # Pfeil „▾“ am Titelmenü eines Bereichs der rechten Seitenleiste

# Rahmenloses Hauptfenster (Fensterpunkte wie macOS, Kanten zum Ziehen der Größe)
GROESSE_FENSTERPUNKT = 12                    # Durchmesser eines Fensterpunkts (schließen, minimieren, maximieren)
ABSTAND_FENSTERPUNKTE = 8                    # Abstand zwischen den Fensterpunkten
RAND_FENSTERPUNKTE = (12, 0, 8, 0)           # Rand der Punktgruppe in der Dokumentreiterleiste
ZEICHEN_FENSTERPUNKT = 3                     # halbe Länge des Zeichens im Punkt beim Darüberfahren
STIFT_FENSTERPUNKT = 1.4                     # Strichbreite dieses Zeichens
BREITE_FENSTERKANTE = 6                      # Breite des Streifens am Fensterrand, an dem die Größe gezogen wird

# Genko-Einstellung (Seitenlayout ▸ Seitengestaltung)
GENKO_VORSCHAU_KAESTCHEN = 6                 # Kästchen über die kurze Blattseite im Vorschaubild (die Vorlage zeigt ein schematisches Raster)
GROESSE_GENKO_VORSCHAU = (282, 146)          # Vorschaufläche rechts neben Formatvorlage, Raster und Farbe (Breite, Höhe)
GROESSE_GENKO_AUSRICHTUNG = (44, 44)         # Bild der Kacheln „Hochformat“ und „Querformat“
BREITE_GENKO_DIALOG = 760                    # Fensterbreite wie in der Vorlage: Beschriftungen stehen links neben ihren Feldern

# Fenster „Zeilennummer-Optionen“ (Seitenlayout ▸ Zeilennummern)
BREITE_ZEILENNUMMERN_DIALOG = 560            # Fensterbreite wie in der Vorlage: Beginnen mit und Zählintervall stehen nebeneinander
GROESSE_ABSCHNITT_BILDCHEN = (150, 212)      # Seitenbild im Abschnittsbereich der linken Leiste wie in der Vorlage: höchstens so breit und hoch (px)

# Fenster „Textrichtung ändern“ (Seitenlayout ▸ Textrichtung)
GROESSE_TEXTRICHTUNG_BREIT = (236, 36)       # Bild der breiten Kacheln „Horizontal“ und „Asiatische Zeichen um 270 Grad drehen“
GROESSE_TEXTRICHTUNG_HOCH = (44, 84)         # Bild der vier hohen Kacheln (gedreht und senkrecht) in der Reihe dazwischen
GROESSE_TEXTRICHTUNG_VORSCHAU = (170, 150)   # Vorschaufläche rechts neben der Ausrichtung (Breite, Höhe)
SCHRIFT_TEXTRICHTUNG_MUSTER_PX = 15          # Mustertext in den Kacheln und in der Vorschau
TEXTRICHTUNG_VORSCHAU_ZEILEN = 4             # Zeilen (senkrecht: Spalten) fortlaufenden Mustertextes in der Vorschau
VIERTELDREHUNG = 90                          # Grad einer Vierteldrehung (gedrehter Mustertext)

# Schnellzugriff (Pfeil ▸ Menüband / Schnellzugriff anpassen)
PADDING_MENUE_TITEL = f'{DROPDOWN_ZEILE_PAD_V}px {ABSTAND_BLOCK}px'   # grauer Abschnittstitel in Menüs („Menüband“), bündig mit den Haken der Zeilen
RAND_SCHWEBELEISTE = (8, 8)                  # schwebende Leiste: Abstand zur oberen linken Ecke der Fläche beim Erscheinen (x, y)

# Unterschrift (Einfügen ▸ Unterschrift): Zeichenfläche und Bildchen der gespeicherten Unterschriften
HOEHE_ZEICHENFELD = 200                      # Zeichenfläche im Reiter „Zeichnen“ (die Breite folgt dem Fenster)
GROESSE_UNTERSCHRIFT_KACHEL = (132, 52)      # Bildchen einer gespeicherten Unterschrift in der Klappe (Breite, Höhe)
