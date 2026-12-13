"""Zustand des Fensters „Unterschrift“: Anfangswerte, Stift der Zeichenfläche, Schriftzug und Bild mit ihren Vorschauen, Freigabe von „Einfügen“
und das Ergebnis. Die Werte (Farbe, Schrift, Strichstärken, Toleranz für den weißen Hintergrund) stehen in ``unterschrift.json``."""
from __future__ import annotations

from collections.abc import Callable

from PySide6.QtCore import QRect, Qt
from PySide6.QtGui import QColor, QFont, QPainter

from vcl.oberflaeche.rendering.formen.bildbearbeitung import bild_aus_datei, farbe_transparent
from vcl.oberflaeche.rendering.formen.bilddateien import png_bytes
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.menues.vorschaubilder import bild_zeichnen, unterschrift_zeichner
import writer.funktionen.objekte as FW


def _seite(d) -> str:
    """Name des gewählten Reiters."""
    return d.daten["reiter"][max(0, d.reiter.currentIndex())]["name"]


def _farbe(d, feld: str) -> str:
    """Farbe eines Farbfeldes; ohne Farbe die Anfangsfarbe."""
    return d.teile[feld].farbe or d.daten["farbe"]


def _staerke(d) -> float:
    """Gewählte Strichstärke in Punkt."""
    return d.daten["staerken"][max(0, d.teile["staerke"].currentIndex())]


def fuellen(d) -> None:
    """Anfangswerte: Strichstärken, Schrift, „Weißen Hintergrund entfernen“ an, der Anfangsreiter; dazu Stift und Freigabe."""
    t, daten = d.teile, d.daten
    t["staerke"].addItems([_t(daten["staerke_text"]).format(f"{s:g}".replace(".", ",")) for s in daten["staerken"]])
    t["staerke"].setCurrentIndex(daten["staerken"].index(daten["staerke"]))
    t["schrift"].setCurrentFont(QFont(daten["schrift"]))
    t["hintergrund"].setChecked(True)
    d.reiter.setCurrentIndex([s["name"] for s in daten["reiter"]].index(daten["start"]))
    stift_nachziehen(d)
    freigeben(d)


def stift_nachziehen(d) -> None:
    """Farbe und Strichstärke an die Zeichenfläche geben."""
    d.teile["flaeche"].stift(_farbe(d, "farbe_zeichnen"), _staerke(d))


def eingabe_nachziehen(d) -> None:
    """Den getippten Namen in der gewählten Schrift und Farbe neu setzen."""
    t = d.teile
    d.eingabe = FW.unterschrift_schriftzug(t["name"].text(), t["schrift"].currentFont().family(), _farbe(d, "farbe_eingabe"))
    t["vorschau_eingabe"].update()
    freigeben(d)


def bild_setzen(d, pfad: str) -> None:
    """Die Bilddatei laden und auf ihre Größe im Dokument bringen (in der Auflösung der Daten); eine unlesbare Datei ändert nichts."""
    img = bild_aus_datei(pfad, still=True)
    if img.isNull():
        return
    b, h = FW.unterschrift_bild_groesse(img.width(), img.height())
    f = d.daten["bild_aufloesung"]
    d.bild = img.scaled(max(1, round(b * f)), max(1, round(h * f)), Qt.KeepAspectRatio, Qt.SmoothTransformation)
    d.bild_masse = (b, h)
    bild_nachziehen(d)


def bild_nachziehen(d) -> None:
    """Das Bild, wie es eingefügt wird: mit „Weißen Hintergrund entfernen“ wird Weiß durchsichtig."""
    if d.bild is None:
        return
    if d.teile["hintergrund"].isChecked():
        d.bild_fertig = farbe_transparent(d.bild, QColor(Farbe.WEISS), d.daten["hintergrund_toleranz"])
    else:
        d.bild_fertig = d.bild
    d.teile["vorschau_bild"].update()
    freigeben(d)


def freigeben(d) -> None:
    """„Einfügen“ nur, wenn der gewählte Reiter eine Unterschrift hat."""
    hat = {"eingabe": lambda: d.eingabe is not None, "bild": lambda: d.bild_fertig is not None,
           "zeichnen": lambda: not d.teile["flaeche"].leer()}
    d.ok.setEnabled(hat[_seite(d)]())


def vorschau_zeichner(d) -> dict[str, Callable[[QPainter, QRect], None]]:
    """Was die Vorschauen malen: den Schriftzug so, wie das Dokument ihn zeigt, und das Bild, wie es eingefügt wird."""
    def eingabe(p: QPainter, r: QRect) -> None:
        """Vorschau des Schriftzugs."""
        if d.eingabe is not None:
            unterschrift_zeichner(d.eingabe, papier=False)(p, r)

    def bild(p: QPainter, r: QRect) -> None:
        """Vorschau des Bildes."""
        if d.bild_fertig is not None:
            bild_zeichnen(p, r, d.bild_fertig)
    return {"vorschau_eingabe": eingabe, "vorschau_bild": bild}


def ergebnis(d) -> FW.GespeicherteUnterschrift | None:
    """Die Unterschrift des gewählten Reiters; ``None``, wenn dort nichts ist."""
    seite = _seite(d)
    if seite == "zeichnen":
        return FW.unterschrift_zeichnung(d.teile["flaeche"].striche(), _staerke(d), _farbe(d, "farbe_zeichnen"))
    if seite == "eingabe":
        return d.eingabe
    if d.bild_fertig is None:
        return None
    return FW.unterschrift_bild(png_bytes(d.bild_fertig), *d.bild_masse)
