"""Dropdowns in den Köpfen von „TEXTFÜLLUNG“ und „TEXTKONTUR“ der Textoptionen des Diagramms (Vorlage): Mixin vor ``TexteffektPanel``/``_TextPanel``.

Die Basis (``texteffekt_dialog.py``) bleibt unverändert: ``_text_kopf_bauen()`` blendet deren Kopfwidgets (``fuell_farbe_kopf``, ``linie_knopf``) aus und hängt je ein
``KopfDropdown`` in den Kopf von ``a_fuell`` und ``a_kontur``. Die Wahl im Popup ruft die vorhandenen Slots des Panels (``_kopffarbe``, ``_kopf_verlauf``,
``_linie_gewaehlt``); das Feld zeigt das Ergebnis und wird in ``_neu`` und ``_setze_fuellung`` nachgeführt.

Schlüssel der Füllung: ``farbe:#hex``, ``graduell:#hex``, ``""`` = keine; der Linie ``art|form|breite_pt``, ``""`` = keine (Arten: ``texteffekt.KONTUR_ARTEN``).
Automatische Textfarbe (leer) zeigt das Feld schwarz wie in der Vorlage.
"""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QIcon, QPainter, QPixmap

from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.rendering import wordart as T
from .fuell_voreinstellungen import FuellPalette, fuell_bild
from vcl.oberflaeche.widgets.menues.auswahl import FarbPalette
from vcl.oberflaeche.widgets.menues.dropdown import KopfDropdown
from .linien_voreinstellungen import linien_bild, linien_menue, linien_schluessel


def text_fuell_menue(parent=None, aktuell: str = "") -> FarbPalette:
    """„Keine Füllung“, die Farbpalette und graduelle Füllung (Muster und Struktur gibt es beim Text nicht)."""
    return FuellPalette(parent, aktuell, keine_text="Keine Füllung", verlauf=True, titel="Textfüllung")


def _text_bild(text: str, groesse) -> QPixmap:
    """Vorschaubild für Textfüllung."""
    pm = QPixmap(groesse); pm.fill(Qt.transparent)
    p = QPainter(pm); p.setPen(QColor(Farbe.TINTE_DUNKEL)); p.drawText(pm.rect(), Qt.AlignCenter, text); p.end()
    return pm


class TextKopfMenueMixin:
    """Aufklappmenüs für Textfüllung und -kontur im Panelkopf."""
    def _text_kopf_bauen(self) -> None:
        """Kopfmenüs anlegen."""
        self.fuell_farbe_kopf.hide(); self.linie_knopf.hide()
        arten = {k: v[0] for k, v in T.KONTUR_ARTEN.items()}
        self.kopf_fuell = KopfDropdown(lambda p: text_fuell_menue(p, self._text_fuell_schluessel()))
        self.kopf_fuell.gewaehlt.connect(self._text_fuell_wahl); self.kopf_fuell.an(self.a_fuell)
        self.kopf_fuell.setAccessibleName("Textfüllung wählen"); self.kopf_fuell.setToolTip("Textfüllung wählen")
        self.kopf_linie = KopfDropdown(lambda p: linien_menue(p, self._text_linien_schluessel(), arten))
        self.kopf_linie.gewaehlt.connect(self._linie_gewaehlt); self.kopf_linie.an(self.a_kontur)
        self.kopf_linie.setAccessibleName("Textkontur wählen"); self.kopf_linie.setToolTip("Textkontur wählen")
        self._text_kopf_aktualisieren()

    def _text_fuell_wahl(self, schluessel: str) -> None:
        """Textfüllung wählen."""
        art, _, wert = schluessel.partition(":")
        if art == "graduell":
            self._kopf_verlauf(wert)
        else:
            self._kopffarbe(wert)                      # "" = keine Füllung

    def _text_fuell_schluessel(self) -> str:
        """Schlüssel der Textfüllung."""
        if self.r_keine.isChecked():
            return ""
        if self.r_verlauf.isChecked():
            return f"graduell:{QColor(self.v1.farbe).name()}" if self.v1.farbe else ""
        return f"farbe:{QColor(self.farbe.farbe or Farbe.SCHWARZ).name()}"

    def _text_linien_schluessel(self) -> str:
        """Schlüssel der Textkontur."""
        if not self.k_linie.isChecked():
            return ""
        return linien_schluessel(self.k_art.currentData(), self.k_form.currentData(), self.k_breite.value())

    def _text_kopf_aktualisieren(self) -> None:
        """Symbole im Kopf nachführen."""
        if not getattr(self, "kopf_fuell", None) or not hasattr(self, "k_breite"):
            return
        if self.r_keine.isChecked():
            spec = {"art": "keine"}
        elif self.r_verlauf.isChecked():
            spec = {"art": "graduell", "dunkel": self.v1.farbe, "hell": self.v2.farbe}
        else:
            spec = {"art": "farbe", "farbe": self.farbe.farbe or Farbe.SCHWARZ}
        self.kopf_fuell.setSymbol(QIcon(fuell_bild(spec, KopfDropdown.SYMBOL)))
        if self.k_keine.isChecked():
            self.kopf_linie.setSymbol(QIcon(_text_bild("Keine", KopfDropdown.SYMBOL)))
        else:
            farbe = (self.kv1.farbe if self.k_verlauf.isChecked() else self.k_farbe.farbe) or Farbe.SCHWARZ
            self.kopf_linie.setSymbol(QIcon(linien_bild({"art": self.k_art.currentData(), "form": self.k_form.currentData(),
                                                         "breite": self.k_breite.value(), "farbe": farbe}, KopfDropdown.SYMBOL)))

    def _neu(self, *a) -> None:
        """Änderung verarbeiten und Kopf nachführen."""
        super()._neu(*a)
        self._text_kopf_aktualisieren()

    def _setze_fuellung(self, w: dict) -> None:
        """Füllung laden und Kopf nachführen."""
        super()._setze_fuellung(w)
        self._text_kopf_aktualisieren()
