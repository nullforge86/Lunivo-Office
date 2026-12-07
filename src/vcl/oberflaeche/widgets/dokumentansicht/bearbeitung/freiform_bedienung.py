"""Punkte einer Form bearbeiten mit der Maus (Zeichentools ▸ Form bearbeiten ▸ Punkte bearbeiten); Rechnen im Kern (``core/geometrie/freiform.py``) über ``writer.anbindung``.

Im Bearbeitungsmodus zeigt die gewählte Form ihre Punkte als kleine Quadrate (Kurven-Steuerpunkte als Kreise): Ziehen verschiebt einen Punkt
(das Bild zeichnet sich dabei laufend neu, gespeichert wird erst beim Loslassen — ein Rückgängig-Schritt), Rechtsklick oder Entf löscht den
gewählten Punkt, Doppelklick auf eine Kante fügt einen Punkt ein, Esc oder ein Klick daneben beendet den Modus. Die Funktionen bekommen den
Editor (``DocumentEditor``) und hängen am Zustand in seinem ``__dict__``: ``_fp_key`` (Schlüssel der Form im Modus), ``_fp_sel`` (gewählter
Punkt), ``_fp_zug`` (Index des gezogenen Elements), ``_fp_arbeit`` (Punktliste während des Ziehens)."""
from __future__ import annotations

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QColor, QPainter, QPen, QTransform

from vcl.oberflaeche.widgets.bausteine.farben import Farbe
import vcl.oberflaeche.rendering.formen.katalog as K
from vcl.oberflaeche.rendering.formen.grundlagen import pfad_zu_vektor
from vcl.oberflaeche.widgets.bausteine.abstaende import STIFT_AUSWAHL, STIFT_BILDCHEN
from writer.anbindung import (form_standard, freiform_aus_ops, freiform_innen, freiform_kantenabstand, freiform_loeschen, freiform_name,
                              freiform_punkt_einfuegen, freiform_rollen, freiform_typen, freiform_verschieben)
from vcl.oberflaeche.widgets.objektwerkzeuge.freiobjekte import ziel, aendern_aus_frei_objekt, zeichnen as FO_zeichnen

TREFFER = 8.0                                                 # so nah (Bildschirmpunkte) trifft die Maus einen Punkt
KANTE = 6.0                                                   # so nah trifft sie eine Kante


# ---- Zustand ---------------------------------------------------------------------------------------------------------------------
def aktiv(ed) -> bool:
    """Wahr, wenn die Punktbearbeitung läuft."""
    k = ed.__dict__.get("_fp_key")
    return k is not None and k == getattr(ed, "_frei_sel", None)


def starten(ed) -> bool:
    """Die gewählte Form in eine Freiform umwandeln (falls nötig; ein Schritt für Rückgängig) und den Modus einschalten."""
    z = ziel(ed)
    if z is None or z[0] != "form":
        return False
    _art, d, _key, a, _bild = z
    if not d.get("punkte"):
        if not aendern_aus_frei_objekt(ed, "form", form=freiform_name(), punkte=_aus_form(d, float(a["b"]), float(a["h"])), adj=None):
            return False
    ed.__dict__["_fp_key"] = ed._frei_sel
    ed.__dict__["_fp_sel"] = None
    ed.__dict__["_fp_zug"] = None
    ed.ansicht.update()
    return True


def _aus_form(d: dict, b: float, h: float) -> list:
    """Die Punktliste der gewählten Form: Umriss aus dem Katalog (oder Rechteck) als Anweisungen, vom Kern in Punkte umgerechnet."""
    x, y, w, hh = freiform_innen(float(d.get("strich", 2.0) or 0.0), b, h)
    name = d.get("form", "Rechteck")
    if K.form_vorhanden(name):
        ops = list(pfad_zu_vektor(K.form_pfad(name, QRectF(x, y, w, hh), d.get("adj"))).ops)
    else:
        ops = [("R", x, y, w, hh)]
    return freiform_aus_ops(ops, x, y, w, hh)


def beenden(ed) -> None:
    """Punktbearbeitung beenden."""
    for k in ("_fp_key", "_fp_sel", "_fp_zug", "_fp_arbeit"):
        ed.__dict__[k] = None
    ed._frei_vorlaeufig.clear() if hasattr(ed, "_frei_vorlaeufig") else None
    ed.ansicht.update()


# ---- Abbildung -------------------------------------------------------------------------------------------------------------------
def _eintrag(ed):
    """Eintrag der bearbeiteten Freiform."""
    k = ed.__dict__.get("_fp_key")
    for key, a, r, hinten, n in getattr(ed, "_frei_treffer", []):
        if key == k and (a.get("daten") or {}).get("punkte"):                      # wurde die Form getauscht, ist der Modus vorbei
            return key, a, r, n
    return None


