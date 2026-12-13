"""Das Ergebnis der Layoutberechnung: Seiten mit ihren Plätzen (Zeilen, Zellen, Rahmen, Objekte, Noten) und die gesetzten Absätze.

Das Ergebnis verweist auf Blöcke des Dokumentmodells über deren Ids und enthält selbst keine Dokumentdaten. Koordinaten sind Bildpunkte
in Seitenkoordinaten (Ursprung links oben auf dem Blatt).
"""
from __future__ import annotations

from dataclasses import dataclass, field

from core.geometrie import Point, Rect
from core.textsatz import Absatzsatz
from core.layout.drucklayout.grundlagen.drehung import aus_lokalem, ins_lokale


@dataclass
class AbsatzOrt:
    """Wo ein Absatz steht: je Zeile Seite und Rechteck."""
    absatz_id: int
    satz: Absatzsatz
    zeilen: list = field(default_factory=list)              # (Seitenindex, Zeilenindex im Satz, Rechteck der Zeile auf der Seite)
    marke: str | None = None                                # Aufzählungszeichen oder Nummer der Liste (nur erste Zeile)
    marke_x: float = 0.0                                    # Abstand der Marke vom linken Rand der Spalte
    ohne_zeilennummer: bool = False
    abschnitt: int = -1                                     # Abschnitt des Absatzes (Zeilennummern „Jeden Abschnitt neu beginnen“; -1: unbekannt)
    hintergrund: tuple | None = None                        # Füllfarbe des Absatzes (r, g, b, a)
    rahmen: str | None = None                               # Absatzrahmen; gleiche Angabe an Nachbarn = ein gemeinsamer Rahmen


@dataclass
class Platz:
    """Ein Stück Seite: eine Absatzzeile, eine Tabellenzelle, ein Rahmen, ein freies Objekt, eine Note oder der Trennstrich über den Noten."""
    art: str                         # "zeile" | "zelle" | "rahmen" | "objekt" | "fussnote" | "endnote" | "notenlinie"
    rect: Rect
    block_id: int = 0                # Absatz (zeile), Tabelle (zelle), Rahmen, Objekt oder Note
    zeile: int = -1                  # Zeile im Satz (zeile) oder Zeile der Zelle (zelle)
    spalte: int = -1                 # Spalte der Zelle
    daten: object = None             # Zelle: (Zellformat, Tabellenformat); Rahmen: Rahmenformat; Fuß-/Endnote: ``Absatzsatz``; Objekt: Umbruchart
    kopie: bool = False              # wiederholte Kopfzeile einer Tabelle: wird gezeichnet, zählt aber nicht für Schreibmarke und Treffertest
    drehung: int = 0                 # gedrehter Fließtext: so viele Grad (im Uhrzeigersinn) gedreht steht der Platz auf dem Blatt (``drehung.py``)


@dataclass
class Seite:
    """Gesetzte Seite: Nummer, Abschnitt, Maße und Plätze der Inhalte."""
    index: int
    abschnitt: int
    einrichtung: object | None       # ``PageSettings`` des Abschnitts
    plaetze: list = field(default_factory=list)
    oben: float = 0.0                # y der Blattoberkante im Blattraum (Blätter stehen untereinander mit Abstand)
    nummer: int = 0                  # angezeigte Seitenzahl (Zahlenformat und Start des Abschnitts berücksichtigt)
    breite_px: float = 0.0           # Weblayout: Größe der einen endlosen Seite (0 = Maße der Seiteneinrichtung)
    hoehe_px: float = 0.0

    @property
    def drehung(self) -> int:
        """Um wie viel Grad der Fließtext dieses Blattes gedreht steht (``PageSettings.drehung``; im Weblayout nie)."""
        return 0 if self.einrichtung is None or self.breite_px else self.einrichtung.drehung


