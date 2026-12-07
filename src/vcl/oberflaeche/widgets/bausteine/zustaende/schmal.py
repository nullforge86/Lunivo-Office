"""Ein Fenster auf eine schmale Breite bringen (Seitenleiste), ohne dass etwas abgeschnitten wird oder seitlich gerollt werden muss.

Zeilen, die zu breit sind, brechen um: eine Reihe aus Feldern (``RasterZeile``) läuft als Fließzeile über mehrere Zeilen, eine Tabelle
(``QGridLayout``) bekommt mehr Zeilen. Beschriftung und Feld bleiben dabei zusammen. Die Reihenfolge zum Durchtabben bleibt dieselbe.

    schmal_machen(dialog, breite)      # umbrechen, was nicht passt
"""
from __future__ import annotations


from PySide6.QtCore import QEvent, QObject, QPoint, QRect, QSize, Qt
from PySide6.QtWidgets import QAbstractButton, QCheckBox, QGridLayout, QLabel, QLayout, QRadioButton, QSizePolicy, QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import PlanRaster
from vcl.oberflaeche.widgets.bausteine.abstaende import RasterLinie

from vcl.oberflaeche.widgets.bausteine.zustaende.fluss_layout import FlussLayout
from vcl.oberflaeche.widgets.bausteine.zustaende.formular_gitter import FormularGitter, tabellen_gitter
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_KLEIN, BREITE_SCHMAL_BESCHRIFTUNG, BREITE_UMBRUCHTEXT_MIN, RAND_KEIN


def _alle_layouts(w: QWidget) -> list[QLayout]:
    """Alle Layouts eines Widgets samt Unterlayouts."""
    out: list[QLayout] = []

    def lauf(l: QLayout) -> None:
        """Layout und seine Unterlayouts sammeln."""
        if l in out:
            return
        out.append(l)
        for i in range(l.count()):
            sub = l.itemAt(i).layout()
            if sub is not None:
                lauf(sub)
    for x in [w] + w.findChildren(QWidget):
        if x.layout() is not None:
            lauf(x.layout())
    return out


def _breite(l: QLayout) -> int:
    """Mindestbreite eines Layouts."""
    n = l.count()
    m = l.contentsMargins()
    return sum(l.itemAt(i).sizeHint().width() for i in range(n)) + l.spacing() * max(0, n - 1) + m.left() + m.right()


def _zeile_zu_fluss(l: RasterLinie) -> None:
    """Waagrechte Zeile durch ein Flusslayout ersetzen."""
    eltern = l.parent()
    if not isinstance(eltern, QLayout):
        return
    fluss = FlussLayout(max(4, l.spacing() if l.spacing() >= 0 else 6))
    fluss.setContentsMargins(l.contentsMargins())
    items = []
    while l.count():
        items.append(l.takeAt(0))
    for it in items:
        if it.spacerItem() is not None:
            continue                                               # Dehnungen fallen weg: der Fluss füllt nicht auf
        fluss.addItem(it)
    i = eltern.indexOf(l)
    if isinstance(eltern, RasterLinie):
        stretch = eltern.stretch(i)
        eltern.removeItem(l)
        eltern.insertLayout(i, fluss, stretch)
    elif isinstance(eltern, QGridLayout):
        r, c, rs, cs = eltern.getItemPosition(i)
        eltern.removeItem(l)
        eltern.addLayout(fluss, r, c, rs, cs)
    else:
        stretch = 0
        eltern.removeItem(l)
        eltern.insertLayout(i, fluss, stretch) if hasattr(eltern, "insertLayout") else None


def _abstand(g: QGridLayout) -> int:
    """Waagrechter Abstand des Gitters."""
    return max(4, g.horizontalSpacing() if g.horizontalSpacing() >= 0 else 6)


def _tabelle_umbrechen(g: QGridLayout, avail: int) -> None:
    """Gitterzeilen bei wenig Platz umbrechen."""
    zeilen: dict[int, list] = {}
    for i in range(g.count()):
        r, c, rs, cs = g.getItemPosition(i)
        zeilen.setdefault(r, []).append((c, rs, cs, g.itemAt(i)))
    if g.property("schmal_fertig"):                                                     # eine Tabelle mit Spalten ordnet man nur einmal um, sonst gerät die Reihenfolge durcheinander
        return
    if any(rs > 1 for z in zeilen.values() for (_c, rs, _cs, _it) in z):                 # Spalten mit Feldern über mehrere Zeilen
        g.setProperty("schmal_fertig", True)
        _spalten_umbrechen(g, zeilen, avail)
        return
    _zeilen_umbrechen(g, zeilen, avail)


