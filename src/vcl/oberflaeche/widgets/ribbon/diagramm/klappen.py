"""Klappen der Knöpfe im Reiter „Diagrammtools“: baut Menüs und Galerien aus den Datenbeschreibungen des Frameworks und den Dropdown-Bausteinen.

``menue_diagrammElement``     Menü „Diagrammelement hinzufügen“: je Element ein Untermenü aus Zeilen mit Sinnbild (``RasterAuswahl`` mit
                              ``zeilenkachel``, wie das Menü „Ränder“) und „Weitere Optionen …“ im Fuß
``menue_diagrammTyp_<Symbol>`` Galerie eines Typ-Knopfes: Bildkacheln der Untertypen in Abschnitten (``RasterAuswahl``)
Was die Klappen enthalten, steht im Framework; hier stehen weder Einträge noch Texte. Jede Klappe liest sich beim Öffnen neu."""
from __future__ import annotations

from PySide6.QtCore import QRectF, QSize
from PySide6.QtGui import QIcon, QPainter, QPixmap

from vcl.oberflaeche.rendering import diagramme as D
from vcl.oberflaeche.widgets.bausteine.abstaende import BREITE_ELEMENT_SINNBILD, GROESSE_DIAGRAMMTYP_KACHEL, GROESSE_ELEMENT_ZEILE, ICON_ELEMENT_MENUE, SPALTEN_DIAGRAMMTYP
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from vcl.oberflaeche.widgets.menues.auswahl import RasterAuswahl, zeilenkachel
from vcl.oberflaeche.widgets.menues.objektmenues import diagramm_strichbild as diagramm_sinnbild
from writer.anbindung import beispiel
from writer.werkzeugleisten.diagramm import TYP_KNOEPFE


def _typ_bild(untertyp: str, groesse: QSize) -> QPixmap:
    """Das Bild eines Untertyps: das Diagramm selbst mit Beispieldaten, als Kachel ohne Beschriftung (wie im Fenster „Diagramm“)."""
    _titel, rubriken, reihen = beispiel(untertyp)
    return QPixmap.fromImage(D.bild(untertyp, "", rubriken, reihen, groesse.width() * 2, groesse.height() * 2, kachel=True))


def _bild_zeichner(bild: QPixmap):
    """Zeichenfunktion für ``zeilenkachel``: setzt das fertige Bild in das Feld der Zeile."""
    def zeichnen(p: QPainter, feld: QRectF) -> None:
        """Bild in die Kachel zeichnen."""
        p.drawPixmap(feld, bild, QRectF(bild.rect()))
    return zeichnen


class DiagrammKlappen:
    # ---- Diagrammelement hinzufügen ------------------------------------------------------------------------------------------------
    """Aufklappmenüs des Reiters „Diagramm“."""
    def menue_diagrammElement(self) -> MenueListe:
        """Klappe der Diagrammelemente."""
        m = MenueListe(self.w)
        m.aboutToShow.connect(lambda: self._dg_elemente_fuellen(m))
        self._dg_elemente_fuellen(m)
        return m

    def _dg_elemente_fuellen(self, m: MenueListe) -> None:
        """Das Menü aus der Beschreibung des Frameworks neu aufbauen, damit Haken und Sinnbilder zum gewählten Diagramm passen."""
        for alt in m.actions():
            if alt.menu() is not None:
                alt.menu().deleteLater()
        m.clear()
        fw = self._dfw()
        if fw is None:
            return
        zeile = QSize(*GROESSE_ELEMENT_ZEILE)
        for element in fw.menue_elemente():
            unter = RasterAuswahl(m, spalten=1, groesse=zeile)
            for wahl in element.unter:
                if wahl.haken is None:                                      # Zeile ohne Haken: „Weitere Optionen …“ steht im Fuß
                    unter.fuss(wahl.text, lambda a=wahl.befehl: (m.close(), self._dg_aktion(a)))
                    continue
                bild = diagramm_sinnbild(fw.sinnbild_daten(wahl.symbol))
                unter.kachel(wahl.befehl, wahl.text, zeilenkachel(_bild_zeichner(bild), wahl.text, bild_breite=BREITE_ELEMENT_SINNBILD, titel_fett=False),
                             aktuell=wahl.haken)
            unter.gewaehlt.connect(lambda aktion: (m.close(), self._dg_aktion(aktion)))
            unter.setIcon(QIcon(diagramm_sinnbild(fw.sinnbild_daten(element.symbol), QSize(ICON_ELEMENT_MENUE, ICON_ELEMENT_MENUE))))
            m.untermenue_einhaengen(unter, element.text)

    # ---- Typ-Knöpfe ----------------------------------------------------------------------------------------------------------------
    def _dg_typ_galerie(self, symbol: str) -> RasterAuswahl:
        """Die Galerie des Typ-Knopfes ``symbol``: Abschnitte mit Überschrift, darunter die Untertypen als Bildkacheln. Die Bilder entstehen
        beim ersten Aufklappen; bei jedem Aufklappen wird die Kachel der geltenden Diagrammart markiert."""
        groesse = QSize(*GROESSE_DIAGRAMMTYP_KACHEL)
        galerie = RasterAuswahl(self.w, spalten=SPALTEN_DIAGRAMMTYP, groesse=groesse)
        galerie.gewaehlt.connect(self._dg_aktion)

        def zeigen() -> None:
            """Typengalerie füllen."""
            fw = self._dfw()
            gruppen = fw.typgruppen(symbol) if fw is not None else ()
            if not galerie.knoepfe:
                for gruppe in gruppen:
                    galerie.abschnitt(gruppe.titel)
                    for kachel in gruppe.kacheln:
                        galerie.kachel(kachel.aktion, kachel.name, _typ_bild(kachel.untertyp, groesse))
                galerie.neu_messen()
            for gruppe in gruppen:
                for kachel in gruppe.kacheln:
                    galerie.knoepfe[kachel.aktion].setChecked(kachel.gewaehlt)
        galerie.aboutToShow.connect(zeigen)
        return galerie


def _typ_klappen() -> None:
    """Je Typ-Knopf des Reiters mit Klappe (``TYP_KNOEPFE``) eine Methode ``menue_<Klappe>``, die seine Galerie baut."""
    for symbol, _name, klappe, _befehl in TYP_KNOEPFE:
        if klappe:
            setattr(DiagrammKlappen, "menue_" + klappe, lambda self, s=symbol: self._dg_typ_galerie(s))


_typ_klappen()
