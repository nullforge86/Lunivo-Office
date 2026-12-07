"""Befehle zu Formen als freie Objekte (Zeichentools): Formstil-Raster, Füllungs-Palette, Anpassungsgriff, Form tauschen, Punkte bearbeiten.

Wirken auf die gewählte freie Form (``vcl/oberflaeche/widgets/objektwerkzeuge/freiobjekte/frei_objekt.py``, Art ``form``). Ein Baustein von ``Befehle`` (siehe ``kern/befehlsliste.py``)."""
from __future__ import annotations

from PySide6.QtCore import QRectF

from vcl.oberflaeche.fenster.befehle.hilfen import farbfeld
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.menues.auswahl import FarbPalette
from vcl.oberflaeche.widgets.menues.auswahl import weitere_farben
from vcl.oberflaeche.widgets.dialoge.dokument import EingabeFenster
from writer.anbindung import vorlagen_aus_formen_daten
from vcl.oberflaeche.widgets.objektwerkzeuge.freiobjekte import aendern_aus_frei_objekt, daten_lesen
import vcl.oberflaeche.widgets.bausteine.farben as F
import vcl.oberflaeche.widgets.dokumentansicht.bearbeitung as FP
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from vcl.oberflaeche.rendering.formen.bedienung import (
    gruppe_aufheben, gruppieren as gruppieren_formen, frei_daten, vorlage, form_aendern, form_wechseln, anpass_griffe, anpass_setzen, formstil,
    formstile_raster,
)


