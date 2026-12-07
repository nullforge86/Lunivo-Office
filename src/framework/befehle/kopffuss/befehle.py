"""Befehle der Funktion „Kopf- und Fußzeile“: annehmen, prüfen, den Kern aufrufen, Ergebnis oder Ereignis melden.

Die Oberfläche ruft diese Klasse auf und abonniert die Ereignisse beim ``Melder``. Der Editor kommt über den ``SeitenPort`` herein (die Oberfläche
setzt ihn um). Nach außen gehen nur Grundtypen und die Datentypen aus ``typen.py``; die Seiteneinrichtung des Kerns bleibt im Framework."""
from __future__ import annotations

from framework.schnittstellen.anzeigeports import SeitenPort
from framework.schnittstellen.datentypen import Art, Ereignis
from framework.ereignisse import Melder
import framework.befehle.kopffuss.menues as menues
from core.layout.drucklayout.ausgabe import KOPFLINIE_VORGABE
from framework.befehle.kopffuss.tabstopp import marke as tabstopp_marke
from framework.befehle.kopffuss.typen import KopfFussOptionen, MenueEintrag
from framework.befehle.kopffuss.zeilen import zeilen_leeren_dokument
from core.dokument import kopf_fusszeilen as kern_optionen

KOPFZEILEN = ("header", "first_header", "even_header")                       # die Zeilen, für die „Kopfzeilen ▾“ gilt
KEIN_VORGAENGER = "Der erste Abschnitt hat keinen Vorgänger."
KEINE_VORIGE = "Es gibt keine vorige Kopfzeile."
KEINE_NAECHSTE = "Es gibt keine nächste Kopfzeile."