def _spalten_umbrechen(g: QGridLayout, zeilen: dict, avail: int) -> None:
    """So viele Spalten nebeneinander, wie hineinpassen; der Rest darunter."""
    spacing = _abstand(g)
    breiten: dict[int, int] = {}
    for z in zeilen.values():
        for (c, _rs, cs, it) in z:
            breiten[c] = max(breiten.get(c, 0), max(it.sizeHint().width(), it.minimumSize().width()) // max(1, cs))
    spalten = sorted(breiten)
    k, summe = 0, 0
    for c in spalten:
        if k > 0 and summe + breiten[c] + spacing > avail:
            break
        summe += breiten[c] + spacing; k += 1
    bleibt = set(spalten[:k])
    alle = [(c, r, rs, cs, it) for r, z in zeilen.items() for (c, rs, cs, it) in z]
    ausr = {id(it): it.alignment() for (_c, _r, _rs, _cs, it) in alle}                  # die Ausrichtung (Mitte, oben …) bleibt erhalten
    for i in range(g.count() - 1, -1, -1):
        g.takeAt(i)
    letzte = 0
    for (c, r, rs, cs, it) in alle:
        if c in bleibt:
            g.addItem(it, r, c, rs, min(cs, k - spalten.index(c)), ausr[id(it)])
            letzte = max(letzte, r + rs)
    n = letzte
    for (c, r, rs, cs, it) in sorted((t for t in alle if t[0] not in bleibt), key=lambda t: (t[0], t[1])):
        g.addItem(it, n, 0, 1, k, ausr[id(it)])
        n += 1


def _zeile_einheiten(items: list) -> list:
    """Beschriftung und das folgende Feld bleiben zusammen (eine Einheit)."""
    einheiten, i = [], 0
    while i < len(items):
        c, rs, cs, it = items[i]
        if cs == 1 and isinstance(it.widget(), QLabel) and i + 1 < len(items) and not isinstance(items[i + 1][3].widget(), QLabel) and items[i + 1][2] == 1:
            einheiten.append([items[i], items[i + 1]]); i += 2
        else:
            einheiten.append([items[i]]); i += 1
    return einheiten


def _zeilen_umbrechen(g: QGridLayout, zeilen: dict, avail: int) -> None:
    """Jede Zeile läuft über mehrere Gitterzeilen, wenn sie nicht passt."""
    for it in range(g.count() - 1, -1, -1):
        g.takeAt(it)
    spacing = _abstand(g)
    nr = 0
    for r in sorted(zeilen):
        x, col = 0, 0
        for e in _zeile_einheiten(sorted(zeilen[r], key=lambda t: t[0])):
            b = sum(max(t[3].sizeHint().width(), t[3].minimumSize().width()) for t in e) + spacing * len(e)
            if x > 0 and x + b > avail:
                nr += 1; x, col = 0, 0
            for t in e:
                g.addItem(t[3], nr, col, 1, 1 if t[2] == 1 else t[2])
                col += t[2]
            x += b
        nr += 1


class _Umbruchtext(QLabel):
    """Der Text neben einem Ankreuzfeld, mit Zeilenumbruch; ein Klick darauf schaltet das Feld wie sonst der Text."""

    def __init__(self, knopf: QAbstractButton, text: str):
        """Baut _Umbruchtext auf."""
        super().__init__(text)
        self._knopf = knopf
        self.setBuddy(knopf)                                      # „&“ bleibt Kürzel (unterstrichen) statt als Zeichen sichtbar
        self.setWordWrap(True)
        self.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
        self.setMinimumWidth(BREITE_UMBRUCHTEXT_MIN)
        self.setEnabled(knopf.isEnabled())
        knopf.installEventFilter(self)

    def eventFilter(self, obj, ev) -> bool:                       # grau, wenn das Feld grau ist
        """Fängt Ereignisse der überwachten Objekte ab."""
        if ev.type() == QEvent.EnabledChange:
            self.setEnabled(self._knopf.isEnabled())
        return False

    def mouseReleaseEvent(self, ev) -> None:
        """Reagiert auf das Loslassen einer Maustaste."""
        if self._knopf.isEnabled() and ev.button() == Qt.LeftButton:
            self._knopf.click()
        super().mouseReleaseEvent(ev)


def _knopf_umbrechen(l: QLayout, k: QAbstractButton) -> None:
    """Knopftext auf mehrere Zeilen umbrechen."""
    text = k.text()
    k.setAccessibleName(text.replace("&", ""))
    k.setText("")
    k.setSizePolicy(QSizePolicy.Fixed, k.sizePolicy().verticalPolicy())
    host = QWidget()
    h = tabellen_gitter(host, rand=RAND_KEIN, waagerecht=ABSTAND_KLEIN, senkrecht=0)
    t = _Umbruchtext(k, text)
    host.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
    l.replaceWidget(k, host)
    h.addWidget(k, 0, 0, Qt.AlignTop)
    h.addWidget(t, 0, 1)
    h.setColumnStretch(1, 1)
    host.show(); k.show(); t.show()


def _nein(l: QLayout) -> bool:
    """Ein Layout (oder eines darüber), das nicht umbrechen soll: ``layout.setProperty("schmal_nein", True)``."""
    while l is not None:
        if l.property("schmal_nein"):
            return True
        l = l.parent() if isinstance(l.parent(), QLayout) else None
    return False


def _beschriftungen_umbrechen(d: QWidget, breite: int) -> None:
    """Lange Texte laufen in die nächste Zeile statt über den Rand."""
    for lb in d.findChildren(QLabel):
        if not lb.wordWrap() and lb.pixmap().isNull() and lb.minimumSizeHint().width() > breite - 30:
            lb.setWordWrap(True)
            lb.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
            lb.setMinimumWidth(BREITE_SCHMAL_BESCHRIFTUNG)


def _kontrollfelder_umbrechen(l: QLayout, breite: int) -> None:
    """Kontrollfelder bei wenig Platz umbrechen."""
    for i in range(l.count()):
        it = l.itemAt(i)
        w = it.widget() if it is not None else None
        if isinstance(w, (QCheckBox, QRadioButton)) and w.text() and w.minimumSizeHint().width() > max(breite - 30, 220):
            _knopf_umbrechen(l, w)


def _layout_umbrechen(l: QLayout, breite: int) -> None:
    """Layout an die Breite anpassen."""
    if isinstance(l, PlanRaster):
        return                                                           # Formular, Fließzeile, Kartenraster, Knopfzeile: verteilen ihre Zellen selbst neu
    if isinstance(l, RasterLinie):
        if not l.senkrecht() and l.parent() is not None and max(_breite(l), l.minimumSize().width()) > breite:
            _zeile_zu_fluss(l)                                           # eine senkrechte Linie (auch kompakt_machen) steht schon untereinander
    elif isinstance(l, QGridLayout):
        if max(_breite_gitter(l), l.minimumSize().width()) > breite:
            _tabelle_umbrechen(l, breite)


def schmal_machen(d: QWidget, breite: int) -> None:
    """Alles in ``d``, was breiter als ``breite`` Pixel ist, umbrechen."""
    _beschriftungen_umbrechen(d, breite)
    for l in _alle_layouts(d):
        if not _nein(l) and not isinstance(l, PlanRaster):                       # Formular, Fließzeile, Kartenraster passen sich selbst an
            _kontrollfelder_umbrechen(l, breite)
    for l in _alle_layouts(d):
        if not _nein(l):
            _layout_umbrechen(l, breite)


def _breite_gitter(g: QGridLayout) -> int:
    """Benötigte Breite eines Gitters."""
    spalten: dict[int, int] = {}
    for i in range(g.count()):
        r, c, rs, cs = g.getItemPosition(i)
        if cs == 1:
            spalten[c] = max(spalten.get(c, 0), g.itemAt(i).sizeHint().width())
    m = g.contentsMargins()
    return sum(spalten.values()) + max(4, g.horizontalSpacing() if g.horizontalSpacing() >= 0 else 6) * max(0, len(spalten) - 1) + m.left() + m.right()