def _punkte(ed, a) -> list:
    """Aktuelle Punkte der Freiform."""
    return ed.__dict__.get("_fp_arbeit") or (a.get("daten") or {}).get("punkte") or []


class _Abb:
    """Anteil (0..1) im Zeichenrechteck der Form ↔ Bildschirm (Editorkoordinaten) für ein Objekt (Zoom, Lage, Drehung)."""

    def __init__(self, a: dict, r: QRectF):
        """Baut _Abb auf."""
        b, h = float(a["b"]), float(a["h"])
        ix, iy, iw, ih = freiform_innen(float((a.get("daten") or {}).get("strich", 2.0) or 0.0), b, h)
        sx, sy = r.width() / max(1.0, b), r.height() / max(1.0, h)
        self.rect = QRectF(r.x() + ix * sx, r.y() + iy * sy, iw * sx, ih * sy)
        dreh = float(a.get("dreh", 0.0) or 0.0)
        self.vor = QTransform().translate(r.center().x(), r.center().y()).rotate(dreh).translate(-r.center().x(), -r.center().y())
        self.rueck = self.vor.inverted()[0]

    def zu_schirm(self, x: float, y: float) -> QPointF:
        """Anteilswerte in Bildschirmkoordinaten."""
        return self.vor.map(QPointF(self.rect.left() + x * self.rect.width(), self.rect.top() + y * self.rect.height()))

    def zu_anteil(self, pos: QPointF) -> tuple[float, float]:
        """Bildschirmposition in Anteilswerte."""
        q = self.rueck.map(pos)
        return (q.x() - self.rect.left()) / max(1e-9, self.rect.width()), (q.y() - self.rect.top()) / max(1e-9, self.rect.height())


def _punkt_bei(punkte: list, abb: _Abb, pos: QPointF):
    """Index des Punkts (oder Steuerpunkts) unter der Maus; Punkte gehen vor Steuerpunkten."""
    rl = freiform_rollen(punkte)
    best = None
    for i, e in enumerate(punkte):
        if rl[i] == "zu":
            continue
        c = abb.zu_schirm(e[1], e[2])
        d = max(abs(pos.x() - c.x()), abs(pos.y() - c.y()))
        if d <= TREFFER and (best is None or (rl[i] == "knoten", -d) > (best[1], -best[2])):
            best = (i, rl[i] == "knoten", d)
    return best[0] if best else None


# ---- Zeichnen --------------------------------------------------------------------------------------------------------------------
def zeichnen(ed, p, r: QRectF, a: dict) -> None:
    """Punkte (Quadrate), Steuerpunkte (Kreise mit Haltelinie) und den gewählten Punkt (gefüllt) der Form."""
    punkte = _punkte(ed, a)
    abb = _Abb(a, r)
    rl = freiform_rollen(punkte)
    erster_steuer = freiform_typen()[2]
    sel = ed.__dict__.get("_fp_sel")
    p.save()
    p.setRenderHint(QPainter.Antialiasing)
    p.setPen(QPen(QColor(Farbe.ROT), STIFT_AUSWAHL))
    p.setBrush(Qt.NoBrush)
    p.drawPath(abb.vor.map(K.pfad(punkte, abb.rect)))                         # roter Umriss der Form, wie in WPS
    p.setPen(QPen(QColor(Farbe.GRIFF_RAND), 1, Qt.DotLine))
    for i, e in enumerate(punkte):                                            # Haltelinien der Kurven
        if rl[i] == "steuer":
            nachbar = i - 1 if punkte[i][0] == erster_steuer else i + 1                  # erster Steuerpunkt: zum Anfang, zweiter: zum Ende der Kurve
            if 0 <= nachbar < len(punkte) and rl[nachbar] == "knoten":
                p.drawLine(abb.zu_schirm(e[1], e[2]), abb.zu_schirm(punkte[nachbar][1], punkte[nachbar][2]))
    for i, e in enumerate(punkte):
        if rl[i] == "zu":
            continue
        c = abb.zu_schirm(e[1], e[2])
        if rl[i] == "steuer":
            p.setPen(QPen(QColor(Farbe.AUSWAHL), STIFT_BILDCHEN)); p.setBrush(QColor(Farbe.WEISS)); p.drawEllipse(c, 3.5, 3.5)
        else:
            p.setPen(QPen(QColor(Farbe.SCHWARZ), STIFT_BILDCHEN)); p.setBrush(QColor(Farbe.AUSWAHL) if i == sel else QColor(Farbe.WEISS))
            p.drawRect(QRectF(c.x() - 4, c.y() - 4, 8, 8))
    p.restore()


# ---- Maus und Tasten -------------------------------------------------------------------------------------------------------------
def _speichern(ed, punkte: list) -> None:
    """Punkte in das Dokument übernehmen."""
    ed._frei_vorlaeufig.clear()
    ed.__dict__["_fp_arbeit"] = None
    aendern_aus_frei_objekt(ed, "form", punkte=punkte)
    ed.ansicht.update()