class KopfFussBefehle:
    """Befehle für Kopf- und Fußzeilen: Bearbeiten, Optionen, Linien, Abstände und Verknüpfung."""
    def __init__(self, editor: SeitenPort, melder: Melder):
        """Befehle über dem Seiten-Port des Editors und dem Melder anlegen."""
        self._editor = editor
        self._melder = melder

    # ---- Bearbeiter (Bearbeiten direkt auf der Seite) ------------------------------------------------------------------------------
    def _bearbeiter(self):
        """Aktiver Kopf-/Fußzeilen-Bearbeiter; ``None``, wenn nicht in Bearbeitung."""
        b = self._editor.kopffuss()
        return b if b is not None and b.aktiv else None

    def bearbeitung_aktiv(self) -> bool:
        """Wahr, wenn gerade eine Kopf- oder Fußzeile bearbeitet wird."""
        return self._bearbeiter() is not None

    def _melden(self, text: str) -> None:
        """Meldung für die Oberfläche senden."""
        self._melder.melden(Ereignis(Art.MELDUNG, text, {"dauer_ms": 4000}))

    def _oeffnen(self, was: str, **daten) -> None:
        """Öffnen-Ereignis für die Oberfläche senden."""
        self._melder.melden(Ereignis(Art.OEFFNEN, was, daten))

    # ---- Menüs als Daten -----------------------------------------------------------------------------------------------------------
    def menue_zone(self, zone: str) -> tuple[MenueEintrag, ...]:
        """Menüeinträge für Kopf- oder Fußzeile."""
        return menues.zone(zone)

    def ausfuehren(self, aktion: str) -> None:
        """Führt eine Aktion aus einem Menüeintrag aus (``bearbeiten:kopf``, ``leeren:header``, ``leeren_dokument:footer,first_footer`` …)."""
        name, *teile = aktion.split(":")
        if name == "bearbeiten":
            self.bearbeiten_starten(teile[0])
        elif name == "ausrichten":
            self.ausrichten(teile[0], teile[1])
        elif name == "leeren":
            self.leeren(tuple(teile[0].split(",")))
        elif name == "leeren_dokument":
            self.leeren_dokument(tuple(teile[0].split(",")))
        elif name == "wechseln":
            self.wechseln()
        elif name == "bild_aus_datei":
            self._oeffnen("bild")
        elif name == "seite_einrichten":
            self._oeffnen("seite_einrichten")
        elif name == "schliessen":
            self.schliessen()

    # ---- Befehle -------------------------------------------------------------------------------------------------------------------
    def bearbeiten_starten(self, zone: str) -> None:
        """Bearbeitung der Kopf- oder Fußzeile starten."""
        self._oeffnen("bearbeiten", zone=zone)

    def ausrichten(self, zone: str, ausrichtung: str) -> None:
        """Text der Zone links, mittig oder rechts ausrichten."""
        b = self._bearbeiter()
        if b is None:
            self.bearbeiten_starten(zone)
            b = self._bearbeiter()
        if b is not None:
            if b.zone != zone:
                b.starte(zone, b.blatt)
            b.ausrichtung_setzen(ausrichtung)

    def leeren(self, felder: tuple[str, ...]) -> None:
        """Genannte Felder leeren."""
        b = self._bearbeiter()
        if b is not None:
            b.speichern()
        seite = self._editor.abschnitt_seite()
        kern_optionen.leeren(seite, felder)
        self._editor.seiteneinrichtung_geaendert(seite)
        if b is not None:
            b._laden()

    def leeren_dokument(self, felder: tuple[str, ...]) -> None:
        """Die genannten Zeilen in allen Abschnitten des Dokuments leeren."""
        b = self._bearbeiter()
        if b is not None:
            b.speichern()
        zeilen_leeren_dokument(self._editor.kennung, felder)
        self._editor.seiteneinrichtung_geaendert(self._editor.abschnitt_seite())
        if b is not None:
            b._laden()

    def schliessen(self) -> None:
        """Kopf- und Fußzeilenbearbeitung beenden."""
        b = self._bearbeiter()
        if b is not None:
            b.beende()

    def wechseln(self) -> None:
        """Zwischen Kopf- und Fußzeile wechseln."""
        b = self._bearbeiter()
        if b is not None:
            b.wechseln()

    def springen(self, richtung: int) -> None:
        """Zum vorigen oder nächsten Abschnitt springen; ohne Ziel kommt eine Meldung."""
        b = self._bearbeiter()
        if b is not None and not b.abschnitt_springen(richtung):
            self._melden(KEINE_VORIGE if richtung < 0 else KEINE_NAECHSTE)

    def tabstopp_einfuegen(self, ausrichtung: str, bezug: str, fuellung: str) -> None:
        """Einen Ausrichtungstabstopp an die Schreibmarke der bearbeiteten Zeile setzen."""
        b = self._bearbeiter()
        if b is not None:
            b.tabstopp_einfuegen(tabstopp_marke(ausrichtung, bezug, fuellung))

    # ---- Optionen: erste Seite anders, gerade/ungerade, Abstand ---------------------------------------------------------------
    def optionen(self) -> KopfFussOptionen:
        """Optionen des Abschnitts (erste Seite anders, gerade/ungerade, Linien)."""
        seite = self._editor.abschnitt_seite()
        return KopfFussOptionen(bool(seite.diff_first), bool(seite.diff_even), kern_optionen.abstand_mm(seite, "kopf"),
                                kern_optionen.abstand_mm(seite, "fuss"), self.verknuepft("kopf"), self.verknuepft("fuss"),
                                self.verknuepfung_moeglich(), bool(seite.header.linie), bool(seite.even_header.linie),
                                bool(seite.first_header.linie), kern_optionen.zeilen_seitenzahl(seite, "kopf"),
                                kern_optionen.zeilen_seitenzahl(seite, "fuss"))

    def erste_seite_anders(self) -> bool:
        """Wahr, wenn die erste Seite eine eigene Kopf- und Fußzeile hat."""
        return bool(self._editor.abschnitt_seite().diff_first)

    def gerade_ungerade(self) -> bool:
        """Wahr, wenn gerade und ungerade Seiten verschiedene Kopf- und Fußzeilen haben."""
        return bool(self._editor.abschnitt_seite().diff_even)

    def erste_seite_anders_umschalten(self) -> None:
        """Andere erste Seite ein- oder ausschalten."""
        seite = self._editor.abschnitt_seite()
        kern_optionen.erste_seite_anders_umschalten(seite)
        self._editor.seiteneinrichtung_geaendert(seite)

    def gerade_ungerade_umschalten(self) -> None:
        """Verschiedene gerade und ungerade Seiten ein- oder ausschalten."""
        seite = self._editor.abschnitt_seite()
        kern_optionen.gerade_ungerade_umschalten(seite)
        self._editor.seiteneinrichtung_geaendert(seite)
        b = self._bearbeiter()
        if b is not None:
            b._laden()

    def optionen_uebernehmen(self, neu: KopfFussOptionen) -> None:
        """Alle Werte des Optionenfensters übernehmen; nur was sich ändert, wird geschrieben."""
        alt = self.optionen()
        if neu == alt:
            return
        self.optionen_setzen(neu.erste_seite_anders, neu.gerade_ungerade)

        def aendern(seite) -> None:
            """Optionen in die Seiteneinstellungen übertragen."""
            for gilt, feld, an in ((True, "header", neu.linie_ungerade), (neu.gerade_ungerade, "even_header", neu.linie_gerade),
                                   (neu.erste_seite_anders, "first_header", neu.linie_erste)):
                zeile = getattr(seite, feld)
                if gilt and an != bool(zeile.linie):
                    zeile.linie = KOPFLINIE_VORGABE if an else ""
            for ort, vorher, nachher in (("kopf", alt.kopf_verknuepft, neu.kopf_verknuepft), ("fuss", alt.fuss_verknuepft, neu.fuss_verknuepft)):
                if self.verknuepfung_moeglich() and vorher != nachher:
                    kern_optionen.verknuepfung_setzen(seite, ort, nachher)
            for ort, vorher, nachher in (("kopf", alt.kopf_seitenzahl, neu.kopf_seitenzahl), ("fuss", alt.fuss_seitenzahl, neu.fuss_seitenzahl)):
                if vorher != nachher:
                    kern_optionen.zeilen_seitenzahl_setzen(seite, ort, nachher)
        self._seite_aendern(aendern)

    def _seite_aendern(self, aendern) -> None:
        """Den Text eines aktiven Bearbeiters sichern, die Einrichtung ändern, zurückgeben und den Bearbeiter neu laden."""
        b = self._bearbeiter()
        if b is not None:
            b.speichern()
        seite = self._editor.abschnitt_seite()
        aendern(seite)
        self._editor.seiteneinrichtung_geaendert(seite)
        if b is not None:
            b._laden()

    # ---- Linie unter der Kopfzeile --------------------------------------------------------------------------------------------------
    def kopflinie(self) -> tuple[str, str]:
        """(Art, Farbe) der Linie der gewöhnlichen Kopfzeile; leer = keine bzw. automatisch."""
        zeile = self._editor.abschnitt_seite().header
        return zeile.linie, zeile.linie_farbe

    def kopflinie_setzen(self, art: str) -> None:
        """Linienart für alle Kopfzeilen des Abschnitts; ``""``: keine Linie."""
        def aendern(seite) -> None:
            """Linienart in alle Kopfzeilen setzen."""
            for feld in KOPFZEILEN:
                getattr(seite, feld).linie = art
        self._seite_aendern(aendern)

    def kopflinie_farbe_setzen(self, farbe: str) -> None:
        """Farbe der Linie (``""``: automatisch); ohne Linie entsteht dabei die einfache."""
        def aendern(seite) -> None:
            """Linienfarbe in alle Kopfzeilen setzen."""
            for feld in KOPFZEILEN:
                zeile = getattr(seite, feld)
                zeile.linie_farbe = farbe
                if farbe and not zeile.linie:
                    zeile.linie = KOPFLINIE_VORGABE
        self._seite_aendern(aendern)

    def optionen_setzen(self, erste_seite_anders: bool, gerade_ungerade: bool) -> None:
        """Übernimmt die Werte des Optionenfensters: nur was sich ändert, wird umgeschaltet; danach lädt ein aktiver Bearbeiter neu."""
        if erste_seite_anders != self.erste_seite_anders():
            self.erste_seite_anders_umschalten()
        if gerade_ungerade != self.gerade_ungerade():
            self.gerade_ungerade_umschalten()
        b = self._bearbeiter()
        if b is not None:
            b._laden()

    def abstand_setzen(self, zone: str, mm: float) -> None:
        """Abstand der Kopf- oder Fußzeile zum Rand in mm setzen."""
        seite = self._editor.abschnitt_seite()
        kern_optionen.abstand_setzen(seite, zone, mm)
        self._editor.seiteneinrichtung_geaendert(seite)

    # ---- Verknüpfung mit dem vorherigen Abschnitt ---------------------------------------------------------------------------------
    def verknuepfung_moeglich(self) -> bool:
        """Grau im ersten Abschnitt: dort gibt es keinen Vorgänger."""
        return self._editor.abschnitt_nr() > 0

    def verknuepft(self, was: str) -> bool:
        """Wahr, wenn der Teil mit dem vorigen Abschnitt verknüpft ist."""
        return self.verknuepfung_moeglich() and kern_optionen.verknuepft(self._editor.abschnitt_seite(), was)

    def verknuepfung_umschalten(self, was: str) -> bool:
        """Schaltet die Verknüpfung von ``kopf`` oder ``fuss`` um; ohne Vorgänger gibt es eine Meldung (Rückgabe ``False``)."""
        if not self.verknuepfung_moeglich():
            self._melden(KEIN_VORGAENGER)
            return False
        seite = self._editor.abschnitt_seite()
        kern_optionen.verknuepfung_setzen(seite, was, not kern_optionen.verknuepft(seite, was))
        self._editor.seiteneinrichtung_geaendert(seite)
        return True

    def bearbeiter_verknuepfen(self) -> None:
        """Schalter „Mit vorheriger verknüpfen“ im Reiter: wirkt auf die Zone des aktiven Bearbeiters."""
        b = self._bearbeiter()
        if b is None:
            return
        self.verknuepfung_umschalten("kopf" if b.zone == "kopf" else "fuss")
        b._laden()

    def bearbeiter_verknuepft(self) -> bool:
        """Wahr, wenn die gerade bearbeitete Zeile mit dem vorigen Abschnitt verknüpft ist."""
        b = self._bearbeiter()
        return bool(b is not None and self.verknuepft("kopf" if b.zone == "kopf" else "fuss"))
