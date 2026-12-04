"""Befehle der Funktion „Verweise“: Beschriftungen, Verzeichnisse, Textmarken, Querverweise, Index, Fuß-/Endnoten, Quellen und Zitate.

Arbeitet mit der Kennung des Dokuments, nie mit dem Editor der Oberfläche. Lesen, Ändern und Springen laufen über den Änderungsrahmen
(``framework.befehle.ausfuehrung.aenderung``); die Fachlogik liegt im Kern und bekommt einen ``Kontext`` der Sitzung."""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import fields

from core.bearbeitung.sitzung import Kontext
from core.verzeichnisse import abbildungsverzeichnis as beschriftung
from core.referenzen import querverweise as querverweis
from core.referenzen.literaturverzeichnis import quellen_kurzname, zitat_einfuegen
from core.referenzen import querverweise as stichwort
from core.referenzen import querverweise as textmarke
from core.verzeichnisse import inhaltsverzeichnis as verzeichnis
from core.referenzen.querverweise import Eintrag
from core.referenzen.literaturverzeichnis import eintrag as literatur_eintrag
from framework.schnittstellen.datentypen import Art, Ereignis
from framework.befehle.ausfuehrung import ausfuehren, bewegen, lesen
import framework.befehle.verweise.einstellungen as verweise_einstellungen
from framework.befehle.verweise.typen import Beschriftung, BeschriftungsStart, IndexEintrag, IndexStart, Quelle, QuerverweisZiel, Textmarke
from framework.schnittstellen.programm import Einstellungen
from framework.ereignisse import Melder

_OBJEKT = "\ufffc"                                             # Platzhalterzeichen eines Objekts im Rohtext


_ZIEL_FELDER = tuple(f.name for f in fields(QuerverweisZiel))
_QUELLE_FELDER = tuple(f.name for f in fields(Quelle))


def _ziel_von(z) -> QuerverweisZiel:
    """Das Ziel des Kerns als unveränderlicher Wert; was der Kern nicht nennt, bleibt ``None``."""
    return QuerverweisZiel(**{f: z[f] for f in _ZIEL_FELDER if f in z})


def _ziel_daten(ziel: QuerverweisZiel):
    """Das Ziel in der Form des Kerns: nur die Felder, die es hat."""
    return {f: w for f in _ZIEL_FELDER if (w := getattr(ziel, f)) is not None}


def _quelle_von(q) -> Quelle:
    return Quelle(**{f: str(q.get(f, "") or "") for f in _QUELLE_FELDER})


