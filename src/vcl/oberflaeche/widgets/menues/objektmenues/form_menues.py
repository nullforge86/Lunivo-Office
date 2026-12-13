"""Menüs und Galerie des Reiters „Zeichentools“ für Formen: „Form bearbeiten“ und die Stilgalerie „Abc“ (nur Aussehen; jede Wahl ruft einen Befehl).

``form_bearbeiten_menue(b)``  Form ändern ▸ (Raster der Formen des Katalogs nach Gruppen, ``b.menue_formAendernRaster``, Wahl ``formAendern``) · Punkte bearbeiten (``formPunkteBearbeiten``: Freiform, Kern: ``core/geometrie/freiform.py``)
``formstile_galerie(b)``      drei Kacheln „Abc“ im Band; der Pfeil öffnet die Stile einer Themenfarbe mit den Farbpunkten darunter (``objekt_menues.formstile``), Wahl ``formstil_anwenden`` (Form, Textfeld, WordArt)
``KLAPPEN`` / ``GALERIEN``    melden sie dem Band (``bild_diagramm_menues.py``)
"""
from __future__ import annotations

from PySide6.QtCore import QSize, Qt

from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from vcl.oberflaeche.widgets.bausteine.abstaende import STIFT_AUSWAHL
from vcl.oberflaeche.widgets.bausteine.abstaende import DROPDOWN_INNEN_FORM, GROESSE_FORMLINIE_KACHEL, GROESSE_FORMSTIL_KACHEL
import vcl.oberflaeche.rendering.formen.katalog as K
from vcl.oberflaeche.widgets.menues.objektmenues.objekt_menues import formstil_anwenden, formstil_zeichner, formstile_menue
from vcl.oberflaeche.widgets.bausteine.symbole import raster_symbol
from vcl.oberflaeche.widgets.menues.auswahl import RasterAuswahl

# Welche Stile die Kacheln im Band zeigen (Reihenfolge wie in der Vorlage: Umriss, Voll, Voll mit Verlauf; alle blau): (Zeile, Spalte) des Rasters
BAND_STILE = ((0, 1), (1, 1), (2, 1))


def form_bearbeiten_menue(b) -> MenueListe:
    """Menü „Form bearbeiten“."""
    m = MenueListe()
    m.einhaengen("Form ändern", b.menue_formAendernRaster())              # wie in der Vorlage ein Raster nach Gruppen, nicht Untermenüs je Gruppe
    m.eintrag("Punkte bearbeiten", lambda: b.formPunkteBearbeiten(),
              tip="Die Punkte der Form ziehen; Rechtsklick löscht einen Punkt, Doppelklick auf eine Kante fügt einen ein")
    return m


def formstile_galerie(b) -> dict:
    """Kacheln der Formstile."""
    kacheln = []
    for z, s in BAND_STILE:
        pm = raster_symbol(formstil_zeichner(f"z{z}{s}"), QSize(*GROESSE_FORMSTIL_KACHEL)).pixmap(QSize(*GROESSE_FORMSTIL_KACHEL))
        kacheln.append((f"Formstil {z + 1}/{s + 1}", pm, lambda k=f"z{z}{s}": formstil_anwenden(b.ed, k)))
    m = formstile_menue(None, lambda: b.ed, True)                     # derselbe Inhalt wie neben der Form im Dokument, im Band aber groß (ohne Einheitsmaß)
    return {"kacheln": kacheln, "menue": m, "name": "Formstile"}


def linien_galerie(b) -> dict:
    """Linien und Pfeile als Kacheln im Band (zwei Reihen, ``zeilen`` der Gruppe); Klick fügt die Linie ein (``formEinfuegen``).
    Der Pfeil daneben öffnet das Raster der Gruppe „Linie“ des Formenkatalogs."""
    from PySide6.QtCore import QRectF as R
    from PySide6.QtGui import QPalette, QPen
    from PySide6.QtWidgets import QApplication
    namen = list(dict(K.KATEGORIEN)["Linie"])

    def zeichner(name):
        """Zeichenfunktion einer Linienkachel."""
        def zeichne(p, r):
            """Linie zeichnen."""
            p.setPen(QPen(QApplication.palette().color(QPalette.WindowText), STIFT_AUSWAHL)); p.setBrush(Qt.NoBrush)
            p.drawPath(K.form_pfad(name, R(r).adjusted(DROPDOWN_INNEN_FORM, DROPDOWN_INNEN_FORM, -DROPDOWN_INNEN_FORM, -DROPDOWN_INNEN_FORM)))
        return zeichne
    kacheln = [(n, raster_symbol(zeichner(n), QSize(*GROESSE_FORMLINIE_KACHEL)).pixmap(QSize(*GROESSE_FORMLINIE_KACHEL)), lambda n=n: b.formEinfuegen(None, n)) for n in namen]
    menue = RasterAuswahl(getattr(b, "w", None), titel="Linien", spalten=5, groesse=QSize(*GROESSE_FORMLINIE_KACHEL))
    for n in namen:
        menue.kachel(n, n, zeichner(n)).setCheckable(False)
    menue.gewaehlt.connect(lambda n: b.formEinfuegen(None, n))
    return {"kacheln": kacheln, "menue": menue, "name": "Linien"}


KLAPPEN = {"formBearbeiten": form_bearbeiten_menue}
GALERIEN = {"zeichenFormstile": formstile_galerie, "zeichenLinien": linien_galerie}
