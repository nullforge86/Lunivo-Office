"""Der Zustand des Fensters „Seite einrichten“: Felder aus der Seite füllen, Papierformat, Breite, Höhe und Ausrichtung gegenseitig nachziehen,
das Ergebnis lesen und prüfen. Die Teile stehen in ``d.teile`` (``seite_einrichten_aufbau``), die bearbeitete Kopie der Seite in ``d.seite``;
welches Feld der Seite ein Teil zeigt, sagt ``feld`` in ``seite_einrichten.json``."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from writer.anbindung import paper_mm


def fuellen(d) -> None:
    """Zahlfelder und Haken aus der Seite, Papierformate eintragen, Format und Ausrichtung nach den Maßen zeigen."""
    t = d.teile
    for n, z in d.daten["zahlfelder"].items():
        t[n].setValue(float(getattr(d.seite, z["feld"])))
    for n, h in d.daten["haken"].items():
        t[n].setChecked(bool(getattr(d.seite, h["feld"])))
    t["papier"].addItems(list(paper_mm()) + [_t(d.daten["benutzerdefiniert"])])
    masse_nachziehen(d)


def masse_nachziehen(d) -> None:
    """Papierformat und Ausrichtung folgen Breite und Höhe; passt kein bekanntes Format, gilt „Benutzerdefiniert“."""
    t = d.teile
    probe = d.seite.copy()
    probe.width_mm, probe.height_mm = t["breite"].value(), t["hoehe"].value()
    t["papier"].blockSignals(True)
    t["papier"].setCurrentText(probe.paper_name() or _t(d.daten["benutzerdefiniert"]))
    t["papier"].blockSignals(False)
    t["hoch"].setChecked(not probe.landscape)
    t["quer"].setChecked(probe.landscape)


def _masse_setzen(d, breite: float, hoehe: float) -> None:
    """Breite und Höhe setzen, danach Format und Ausrichtung nachziehen."""
    t = d.teile
    for n, wert in (("breite", breite), ("hoehe", hoehe)):
        t[n].blockSignals(True)
        t[n].setValue(wert)
        t[n].blockSignals(False)
    masse_nachziehen(d)


def papier_gewaehlt(d) -> None:
    """Ein bekanntes Format setzt Breite und Höhe in der gewählten Ausrichtung; „Benutzerdefiniert“ lässt die Maße stehen."""
    name = d.teile["papier"].currentText()
    if name not in paper_mm():
        return
    kurz, lang = sorted(paper_mm()[name])
    _masse_setzen(d, *((lang, kurz) if d.teile["quer"].isChecked() else (kurz, lang)))


def ausrichtung(d, quer: bool) -> None:
    """Hoch- oder Querformat: Breite und Höhe tauschen, wenn die Lage nicht passt."""
    t = d.teile
    breite, hoehe = t["breite"].value(), t["hoehe"].value()
    if (breite > hoehe) != quer:
        _masse_setzen(d, hoehe, breite)
    else:
        masse_nachziehen(d)


def ergebnis(d):
    """Die Seite mit den Werten der Felder (Kopie)."""
    p = d.seite.copy()
    for n, z in d.daten["zahlfelder"].items():
        wert = d.teile[n].value()
        setattr(p, z["feld"], int(wert) if z.get("ganz") else wert)
    for n, h in d.daten["haken"].items():
        setattr(p, h["feld"], d.teile[n].isChecked())
    return p


def gueltig(d) -> bool:
    """Zwischen den Rändern bleibt Platz für Text (mindestens ``mindestens_text_mm`` in beiden Richtungen)."""
    p, rest = ergebnis(d), d.daten["mindestens_text_mm"]
    return p.margin_left_mm + p.margin_right_mm < p.width_mm - rest and p.margin_top_mm + p.margin_bottom_mm < p.height_mm - rest


def zeilennummern_angaben(d) -> dict:
    """Angaben der Zeilennummern der Seite für das Fenster „Zeilennummer-Optionen“."""
    s = d.seite
    return {"an": s.zeilennummern, "neu": s.zeilennummern_neu, "start": s.zeilennummern_start, "intervall": s.zeilennummern_intervall,
            "abstand_mm": s.zeilennummern_abstand_mm}


def zeilennummern_uebernehmen(d, angaben: dict) -> None:
    """Die Wahl aus „Zeilennummer-Optionen“ in die bearbeitete Seite (gilt erst mit OK)."""
    for k, wert in angaben.items():
        setattr(d.seite, "zeilennummern" if k == "an" else f"zeilennummern_{k}", wert)
