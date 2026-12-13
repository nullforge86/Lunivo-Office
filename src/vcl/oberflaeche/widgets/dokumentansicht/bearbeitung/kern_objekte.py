"""Objekte im Editor: Auswahl, Angaben und Ändern von Bildern, Formen, Textfeldern, Diagrammen und SmartArt — frei positioniert oder im Text.

``KernObjekte`` gehört zu ``KernEditor`` (``kern_editor.py``). Die Bild-, Form- und Layoutfunktionen in ``vcl/oberflaeche/rendering/formen/`` arbeiten mit einer „Angabe“
(Wörterbuch mit den Schlüsseln ``b``, ``h``, ``bh``, ``xh``, ``ah``, ``bv``, ``yv``, ``av``, ``hinter``, ``n``, ``dreh``, ``fuell``, ``rand``, ``fx`` …). Hier wird
diese Angabe aus einem Objekt des Dokumentmodells gebildet und nach dem Ändern über die Bearbeitungssitzung (ein Rückgängig-Schritt) zurückgeschrieben.

Ziel eines Bildbefehls (``z``): ``("frei", ("o", Id), Angabe, Bild)`` für ein frei positioniertes Objekt, ``("text", InlineObjekt)`` für eines im Text.
"""
from __future__ import annotations

import dataclasses

from PySide6.QtCore import QBuffer, QByteArray, QIODevice, QRectF
from PySide6.QtGui import QImage

from writer.funktionen import bearbeiten as ST
from writer.funktionen import objekte as OW
from writer.werte import Rechteck, Stelle
from writer.funktionen import bearbeiten as _bearbeiten
import vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.objekt_texteingabe as TE
import vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.freiform_bedienung as FB
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.freie_bilder_geometrie import abbilden
import vcl.oberflaeche.rendering.formen.bildbearbeitung as BZ

class _BildFormat:
    """Maße eines Bildes im Text (die Fenster fragen ``width()``, ``height()`` und ``name()``)."""

    def __init__(self, o):
        """Baut _BildFormat auf."""
        self._o = o

    def width(self) -> float:
        """Breite des Bilds."""
        return self._o.breite

    def height(self) -> float:
        """Höhe des Bilds."""
        return self._o.hoehe

    def name(self) -> str:
        """Ressourcenname des Bilds."""
        return self._o.ressource