class FormToolsBefehle:
    """Befehle des Reiters Formtools."""
    def _form(self) -> dict | None:
        """Daten der gewählten Form."""
        return daten_lesen(self.ed, "form") if self.ed else None

    def _form_hinweis(self) -> bool:
        """Hinweis, zuerst eine Form zu wählen."""
        self.w.lbl_msg.setText("Bitte zuerst eine Form auswählen.")
        return False

    # ---- Formstile --------------------------------------------------------------------------------------------------------------
    def formstileRaster(self, k=None) -> list[list[dict]]:
        """Daten der Galerie „Formstile“: 6 Zeilen × 7 Spalten (``vcl/oberflaeche/rendering/formen/formen_stile.formstile_raster``)."""
        return formstile_raster()

    def formStilRaster(self, k=None, zeile=0, spalte=0):
        """Stil (Zeile, Spalte) des Rasters auf die gewählte Form: Füllung, Verlaufsart, Linie, Strichbreite und Effekt."""
        if self._form() is None:
            return self._form_hinweis()
        w = formstil(int(zeile), int(spalte))
        ok = aendern_aus_frei_objekt(self.ed, "form", form_fuell=w["fuell"], fuell_art=w["fuell_art"] or None, form_linie=w["linie"], form_strich=w["strich"],
                        form_effekt=w["effekt"])
        self.w.band.aktualisieren()
        return ok

    def zeichenFuellungDaten(self, k=None) -> dict:
        """Daten des Füllungs-Popups aus dem Baustein ``vcl/oberflaeche/widgets/bausteine/farben/farben.py``: {"thema": Zeilen × 10 Spalten, "standard": [Farben],
        "verlauf": [Farben] (jede als Verlauf), "keine": True}. Die Auswahl setzen ``zeichenFuellung``-Wege des Popups (``FreiMenue.fuell``)."""
        return {"thema": F.thema_raster(), "standard": list(F.STANDARD_FARBEN), "verlauf": list(F.STANDARD_FARBEN), "keine": True}

    # ---- Anpassungsgriff und Formwechsel -------------------------------------------------------------------------------------------
    def formAnpassen(self, k=None, wert=0.0, index=0):
        """Parameter ``index`` des Anpassungsgriffs der gewählten Form auf ``wert`` setzen (``formen.anpass_setzen``)."""
        if self._form() is None:
            return self._form_hinweis()
        return anpass_setzen(self.ed, float(wert), int(index))

    def kann_formAnpassen(self) -> bool:
        """Wahr, wenn »form Anpassen« derzeit möglich ist."""
        d = self._form()
        return bool(d) and bool(anpass_griffe(d.get("form", "Rechteck"), QRectF(0, 0, 1, 1)))

    def formAendern(self, k=None, name=None):
        """„Form bearbeiten ▸ Form ändern“: die gewählte Form durch ``name`` (Katalogname) ersetzen; Größe, Füllung und Kontur bleiben."""
        if self._form() is None:
            return self._form_hinweis()
        ok = form_wechseln(self.ed, name)
        if ok and FP.aktiv(self.ed):
            FP.beenden(self.ed)                                           # eine andere Form hat keine eigenen Punkte mehr
        return ok

    def formPunkteBearbeiten(self, k=None):
        """„Punkte bearbeiten“: die gewählte Form wird zur Freiform (Kern: ``core/geometrie/freiform.py``, Punktliste in ``daten["punkte"]``) und zeigt ihre
        Punkte zum Ziehen; Rechtsklick/Entf löscht einen Punkt, Doppelklick auf eine Kante fügt einen ein, Esc beendet."""
        if self._form() is None:
            return self._form_hinweis()
        ok = FP.starten(self.ed)
        if ok:
            self.w.statusBar().showMessage("Punkte ziehen · Rechtsklick oder Entf löscht einen Punkt · Doppelklick auf eine Kante fügt einen ein · Esc beendet.", 8000)
        return ok

    def kann_formPunkteBearbeiten(self) -> bool:
        """Wahr, wenn »form Punkte Bearbeiten« derzeit möglich ist."""
        return self._form() is not None

    def kann_formText(self) -> bool:
        """Wahr, wenn »form Text« derzeit möglich ist."""
        return self._form() is not None

    def kann_klappe_formVorlagen(self) -> bool:
        """Wahr, wenn »klappe form Vorlagen« derzeit möglich ist."""
        return self._form() is not None

    # ---- Form-Menüs, Vorlagen, Text in der Form, Gruppieren (aus dem Kontext-Reiter) ---------------------------------------------------
    # ---- Form- und WordArt-Tools --------------------------------------------------------------------------------------------
    FARBEN = Farbe.FORMFARBEN

    def _form_farbe(self, feld: str, titel: str):
        """Farbe wählen und der Form zuweisen."""
        c = weitere_farben(self.w, Farbe.AKZENT_DUNKEL, titel)
        if c is not None:
            self._form_aendern(**{feld: c.name()})

    def _form_aendern(self, **kw):
        """Eigenschaften der gewählten Form ändern."""
        if not (self.ed and form_aendern(self.ed, **kw)):
            self.w.lbl_msg.setText("Bitte zuerst eine Form auswählen (Schreibmarke vor der Form oder Form markieren).")

    def menue_formFuellung(self):
        """Farbpalette für die Füllung."""
        m = FarbPalette(self.w, keine_text="Keine Füllung", start=Farbe.AKZENT_DUNKEL, titel="Füllfarbe")
        m.gewaehlt.connect(lambda c: self._form_aendern(fuell=c.name() if c is not None else ""))
        return m

    def menue_formKontur(self):
        """Farbpalette für die Kontur."""
        m = FarbPalette(self.w, keine_text=None, start=Farbe.AKZENT_DUNKEL, titel="Linienfarbe")
        m.gewaehlt.connect(lambda c: self._form_aendern(linie=c.name()))
        m.addSeparator()
        st = m.untermenue("Linienstärke")
        for w in (0.5, 1.0, 2.0, 3.0, 5.0, 8.0):
            st.eintrag(f"{w:g} pt".replace(".", ","), lambda w=w: self._form_aendern(strich=w))
        return m

    def menue_formVorlagen(self):
        """Menü der Formvorlagen."""
        m = MenueListe()
        for n, fu, li, _st in vorlagen_aus_formen_daten():
            m.eintrag(n, lambda n=n: self._form_vorlage(n), symbol=farbfeld(fu or Farbe.WEISS))
        return m

    def _form_vorlage(self, name):
        """Formvorlage anwenden."""
        if not (self.ed and vorlage(self.ed, name)):
            self.w.lbl_msg.setText("Bitte zuerst eine Form auswählen.")

    def formText(self, k=None):
        """Bedienaktion »form Text«."""
        frei = frei_daten(self.ed) if self.ed else None            # als freies Objekt gewählte Form
        if frei is not None:
            akt = frei.get("text", "")
        else:
            e, f = self._bild()
            if f is None:
                return
            akt = (e.inline_daten("form") or {}).get("text", "")
        t, ok = EingabeFenster.getText(self.w, "Text in der Form", "Text:", text=akt)
        if ok:
            self._form_aendern(text=t)

    def gruppieren(self, k=None):
        """Bedienaktion »gruppieren«."""
        if self.ed:
            r = gruppieren_formen(self.ed)
            self.w.lbl_msg.setText(r or "Formen gruppiert.")

    def gruppeAufheben(self, k=None):
        """Bedienaktion »gruppe Aufheben«."""
        if self.ed:
            r = gruppe_aufheben(self.ed)
            self.w.lbl_msg.setText(r or "Gruppierung aufgehoben.")
