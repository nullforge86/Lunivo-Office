"""Seite und Abschnitte im Editor: aktuelle Seite und Seitenzahl, Seiteneinrichtung des Abschnitts lesen und ersetzen, Umbrüche, Zeilennummern.

``SeiteTeil`` ist ein Teil von ``KernEditor`` (``kern_editor.py``)."""
from __future__ import annotations

from writer.funktionen import bearbeiten as _bearbeiten
from writer.werte import mm_zu_px as mm_to_px


class SeiteTeil:
    # ---- Zustand --------------------------------------------------------------------------------------------------------------------------
    """Seitenfunktionen des Editors."""
    def aktuelle_seite(self) -> int:
        """Seite der Schreibmarke."""
        erg = self.ansicht.ergebnis()
        s = erg.seite_von(_bearbeiten.auswahl(self.kennung).kopf.absatz_id)
        return (s if s is not None else 0) + 1

    @property
    def seitenanzahl(self) -> int:
        """Anzahl der Seiten."""
        return self.ansicht.seitenzahl()

    def _seite_melden(self) -> None:
        """Seitenstand melden."""
        self.pageInfoChanged.emit(self.aktuelle_seite(), self.seitenanzahl)

    def _recount(self) -> None:
        """Seitenstand neu melden."""
        self._seite_melden()

    # ---- Seiteneinrichtung ------------------------------------------------------------------------------------------------------------------------
    def abschnitt_nr(self) -> int:
        """Abschnitt der Schreibmarke."""
        return _bearbeiten.dok_abschnitt_index(self.kennung, _bearbeiten.auswahl(self.kennung).kopf.absatz_id)

    def abschnitt_seite(self, nr: int | None = None):
        """Die Seiteneinrichtung des Abschnitts ``nr`` (ohne Angabe: an der Schreibmarke) als Kopie zum Ändern."""
        n = self.abschnitt_nr() if nr is None else nr
        return _bearbeiten.seite_des_abschnitts(self.kennung, n)

    @property
    def page(self):
        """Die Seiteneinrichtung des Abschnitts an der Schreibmarke zum Lesen (zum Ändern: ``abschnitt_seite``); je Stand des Dokuments einmal geholt."""
        schluessel = (getattr(self, "revision", 0), self.abschnitt_nr())
        gemerkt = getattr(self, "_seite_gemerkt", None)
        if gemerkt is None or gemerkt[0] != schluessel:
            gemerkt = self._seite_gemerkt = (schluessel, _bearbeiten.seite_des_abschnitts(self.kennung, schluessel[1]))
        return gemerkt[1]

    def _seite_ersetzen(self, index: int, seite) -> bool:
        """Die Seiteneinrichtung des Abschnitts ersetzen: ihre Felder gehen als Wörterbuch an das Framework."""
        return self.ansicht._befehl(lambda: _bearbeiten.aenderung_seite_ersetzen(self.kennung, index, seite.als_felder()))

    def seiteneinrichtung_geaendert(self, seite) -> None:
        """Seite des aktuellen Abschnitts ersetzen."""
        index = self.abschnitt_nr()
        self._seite_ersetzen(index, seite)
        self.pageApplied.emit()

    def seite_anwenden(self, seite) -> None:
        """Seiteneinstellung anwenden."""
        self._seite_ersetzen(0, seite)
        self.pageApplied.emit()

    def zeilennummern_setzen(self, an: bool, neu: str = "") -> None:
        """Zeilennummern einstellen."""
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_seite_setzen(self.kennung, self.abschnitt_nr(), zeilennummern=bool(an), zeilennummern_neu=neu))

    def zeilennummern_einstellen(self, **angaben) -> None:
        """Angaben der Zeilennummern des Abschnitts in einem Schritt setzen: ``an`` schaltet sie ein oder aus, die übrigen Schlüssel sind die Felder
        ``zeilennummern_…`` ohne Vorsatz (``neu``, ``start``, ``intervall``, ``abstand_mm``, ``leere_verstecken``)."""
        felder = {"zeilennummern" if k == "an" else f"zeilennummern_{k}": v for k, v in angaben.items()}
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_seite_setzen(self.kennung, self.abschnitt_nr(), **felder))

    def genko_setzen(self, genko: dict | None, breite_mm: float, hoehe_mm: float) -> None:
        """Genko-Raster (``None``: aus), Papiermaße und Ausrichtung des Abschnitts in einem Schritt setzen (Seitenlayout ▸ Genko-Einstellung)."""
        wert = dict(genko) if genko else None
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_seite_setzen(self.kennung, self.abschnitt_nr(), genko=wert, width_mm=breite_mm, height_mm=hoehe_mm))

    def textrichtung_setzen(self, richtung: str, ziel: str = "abschnitt") -> None:
        """Textrichtung des Fließtexts setzen (Seitenlayout ▸ Textrichtung): im Abschnitt der Schreibmarke, im ganzen Dokument oder ab hier."""
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_textrichtung_setzen(self.kennung, richtung, ziel))

    # ---- Umbrüche -----------------------------------------------------------------------------------------------------------------------------
    def seitenumbruch_einfuegen(self) -> None:
        """Seitenumbruch einfügen."""
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_umbruch_einfuegen(self.kennung, "seite"))

    def spaltenumbruch_einfuegen(self) -> None:
        """Spaltenumbruch einfügen."""
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_umbruch_einfuegen(self.kennung, "spalte"))

    # ---- Seitenzahlen von Stellen ------------------------------------------------------------------------------------------------------------
    def seiten_von(self, offsets: list) -> list:
        """Die angezeigten Seitenzahlen der Stellen im Rohtext (``"?"``, wenn eine Stelle nirgends steht)."""
        erg = self.ansicht.ergebnis()
        aus = []
        for o in offsets:
            seite = erg.seite_von(_bearbeiten.stelle_von(self.kennung, o).absatz_id)
            aus.append(str(erg.seiten[seite].nummer or seite + 1) if seite is not None else "?")
        return aus

    # ---- Lage der Blätter (für Kopf- und Fußzeilenfelder über dem Blatt) -------------------------------------------------------------
    def _blatt(self, i: int) -> dict:
        """Lage des Blattes ``i`` in der Ansicht: ``x`` links, ``H`` Höhe, ``ml`` linker Rand und ``cw`` Textbreite (Bildpunkte der Ansicht)."""
        erg = self.ansicht.ergebnis()
        i = max(0, min(i, len(erg.seiten) - 1))
        r, e, z = self.ansicht.blatt(i), erg.seiten[i].einrichtung, self.ansicht.zoom
        return {"x": r.left(), "H": r.height(), "ml": mm_to_px(e.margin_left_mm) * z if e is not None else 0.0,
                "cw": e.content_width_px * z if e is not None else r.width()}

    def blatt_oben(self, i: int) -> float:
        """Oberkante eines Blatts."""
        return self.ansicht.blatt(max(0, min(i, len(self.ansicht.ergebnis().seiten) - 1))).top()

    def _blatt_bei_y(self, y: float) -> int:
        """Blatt an der Höhe."""
        from PySide6.QtCore import QPointF
        return self.ansicht._naechstes_blatt(QPointF(0.0, y))

    def marken_rechteck(self):
        """Rechteck der Schreibmarke."""
        r = self.ansicht.cursor_flaeche()
        return r.toRect() if r is not None else self.ansicht.rect()