def _vorschau(ed, key, a, punkte) -> None:
    """Das Bild der Form mit den vorläufigen Punkten neu zeichnen — ohne Dokumentschritt."""
    d = {**form_standard(), **(a.get("daten") or {}), "form": freiform_name(), "punkte": punkte}
    n = ed.__dict__.get("_fp_vz", 0) + 1
    ed.__dict__["_fp_vz"] = n
    ed._frei_vorlaeufig[key] = {**a, "_vorschau": FO_zeichnen("form", d, a["b"], a["h"]), "_vz": n}
    ed.ansicht.update()


def _maus_press(ed, e, punkte, abb, pos) -> bool:
    """Mausdruck bei der Punktbearbeitung."""
    i = _punkt_bei(punkte, abb, pos)
    if e.button() == Qt.RightButton:
        if i is None:
            return False
        neu = freiform_loeschen(punkte, i)
        if neu is not None:
            ed.__dict__["_fp_sel"] = None
            _speichern(ed, neu)
        return True
    if e.button() != Qt.LeftButton:
        return False
    if i is not None:
        ed.__dict__["_fp_sel"] = i
        ed.__dict__["_fp_zug"] = i
        ed.__dict__["_fp_arbeit"] = [list(x) for x in punkte]
        ed.ansicht.update()
        return True
    x, y = abb.zu_anteil(pos)
    k = freiform_kantenabstand(punkte, x, y, abb.rect.width(), abb.rect.height())
    if k is not None and k <= KANTE:
        ed.__dict__["_fp_sel"] = None
        ed.ansicht.update()
        return True                                                          # auf einer Kante: nichts beenden (Doppelklick fügt ein)
    beenden(ed)                                                              # Klick daneben: Modus aus, der Klick gilt normal weiter
    return False


def _maus_move(ed, e, key, a, abb, pos) -> bool:
    """Punkt ziehen."""
    zug = ed.__dict__.get("_fp_zug")
    if zug is None or not (e.buttons() & Qt.LeftButton):
        return False
    x, y = abb.zu_anteil(pos)
    x, y = min(1.0, max(0.0, x)), min(1.0, max(0.0, y))
    arbeit = freiform_verschieben(ed.__dict__["_fp_arbeit"], zug, x, y)
    ed.__dict__["_fp_arbeit"] = arbeit
    _vorschau(ed, key, a, arbeit)
    return True


def _maus_release(ed, a) -> bool:
    """Ziehen abschließen."""
    if ed.__dict__.get("_fp_zug") is None:
        return False
    arbeit = ed.__dict__["_fp_arbeit"]
    ed.__dict__["_fp_zug"] = None
    if arbeit != (a.get("daten") or {}).get("punkte"):
        _speichern(ed, arbeit)
    else:
        ed._frei_vorlaeufig.clear(); ed.__dict__["_fp_arbeit"] = None; ed.ansicht.update()
    return True


def _maus_doppel(ed, punkte, abb, pos) -> bool:
    """Doppelklick: Punkt einfügen."""
    x, y = abb.zu_anteil(pos)
    if _punkt_bei(punkte, abb, pos) is not None:
        return True
    neu = freiform_punkt_einfuegen(punkte, x, y, abb.rect.width(), abb.rect.height(), KANTE)
    if neu is None:
        return False
    ed.__dict__["_fp_sel"] = neu[1]
    _speichern(ed, neu[0])
    return True


def maus(ed, e, art: str) -> bool:
    """True, wenn das Ereignis zum Bearbeiten der Punkte gehört (art: press, move, release, doppel)."""
    t = _eintrag(ed)
    if t is None:
        beenden(ed)
        return False
    key, a, r, _n = t
    pos = e.position()
    punkte = _punkte(ed, a)
    abb = _Abb(a, r)
    if art == "press":
        return _maus_press(ed, e, punkte, abb, pos)
    if art == "move":
        return _maus_move(ed, e, key, a, abb, pos)
    if art == "release":
        return _maus_release(ed, a)
    if art == "doppel":
        return _maus_doppel(ed, punkte, abb, pos)
    return False


def taste(ed, e) -> bool:
    """Esc beendet den Modus, Entf/Rücktaste löscht den gewählten Punkt (nie die ganze Form)."""
    if not aktiv(ed):
        return False
    if e.key() == Qt.Key_Escape:
        beenden(ed)
        return True
    if e.key() in (Qt.Key_Delete, Qt.Key_Backspace):
        t = _eintrag(ed)
        sel = ed.__dict__.get("_fp_sel")
        if t is not None and sel is not None:
            neu = freiform_loeschen(_punkte(ed, t[1]), sel)
            if neu is not None:
                ed.__dict__["_fp_sel"] = None
                _speichern(ed, neu)
        return True
    return False
