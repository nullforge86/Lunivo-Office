"""Absatzformat des Editors: Ausrichtung, Einzug, Zeilen- und Absatzabstand, Formatvorlage und Listen.

``AbsatzformatTeil`` ist ein Teil von ``KernEditor`` (``kern_editor.py``)."""
from __future__ import annotations

from PySide6.QtCore import Qt

from writer.anbindung import aus_text, als_text, vorgabe_aus_absatzoptionen
from writer.anbindung import richtung
from writer.funktionen import bearbeiten as _bearbeiten
from writer.formatierungswerkzeuge.formatvorlagen import formatvorlage_anwenden as _bearbeiten_formatvorlage_anwenden
from writer.werte import mm_zu_px as mm_to_px, px_zu_mm as px_to_mm
from vcl.oberflaeche.rendering.formen.flaechen import Linie
import vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.objekt_texteingabe as TE

LISTEN_ART = {"bullet": "disc", "number": "dezimal"}


class KernListe:
    """Die Liste des Absatzes an der Schreibmarke; ``stil`` ist die Aufzählungs- oder Zahlenart (Name im Dokumentenmodell)."""

    def __init__(self, definition, ebene: int):
        """Baut KernListe auf."""
        self.definition, self.ebene = definition, ebene

    @property
    def stil(self) -> str:
        """Art der Liste auf der Ebene des Absatzes: ``disc``, ``circle``, ``square``, ``dezimal``, ``klein``, ``gross`` …"""
        return self.definition.ebenen[min(self.ebene, len(self.definition.ebenen) - 1)].stil


