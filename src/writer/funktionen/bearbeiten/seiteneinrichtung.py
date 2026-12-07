"""Kopf- und Fußzeile eines Abschnitts als Text setzen und die Seitenzahl einfügen: ordnet die Bedienung den Framework-Befehlen zu."""
from __future__ import annotations

from framework.befehle import kopffuss as _befehle, bearbeiten as _bearbeiten
from writer.anbindung import paper_mm, papier_name, inhalt_px
from writer.werte import eigene_kopie


def kopffuss_zeile_setzen(kennung: int, abschnitt: int, zeile: str, text: str, ausrichtung: str) -> bool:
    """Die Zeile (``header``, ``footer``, ``first_header`` oder ``first_footer``) des Abschnitts durch Text mit Ausrichtung ersetzen."""
    return _befehle.zeile_setzen(kennung, abschnitt, zeile, text, ausrichtung)


def seitenzahl_einfuegen(kennung: int, abschnitt: int) -> bool:
    """Die Seitenzahl in die Fußzeile des Abschnitts setzen (leere Fußzeile: mittig; sonst angehängt)."""
    return _befehle.seitenzahl_einfuegen(kennung, abschnitt)


def kopffuss_blatt(kennung: int, abschnitt: int, blatt: int) -> tuple[str, str, str, str, str]:
    """Für das Bearbeiten auf der Seite: (Feldname der Kopfzeile, Feldname der Fußzeile, angezeigte Seitenzahl, Ausrichtung Kopf, Ausrichtung Fuß)
    des Blattes ``blatt`` (ab 0) mit der Einrichtung des Abschnitts."""
    z = _befehle.blatt_zeilen(kennung, abschnitt, blatt)
    return z.kopf, z.fuss, z.nummer, z.kopf_ausrichtung, z.fuss_ausrichtung


def kopffuss_seitenzahl_loeschen(kennung: int, abschnitt: int, art: str, blatt: int) -> bool | None:
    """Seitenzahl entfernen (``dokument``, ``abschnitt``, ``aktuelle``, ``auf``, ``von``): ``True`` geändert, ``False`` es gab keine, ``None`` nicht darstellbar."""
    return _befehle.seitenzahl_loeschen(kennung, abschnitt, art, blatt)


def kopffuss_bild_einfuegen(kennung: int, abschnitt: int, zone: str, breite: float, hoehe: float, bilddaten: bytes) -> int | None:
    """Ein Bild frei platziert in die Kopf- (``kopf``) oder Fußzeile (``fuss``) des Abschnitts legen; es steht auf jedem Blatt des Abschnitts. → Id des Objekts."""
    return _befehle.bild_einfuegen(kennung, abschnitt, zone, breite, hoehe, bilddaten)


def kopffuss_bilder(kennung: int, abschnitt: int, zone: str) -> tuple[int, ...]:
    """Die Ids der Bilder in der Kopf- bzw. Fußzeile des Abschnitts."""
    return tuple(_befehle.bilder_der_zeile(kennung, abschnitt, zone))


KOPF_FUSS = ("header", "footer", "first_header", "first_footer", "even_header", "even_footer")


class Zeile:
    """Eine Kopf- oder Fußzeile der Seiteneinrichtung der Oberfläche: Text, Ausrichtung, Zeichenformat, Textstücke und Linie darunter."""

    def __init__(self, text: str = "", align: str = "center", fmt: dict | None = None, runs: list | None = None, linie: str = "",
                 linie_farbe: str = ""):
        """Legt das Objekt mit den übergebenen Angaben an."""
        self.text, self.align, self.fmt, self.runs = text, align, dict(fmt or {}), [dict(r) for r in (runs or [])]
        self.linie, self.linie_farbe = linie, linie_farbe

    def kopie(self, text: str | None = None, align: str | None = None) -> "Zeile":
        """Kopie der Zeile, optional mit anderem Text oder anderer Ausrichtung."""
        return Zeile(self.text if text is None else text, self.align if align is None else align, self.fmt, self.runs, self.linie, self.linie_farbe)

    def is_empty(self) -> bool:
        """Wahr, wenn die Zeile nur aus Leerraum besteht."""
        return not self.text.strip()

    def als_felder(self) -> dict:
        """Die Felder der Zeile als Wörterbuch."""
        return {"text": self.text, "align": self.align, "fmt": dict(self.fmt), "runs": [dict(r) for r in self.runs], "linie": self.linie,
                "linie_farbe": self.linie_farbe}


