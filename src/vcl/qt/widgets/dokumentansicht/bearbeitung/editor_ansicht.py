"""Ansichtsoptionen des Editors: Zoom, Weblayout, Gliederung, Textgrenzen, Gitter, Zeilenfokus, Lesehilfe, Silbenfarben, Formatzeichen.

``AnsichtsoptionenTeil`` ist ein Teil von ``KernEditor`` (``kern_editor.py``). Alles hier ist reine Anzeige; das Dokument bleibt unverändert."""
from __future__ import annotations


class AnsichtsoptionenTeil:
    marken = False
    gitter = False
    zeilenfokus = False
    gliederung = False

    @property
    def zoom(self) -> float:
        return self.ansicht.zoom

    def zoom_setzen(self, faktor: float) -> None:
        self.ansicht.zoom_setzen(faktor)

    def formatzeichen_setzen(self, absatz: bool, leer: bool) -> None:
        self.ansicht.formatzeichen_setzen(absatz, leer)

    @property
    def web(self) -> bool:
        return self.ansicht.seitenansicht == "web"

    def web_setzen(self, an: bool) -> None:
        self.ansicht.set_seitenansicht("web" if an else "einzeln")

    def gliederung_setzen(self, an: bool) -> None:
        """Gliederungsansicht: nur die Überschriften des Dokuments."""
        self.gliederung = bool(an)
        self.ansicht.set_ansicht(gliederung=self.gliederung)

    def textbegrenzungen_setzen(self, an: bool) -> None:
        self.marken = bool(an)
        self.ansicht.set_ansicht(textgrenzen=self.marken)

    def freie_bereiche_hervorheben(self, an: bool) -> None:
        """Die trotz Dokumentschutz bearbeitbaren Bereiche farbig hinterlegen."""
        if self.ansicht.freie_bereiche != bool(an):
            self.ansicht.set_ansicht(freie_bereiche=bool(an))

    def gitter_setzen(self, an: bool) -> None:
        self.gitter = bool(an)
        self.ansicht.set_ansicht(gitter=self.gitter)

    def zeilenfokus_setzen(self, an: bool) -> None:
        self.zeilenfokus = bool(an)
        self.ansicht.set_ansicht(zeilenfokus=self.zeilenfokus)

    def lesehilfe_setzen(self, papier, buchstaben: float = 0.0, wort: float = 0.0) -> None:
        """Lesehilfe: Blattfarbe sowie zusätzlicher Buchstaben- und Wortabstand (Bildpunkte)."""
        self.ansicht.set_ansicht(papier=str(papier), buchstaben=float(buchstaben), wort=float(wort))

    def zeilenluft_setzen(self, faktor: float) -> None:
        self.ansicht.set_ansicht(zeilenluft=float(faktor))

    def versteckt_zeigen_setzen(self, an: bool) -> None:
        self.ansicht.set_ansicht(versteckt=bool(an))

    def silbenfarben_setzen(self, k) -> None:
        """Lesehilfe „Silbenfarben“ (``k``: ``SilbenEinstellung`` vom Framework): reine Anzeige, das Dokument bleibt unverändert."""
        if not k or not k.an:
            self.ansicht.set_silben(None)
            return
        self.ansicht.set_silben(k)

    def lesefokus_setzen(self, groesser: float = 1.0, zurueck: float = 1.0) -> None:
        """Lesehilfe: Alles außer dem Absatz der Schreibmarke tritt zurück (``zurueck`` kleiner als 1 = blasser)."""
        self.ansicht.set_ansicht(lesefokus=float(zurueck))
