"""Der Zustand des Fensters „Optionen für Inhaltsverzeichnis“: die Zeilen der Formatvorlagen in die Rasterliste legen, Ebenen eintragen,
✓ setzen, die Liste freigeben, das Ergebnis lesen. Die Teile stehen in ``d.teile`` (``beschriftung_aufbau``)."""
from __future__ import annotations

import json

from PySide6.QtCore import Qt
from PySide6.QtGui import QIntValidator
from PySide6.QtWidgets import QLabel

from vcl.oberflaeche.widgets.bausteine.abstaende import ICON_NORMAL
from vcl.oberflaeche.widgets.bausteine.interaktion import zeilenfeld
from vcl.oberflaeche.widgets.bausteine.symbole import symbolbild


def zuordnung(text: str) -> dict[str, int] | None:
    """Die eigene Zuordnung Formatvorlage → Ebene aus ``vorlagen`` (JSON); None: Vorgabe."""
    try:
        d = json.loads(text) if text else None
        return {str(n): int(e) for n, e in d.items()} if isinstance(d, dict) else None
    except (ValueError, TypeError):
        return None


def fuellen(d, opt: dict, hoechste: int) -> None:
    """Haken setzen, je Formatvorlage eine Rasterzeile (✓, Name, Ebenenfeld) anlegen, dann die Ebenen eintragen."""
    o = {**d.daten["vorgabe"], **opt}
    d.ebenen = int(o.get("ebenen", hoechste))
    t = d.teile
    for n in d.daten["haken"]:
        t[n].setChecked(bool(o[n]))
    g = t["liste"].gitter
    d.felder, d.marken = {}, {}
    for zeile, (name, _eigene) in enumerate(d.vorlagen):
        marke, feld = QLabel(), zeilenfeld("zahl", name=name)
        marke.setFixedWidth(ICON_NORMAL)
        feld.setValidator(QIntValidator(1, hoechste, feld)); feld.setAlignment(Qt.AlignCenter)
        for spalte, w in enumerate((marke, QLabel(name), feld)):
            g.addWidget(w, zeile, spalte)
        d.marken[name], d.felder[name] = marke, feld
    g.setColumnStretch(1, 1)
    erstes = next(iter(d.felder.values()), None)
    if erstes is not None:
        t["ebene"].setBuddy(erstes)                                   # „Inhaltsverzeichnis&ebene“ springt ins erste Feld
    else:
        t["ebene"].setText(t["ebene"].text().replace("&", ""))
    eintragen(d, zuordnung(str(o.get("vorlagen") or "")))


def vorgabe(d) -> dict[str, int]:
    """Die Vorgabe: jede Vorlage mit ihrer eigenen Gliederungsebene, soweit „Ebenen anzeigen“ reicht."""
    return {n: e for n, e in d.vorlagen if 1 <= e <= d.ebenen}


def eintragen(d, zuordnung_: dict[str, int] | None) -> None:
    """Ebenen in die Felder schreiben (None: die Vorgabe)."""
    z = vorgabe(d) if zuordnung_ is None else zuordnung_
    for name, feld in d.felder.items():
        feld.setText(str(z[name]) if name in z else "")
        markieren(d, name)


def markieren(d, name: str) -> None:
    """✓ vor der Vorlage, wenn sie eine Ebene hat."""
    marke = d.marken[name]
    if d.felder[name].text():
        marke.setPixmap(symbolbild(d.daten["haken_symbol"], ICON_NORMAL).pixmap(ICON_NORMAL))
    else:
        marke.clear()


def freigeben(d) -> None:
    """Die Liste gilt nur mit „Formatvorlagen“."""
    d.teile["liste"].setEnabled(d.teile["aus_vorlagen"].isChecked())


def ergebnis(d) -> dict:
    """Die Quellen des Verzeichnisses; ``ebenen`` wächst bis zur höchsten vergebenen Ebene."""
    z = {n: int(f.text()) for n, f in d.felder.items() if f.text()}
    eigene = "" if z == vorgabe(d) else json.dumps(z, ensure_ascii=False)
    return {**{n: d.teile[n].isChecked() for n in d.daten["haken"]}, "vorlagen": eigene, "ebenen": max([d.ebenen, *z.values()])}
