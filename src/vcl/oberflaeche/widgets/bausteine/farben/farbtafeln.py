"""Farbtafeln des Themas: hell, dunkel, weicher Kontrast und die Kennfarben der Anwendungen."""
from __future__ import annotations


FARBEN = {
    False: dict(bg="#f3f4f6", flaeche="#ffffff", karte="#ffffff", tafel="#ffffff", feld="#ffffff", dokleiste="#f3f4f6", rand="#d9dde3",       # tafel wie flaeche: die Seitenleisten sind Karten wie das Band
                text="#1f2328", text2="#59616b", hover="#e6eaf0", akzent="#2f6fb5", weich="#d8e6f7", grau="#7a828c", griff="#c3c9d1",
                griff_h="#a9b1bb"),
    # Dunkel in drei Ebenen: Fensterrahmen und Leisten #1B1C1F, die Arbeitsfläche hinter dem Blatt etwas heller #2B2D31 (Palette „Dark“, siehe
    # ``_setze``), das Blatt weiß. Karten (Band, Seitenleiste) #26282C mit Rand #33363B, Knöpfe und Menüs #2C2F34, Eingabefelder #1F2124,
    # Überfahren #34373D, gewählt #2F4A7A; Schrift #E6E9EC, Nebenschrift #A7AFB7, Deaktiviertes #7C858E
    True: dict(bg="#1b1c1f", flaeche="#26282c", karte="#2c2f34", tafel="#26282c", feld="#1f2124", dokleiste="#1b1c1f", rand="#33363b",
               text="#e6e9ec", text2="#a7afb7", hover="#34373d", akzent="#4a8fd8", weich="#2f4a7a", grau="#7c858e", griff="#454b52",
               griff_h="#5a6169"),
}

ARBEITSFLAECHE_DUNKEL = "#2b2d31"                                  # dunkles Thema: die Fläche hinter dem Blatt (hell: siehe ``_hell_feinschliff``)


WEICHE_FARBEN = {
    False: dict(bg="#efebe3", flaeche="#f5f2ec", karte="#ffffff", tafel="#f5f2ec", feld="#ffffff", dokleiste="#efebe3", rand="#c9c3b8",
                text="#232019", text2="#5a5449", hover="#e4dfd5", akzent="#2f6fb5", weich="#d8e6f7", grau="#86806f", griff="#c9c3b8",
                griff_h="#b3ac9e"),
    True: dict(bg="#3d444b", flaeche="#3d444b", karte="#434b53", tafel="#394046", feld="#343a40", dokleiste="#343a40", rand="#525b63",
               text="#dde2e6", text2="#b9c1c8", hover="#4a525a", akzent="#75abe8", weich="#35506b", grau="#8c949b", griff="#59626b",
               griff_h="#6b747d"),
}

# Kennfarbe je Anwendung (aus dem jeweiligen Programmsymbol gemessen): Writer blau, PDF-Editor rot, Präsentations-Editor orange. Sie ersetzt in
# Hell und Dunkel die Akzentfarbe (``akzent``) und deren helle Fläche (``weich``), damit man am Fenster sieht, in welchem Editor man ist.
# ``False`` = helles, ``True`` = dunkles Thema.
# Farbe der Blattsymbole auf der Startseite je Anwendung (Werte aus Kays Vorlage „Lunivo-Dashboard.svg“)
BLATTFARBEN = {"writer": "#5a91e9", "pdf": "#d66c72", "praesentation": "#e5a05c"}

KENNFARBEN = {
    "writer": {False: dict(akzent="#2060d0", weich="#d6e3fa"), True: dict(akzent="#4f8bea", weich="#2a468a")},
    "pdf": {False: dict(akzent="#c8141c", weich="#fadcdd"), True: dict(akzent="#f0666b", weich="#6e262a")},
    "praesentation": {False: dict(akzent="#cf4f06", weich="#fde4d0"), True: dict(akzent="#f8923a", weich="#70401a")},
}

