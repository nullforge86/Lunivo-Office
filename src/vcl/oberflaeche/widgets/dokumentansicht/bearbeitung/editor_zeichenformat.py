"""Zeichenformat des Editors: das wirksame Format an der Schreibmarke lesen und Schrift, Auszeichnung, Farbe und Schreibweise setzen.

``ZeichenformatTeil`` ist ein Teil von ``KernEditor`` (``kern_editor.py``). Steht die Schreibmarke im Kopf- oder Fußfeld, gilt das Format der Zeile dort;
ist ein Objekt mit Text gewählt (WordArt, Textfeld, Form — auch beim Schreiben darin), gilt es dessen Text (``objekt_texteingabe``)."""
from __future__ import annotations

from PySide6.QtGui import QColor

from writer.funktionen import bearbeiten as _bearbeiten
import vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.objekt_texteingabe as TE

STANDARD_PT = 11.0


def _hex(farbe) -> str | None:
    """``QColor`` oder Farbtext als ``#rrggbb``; ungültig oder ``None``: ``None`` (Eigenschaft entfernen)."""
    if farbe is None:
        return None
    c = QColor(farbe)
    return c.name() if c.isValid() else None


class ZeichenformatTeil:
    # ---- Format an der Schreibmarke ------------------------------------------------------------------------------------------------------
    """Zeichenformatierung des Editors."""
    def _absatz_an_marke(self):
        """Absatz an der Schreibmarke."""
        return _bearbeiten.dok_absatz_an_marke(self.kennung)

    def _zeichen(self) -> dict:
        """Das wirksame Zeichenformat an der Schreibmarke (am Anfang einer Auswahl: das erste Zeichen); im Kopf-/Fußfeld das Format der Zeile,
        bei gewähltem Objekt mit Text das seines Textes."""
        objekt = TE.zeichenformat_lesen(self)
        if objekt is not None:
            return objekt
        kf = self._kf()
        if kf is not None:
            return kf.format_lesen()
        return _bearbeiten.wirksames_zeichenformat(self.kennung)

    def zeichenformat(self) -> dict:
        """Das wirksame Zeichenformat an der Schreibmarke (Modellnamen, Wörterbuch)."""
        return self._zeichen()

    # ---- Zeichenformat ----------------------------------------------------------------------------------------------------------------------
    def objekttext_markiert(self) -> bool:
        """Wahr, wenn im Eingabefeld eines Objekts Text markiert ist (für die Minileiste)."""
        return TE.objekttext_markiert(self)

    def objekttext_formatieren(self, **kw) -> bool:
        """Angaben der Texttools (Schlüssel des Objekts) auf den Text des gewählten Objekts: beim Schreiben auf die Markierung, sonst auf alles."""
        return TE.format_anwenden(self, **kw)

    def objekttext_auswahl(self) -> dict | None:
        """Zeichenformate der Markierung im Eingabefeld (Schlüssel des Objekts); None, wenn nicht im Objekt geschrieben wird."""
        return TE.auswahl_daten(self)

    def _zf(self, aenderung: dict) -> None:
        """Zeichenformat anwenden."""
        if TE.zeichenformat_anwenden(self, aenderung):           # gewähltes Objekt mit Text: sein Text (beim Schreiben die Markierung)
            return
        kf = self._kf()
        if kf is not None:                                      # die Schreibmarke steht im Kopf-/Fußfeld: das Format gilt der Zeile
            kf.format_anwenden(aenderung)
            return
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_zeichenformat_anwenden(self.kennung, aenderung))

    def fett_umschalten(self, an: bool) -> None:
        """Fett schalten."""
        self._zf({"fett": True if an else None, "gewicht": None})

    def kursiv_umschalten(self, an: bool) -> None:
        """Kursiv schalten."""
        self._zf({"kursiv": True if an else None})

    def unterstrichen_umschalten(self, an: bool) -> None:
        """Unterstreichung schalten."""
        self._zf({"unterstrichen": True if an else None, "unter_art": None})

    def durchgestrichen_umschalten(self, an: bool) -> None:
        """Durchstreichung schalten."""
        self._zf({"durchgestrichen": True if an else None})

    def hoch_tief_setzen(self, art) -> None:
        """Hoch- oder tiefstellen."""
        self._zf({"hoch_tief": {"sup": "hoch", "sub": "tief"}.get(art)})

    def schriftart_setzen(self, familie: str) -> None:
        """Schriftart setzen."""
        self._zf({"schrift": familie})

    def schriftgroesse_setzen(self, pt: float) -> None:
        """Schriftgröße setzen."""
        if pt > 0:
            self._zf({"groesse_pt": float(pt)})

    def schriftgroesse_aendern(self, delta: float) -> None:
        """Schriftgröße schrittweise ändern."""
        aktuell = float(self._zeichen().get("groesse_pt") or STANDARD_PT)
        self.schriftgroesse_setzen(max(1.0, min(400.0, aktuell + delta)))

    def textfarbe_setzen(self, farbe) -> None:
        """Textfarbe setzen."""
        self._zf({"farbe": _hex(farbe)})

    def hervorhebung_setzen(self, farbe) -> None:
        """Hervorhebungsfarbe setzen."""
        self._zf({"marker": _hex(farbe)})

    def grossschreibung_setzen(self, art: str) -> None:
        """Schreibweise der Buchstaben als Zeichenformat des Kerns: ``"kapitaelchen"``, ``"gross"`` (Großbuchstaben) oder ``"normal"``."""
        self._zf({"kapitaelchen": True if art == "kapitaelchen" else None, "grossbuchstaben": True if art == "gross" else None})

    def zeichenabstand_setzen(self, px: float) -> None:
        """Zeichenabstand setzen."""
        self._zf({"zeichenabstand": float(px) if px else None, "zeichenabstand_art": 1 if px else None})

    def formatierung_loeschen(self) -> None:
        """Zeichenformatierung entfernen."""
        if TE.format_anwenden(self, schrift=None, pt=None, fett=None, kursiv=None, unter=None, durch=None, hoch=None, tief=None, hervor=None, fuell=None):
            return                                              # gewähltes Objekt mit Text: zurück auf das Format des Objekts
        kf = self._kf()
        if kf is not None:
            kf.format_loeschen()
            return
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_zeichenformat_anwenden(self.kennung, {}, ersetzen=True))

    def schreibweise_aendern(self, art) -> None:
        """Groß-/Kleinschreibung des markierten Textes ändern (``art``: „gross“, „klein“, „wortanfang“, „satzanfang“)."""
        anker, kopf = _bearbeiten.auswahl(self.kennung)
        if anker == kopf:
            return
        text = _bearbeiten.auswahl_text(self.kennung)
        neu = {"gross": text.upper(), "klein": text.lower(), "wortanfang": text.title(), "satzanfang": text[:1].upper() + text[1:].lower()}.get(art)
        if neu is not None and neu != text:
            self.ansicht._befehl(lambda: _bearbeiten.aenderung_ersetzen(self.kennung, neu))

    # ---- Umriss, versteckter Text, Format übertragen ---------------------------------------------------------------------------------
    def zeichenumriss_setzen(self, an: bool) -> None:
        """Zeichenkontur schalten."""
        self._zf({"effekt": {"kontur": True} if an else None})

    def ist_versteckt(self) -> bool:
        """Wahr bei verstecktem Text."""
        return bool(self._zeichen().get("versteckt"))

    def versteckt_setzen(self, an: bool) -> None:
        """Text verstecken oder zeigen."""
        self._zf({"versteckt": True if an else None})

    def format_aufnehmen(self) -> dict:
        """Zeichen- und Absatzformat an der Schreibmarke für „Format übertragen“."""
        a = self._absatz_an_marke()
        z = {k: v for k, v in self._zeichen().items() if k in ("schrift", "groesse_pt", "fett", "kursiv", "unterstrichen", "durchgestrichen", "farbe",
                                                               "marker", "hoch_tief", "kapitaelchen", "grossbuchstaben", "zeichenabstand", "effekt")}
        return {"zeichen": z, "absatz": dict(a.format)}

    def format_uebertragen(self, probe: dict) -> None:
        """Das aufgenommene Format auf die Auswahl legen (Zeichen) — bei leerer Auswahl auf den Absatz."""
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_format_uebertragen(self.kennung, probe["zeichen"], probe["absatz"]))