class Seiteneinrichtung:
    """Die Seiteneinrichtung eines Abschnitts als eigener Wert der Oberfläche (dieselben Felder wie im Dokument). Ändern wirkt erst, wenn die
    Einrichtung über einen Befehl an das Dokument zurückgeht."""

    def __init__(self, felder: dict):
        """Legt das Objekt mit den übergebenen Angaben an."""
        import copy
        for name, wert in felder.items():
            setattr(self, name, Zeile(**wert) if name in KOPF_FUSS else copy.deepcopy(wert))
        self._namen = tuple(felder)

    @property
    def landscape(self) -> bool:
        """Wahr, wenn die Seite im Querformat ist."""
        return self.width_mm > self.height_mm

    def set_orientation(self, landscape: bool) -> None:
        """Hoch- oder Querformat setzen; Breite und Höhe werden bei Bedarf getauscht."""
        if landscape != self.landscape:
            self.width_mm, self.height_mm = self.height_mm, self.width_mm

    def set_paper(self, name: str) -> None:
        """Papierformat nach Namen setzen und die Ausrichtung beibehalten."""
        w, h = paper_mm()[name]
        if self.landscape:
            w, h = h, w
        self.width_mm, self.height_mm = w, h

    def paper_name(self) -> str:
        """Name des Papierformats zu den aktuellen Maßen."""
        return papier_name(self.width_mm, self.height_mm)

    def _inhalt(self) -> tuple[float, float]:
        """Breite und Höhe des Inhaltsbereichs in Pixel."""
        return inhalt_px(self.width_mm, self.height_mm, self.margin_top_mm, self.margin_bottom_mm, self.margin_left_mm, self.margin_right_mm)

    @property
    def content_width_px(self) -> float:
        """Breite des Inhaltsbereichs in Pixel."""
        return self._inhalt()[0]

    @property
    def content_height_px(self) -> float:
        """Höhe des Inhaltsbereichs in Pixel."""
        return self._inhalt()[1]

    def als_felder(self) -> dict:
        """Die Felder als Wörterbuch für den Befehl an das Dokument (Kopf- und Fußzeilen ebenfalls als Wörterbuch)."""
        import copy
        return {n: getattr(self, n).als_felder() if n in KOPF_FUSS else copy.deepcopy(getattr(self, n)) for n in self._namen}

    def copy(self) -> "Seiteneinrichtung":
        """Unabhängige Kopie der Seiteneinrichtung."""
        return Seiteneinrichtung(self.als_felder())


def seite_des_abschnitts(kennung: int, index: int) -> Seiteneinrichtung:
    """Die Seiteneinrichtung des Abschnitts ``index`` (höchstens der letzte) als eigene Kopie der Oberfläche."""
    return Seiteneinrichtung(eigene_kopie(_bearbeiten.abbild_seite_felder(kennung, index)))


class Metadaten(dict):
    """Die Metadaten eines Dokuments für die Oberfläche: eine eigene Kopie, deren Änderungen sofort als Befehl an das Framework gehen."""

    def __init__(self, kennung: int):
        """Legt das Objekt mit den übergebenen Angaben an."""
        super().__init__(eigene_kopie(_bearbeiten.abbild_metadaten(kennung)))
        self._kennung = kennung

    def __setitem__(self, name, wert) -> None:
        """Metadatum setzen und im Dokument speichern."""
        super().__setitem__(name, wert)
        _bearbeiten.abbild_metadatum_setzen(self._kennung, name, wert)

    def __delitem__(self, name) -> None:
        """Metadatum entfernen und im Dokument löschen."""
        super().__delitem__(name)
        _bearbeiten.abbild_metadatum_entfernen(self._kennung, name)

    def pop(self, name, *ersatz):
        """Metadatum entnehmen und im Dokument löschen."""
        wert = super().pop(name, *ersatz)
        _bearbeiten.abbild_metadatum_entfernen(self._kennung, name)
        return wert

    def update(self, *quellen, **eintraege) -> None:
        """Mehrere Metadaten setzen."""
        for name, wert in dict(*quellen, **eintraege).items():
            self[name] = wert

    def setdefault(self, name, ersatz=None):
        """Metadatum nur setzen, wenn es noch fehlt."""
        if name not in self:
            self[name] = ersatz
        return self[name]

    def clear(self) -> None:
        """Alle Metadaten entfernen."""
        for name in list(self):
            del self[name]


def dokument_metadaten(kennung: int) -> Metadaten:
    """Die Metadaten des Dokuments für die Oberfläche; Änderungen daran gehen sofort an das Framework."""
    return Metadaten(kennung)