@dataclass
class Ergebnis:
    """Gesamtergebnis des Seitensatzes: Seiten, Orte der Absätze und weitere Zuordnungen."""
    seiten: list = field(default_factory=list)
    absaetze: dict = field(default_factory=dict)             # Absatz-Id → AbsatzOrt
    reihenfolge: list = field(default_factory=list)          # Ids der gesetzten Absätze in Lesereihenfolge
    objekte: dict = field(default_factory=dict)              # Id eines freien Objekts → (Seitenindex, Rechteck)
    hinweise: list = field(default_factory=list)

    def cursor(self, absatz_id: int, index: int):
        """(Seite, Punkt) der oberen linken Ecke der Zeile, in der die Schreibmarke vor dem Zeichen ``index`` steht."""
        ort = self.absaetze.get(absatz_id)
        if ort is None:
            return None
        zi = ort.satz.zeile_von(index)
        for seite, z, r in ort.zeilen:
            if z == zi:
                ecke = aus_lokalem(r, self.seiten[seite].drehung, Rect(ort.satz.cursor_x(index, zi), 0.0, 0.0, 0.0))
                return seite, Point(ecke.x, ecke.y)
        return None

    def zeilennummern(self, art: str | None = None):
        """(Seitenindex, y auf der Seite, Zeilenhöhe, Nummer) für jede Zeile, die eine Nummer zeigt, in Lesereihenfolge. Die Einrichtung der Seite
        bestimmt den Neubeginn ("" fortlaufend, "seite", "abschnitt"; ``art`` gibt ihn für alle Seiten vor), den Startwert, das Zählintervall
        (gezählt wird jede Zeile, gezeigt nur jede so vielte Nummer) und ob leere Zeilen ohne Nummer bleiben und nicht zählen. Absätze mit „Für
        aktuellen Absatz unterdrücken“ zählen nicht."""
        nr, seite_vorher, abschnitt = None, -1, None
        for seite in self.seiten:
            einr = seite.einrichtung
            neu = getattr(einr, "zeilennummern_neu", "") if art is None else art
            start = int(getattr(einr, "zeilennummern_start", 1))
            intervall = max(1, int(getattr(einr, "zeilennummern_intervall", 1)))
            leere_weg = getattr(einr, "zeilennummern_leere_verstecken", False)
            for p in seite.plaetze:
                if p.art != "zeile" or p.kopie:
                    continue
                ort = self.absaetze[p.block_id]
                if ort.ohne_zeilennummer or (leere_weg and self._zeile_leer(ort, p.zeile)):
                    continue
                teil = ort.abschnitt if ort.abschnitt >= 0 else seite.abschnitt     # ein fortlaufender Abschnitt beginnt mitten auf der Seite
                if nr is None or (neu == "seite" and seite.index != seite_vorher) or (neu == "abschnitt" and teil != abschnitt):
                    nr = start - 1
                seite_vorher, abschnitt = seite.index, teil
                nr += 1
                if nr % intervall == 0:
                    yield seite.index, p.rect.y, p.rect.height, nr

    @staticmethod
    def _zeile_leer(ort: AbsatzOrt, zeile: int) -> bool:
        """Wahr, wenn die Zeile des Absatzes nichts Sichtbares trägt (leerer Absatz, nur Leerraum oder Zeilenumbruch)."""
        z = ort.satz.zeilen[zeile]
        return not ort.satz.text[z.box.start:z.ende].strip()

    def treffer(self, seite: int, punkt: Point):
        """(Absatz-Id, Zeichenstelle) für einen Punkt auf der Seite (die nächste Textzeile); ``None``, wenn die Seite keinen Text hat."""
        zeilen = [p for p in self.seiten[seite].plaetze if p.art == "zeile" and not p.kopie]
        if not zeilen:
            return None

        def abstand(p: Platz):
            """Abstand des Punktes zum Platz, zuerst quer zur Zeile; 0 im Platz."""
            dy = max(p.rect.y - punkt.y, 0.0, punkt.y - p.rect.bottom)
            dx = max(p.rect.x - punkt.x, 0.0, punkt.x - p.rect.right)
            return (dx, dy) if p.drehung else (dy, dx)
        best = min(zeilen, key=abstand)
        satz = self.absaetze[best.block_id].satz
        return best.block_id, satz.treffer(ins_lokale(best.rect, best.drehung, punkt).x, satz.zeilen[best.zeile].y + 0.1)

    def objekt_bei(self, seite: int, punkt: Point):
        """Id des obersten freien Objekts an dem Punkt der Seite, sonst ``None``."""
        for p in reversed(self.seiten[seite].plaetze):
            if p.art == "objekt" and p.rect.contains(punkt):
                return p.block_id
        return None

    def seite_von(self, absatz_id: int) -> int | None:
        """Der Index der Seite, auf der der Absatz beginnt."""
        ort = self.absaetze.get(absatz_id)
        return ort.zeilen[0][0] if ort is not None and ort.zeilen else None