class VerweiseBefehle:
    def __init__(self, kennung: int, einstellungen: Einstellungen | None = None, melder: Melder | None = None):
        self._kennung = kennung
        self._einstellungen = einstellungen
        self._melder = melder

    def _melden(self, text: str, dauer_ms: int = 4000) -> None:
        if self._melder is not None:
            self._melder.melden(Ereignis(Art.MELDUNG, text, {"dauer_ms": dauer_ms}))

    def _lesen(self, arbeit):
        return lesen(self._kennung, lambda s: arbeit(Kontext(s)))

    def _aendern(self, arbeit):
        return ausfuehren(self._kennung, lambda s: arbeit(Kontext(s)))

    def _bewegen(self, arbeit):
        return bewegen(self._kennung, lambda s: arbeit(Kontext(s)))

    # ---- Beschriftung -------------------------------------------------------------------------------------------------------------
    def beschriftung_vorbereiten(self) -> BeschriftungsStart:
        tabelle, auswahl = self._lesen(lambda k: (k.tabelle_an_marke() is not None, k.auswahl_text())) or (False, "")
        objekt = tabelle or _OBJEKT in auswahl
        eigene = verweise_einstellungen.eigene_beschriftungen(self._einstellungen) if self._einstellungen is not None else []
        return BeschriftungsStart(eigene, bool(objekt), "Tabelle" if tabelle else "Abbildung")

    def naechste_nummer(self, label: str, zahl: str) -> str:
        return self._lesen(lambda k: beschriftung.naechste_nummer(k, label, zahl)) or ""

    def eigene_beschriftungen_speichern(self, eigene: Sequence[str]) -> None:
        if self._einstellungen is not None:
            verweise_einstellungen.eigene_beschriftungen_setzen(self._einstellungen, eigene)

    def beschriftung_einfuegen(self, label: str, oben: bool, nach: str | None, ohne: bool, zahl: str) -> None:
        self._aendern(lambda k: beschriftung.beschriftung_einfuegen(k, label, "", oben, nach=nach, ohne_bezeichnung=ohne, zahl=zahl))

    def beschriftungen_liste(self) -> tuple[Beschriftung, ...]:
        return tuple(Beschriftung(x["label"], x["text"], x["pos"], x["block"]) for x in self._lesen(beschriftung.beschriftungen_liste) or ())

    # ---- Verzeichnisse ------------------------------------------------------------------------------------------------------------
    def verzeichnis_einfuegen(self, art: str, opt: Mapping[str, str | int | bool] | None = None) -> int:
        """Fügt ein Verzeichnis ein (``abb``, ``index``, ``lit``, ``toc``); gibt die Zahl der Einträge zurück (0: es gab nichts aufzunehmen)."""
        return self._aendern(lambda k: verzeichnis.verzeichnis_einfuegen(k, art, dict(opt) if opt is not None else None)) or 0

    def verzeichnis_aktualisieren(self, art: str, fehlt_meldung: str) -> None:
        if not self._lesen(lambda k: verzeichnis.vorhanden(k.sitzung.dokument, art)):
            self._melden(fehlt_meldung)
            return
        self._aendern(lambda k: verzeichnis.verzeichnis_aktualisieren(k, art))

    def verzeichnis_alle_aktualisieren(self) -> int:
        """Alle Verzeichnisse des Dokuments neu schreiben; → Zahl der Zeilen."""
        return self._aendern(lambda k: verzeichnis.verzeichnis_aktualisieren(k)) or 0

    # ---- Textmarken ---------------------------------------------------------------------------------------------------------------
    def textmarken_liste(self, versteckte: bool = True) -> tuple[Textmarke, ...]:
        return tuple(Textmarke(x["name"], x["von"], x["bis"]) for x in self._lesen(lambda k: textmarke.lesezeichen_liste(k, versteckte=versteckte)) or ())

    def lesezeichen_namen(self, versteckte: bool = False) -> tuple[str, ...]:
        return tuple(m.name for m in self.textmarken_liste(versteckte))

    @staticmethod
    def lesezeichen_name_gueltig(name: str) -> bool:
        return textmarke.lesezeichen_name_gueltig(name)

    def lesezeichen_setzen(self, name: str) -> bool:
        return bool(self._aendern(lambda k: textmarke.lesezeichen_setzen(k, name)))

    def lesezeichen_loeschen(self, name: str) -> None:
        self._aendern(lambda k: textmarke.lesezeichen_loeschen(k, name))

    def lesezeichen_gehe(self, name: str) -> bool:
        return bool(self._bewegen(lambda k: textmarke.lesezeichen_gehe(k, name)))

    # ---- Querverweis --------------------------------------------------------------------------------------------------------------
    def querverweis_ziele(self) -> tuple[QuerverweisZiel, ...]:
        """Die möglichen Ziele: nummerierte Absätze, Überschriften, Beschriftungen, Textmarken, Fuß- und Endnoten."""
        return tuple(_ziel_von(z) for z in self._lesen(querverweis.querverweis_ziele) or ())

    @staticmethod
    def dokumentanfang() -> QuerverweisZiel:
        """Das Ziel „Anfang des Dokuments“ für einen internen Hyperlink."""
        return QuerverweisZiel("Anfang", "", block=0)

    def marke_sichern(self, ziel: QuerverweisZiel) -> str:
        """Name der Textmarke am Ziel (legt bei Bedarf eine verborgene an)."""
        return self._aendern(lambda k: querverweis.marke_sichern(k, _ziel_daten(ziel))) or ""

    def querverweis_einfuegen(self, ziel: QuerverweisZiel, wie: str, link: bool, oben_unten: bool) -> None:
        self._aendern(lambda k: querverweis.querverweis_einfuegen(k, _ziel_daten(ziel), wie, link=link, oben_unten=oben_unten))

    # ---- Index --------------------------------------------------------------------------------------------------------------------
    def index_vorbereiten(self) -> IndexStart:
        text = (self._lesen(lambda k: k.auswahl_text()) or "").strip()
        return IndexStart(text, self.lesezeichen_namen(), bool(text))

    def index_markieren(self, eintrag: IndexEintrag, alle: bool) -> int:
        e = Eintrag(**{f: getattr(eintrag, f) for f in ("haupt", "unter", "lesung", "lesung_unter", "siehe", "marke", "fett", "kursiv")})
        n = self._aendern(lambda k: stichwort.index_eintragen(k, e, alle)) or 0
        self._melden(f"{n} Indexeintrag markiert." if n == 1 else f"{n} Indexeinträge markiert." if n else "Bitte Text markieren oder in ein Wort klicken.")
        return n

    # ---- Gliederung und Noten -------------------------------------------------------------------------------------------------------
    def gliederungsebene(self) -> int:
        return int(self._lesen(lambda k: k.absatzformat().get("gliederungsebene") or 0) or 0)

    def note_springen(self, delta: int, art: str, titel: str) -> None:
        ziel = self._bewegen(lambda k: k.springe([n for n in k.noten_stellen() if art is None or n["art"] == art], delta))
        if ziel is None:
            self._melden(f"Im Dokument gibt es keine {titel}.", 3000)

    # ---- Quellen und Zitate -----------------------------------------------------------------------------------------------------------
    def _quellen_roh(self):
        """Die Quellen in der Form des Kerns (eigene Kopien), nur für die Befehle dieser Klasse."""
        return tuple(dict(q) for q in self._lesen(lambda k: k.quellen) or ())

    def _quelle_roh(self, tag: str):
        return next((q for q in self._quellen_roh() if q["tag"] == tag), None)

    def quellen(self) -> tuple[Quelle, ...]:
        """Die Literaturquellen des Dokuments."""
        return tuple(_quelle_von(q) for q in self._quellen_roh())

    def quelle_beschreibung(self, tag: str) -> str:
        """Der Eintrag der Quelle ``tag`` in der Zitierweise des Dokuments („“: die Quelle gibt es nicht)."""
        q = self._quelle_roh(tag)
        return literatur_eintrag(q, self.zitierweise()) if q is not None else ""

    def zitierweise(self) -> str:
        return self._lesen(lambda k: k.zitierweise) or "APA"

    def zitierweise_setzen(self, name: str) -> None:
        self._aendern(lambda k: k.sitzung.eigenschaft_setzen("zitierweise", name))

    def quelle_neu(self, *, typ: str, autor: str, titel: str, jahr: str, verlag: str, ort: str, url: str) -> None:
        q = {"autor": autor, "titel": titel, "jahr": jahr, "verlag": verlag, "ort": ort, "url": url, "typ": typ}
        q["tag"] = quellen_kurzname(self._quellen_roh(), q)
        self._aendern(lambda k: k.sitzung.quelle_setzen(q))

    def quelle_aendern(self, tag: str, *, typ: str, autor: str, titel: str, jahr: str, verlag: str, ort: str, url: str) -> None:
        q = self._quelle_roh(tag)
        if q is not None:
            werte = {"autor": autor, "titel": titel, "jahr": jahr, "verlag": verlag, "ort": ort, "url": url, "typ": typ}
            self._aendern(lambda k: k.sitzung.quelle_setzen({**q, **werte}))

    def quelle_entfernen(self, tag: str) -> None:
        self._aendern(lambda k: k.sitzung.quelle_loeschen(tag))

    def zitat_einfuegen(self, tag: str) -> None:
        q = self._quelle_roh(tag)
        if q is not None:
            self._aendern(lambda k: zitat_einfuegen(k, q))
