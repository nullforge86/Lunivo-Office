"""Der Zustand der Fenster „Beschriftung“, „Beschriftung hinzufügen“ und „Nummerierung der Beschriftung“: Felder füllen, Vorspann und
Beispiel nachziehen, Knöpfe freigeben, Ergebnis lesen. Die Teile stehen in ``d.teile`` (``beschriftung_aufbau``)."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from writer.anbindung import beschriftungs_bezeichnungen, listen_ebenen, nummerierungsformate, trenner_aus_seitenzahl


# ---- Beschriftung ------------------------------------------------------------------------------------------------
def fuellen(d, objekt: bool, label: str) -> None:
    """Bezeichnungen (vorgegebene und eigene) eintragen; die Position gilt nur bei markiertem Objekt."""
    t = d.teile
    vorgegeben = beschriftungs_bezeichnungen()
    t["label"].addItems(list(vorgegeben) + [x for x in d.eigene if x not in vorgegeben])
    t["label"].setCurrentText(label)
    t["pos"].setEnabled(objekt)


def vorspann(d) -> None:
    """Den Anfang „Tabelle 1“ im Feld erneuern, Geschriebenes dahinter behalten."""
    t = d.teile
    text, label = t["text"].text(), t["label"].currentText()
    rest = text[len(d.vorne):] if text.startswith(d.vorne) else ""
    nr = d.naechste(label, d.zahl, *d.kapitel)
    abstand = "" if t["dicht"].isChecked() else " "
    d.vorne = nr if t["ohne"].isChecked() else f"{label}{abstand}{nr}"
    t["text"].setText(d.vorne + rest)
    t["dicht"].setEnabled(not t["ohne"].isChecked())                          # ohne Bezeichnung gibt es keinen Abstand davor
    t["loeschen"].setEnabled(label not in beschriftungs_bezeichnungen())


def ergebnis(d) -> dict:
    """Angaben der Beschriftung: label, nach, oben, ohne, dicht, zahl, kapitel."""
    t = d.teile
    text = t["text"].text()
    nach = text[len(d.vorne):] if text.startswith(d.vorne) else (": " + text.strip() if text.strip() else "")
    return {"label": t["label"].currentText(), "nach": nach, "oben": t["pos"].isEnabled() and t["pos"].currentIndex() == 1,
            "ohne": t["ohne"].isChecked(), "dicht": t["dicht"].isEnabled() and t["dicht"].isChecked(), "zahl": d.zahl, "kapitel": d.kapitel}


# ---- Beschriftung hinzufügen ---------------------------------------------------------------------------------------
def bezeichnung(d) -> str:
    """Die eingegebene Bezeichnung ohne überzählige Leerzeichen."""
    return " ".join(d.teile["feld"].text().split())


def etikett_nachziehen(d) -> None:
    """„Bestätigen“ erst mit Text."""
    d.ok.setEnabled(bool(bezeichnung(d)))


# ---- Nummerierung der Beschriftung ----------------------------------------------------------------------------------
def nummerierung_fuellen(d, zahl: str, kapitel: tuple[int, str]) -> None:
    """Formate, Überschriftsebenen und Trennzeichen eintragen und die bisherige Wahl herstellen."""
    t = d.teile
    for k, text in nummerierungsformate():
        t["format"].addItem(text, k)
    for n in range(listen_ebenen()):
        t["stil"].addItem(_t(d.daten["ueberschrift"]).format(n + 1), n + 1)
    for z, text, _docx in trenner_aus_seitenzahl():
        t["trenner"].addItem(text, z)
    t["format"].setCurrentIndex(max(0, t["format"].findData(zahl)))
    t["kapitel"].setChecked(bool(kapitel[0]))
    t["stil"].setCurrentIndex(max(0, t["stil"].findData(kapitel[0])))
    t["trenner"].setCurrentIndex(max(0, t["trenner"].findData(kapitel[1])))


def nummerierung_nachziehen(d) -> None:
    """Kapitelteil nach dem Haken freigeben und das Beispiel zur gewählten Schreibweise zeigen."""
    t = d.teile
    mit = t["kapitel"].isChecked()
    for n in d.daten["kapitel_teile"]:
        t[n].setEnabled(mit)
    vorne = _t(d.daten["kapitel_beispiel"]) + t["trenner"].currentData() if mit else ""
    t["beispiel"].setText(_t(d.daten["beispiel"]).format(*(vorne + z for z in t["format"].currentText().split(", "))))


def zahl(d) -> str:
    """Gewähltes Zahlenformat."""
    return d.teile["format"].currentData()


def kapitel(d) -> tuple[int, str]:
    """(Überschriftsebene, Trennzeichen) der Kapitelnummer; Ebene 0 ohne Haken."""
    t = d.teile
    return (t["stil"].currentData() if t["kapitel"].isChecked() else 0), t["trenner"].currentData()
