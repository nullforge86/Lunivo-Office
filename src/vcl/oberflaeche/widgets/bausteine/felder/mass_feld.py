"""Zahlenfeld mit Maßeinheit: intern immer Millimeter, angezeigt in der gewählten Einheit (Optionen ▸ Speichern)."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QComboBox, QDoubleSpinBox, QWidget
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_KLEIN, BREITE_REGLER_MIN, RAND_KEIN
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
from vcl.oberflaeche.widgets.bausteine.abstaende import DROPDOWN_ZEICHEN_ZAHL


# Maßeinheit der Oberfläche (Optionen ▸ Speichern): intern bleibt alles in Millimetern, nur die Anzeige wechselt.
EINHEITEN = {"Millimeter": (1.0, "mm"), "Zentimeter": (0.1, "cm"), "Zoll": (1 / 25.4, "in"),
             "Punkt": (72 / 25.4, "pt"), "Pica": (6 / 25.4, "pc")}
_einheit = "Millimeter"


def set_einheit(name: str) -> None:
    """Anzeigeeinheit für Maße setzen."""
    global _einheit
    _einheit = name if name in EINHEITEN else "Millimeter"


def einheit() -> tuple[float, str]:
    """Faktor und Kürzel der Einheit."""
    return EINHEITEN[_einheit]


class MassSpin(QDoubleSpinBox):
    """Wert in mm, Anzeige in der gewählten Maßeinheit; wer „mm“ eingibt oder „2 cm“ tippt, wird verstanden."""

    def textFromValue(self, v: float) -> str:
        """Wert in der Einheit anzeigen."""
        f, kurz = einheit()
        return f"{v * f:.{2 if f != 1.0 else self.decimals()}f}".replace(".", ",") + " " + kurz

    def valueFromText(self, text: str) -> float:
        """Eingabe mit Einheit in mm umrechnen."""
        import re
        m = re.match(r"\s*(-?\d+(?:[.,]\d+)?)\s*([a-zA-Z]*)", text)
        if not m:
            return self.value()
        zahl = float(m.group(1).replace(",", "."))
        f, kurz = einheit()
        eigene = {"mm": 1.0, "cm": 0.1, "in": 1 / 25.4, "zoll": 1 / 25.4, "pt": 72 / 25.4, "pc": 6 / 25.4}
        fak = eigene.get(m.group(2).lower(), f)
        return zahl / fak

    def validate(self, text, pos):
        """Eingabe prüfen."""
        from PySide6.QtGui import QValidator
        import re
        return (QValidator.Acceptable if re.match(r"^\s*-?\d*[.,]?\d*\s*[a-zA-Z]*\s*$", text) else QValidator.Invalid), text, pos


def spin(value: float, lo=0.0, hi=500.0, suffix=" mm", step=1.0, decimals=1) -> QDoubleSpinBox:
    """Zahlenfeld mit Bereich und Einheit."""
    s = MassSpin() if suffix == " mm" else QDoubleSpinBox()
    s.setRange(lo, hi); s.setSingleStep(step); s.setDecimals(decimals); s.setValue(value)
    if suffix != " mm":
        s.setSuffix(suffix)
    return s


# Einheiten des Feldes mit Einheiten-Auswahl: Name → (Faktor von mm, Kürzel, Nachkommastellen). 1 Zeichen = 1 Schriftgröße des Standardtexts (11 pt),
# 1 Zeile = 1,2 Schriftgrößen.
PT_MM = 25.4 / 72
FELD_EINHEITEN = {"mm": (1.0, "mm", 1), "cm": (0.1, "cm", 2), "in": (1 / 25.4, "in", 2), "pt": (1 / PT_MM, "pt", 1),
                  "Zeichen": (1 / (11 * PT_MM), "Zeichen", 2), "Zeile": (1 / (13.2 * PT_MM), "Zeilen", 2)}


class EinheitFeld(QWidget):
    """Zahlenfeld mit Einheiten-Auswahl daneben (wie „0 char ▾“ in der Vorlage): der Wert ist immer in Millimetern, angezeigt wird er in der
    gewählten Einheit. ``value()`` / ``setValue()`` / ``valueChanged`` arbeiten in Millimetern."""
    valueChanged = Signal(float)

    def __init__(self, wert_mm: float = 0.0, lo: float = 0.0, hi: float = 500.0, einheiten=("mm", "cm", "in", "pt", "Zeichen"), start: str | None = None,
                 leer_bei_null: bool = False):
        """Baut EinheitFeld auf."""
        super().__init__()
        self._mm = wert_mm
        self._lo, self._hi = lo, hi
        h = _reihe("eng", self)
        self.zahl = QDoubleSpinBox(); self.zahl.setSingleStep(1.0)
        if leer_bei_null:
            self.zahl.setSpecialValueText(" ")            # leer, solange nichts eingetragen ist
        self.einheit = Auswahlfeld()
        for k in einheiten:
            self.einheit.addItem(FELD_EINHEITEN[k][1], k)
        self.zahl.setMinimumWidth(BREITE_REGLER_MIN); self.einheit.rolle("einheit", "feld", mindest=True); self.einheit.zeichen(DROPDOWN_ZEICHEN_ZAHL)
        h.addWidget(self.zahl, 1); h.addWidget(self.einheit)
        k0 = start or einheit_name()
        self.einheit.setCurrentIndex(max(0, self.einheit.findData(k0)))
        self._zeige()
        self.zahl.valueChanged.connect(self._gelesen)
        self.einheit.currentIndexChanged.connect(lambda *_: self._zeige())

    def _faktor(self) -> float:
        """Umrechnungsfaktor der gewählten Einheit."""
        return FELD_EINHEITEN[self.einheit.currentData()][0]

    def _zeige(self) -> None:
        """Wert in der Einheit anzeigen."""
        f, _k, nk = FELD_EINHEITEN[self.einheit.currentData()]
        self.zahl.blockSignals(True)
        self.zahl.setDecimals(nk); self.zahl.setRange(self._lo * f, self._hi * f); self.zahl.setValue(self._mm * f)
        self.zahl.blockSignals(False)

    def _gelesen(self, v: float) -> None:
        """Eingabe übernehmen und melden."""
        self._mm = v / self._faktor()
        self.valueChanged.emit(self._mm)

    def value(self) -> float:
        """Wert in mm."""
        return self._mm

    def setValue(self, mm: float) -> None:
        """Wert in mm setzen."""
        if abs(mm - self._mm) < 1e-9:
            return
        self._mm = mm; self._zeige()
        self.valueChanged.emit(mm)


def einheit_name() -> str:
    """Kürzel der Maßeinheit der Oberfläche (Optionen ▸ Speichern) als Schlüssel von ``FELD_EINHEITEN``."""
    return {"Millimeter": "mm", "Zentimeter": "cm", "Zoll": "in", "Punkt": "pt", "Pica": "mm"}.get(_einheit, "mm")