class KernObjekte:
    """Gemischt in ``KernEditor``."""

    # ---- Auswahl ---------------------------------------------------------------------------------------------------------------------------
    @property
    def _frei_sel(self):
        """Gewähltes freies Objekt."""
        oid = self.ansicht.gewaehltes_objekt
        return ("o", oid) if oid is not None and _bearbeiten.dok_objekt(self.kennung, oid) is not None else None

    @_frei_sel.setter
    def _frei_sel(self, wert) -> None:
        """Objektauswahl setzen."""
        neu = wert[1] if wert else None
        if neu != self.ansicht.gewaehltes_objekt:
            self.ansicht.gewaehltes_objekt = neu
            self.ansicht.update()
            self.freiAuswahlGeaendert.emit()

    def inline_gewaehlt(self):
        """Das Objekt im Text, das die Auswahl genau umfasst (ein Zeichen), sonst ``None``."""
        i = OW.inline_gewaehlt(self.kennung)
        return _bearbeiten.dok_inline(self.kennung, i) if i is not None else None

    def objekt_ziel(self):
        """Das Ziel der Bildbefehle: gewähltes freies Objekt oder gewähltes Objekt im Text; sonst ``None``."""
        o = self.objekt_gewaehlt()
        if o is not None:
            return ("frei", ("o", o.id), OW.objekt_angabe(self.kennung, o.id), self.objekt_bild(o) or QImage())
        i = self.inline_gewaehlt()
        return ("text", i) if i is not None else None

    def objekt_art(self) -> str | None:
        """Art des gewählten Objekts."""
        o = self.objekt_gewaehlt()
        return o.art if o is not None else None

    def bild_format(self):
        """Maße des gewählten Bildes im Text (``None``, wenn die Auswahl kein solches Objekt ist)."""
        i = self.inline_gewaehlt()
        return _BildFormat(i) if i is not None else None

    def _bild_cursor(self):
        """Gewähltes Objekt in der Textzeile."""
        return self.inline_gewaehlt()

    def _frei_liste(self) -> list:
        """[(Schlüssel, Angabe, Bild, Rechteck in Koordinaten der Ansicht, hinten, Seite)] der frei positionierten Objekte in Dokumentreihenfolge."""
        aus = []
        erg = self.ansicht.ergebnis()
        for oid, o in ((o.id, o) for o in _bearbeiten.dok_objekte(self.kennung)):
            seite, r = erg.objekte.get(oid, (0, None))
            blatt, z = self.ansicht.blatt(seite), self.ansicht.zoom
            rect = QRectF(blatt.left() + r.x * z, blatt.top() + r.y * z, r.width * z, r.height * z) if r is not None else QRectF()
            aus.append((("o", oid), OW.objekt_angabe(self.kennung, oid), self.objekt_bild(o) or QImage(), rect, o.umbruch == "hinter", seite))
        return aus

    # ---- Ändern ----------------------------------------------------------------------------------------------------------------------------
    def angabe_speichern(self, objekt_id: int, angabe: dict) -> bool:
        """Schreibt die Angabe eines freien Objekts zurück (mit den Bildern, die ``addResource`` des Dokuments gesammelt hat) in einem Schritt."""
        wartend, self._wartende_bilder = dict(getattr(self, "_wartende_bilder", {})), {}
        ok = self.ansicht._befehl(lambda: OW.objekt_angabe_speichern(self.kennung, objekt_id, angabe, wartend))
        self.ansicht.update()
        return ok

    def inline_aendern(self, objekt_id: int, **felder) -> bool:
        """Ändert ein Objekt im Text (Größe, Daten, Bild …); neue Bilder aus ``bild_ressource_neu`` kommen im selben Schritt ins Dokument."""
        wartend, self._wartende_bilder = dict(getattr(self, "_wartende_bilder", {})), {}

        return self.ansicht._befehl(lambda: _bearbeiten.aenderung_inline_aendern(self.kennung, objekt_id, wartend, felder))

    def bild_setzen(self, width: float | None = None, height: float | None = None, alt: str | None = None, dekor: bool | None = None) -> bool:
        """Größe, Alternativtext und „dekorativ“ des gewählten Bildes im Text."""
        i = self.inline_gewaehlt()
        if i is None:
            return False
        felder: dict = {}
        if width is not None:
            felder["breite"] = float(width)
        if height is not None:
            felder["hoehe"] = float(height)
        if alt is not None:
            felder["alt_text"] = alt
        if dekor is not None:
            felder["daten"] = {**i.daten, "dekor": bool(dekor)}
        return bool(felder) and self.inline_aendern(i.id, **felder)

    def bild_im_text_einfuegen(self, img: QImage, alt: str = "", art: str | None = None, daten: dict | None = None) -> bool:
        """Fügt ein Bild (Form, WordArt, Diagramm, Datei …) wie ein Zeichen an der Schreibmarke ein, auf die Inhaltsbreite begrenzt."""
        b, h = float(img.width()), float(img.height())
        maxb = self.page.content_width_px
        if b > maxb:
            h, b = h * maxb / b, maxb
        d = {"daten": dict(daten)} if daten else {}
        png = self._png(img)
        return self.ansicht._befehl(lambda: _bearbeiten.aenderung_objekt_einfuegen(self.kennung, art or "bild", b, h, bilddaten=png, daten=d, alt_text=alt))

    def objekt_im_text_einfuegen(self, art: str, breite: float, hoehe: float, daten: dict, alt: str = "") -> bool:
        """Fügt ein Objekt, das der Kern aus seinen Daten zeichnet (Form, Formgruppe), ohne Bild an der Schreibmarke ein, auf die Inhaltsbreite begrenzt."""
        b, h = float(breite), float(hoehe)
        maxb = self.page.content_width_px
        if b > maxb:
            h, b = h * maxb / b, maxb
        return self.ansicht._befehl(lambda: _bearbeiten.aenderung_objekt_einfuegen(self.kennung, art, b, h, daten={"daten": dict(daten)}, alt_text=alt))

    def inline_daten_setzen(self, daten: dict, breite: float, hoehe: float, alt: str | None = None) -> bool:
        """Das gewählte Objekt im Text bekommt neue Parameter und Größe; der Kern zeichnet es daraus (ein altes Bild fällt weg)."""
        i = self.inline_gewaehlt()
        if i is None:
            return False
        felder = {"ressource": "", "breite": float(breite), "hoehe": float(hoehe), "daten": {**i.daten, "daten": dict(daten)}}
        if alt is not None:
            felder["alt_text"] = alt
        return self.inline_aendern(i.id, **felder)

    def inline_daten(self, art: str | None = None) -> dict | None:
        """Die Parameter des gewählten Objekts im Text (Kopie); mit ``art`` nur, wenn es von dieser Art ist."""
        i = self.inline_gewaehlt()
        if i is None or (art is not None and i.art != art):
            return None
        return dict(i.daten.get("daten") or {})

    def inline_objekte_der_auswahl(self) -> list | None:
        """Die Objekte im Text, wenn die Auswahl nur aus Objekten (und Leerraum) besteht; sonst ``None``."""
        ids = OW.inline_der_auswahl(self.kennung)
        return None if ids is None else [_bearbeiten.dok_inline(self.kennung, i) for i in ids]

    def bild_ressource(self, name: str):
        """Das Bild einer Ressource (auch eines, das noch nicht gespeichert ist) oder ``None``."""
        roh = getattr(self, "_wartende_bilder", {}).get(name) or _bearbeiten.dok_ressource(self.kennung, name)
        if not roh:
            return None
        img = QImage()
        return img if img.loadFromData(bytes(roh)) else None

    def bild_ressource_neu(self, img: QImage, name: str | None = None) -> str:
        """Legt ein Bild für die nächste Angabe bereit; → sein Name (er gehört dann in ``n`` bzw. ``fuell['n']`` der Angabe)."""
        if name is None:
            n = 1
            while self.bild_ressource(f"frei-{n}") is not None:
                n += 1
            name = f"frei-{n}"
        if not hasattr(self, "_wartende_bilder"):
            self._wartende_bilder = {}
        self._wartende_bilder[name] = self._png(img)
        return name

    def objekt_inline_rechteck(self, objekt_id: int):
        """(Seite, Rechteck) eines Objekts im Text in Seitenkoordinaten oder ``None``."""
        pos = _bearbeiten.dok_objekt_position(self.kennung, objekt_id)
        if pos is None:
            return None
        erg = self.ansicht.ergebnis()
        von, bis = erg.cursor(pos.absatz_id, pos.versatz), erg.cursor(pos.absatz_id, pos.versatz + 1)
        if von is None or bis is None:
            return None
        o = _bearbeiten.dok_inline(self.kennung, objekt_id)
        return von[0], Rechteck(von[1].x, von[1].y, max(bis[1].x - von[1].x, 1.0), o.hoehe)

    def inline_bei(self, ziel: Stelle, punkt) -> int | None:
        """Id des Objekts im Text, das an der Stelle ``ziel`` getroffen ist (Klick auf das Zeichen), sonst ``None``."""
        for oid in OW.inline_an(self.kennung, ziel.absatz_id, (ziel.versatz, ziel.versatz - 1)):
            r = self.objekt_inline_rechteck(oid)
            if r is not None and r[1].x - 2 <= punkt[0] <= r[1].right + 2:
                return oid
        return None

    def inline_waehlen(self, objekt_id: int) -> None:
        """Objekt in der Textzeile auswählen."""
        pos = _bearbeiten.dok_objekt_position(self.kennung, objekt_id)
        if pos is not None:
            ST.auswahl_setzen(self.kennung, pos, Stelle(pos.absatz_id, pos.versatz + 1))
            self.ansicht.gewaehltes_objekt = None
            self.ansicht.nach_bewegung()

    # ---- Befehle ---------------------------------------------------------------------------------------------------------------------------
    def objekt_drehen(self, grad: float) -> bool:
        """Objekt drehen."""
        o = self.objekt_gewaehlt()
        if o is None:
            return False
        return self.objekt_setzen(o.id, daten={**o.daten, "dreh": (float(o.daten.get("dreh", 0.0)) + grad) % 360.0})

    def objekt_spiegeln(self, waagerecht: bool) -> bool:
        """Objekt spiegeln."""
        o = self.objekt_gewaehlt()
        if o is None:
            return False
        schl = "flipH" if waagerecht else "flipV"
        return self.objekt_setzen(o.id, daten={**o.daten, schl: not o.daten.get(schl)})

    def objekt_umbruch(self, art: str) -> bool:
        """Textumbruch des gewählten Objekts: ``textfluss`` (im Text), ``quadrat``, ``eng``, ``durch``, ``oben_unten``, ``hinter``, ``vor``."""
        o = self.objekt_gewaehlt()
        i = self.inline_gewaehlt()
        if art == "textfluss":
            if o is None:
                return False
            return self.ansicht._befehl(lambda: _bearbeiten.aenderung_objekt_zu_inline(self.kennung, o.id))
        if o is not None:
            return self.objekt_setzen(o.id, umbruch=art)
        if i is not None:
            ok = self.ansicht._befehl(lambda: _bearbeiten.aenderung_objekt_zu_frei(self.kennung, i.id, art))
            if ok:
                self.ansicht.gewaehltes_objekt = i.id
                self.freiAuswahlGeaendert.emit()
            return ok
        return False

    # ---- Anbindung der Zeichenfläche -------------------------------------------------------------------------------------------------------
    def objekte_verbinden(self) -> None:
        """Belegt die Rückrufe der Zeichenfläche (Auswahl, Ziehen, Drehen, Schaltflächen, Doppelklick) mit den Operationen des Editors."""
        a = self.ansicht
        a.objekt_geaendert = self.objekt_verschieben
        a.objekt_gedreht = self.objekt_gedreht
        a.inline_gewaehlt_id = lambda: (lambda i: i.id if i is not None else None)(self.inline_gewaehlt())
        a.inline_rechteck = self.objekt_inline_rechteck
        a.inline_bei = self.inline_bei
        a.inline_waehlen = self.inline_waehlen
        a.inline_groesse = self.inline_groesse
        a.objekt_art_von = self.objekt_art_von
        a.objekt_doppelklick = self.objekt_doppelklick
        a.zuschnitt_aktiv = lambda: bool(self.__dict__.get("_frei_zuschnitt"))
        a.zuschnitt_geaendert = self.objekt_zuschneiden
        a.zuschnitt_lesen = self.zuschnitt_lesen
        a.objektKnopf.connect(self._frei_knopf)
        a.freiform_hook = self.freiform_ereignis
        a.objekt_teil_klick = self.teil_klick
        a.objekt_teil_rahmen = self.frei_teil_rahmen
        a.objekt_teil_tipp = self.frei_teil_tipp
        a.objekt_teil_taste = self.frei_knoten_taste
        a.objekt_wahl_endet = self._frei_teilwahl_aufheben
        a.freiform_taste = self.freiform_taste
        a.freiform_aktiv = lambda: FB.aktiv(self)
        a.nach_zeichnen = self.freiform_zeichnen
        a.objekttext_endet = lambda oid: TE.nach_dem_schreiben(self, oid)

    @property
    def _frei_treffer(self) -> list:
        """[(Schlüssel, Angabe, Rechteck in der Ansicht, hinten, Seite)] — wie ``_frei_liste`` ohne Bild (für Diagramm-, SmartArt- und Freiformbedienung)."""
        return [(k, a, r, h, n) for k, a, _b, r, h, n in self._frei_liste()]

    _frei_vorlaeufig: dict = {}

    def _frei_angabe(self):
        """Die Angabe des gewählten freien Objekts oder ``None``."""
        o = self.objekt_gewaehlt()
        return OW.objekt_angabe(self.kennung, o.id) if o is not None else None

    @staticmethod
    def _frei_abbilden(r, a: dict, rr):
        """Rechteck auf den neuen Rahmen abbilden."""
        return abbilden(r, a, rr)

    def teil_klick(self, pos) -> None:
        """Klick in das gewählte Diagramm oder SmartArt: wählt den Teil bzw. Knoten darunter."""
        a = self._frei_angabe()
        if a is not None and a.get("art") in ("diagramm", "smartart"):
            self._frei_teil_klick(pos, a)

    def freiform_ereignis(self, art: str, ev) -> bool:
        """Maus im Punktebearbeitungsmodus der Freiform (Zeichentools ▸ Form bearbeiten); ``True``, wenn das Ereignis dazu gehört."""
        return FB.aktiv(self) and FB.maus(self, ev, art)

    def freiform_taste(self, ev) -> bool:
        """Taste an die Punktbearbeitung geben."""
        return FB.taste(self, ev)

    def freiform_zeichnen(self, p) -> None:
        """Punkte der Freiform zeichnen."""
        if FB.aktiv(self):
            t = FB._eintrag(self)
            if t is not None:
                FB.zeichnen(self, p, t[2], t[1])

    def objekt_gedreht(self, objekt_id: int, winkel: float) -> None:
        """Drehwinkel eines Objekts übernehmen."""
        o = _bearbeiten.dok_objekt(self.kennung, objekt_id)
        if o is not None:
            self.objekt_setzen(objekt_id, daten={**o.daten, "dreh": float(winkel) % 360.0})

    def inline_groesse(self, objekt_id: int, breite: float, hoehe: float) -> None:
        """Größe eines Objekts in der Zeile setzen."""
        self.inline_aendern(objekt_id, breite=breite, hoehe=hoehe)

    def objekt_art_von(self, art: str, objekt_id: int):
        """Art eines Objekts."""
        if art == "frei":
            o = _bearbeiten.dok_objekt(self.kennung, objekt_id)
            return o.art if o is not None else None
        f = _bearbeiten.dok_inline(self.kennung, objekt_id)
        return f.art if f else None

    def objekt_doppelklick(self, objekt_id: int) -> None:
        """Doppelklick auf ein freies Objekt: auf einer Unterschriftszeile unterschreiben, Text in Form, Textfeld und WordArt bearbeiten, sonst das
        Layoutfenster."""
        o = _bearbeiten.dok_objekt(self.kennung, objekt_id)
        if o is None:
            return
        if OW.ist_unterschriftszeile(self.kennung, objekt_id):
            self.unterschriftszeileGewaehlt.emit(objekt_id)
            return
        if o.art == "smartart":
            if not self.frei_knoten_bild_waehlen() and not self.frei_knoten_edit_starten():
                self.bild_layout_dialog()
            return
        if o.art in ("form", "textfeld", "wordart"):
            TE.bearbeiten_starten(self)
        else:
            self.bild_layout_dialog()

    def zuschnitt_lesen(self, objekt_id: int) -> tuple:
        """Der Zuschnitt (links, oben, rechts, unten) als Anteile des freien Objekts."""
        o = _bearbeiten.dok_objekt(self.kennung, objekt_id)
        return BZ.zuschnitt_lesen(OW.objekt_angabe(self.kennung, objekt_id)) if o is not None else (0.0, 0.0, 0.0, 0.0)

    def objekt_zuschneiden(self, objekt_id: int, seite: int, rect, zu: tuple) -> None:
        """Zuschneiden-Modus: die Kanten sind gezogen; das Objekt bekommt den neuen sichtbaren Ausschnitt und seine Lage (ein Schritt)."""
        with _bearbeiten.schritt(self.kennung, "Zuschneiden"):
            self.objekt_verschieben(objekt_id, seite, rect)
            BZ.zuschnitt_setzen(self, self.objekt_ziel(), zu=tuple(zu), b=float(rect.width), h=float(rect.height))
