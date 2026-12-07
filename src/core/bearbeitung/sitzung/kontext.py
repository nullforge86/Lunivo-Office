"""Kontext einer Kern-Funktion: was sie über das Dokument an der Schreibmarke braucht – berechnet aus der Bearbeitungssitzung, ohne Oberfläche.

Ersetzt den früheren Zugriff des Kerns auf den Editor der Oberfläche (``ed``). Stellen im Text sind Zeichenstellen des Rohtextes (Absätze durch je
ein Zeichen getrennt). Seitenzahlen kommen aus dem Druck-Layout des Kerns."""
from __future__ import annotations

from core.bearbeitung.protokoll import BearbeitungsFehler
from core.dokument import teile, Auswahl
from core.dokument.modell import offset_zu_position, position_zu_offset
from core.layout.drucklayout.satzlauf import LayoutEngine
from core.layout.drucklayout.grundlagen import absatzformat


class Kontext:
    """Lese- und Auswahlzugriff auf die Bearbeitungssitzung in Textpositionen (Zeichenversätze) für Funktionen wie Suche, Korrektur und Verzeichnisse."""
    def __init__(self, sitzung, layout_optionen: dict | None = None) -> None:
        """Kontext über der Sitzung mit den Layout-Optionen der Ansicht anlegen."""
        self.sitzung = sitzung
        self._optionen = dict(layout_optionen or {})       # Layout-Optionen der Ansicht: Seitenzahlen wie auf dem Bildschirm
        self._layout = None
        self.bewegt = False                  # die Auswahl wurde gesetzt (Sprung): das Framework meldet es der Oberfläche

    # ---- Ändern und Auswählen -------------------------------------------------------------------------------------------------------
    def aendern(self, arbeit) -> bool:
        """Führt ``arbeit(sitzung)`` aus; ``False``, wenn der Kern die Änderung ablehnt."""
        try:
            arbeit(self.sitzung)
        except BearbeitungsFehler:
            return False
        return True

    def auswaehlen(self, von: int, bis: int) -> None:
        """Bereich von ``von`` bis ``bis`` (Zeichenversätze) markieren."""
        d = self.sitzung.dokument
        self.sitzung.setze_auswahl(offset_zu_position(d, von), offset_zu_position(d, bis))
        self.bewegt = True

    def springe(self, bereiche: list, delta: int):
        """Wählt den nächsten (``delta`` 1) oder vorigen (-1) Bereich hinter bzw. vor der Schreibmarke (mit Umlauf); ``None``, wenn es keinen gibt."""
        if not bereiche:
            return None
        anfang, ende = self.auswahl_stellen()
        pos = ende if delta > 0 else anfang
        if delta > 0:
            ziel = next((b for b in bereiche if b["von"] >= pos), bereiche[0])
        else:
            ziel = next((b for b in reversed(bereiche) if b["bis"] <= pos or b["von"] < pos), bereiche[-1])
        self.auswaehlen(ziel["von"], ziel["bis"])
        return ziel

    # ---- Lesen -----------------------------------------------------------------------------------------------------------------------
    def position(self) -> int:
        """Stelle der Schreibmarke (Kopf der Auswahl)."""
        return position_zu_offset(self.sitzung.dokument, self.sitzung.auswahl.kopf)

    def auswahl_stellen(self) -> tuple[int, int]:
        """Anker und Kopf der Auswahl als Zeichenversätze."""
        d = self.sitzung.dokument
        a, k = position_zu_offset(d, self.sitzung.auswahl.anker), position_zu_offset(d, self.sitzung.auswahl.kopf)
        return min(a, k), max(a, k)

    def layout(self):
        """Das Layout des Dokuments (einmal je Kontext berechnet)."""
        if self._layout is None:
            self._layout = LayoutEngine(optionen=dict(self._optionen)).berechnen(self.sitzung.dokument)
        return self._layout

    def aktuelle_seite(self) -> int:
        """Seite der Schreibmarke (ab 1)."""
        s = self.layout().seite_von(self.sitzung.auswahl.kopf.absatz_id)
        return (s if s is not None else 0) + 1

    def seiten_von(self, stellen: list) -> list:
        """Die Seitenzahlen der Stellen (``"?"``, wenn eine Stelle nirgends steht) – aus dem Druck-Layout."""
        d = self.sitzung.dokument
        erg = self.layout()
        aus = []
        for o in stellen:
            seite = erg.seite_von(offset_zu_position(d, o).absatz_id)
            aus.append(str(erg.seiten[seite].nummer or seite + 1) if seite is not None else "?")
        return aus

    def absatzformat(self) -> dict:
        """Das wirksame Absatzformat des Absatzes an der Schreibmarke."""
        s = self.sitzung
        return absatzformat(s.dokument, s._absatz(s.auswahl.kopf.absatz_id))

    def auswahl_text(self) -> str:
        """Markierten Text; leer, wenn nichts markiert ist."""
        s = self.sitzung
        return "" if s.auswahl.leer else s.text(s.auswahl)

    @property
    def quellen(self) -> list:
        """Kopie der Literaturquellen des Dokuments."""
        return [dict(q) for q in self.sitzung.dokument.quellen]

    @property
    def zitierweise(self) -> str:
        """Zitierweise des Dokuments; Standard APA."""
        return str(self.sitzung.dokument.eigenschaften.get("zitierweise") or "APA")

    @property
    def noten(self) -> dict:
        """Texte der Fuß- und Endnoten: Art → Id → Text."""
        return {art: {n.id: n.text for n in noten.values()} for art, noten in self.sitzung.dokument.noten.items()}

    @property
    def kommentare(self) -> dict:
        """Kommentare des Dokuments: Id → Autor, Initialen, Datum, Text, gelöst."""
        return {k.id: {"autor": k.autor, "initialen": k.initialen, "datum": k.datum, "text": k.text, "geloest": k.geloest}
                for k in self.sitzung.dokument.kommentare.values()}

    def _format_bei(self, pos) -> dict:
        """Zeichenformat an der Position."""
        rest = teile(self.sitzung._absatz(pos.absatz_id).inhalte, pos.versatz)[1]
        return rest[0].format if rest else {}

    def kommentar_bereiche(self) -> list:
        """[{"von", "bis", "wert"}] der kommentierten Bereiche (``wert``: Kommentar-Id)."""
        d = self.sitzung.dokument
        return [{"von": position_zu_offset(d, b.anker), "bis": position_zu_offset(d, b.kopf), "wert": self._format_bei(b.anker).get("kommentar")}
                for b in self.sitzung.bereiche(lambda f: "kommentar" in f, lambda f: f.get("kommentar"))]

    def kommentar_am_zeiger(self) -> int | None:
        """Id des Kommentars, in dem die Schreibmarke steht (sonst ``None``)."""
        p = self.position()
        return next((int(b["wert"]) for b in self.kommentar_bereiche() if b["von"] <= p <= b["bis"]), None)

    def aenderungen(self) -> list:
        """Die nachverfolgten Änderungen: [{"von", "bis", "wert" ("ins"/"del"), "autor", "datum"}] in Dokumentreihenfolge."""
        d = self.sitzung.dokument
        aus = []
        for b in self.sitzung.bereiche(lambda f: "aenderung" in f, lambda f: (f["aenderung"], f.get("autor", ""), f.get("datum", ""))):
            f = self._format_bei(b.anker)
            aus.append({"von": position_zu_offset(d, b.anker), "bis": position_zu_offset(d, b.kopf), "wert": f["aenderung"],
                        "autor": f.get("autor", ""), "datum": f.get("datum", "")})
        return aus

    def aenderung_am_zeiger(self) -> dict | None:
        """Die Änderung, in der die Schreibmarke steht oder die die Auswahl berührt (sonst ``None``)."""
        p, q = self.auswahl_stellen()
        return next((b for b in self.aenderungen() if b["von"] <= p < b["bis"] or (q > b["von"] and p < b["bis"])), None)

    def bereich(self, von: int, bis: int):
        """Die ``Auswahl`` zwischen zwei Stellen des Rohtextes."""
        d = self.sitzung.dokument
        return Auswahl(offset_zu_position(d, von), offset_zu_position(d, bis))

    def noten_stellen(self) -> list:
        """Stellen aller Fuß- und Endnoten im Text."""
        d = self.sitzung.dokument
        aus = []
        for b in self.sitzung.bereiche(lambda f: "note" in f):
            a = self.sitzung._absatz(b.anker.absatz_id)
            rest = teile(a.inhalte, b.anker.versatz)[1]
            art, _, nid = (rest[0].format if rest else {})["note"].partition(":")
            aus.append({"von": position_zu_offset(d, b.anker), "bis": position_zu_offset(d, b.kopf), "art": art, "id": int(nid)})
        return aus

    @property
    def seite(self):
        """Die Seiteneinrichtung des Abschnitts an der Schreibmarke."""
        s = self.sitzung
        abschnitte = s.dokument.abschnitte
        return abschnitte[min(s.abschnitt_index(s.auswahl.kopf.absatz_id), len(abschnitte) - 1)].seite

    def tabelle_an_marke(self):
        """Die Tabelle, in der die Schreibmarke steht (sonst ``None``)."""
        stelle = self.sitzung.tabelle_von(self.sitzung.auswahl.kopf.absatz_id)
        return stelle[0] if stelle is not None else None
