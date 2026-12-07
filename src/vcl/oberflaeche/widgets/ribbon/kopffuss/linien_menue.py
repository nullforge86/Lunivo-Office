"""Das Menü „Kopfzeilen ▾“ nach der Vorlage: „Keine Linie“, jede Linienart als Strichbild in einer eigenen Reihe und darunter „Kopfzeilenfarbe ▸“
mit „Automatisch“, dem Farbraster und „Mehr Farben“ (das Fenster „Farben“ in der Seitenleiste)."""
from __future__ import annotations

from PySide6.QtCore import QSize
from PySide6.QtGui import QColor
from PySide6.QtWidgets import QWidget

from writer.anbindung import kopflinie_masse, kopflinien
from writer.funktionen.kopffuss import blattklappen as T
from vcl.oberflaeche.rendering.formen.flaechen import strich_zeichner
from vcl.oberflaeche.widgets.bausteine.abstaende import KOPFZEILEN_GALERIE_HOEHE, KOPFZEILEN_LINIE_KACHEL
from vcl.oberflaeche.widgets.bausteine.farben import KOPFZEILEN_FARBRASTER, Farbe
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf
from vcl.oberflaeche.widgets.menues.auswahl import FarbPalette, RasterAuswahl


def linien_menue(holen, fenster: QWidget) -> RasterAuswahl:
    """``holen()`` liefert die Befehle des Frameworks für das aktuelle Dokument (oder ``None``). Das Menü entsteht mit dem Reiter; welche Linie und
    Farbe gelten, wird bei jedem Aufklappen gelesen. ``fenster``: das Programmfenster, in dessen Seitenleiste „Farben“ erscheint."""
    menue = RasterAuswahl(fenster, spalten=1, groesse=QSize(*KOPFZEILEN_LINIE_KACHEL), hoehe_max=KOPFZEILEN_GALERIE_HOEHE)

    def ausfuehren(befehl) -> None:
        """Linienbefehl ausführen."""
        menue.close()
        fw = holen()
        if fw is not None:
            befehl(fw)

    keine = knopf_knopf("standard", T.LINIE_KEINE)
    keine.clicked.connect(lambda: ausfuehren(lambda fw: fw.kopflinie_setzen("")))
    menue.kopf(keine)
    for art in kopflinien():
        menue.kachel(art, "", strich_zeichner(art, kopflinie_masse(art)[0]))
    menue.gewaehlt.connect(lambda art: ausfuehren(lambda fw: fw.kopflinie_setzen(art)))
    menue.trenner()
    farben = FarbPalette(menue, keine_text=T.LINIE_FARBE_AUTO, keine_haken=True, raster=KOPFZEILEN_FARBRASTER, titel=T.LINIE_FARBE,
                         start=QColor(Farbe.SCHWARZ), zuletzt=False, weitere_text=T.LINIE_FARBE_MEHR, pipette=False)
    farben.gewaehlt.connect(lambda c: ausfuehren(lambda fw: fw.kopflinie_farbe_setzen("" if c is None else c.name())))
    menue.untermenue_einhaengen(farben, T.LINIE_FARBE)

    def stand() -> None:
        """Aktuelle Linie markieren."""
        fw = holen()
        art, farbe = fw.kopflinie() if fw is not None else ("", "")
        for name, kachel in menue.knoepfe.items():
            kachel.setChecked(name == art)
        farben.keine_haken_setzen(not farbe)

    menue.aboutToShow.connect(stand)
    return menue
