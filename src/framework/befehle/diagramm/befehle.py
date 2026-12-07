"""Befehle der Funktion „Diagramm“ (Kontext-Reiter „Diagrammtools“): annehmen, prüfen, den Kern rechnen lassen, Ergebnis oder Ereignis melden.

Die Oberfläche ruft diese Klasse auf und abonniert die Ereignisse beim ``Melder``. Das gewählte Diagramm kommt über den ``DiagrammPort`` herein
(die Oberfläche setzt ihn um). Nach außen gehen nur Grundtypen, ``Menueeintrag`` und die Datentypen aus ``typen.py``."""
from __future__ import annotations

from collections.abc import Mapping

from framework.anbindung import element_waehlen as _elemente_element_waehlen, standard_elemente, elemente_aufgeloest, element_schalter, element_menue
from framework.anbindung import art, namen
import framework.befehle.diagramm.datentabelle as datentabelle
import framework.befehle.diagramm.menues as menues
from framework.befehle.diagramm.typen import Typgruppe
from framework.ereignisse import Melder
from framework.schnittstellen.anzeigeports import DiagrammPort
from framework.schnittstellen.datentypen import Art, Ereignis, Menueeintrag

KEIN_DIAGRAMM = "Bitte zuerst ein Diagramm auswählen."
DATEN_UEBERNOMMEN = "Die Diagrammdaten aus der Tabelle sind übernommen."
# Das Beispieldiagramm der Sinnbilder: Titel und Legende unten, sonst die Vorgaben
SINNBILD_GRUND = {"art": "saeule_gruppiert", "titel_an": True, "legende": True, "legende_pos": "unten", "labels": False}


