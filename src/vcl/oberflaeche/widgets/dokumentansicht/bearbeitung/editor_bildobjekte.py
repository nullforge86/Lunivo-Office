"""Objekte und Bilder im Editor: Bild und freies Objekt einfügen, das gewählte Objekt lesen, ändern, verschieben, in der Ebene ordnen und löschen.

``BildObjekteTeil`` ist ein Teil von ``KernEditor`` (``kern_editor.py``). Die Zeichenfunktionen der freien Objekte stehen in ``vcl/oberflaeche/rendering/formen``."""
from __future__ import annotations

from writer.funktionen import bearbeiten as _bearbeiten
from writer.werte import Punkt
import vcl.oberflaeche.rendering.formen.bilddateien as BD
from vcl.oberflaeche.widgets.objektwerkzeuge.freiobjekte import daten_lesen, daten_still, einfuegen_aus_frei_objekt as einfuegen


class BildObjekteTeil:
    """Bilder und Objekte im Editor."""
    @staticmethod
    def _png(img) -> bytes:
        """Die Bytes des Bildes fürs Dokument: ein Rasterbild aus einer Datei (JPEG, GIF …) bleibt im Original, sonst PNG."""
        q = BD.quelle_zu(img)
        if q is not None and q.format in ("jpeg", "gif", "bmp", "tiff", "webp"):
            return q.daten
        from PySide6.QtCore import QBuffer, QIODevice
        puffer = QBuffer()
        puffer.open(QIODevice.WriteOnly)
        img.save(puffer, "PNG")
        return bytes(puffer.data())

    def objekt_frei_einfuegen(self, art: str, daten: dict, breite: float, hoehe: float, bild, alt: str = "") -> int | None:
        """Legt ein frei positioniertes Objekt am Absatz der Schreibmarke an (``bild`` als Darstellung; ``None``: der Kern zeichnet es aus seinen
        Daten) und wählt es aus; → Id des Objekts."""
        maxb = self.page.content_width_px
        if breite > maxb:
            hoehe, breite = hoehe * maxb / breite, maxb
        ergebnis: list = []
        png = None if bild is None else self._png(bild)

        def f() -> bool:
            """Freies Objekt einfügen und Kennung merken."""
            oid = _bearbeiten.aenderung_objekt_frei_einfuegen(self.kennung, art, breite, hoehe, png, dict(daten or {}), alt)
            if oid is not None:
                ergebnis.append(oid)
            return oid is not None
        ok = self.ansicht._befehl(f)
        if not ok or not ergebnis:
            return None
        self.ansicht.gewaehltes_objekt = ergebnis[0]
        self.ansicht.update()
        self.freiAuswahlGeaendert.emit()
        return ergebnis[0]

    def bild_einfuegen(self, pfad: str) -> bool:
        """Fügt ein Bild aus einer Datei wie ein Zeichen in den Text ein, auf die Inhaltsbreite begrenzt. Solange Kopf- oder Fußzeile bearbeitet wird,
        kommt das Bild frei platziert dorthin und steht auf jedem Blatt des Abschnitts."""
        from PySide6.QtGui import QImage
        if self._kopffuss is not None and self._kopffuss.aktiv:
            return self._kopffuss.bild_einfuegen(pfad)
        try:
            with open(pfad, "rb") as f:
                roh = f.read()
        except OSError:
            return False
        img = QImage()
        if not img.loadFromData(roh):
            return False
        b, h = float(img.width()), float(img.height())
        maxb = self.page.content_width_px
        if b > maxb:
            h, b = h * maxb / b, maxb
        return self.ansicht._befehl(lambda: _bearbeiten.aenderung_objekt_einfuegen(self.kennung, "bild", b, h, bilddaten=roh, alt_text=""))

    def objekt_gewaehlt(self):
        """Das gewählte frei positionierte Objekt (``FreiesObjekt``) oder ``None``."""
        return _bearbeiten.dok_objekt(self.kennung, self.ansicht.gewaehltes_objekt)

    def objekt_bild(self, objekt):
        """Das Darstellungsbild eines Objekts (Ressource) als ``QImage``; ``None`` ohne Bilddaten."""
        from PySide6.QtGui import QImage
        roh = _bearbeiten.dok_ressource(self.kennung, objekt.ressource)
        img = QImage()
        return img if roh and img.loadFromData(roh) else None

    def objekt_setzen(self, objekt_id: int, **felder) -> bool:
        """Ändert Felder eines frei positionierten Objekts (``daten``, ``breite``, ``hoehe``, ``bilddaten`` …) in einem Schritt."""
        return self.ansicht._befehl(lambda: _bearbeiten.aenderung_objekt_aendern(self.kennung, objekt_id, **felder))

    # ---- Freie Objekte: Rückrufe der Kerndaten (der Kern kennt die Zeichenfunktionen nicht) ------------------------------------------------------------
    def frei_daten_lesen(self, art: str) -> dict | None:
        """Die Daten des gewählten freien Objekts dieser Art (WordArt, Form, SmartArt …) oder ``None``."""
        return daten_lesen(self, art)

    def frei_daten_still(self, art: str, **kw) -> bool:
        """Daten des gewählten freien Objekts ändern, ohne das Bild neu zu zeichnen."""
        return daten_still(self, art, **kw)

    def frei_einfuegen(self, art: str, daten: dict):
        """Ein freies Objekt dieser Art mit diesen Daten einfügen und auswählen. → Id."""
        return einfuegen(self, art, daten)

    # ---- Lage, Ebene, Löschen -----------------------------------------------------------------------------------------------------------------
    def objekt_verschieben(self, objekt_id: int, seite: int, rect) -> None:
        """Setzt ein frei positioniertes Objekt an das Rechteck ``rect`` (Seitenkoordinaten der Seite ``seite``): Es hängt danach am Absatz, der dort
        steht, und ist auf dem Blatt festgelegt; Größe folgt dem Rechteck."""
        erg = self.ansicht.ergebnis()
        o = _bearbeiten.dok_objekt(self.kennung, objekt_id)
        anker = o.anker
        treffer = erg.treffer(seite, Punkt(rect.x + 1, rect.y + 1))
        if treffer is not None and erg.seite_von(treffer[0]) == seite:
            anker = treffer[0]
        self.objekt_setzen(objekt_id, anker=anker, bezug_h="seite", x=float(rect.x), ausr_h="", bezug_v="seite", y=float(rect.y), ausr_v="",
                           breite=float(rect.width), hoehe=float(rect.height))

    def objekt_ebene(self, wohin: str) -> bool:
        """Stapelreihenfolge des gewählten Objekts: ``vorn``, ``hinten``, ``vor``, ``zurueck``."""
        oid = self.ansicht.gewaehltes_objekt
        return oid is not None and self.ansicht._befehl(lambda: _bearbeiten.aenderung_objekt_ebene(self.kennung, oid, wohin))

    def objekte_gewaehlt(self) -> tuple[int, ...]:
        """Die gewählten freien Objekte in der Reihenfolge der Wahl (das zuerst gewählte vorn, das zuletzt gewählte hinten)."""
        a = self.ansicht
        return () if a.gewaehltes_objekt is None else (a.gewaehltes_objekt, *a.weitere_objekte)

    def objekte_anordnen(self, wie: str) -> bool:
        """Die gewählten freien Objekte ausrichten, verteilen oder angleichen; Bezug wie im Ausrichten-Menü gewählt (``ansicht.ausrichten_bezug``)."""
        ids = self.objekte_gewaehlt()
        return bool(ids) and self.ansicht._befehl(lambda: _bearbeiten.aenderung_objekte_anordnen(self.kennung, ids, wie, self.ansicht.ausrichten_bezug))

    def objekt_loeschen(self) -> bool:
        """Gewähltes Objekt löschen."""
        oid = self.ansicht.gewaehltes_objekt
        if oid is None:
            i = self.inline_gewaehlt()
            return i is not None and self.ansicht._befehl(lambda: _bearbeiten.aenderung_objekt_entfernen(self.kennung, i.id))
        ok = self.ansicht._befehl(lambda: _bearbeiten.aenderung_objekt_entfernen(self.kennung, oid))
        self.ansicht.gewaehltes_objekt = None
        self.freiAuswahlGeaendert.emit()
        return ok
