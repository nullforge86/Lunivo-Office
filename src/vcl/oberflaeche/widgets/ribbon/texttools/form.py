"""Texttools ▸ Form (Kasten hinter dem Text): Formstile, Füllung, Kontur und Effekte — dieselben Menüs und Wege wie im Reiter
Zeichentools (Baukasten, ``_frei_wirken``)."""
from __future__ import annotations

from PySide6.QtCore import QRectF, QSize
from PySide6.QtGui import QColor, QPainter, QPixmap

from vcl.oberflaeche.fenster.befehle import FreiMenue
from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_FORMSTIL_KACHEL
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from writer.werkzeugleisten.texttools import FORMSTIL_KACHELN
from vcl.oberflaeche.widgets.menues.objektmenues import formstil_werte, formstil_zeichner
import vcl.oberflaeche.rendering.formen.bildbearbeitung as BL


class TextToolsForm:
    """Befehle „Form“ des Reiters „Textwerkzeuge“."""
    def ttFormstil(self, schl: str):
        """Formstil anwenden."""
        w = formstil_werte(schl)
        if self.ed:
            self.ed._frei_wirken(fuell=w["fuell"], rand=w["rand"])

    def galerie_ttFormstile(self):
        """Die drei Kacheln „Abc“ im Band (schwarzer, blauer, oranger Rand; so groß wie die Formstile bei Zeichentools) und die Klappe der Formstile
        (Stile einer Themenfarbe, darunter die Farbpunkte)."""
        kacheln = []
        for k in FORMSTIL_KACHELN:
            pm = QPixmap(QSize(*GROESSE_FORMSTIL_KACHEL)); pm.fill(QColor(Farbe.PAPIER))
            p = QPainter(pm); formstil_zeichner(k)(p, QRectF(pm.rect())); p.end()
            kacheln.append(("Formstil", pm, lambda k=k: self.ttFormstil(k)))
        return {"kacheln": kacheln, "menue": FreiMenue.formstile(self), "name": "Formstile"}

    def menue_ttFormFuellung(self):
        """Klappe „Fülleffekt“."""
        return FreiMenue.fuell(self)

    def menue_ttFormKontur(self):
        """Klappe „Formkontur“."""
        return FreiMenue.kontur(self)

    def ttFormEffekte(self, k=None):
        """Weitere Formeffekte: die Seitenleiste „Formatierung“ auf dem Reiter Effekte (Schatten, Reflektion, Leuchten, Weiche Kanten)."""
        if self.ed:
            self.ed._frei_effekte()

    def menue_ttFormEffekte(self):
        """Schatten, Spiegelung und Leuchteffekt der Form (wie die Voreinstellungen der Seitenleiste), darunter „Weitere Effekte …“."""

        def setze(**teile):
            """Formeffekt anwenden."""
            z = BL.bildlayout_ziel(self.ed) if self.ed else None
            if z is None or z[0] != "frei":
                self.w.lbl_msg.setText("Bitte zuerst ein WordArt oder Textfeld markieren.")
                return
            fx = dict(z[2].get("fx") or {})
            for schl, v in teile.items():
                if v is None:
                    fx.pop(schl, None)
                else:
                    fx[schl] = dict(v)
            BL.format_setzen(self.ed, z, fx=fx)
        m = self._effekt_menue(setze, "fx")
        m.addSeparator()
        m.eintrag("Weitere Effekte …", self.ttFormEffekte)
        return m