class DiagrammBefehle:
    """Befehle zum Bearbeiten eines Diagramms."""
    def __init__(self, anzeige: DiagrammPort, melder: Melder):
        """Befehle über dem Diagramm-Port anlegen."""
        self._anzeige = anzeige
        self._melder = melder

    def _melden(self, text: str) -> None:
        """Meldung für die Oberfläche senden."""
        self._melder.melden(Ereignis(Art.MELDUNG, text, {"dauer_ms": 4000}))

    def _oeffnen(self, was: str, **daten) -> None:
        """Öffnen-Ereignis für die Oberfläche senden."""
        self._melder.melden(Ereignis(Art.OEFFNEN, was, daten))

    def _aendern(self, aenderung: Mapping) -> bool:
        """Diagrammdaten ändern; wahr, wenn etwas geändert wurde."""
        if not aenderung:
            return False
        if not self._anzeige.diagramm_aendern(aenderung):
            self._melden(KEIN_DIAGRAMM)
            return False
        return True

    # ---- Abfragen ------------------------------------------------------------------------------------------------------------------
    def diagramm_gewaehlt(self) -> bool:
        """Wahr, wenn ein Diagramm gewählt ist."""
        return self._anzeige.diagramm_daten() is not None

    def untertyp(self) -> str:
        """Der Untertyp des gewählten Diagramms (leer ohne Diagramm)."""
        d = self._anzeige.diagramm_daten()
        return art(d) if d is not None else ""

    # ---- Menüs und Galerien als Daten ----------------------------------------------------------------------------------------------
    def menue_elemente(self) -> tuple[Menueeintrag, ...]:
        """Das Menü „Diagrammelement hinzufügen“ mit den Haken des gewählten Diagramms."""
        return menues.elemente(self._anzeige.diagramm_daten() or {})

    def typgruppen(self, symbol: str) -> tuple[Typgruppe, ...]:
        """Die Galerie des Typ-Knopfes ``symbol``; die Kachel des geltenden Untertyps ist gewählt."""
        return menues.typgruppen(symbol, self.untertyp())

    def sinnbild_daten(self, symbol: str) -> Mapping:
        """Die Angaben eines Beispieldiagramms für das Sinnbild eines Menüeintrags: ``<Element>`` (das Element eingeschaltet) oder
        ``<Element>:<Wahl>``. Enthält ``titel_an``, ``legende``, ``legende_pos``, ``labels``, ``elemente`` und ``varianten`` (einzeln aufgelöst)."""
        element, _trenner, wahl = symbol.partition(":")
        if not wahl:                                                    # das Element selbst: eingeschaltet in seiner ersten Variante
            if element in element_schalter():
                wahl = "an"
            else:
                wahl = next((s for e, _n, w in element_menue() if e == element for s, _t in w if s != "aus"), "aus")
        daten = {**SINNBILD_GRUND, **_elemente_element_waehlen(SINNBILD_GRUND, element, wahl)}
        el = {**standard_elemente(), **(daten.get("elemente") or {})}
        return {**daten, "elemente": el, "varianten": elemente_aufgeloest(el, False)}

    # ---- Befehle -------------------------------------------------------------------------------------------------------------------
    def ausfuehren(self, aktion: str) -> None:
        """Führt die Aktion eines Menüeintrags oder einer Kachel aus (``element:legende:rechts``, ``typ:linie``, ``optionen:gitter``)."""
        name, *teile = aktion.split(":")
        if name == "element":
            self.element_waehlen(teile[0], teile[1])
        elif name == "typ":
            self.typ_setzen(teile[0])
        elif name == "optionen":
            self.optionen_oeffnen(teile[0])

    def element_waehlen(self, element: str, wahl: str) -> bool:
        """Eine Variante eines Diagrammelements wählen oder einen seiner Einzelschalter umschalten."""
        d = self._anzeige.diagramm_daten()
        if d is None:
            self._melden(KEIN_DIAGRAMM)
            return False
        return self._aendern(_elemente_element_waehlen(d, element, wahl))

    def typ_setzen(self, untertyp: str) -> bool:
        """Die Diagrammart direkt setzen; eine eigene Kombination der Reihen gilt nur beim Untertyp ``kombi_eigen`` weiter."""
        if untertyp not in namen():
            return False
        return self._aendern({"untertyp": untertyp, **({} if untertyp == "kombi_eigen" else {"kombi": None})})

    # ---- Daten im Tabellenprogramm -------------------------------------------------------------------------------------------------
    def daten_extern_bearbeiten(self) -> None:
        """Rubriken und Datenreihen des gewählten Diagramms als Tabelle ablegen; die Oberfläche soll sie im Tabellenprogramm des Rechners
        öffnen (Ereignis ``tabelle`` mit dem Pfad) und jedes Speichern mit ``daten_tabelle_uebernehmen`` zurückmelden."""
        d = self._anzeige.diagramm_daten()
        if d is None:
            self._melden(KEIN_DIAGRAMM)
            return
        pfad = datentabelle.arbeitsdatei()
        try:
            datentabelle.schreiben(pfad, d)
        except datentabelle.TabellenFehler as fehler:
            datentabelle.aufraeumen(pfad)
            self._melden(str(fehler))
            return
        self._oeffnen("tabelle", pfad=pfad)

    def daten_tabelle_uebernehmen(self, pfad: str) -> bool:
        """Die im Tabellenprogramm gespeicherte Tabelle ``pfad`` als Rubriken und Datenreihen ins gewählte Diagramm übernehmen."""
        d = self._anzeige.diagramm_daten()
        if d is None:
            self._melden(KEIN_DIAGRAMM)
            return False
        try:
            neu = datentabelle.lesen(pfad)
        except datentabelle.TabellenFehler as fehler:
            self._melden(str(fehler))
            return False
        reihen = {name: list(werte) for name, werte in neu["reihen"].items()}
        kombi = [list(x) for x in (d.get("kombi") or [])][:len(reihen)]         # eine eigene Kombination gilt für die verbliebenen Reihen weiter
        if not self._aendern({"kategorien": list(neu["kategorien"]), "reihen": reihen, "kombi": kombi or None}):
            return False
        self._melden(DATEN_UEBERNOMMEN)
        return True

    def optionen_oeffnen(self, element: str) -> None:
        """„Weitere Optionen …“: die Oberfläche soll die Seitenleiste „Formatierung“ für den Diagrammteil des Elements öffnen."""
        if self._anzeige.diagramm_daten() is None:
            self._melden(KEIN_DIAGRAMM)
            return
        self._oeffnen("format", teil=menues.ELEMENT_TEIL.get(element, menues.TEIL_VORGABE), ersatz=menues.TEIL_VORGABE)