class AbsatzformatTeil:
    """Absatzformatierung des Editors."""
    def absatzformat(self) -> dict:
        """Das wirksame Absatzformat des Absatzes an der Schreibmarke (Modellnamen, Wörterbuch); bei gewähltem Objekt mit Text gilt dessen Ausrichtung."""
        af = _bearbeiten.wirksames_absatzformat(self.kennung)
        ausr = TE.ausrichtung_lesen(self)
        return af if ausr is None else {**af, "ausrichtung": ausr}

    def aktuelle_formatvorlage(self) -> str:
        """Formatvorlage an der Schreibmarke."""
        return self._absatz_an_marke().format.get("vorlage") or "Standard"

    def liste_an_marke(self):
        """Liste an der Schreibmarke."""
        a = self._absatz_an_marke()
        d = _bearbeiten.dok_liste(self.kennung, a.liste_id)
        return KernListe(d, a.ebene) if d is not None and d.ebenen else None

    # ---- Absatzformat -------------------------------------------------------------------------------------------------------------------------
    def _af(self, aenderung: dict) -> None:
        """Absatzformat anwenden."""
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_absatzformat_anwenden(self.kennung, aenderung))

    def ausrichtung_setzen(self, al) -> None:
        """Ausrichtung setzen."""
        wert = al if isinstance(al, str) else ("block" if al & Qt.AlignJustify else "mitte" if al & Qt.AlignHCenter else "rechts" if al & Qt.AlignRight else "links")
        wert = {"left": "links", "center": "mitte", "right": "rechts", "justify": "block"}.get(wert, wert)
        if TE.format_anwenden(self, ausr=wert):                 # gewähltes Objekt mit Text: sein Text
            return
        kf = self._kf()
        if kf is not None:                                      # im Kopf-/Fußfeld: die Zeile ausrichten (Blocksatz gibt es dort nicht)
            kf.ausrichtung_setzen({"mitte": "center", "rechts": "right"}.get(wert, "left"))
            return
        self._af({"ausrichtung": wert})

    def einzug_aendern(self, delta_mm: float) -> None:
        """Linken Einzug ändern."""
        aktuell = float(self._absatz_formatwert("einzug_links"))
        self._af({"einzug_links": max(0.0, aktuell + mm_to_px(delta_mm)) or None})

    def _absatz_formatwert(self, name: str) -> float:
        """Formatwert des Absatzes."""
        return _bearbeiten.absatz_formatwert(self.kennung, name)

    def zeilenabstand_setzen(self, faktor: float) -> None:
        """Zeilenabstand setzen."""
        if TE.format_anwenden(self, zeilenabstand=float(faktor)):   # gewähltes Objekt mit Text: sein Text
            return
        self._af({"zeilenabstand_art": "vielfach", "zeilenabstand": faktor * 100.0})

    def zeilenhoehe_setzen(self, art: str, wert: float) -> None:
        """Zeilenabstand: ``faktor`` (Vielfaches), ``mindestens`` oder ``genau`` (Punkt)."""
        if art == "faktor":
            self.zeilenabstand_setzen(wert)
        else:
            self._af({"zeilenabstand_art": art, "zeilenabstand": wert / 0.75})

    def absatzabstand_setzen(self, davor_pt: float, danach_pt: float) -> None:
        """Abstand vor und nach dem Absatz setzen."""
        self._af({"abstand_vor": davor_pt / 0.75 or None, "abstand_nach": danach_pt / 0.75 or None})

    def seitenumbruch_davor_setzen(self, an: bool) -> None:
        """Seitenumbruch davor schalten."""
        self._af({"seitenumbruch_vor": True if an else None})

    def formatvorlage_anwenden(self, name: str) -> None:
        """Formatvorlage ``name`` auf die Auswahl anwenden – das Framework holt sie aus dem Katalog ins Dokument."""
        _bearbeiten_formatvorlage_anwenden(self.kennung, name)

    def liste_umschalten(self, art: str, stil=None) -> None:
        """Liste ein- oder ausschalten."""
        a = self._absatz_an_marke()
        gewuenscht = LISTEN_ART.get(art, "disc")
        liste = _bearbeiten.dok_liste(self.kennung, a.liste_id)
        if liste is not None and liste.ebenen and liste.ebenen[0].stil == gewuenscht:
            self.ansicht._befehl(lambda: _bearbeiten.aenderung_liste_entfernen(self.kennung))
            return

        self.ansicht._befehl(lambda: _bearbeiten.aenderung_liste_anlegen_anwenden(self.kennung, gewuenscht))

    def listenebene_aendern(self, schritte: int) -> None:
        """Listenebene ändern."""
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_listenebene_aendern(self.kennung, schritte))

    def liste_spec(self):
        """Beschreibung der Liste am Absatz der Schreibmarke (für die Listenfenster), ``None`` ohne Liste; bei gewähltem Objekt mit Text seine Liste."""
        if TE.objekttext_art(self) is not None:
            return TE.liste_lesen(self)
        return _bearbeiten.liste_spec(self.kennung)

    def liste_setzen(self, spec) -> None:
        """Wendet die Liste auf die Absätze der Auswahl an (``None``: Liste entfernen). Folgt sie unmittelbar auf eine gleiche Liste, zählt sie weiter."""
        if TE.format_anwenden(self, liste=spec or None):             # gewähltes Objekt mit Text: sein Text
            return
        if not spec:
            self.ansicht._befehl(lambda: _bearbeiten.aenderung_liste_entfernen(self.kennung))
            return
        self.ansicht._befehl(lambda: _bearbeiten.liste_setzen(self.kennung, spec))

    def liste_neu_beginnen(self, start: int = 1) -> None:
        """Nummerierung neu beginnen."""
        a = self._absatz_an_marke()
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_liste_neu_beginnen(self.kennung, a.id, start))

    # ---- Einzüge, Optionen, Tabulatoren, Richtung -----------------------------------------------------------------------------------
    def einzuege_setzen(self, links_mm: float, rechts_mm: float, erste_mm: float) -> None:
        """Alle Einzüge setzen."""
        self._af({"einzug_links": mm_to_px(links_mm) or None, "einzug_rechts": mm_to_px(rechts_mm) or None, "einzug_erste": mm_to_px(erste_mm) or None})

    def absatz_option(self, name: str):
        """Eine Absatzoption (``core/formatierung/absatz/absatzopt.py``) des Absatzes an der Schreibmarke."""
        roh = _bearbeiten.wirksames_absatzformat(self.kennung).get("optionen")
        return aus_text(roh if isinstance(roh, str) else "").get(name, vorgabe_aus_absatzoptionen().get(name))

    def absatz_option_setzen(self, name: str, wert) -> None:
        """Eine Absatzoption setzen."""
        roh = _bearbeiten.wirksames_absatzformat(self.kennung).get("optionen")
        w = aus_text(roh if isinstance(roh, str) else "")
        w[name] = wert
        self._af({"optionen": als_text(w) or None})

    def absatzoptionen_setzen(self, opt) -> None:
        """Alle Absatzoptionen setzen."""
        text = opt if isinstance(opt, str) else als_text(opt or {})
        self._af({"optionen": text or None})

    def tabstopps_setzen(self, stopps) -> None:
        """Tabstopps als Liste aus (Millimeter, Ausrichtung, Füllzeichen)."""
        liste = [[mm_to_px(m), art, ""] for m, art, _f in stopps]
        fuell = ";".join(f"{mm_to_px(m):.2f}:{f}" for m, _a, f in stopps if f)
        self._af({"tabstopps": liste or None, "tabfuell": fuell or None})

    def standard_tab_mm(self) -> float:
        """Standard-Tabulatorabstand in Millimetern."""
        return round(px_to_mm(_bearbeiten.tab_abstand(self.kennung)), 2)

    def standard_tab_mm_setzen(self, mm: float) -> None:
        """Standard-Tabulatorabstand setzen."""
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_eigenschaft_setzen(self.kennung, "tab_abstand", mm_to_px(mm)))

    def rtl_umschalten(self) -> None:
        """Schreibrichtung umschalten."""
        a = _bearbeiten.wirksames_absatzformat(self.kennung)
        self._af({"richtung": "ltr" if richtung(a) == "rtl" else "rtl", "ausrichtung": None if a.get("ausrichtung") in (None, "links", "rechts") else a["ausrichtung"]})

    # ---- Rahmen und Schattierung -----------------------------------------------------------------------------------------------------
    def absatzrahmen(self):
        """Absatzrahmen."""
        return Linie.aus_text(_bearbeiten.wirksames_absatzformat(self.kennung).get("rahmen"))

    def absatzrahmen_setzen(self, text) -> None:
        """Absatzrahmen setzen."""
        self._af({"rahmen": text or None})

    def absatzschatten(self) -> tuple:
        """Absatzschattierung."""
        a = _bearbeiten.wirksames_absatzformat(self.kennung)
        return a.get("hintergrund"), a.get("muster")

    def absatzschatten_setzen(self, fuell=None, muster=None, musterfarbe=None) -> None:
        """Absatzschattierung setzen."""
        if hasattr(fuell, "name") and callable(fuell.name):
            fuell = fuell.name()
        self._af({"hintergrund": fuell or None, "muster": (f"{muster}|{musterfarbe}" if musterfarbe else str(muster)) if muster else None})

    # ---- Gliederung -------------------------------------------------------------------------------------------------------------------
    def gliederung_ebene(self, delta: int) -> None:
        """Gliederungsansicht: Überschrift des Absatzes um ``delta`` Ebenen herauf- (−1) oder herabstufen (+1); Ebene 0 ist Fließtext."""
        neu = max(0, min(9, _bearbeiten.ueberschriftsebene_an_marke(self.kennung) + delta))
        self.formatvorlage_anwenden("Standard" if neu == 0 else f"Überschrift {neu}")
