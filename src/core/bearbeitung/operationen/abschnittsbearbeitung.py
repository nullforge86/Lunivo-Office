"""Abschnittsoperationen der Sitzung: Abschnittswechsel, Seiteneinrichtung, Kopf- und Fußzeilen, Dokumenteigenschaften."""
from __future__ import annotations

import dataclasses

from core.dokument.abschnitte import PageSettings, TEXTRICHTUNGEN, ZEILENNUMMERN_NEU

from core.dokument import ABSCHNITT_BEGINN, Absatz, Abschnitt, Position
from core.bearbeitung.protokoll import BearbeitungsFehler, schritt

KOPF_FUSS = ("header", "footer", "first_header", "first_footer", "even_header", "even_footer")
_SEITENFELDER = {f.name for f in dataclasses.fields(PageSettings)}


class AbschnittTeil:
    """Abschnitte der Sitzung: Beginn, Seiteneinstellungen und Kopf-/Fußzeilen ändern."""
    def _abschnitt(self, index: int) -> Abschnitt:
        """Abschnitt mit diesem Index; ungültige Indizes werden als Bearbeitungsfehler gemeldet."""
        if not 0 <= index < len(self.dokument.abschnitte):
            raise BearbeitungsFehler(f"Kein Abschnitt {index}")
        return self.dokument.abschnitte[index]

    def abschnitt_index(self, block_id: int) -> int:
        """Der Abschnitt (Index), in dem der Absatz oder die Tabelle steht."""
        try:
            return self.dokument.abschnitte.index(self.dokument.abschnitt_von(block_id))
        except KeyError as e:
            raise BearbeitungsFehler(str(e)) from None

    @schritt("Abschnittswechsel", "abschnitt")
    def abschnitt_einfuegen(self, pos: Position | None = None, beginn: str = "naechste", seite: PageSettings | None = None) -> int:
        """Beginnt an der Stelle einen neuen Abschnitt (nur im Fließtext, nicht in einer Tabelle). Der neue Abschnitt übernimmt die
        Seiteneinrichtung des bisherigen, wenn keine angegeben ist. Gibt den Index des neuen Abschnitts zurück."""
        if beginn not in ABSCHNITT_BEGINN:
            raise BearbeitungsFehler(f"Unbekannter Abschnittsbeginn: {beginn}")
        pos = self._pruefe_position(self.auswahl.kopf if pos is None else pos)
        besitzer, bloecke, i, _a = self.dokument.finde(pos.absatz_id)
        if not isinstance(besitzer, Abschnitt):
            raise BearbeitungsFehler("In einer Tabelle kann kein Abschnitt beginnen")
        if pos.versatz > 0 or i == 0:
            ziel = self._teilen(pos)
            i += 1
        else:
            ziel = pos
        if i > 0 and not isinstance(bloecke[i - 1], Absatz):      # der Abschnitt davor endet immer mit einem Absatz
            self._liste(bloecke, i, 0, [Absatz(self._id())])
            i += 1
        n = self.dokument.abschnitte.index(besitzer)
        neu = Abschnitt(self._id(), list(bloecke[i:]), (seite or besitzer.seite).copy(), beginn)
        self._liste(bloecke, i, len(bloecke) - i)
        self._liste(self.dokument.abschnitte, n + 1, 0, [neu])
        self._beruehrt(*(b.id for b in neu.bloecke))
        self._setze(ziel)
        return n + 1

    @schritt("Abschnittswechsel", "abschnitt")
    def abschnitt_vor_einfuegen(self, block_id: int, beginn: str = "naechste", seite: PageSettings | None = None) -> int:
        """Beginnt einen neuen Abschnitt unmittelbar vor dem Block (Absatz, Tabelle oder Rahmen) im Haupttext — der Block davor beschließt
        den bisherigen. Gibt den Index des neuen Abschnitts zurück."""
        if beginn not in ABSCHNITT_BEGINN:
            raise BearbeitungsFehler(f"Unbekannter Abschnittsbeginn: {beginn}")
        f = self.dokument.finde(block_id)
        if f is None:
            raise BearbeitungsFehler(f"Kein Block mit der Id {block_id}")
        besitzer, bloecke, i, _b = f
        if not isinstance(besitzer, Abschnitt) or i == 0:
            raise BearbeitungsFehler("Ein Abschnitt beginnt nur zwischen zwei Blöcken des Haupttexts")
        n = self.dokument.abschnitte.index(besitzer)
        neu = Abschnitt(self._id(), list(bloecke[i:]), (seite or besitzer.seite).copy(), beginn)
        self._liste(bloecke, i, len(bloecke) - i)
        self._liste(self.dokument.abschnitte, n + 1, 0, [neu])
        self._beruehrt(*(b.id for b in neu.bloecke))
        return n + 1

    @schritt("Abschnitt voranstellen", "abschnitt")
    def abschnitt_voranstellen(self, seite: PageSettings) -> int:
        """Stellt vor den ersten Abschnitt einen neuen mit einem leeren Absatz und eigener Seiteneinrichtung; der bisherige Anfang beginnt
        auf der nächsten Seite. Gibt die Id des leeren Absatzes zurück."""
        absatz = Absatz(self._id())
        neu = Abschnitt(self._id(), [absatz], seite.copy(), "naechste")
        self._attr(self.dokument.abschnitte[0], "beginn", "naechste")
        self._liste(self.dokument.abschnitte, 0, 0, [neu])
        self._beruehrt(absatz.id)
        return absatz.id

    @schritt("Abschnitt hinzufügen", "abschnitt")
    def abschnitt_anhaengen(self, index: int, beginn: str = "naechste") -> int:
        """Stellt hinter den Abschnitt ``index`` einen neuen mit einem leeren Absatz und dessen Seiteneinrichtung; der Text bleibt, wo er ist.
        Die Schreibmarke steht im neuen Abschnitt. Gibt seinen Index zurück."""
        if beginn not in ABSCHNITT_BEGINN:
            raise BearbeitungsFehler(f"Unbekannter Abschnittsbeginn: {beginn}")
        vorn = self._abschnitt(index)
        absatz = Absatz(self._id())
        self._liste(self.dokument.abschnitte, index + 1, 0, [Abschnitt(self._id(), [absatz], vorn.seite.copy(), beginn)])
        self._beruehrt(absatz.id)
        self._setze(Position(absatz.id))
        return index + 1

    @schritt("Abschnittswechsel entfernen", "abschnitt")
    def abschnitt_entfernen(self, index: int, behalte: str = "vorher") -> None:
        """Hebt den Wechsel vor dem Abschnitt ``index`` auf: Sein Text gehört danach zum Abschnitt davor. ``behalte`` bestimmt,
        wessen Seiteneinrichtung und Name gelten (``vorher`` oder ``nachher``)."""
        self._wechsel_aufheben(index, behalte)

    @schritt("Abschnitte zusammenführen", "abschnitt")
    def abschnitte_zusammenfuehren(self, index: int, ziel: int) -> int:
        """Führt den Abschnitt ``index`` mit dem Abschnitt ``ziel`` zusammen; Abschnitte dazwischen gehen mit auf. Es gelten Seiteneinrichtung
        und Name des Ziels, der Beginn des vorderen. Gibt den Index des zusammengeführten Abschnitts zurück."""
        self._abschnitt(index), self._abschnitt(ziel)
        if index == ziel:
            raise BearbeitungsFehler("Ein Abschnitt lässt sich nicht mit sich selbst zusammenführen")
        vorn, hinten = sorted((index, ziel))
        for k in range(hinten, vorn, -1):
            self._wechsel_aufheben(k, "vorher" if ziel == vorn else "nachher")
        return vorn

    def _wechsel_aufheben(self, index: int, behalte: str) -> None:
        """Den Wechsel vor dem Abschnitt ``index`` aufheben (siehe ``abschnitt_entfernen``)."""
        if index < 1:
            raise BearbeitungsFehler("Vor dem ersten Abschnitt gibt es keinen Wechsel")
        hinten, vorn = self._abschnitt(index), self._abschnitt(index - 1)
        if behalte not in ("vorher", "nachher"):
            raise BearbeitungsFehler(f"Unbekannte Angabe: {behalte}")
        if behalte == "nachher":
            self._attr(vorn, "seite", hinten.seite)
            self._attr(vorn, "name", hinten.name)
        self._beruehrt(*(b.id for b in hinten.bloecke))
        self._liste(vorn.bloecke, len(vorn.bloecke), 0, hinten.bloecke)
        self._liste(self.dokument.abschnitte, index, 1)

    @schritt("Abschnitt umbenennen", "abschnitt")
    def abschnitt_umbenennen(self, index: int, name: str) -> None:
        """Dem Abschnitt einen Namen geben; leer: unbenannt."""
        self._attr(self._abschnitt(index), "name", name.strip())

    @schritt("Abschnittsbeginn", "abschnitt")
    def abschnitt_beginn_setzen(self, index: int, beginn: str) -> None:
        """Beginn des Abschnitts setzen (fortlaufend, neue Seite, …)."""
        if beginn not in ABSCHNITT_BEGINN:
            raise BearbeitungsFehler(f"Unbekannter Abschnittsbeginn: {beginn}")
        self._attr(self._abschnitt(index), "beginn", beginn)

    # ---- Seiteneinrichtung -------------------------------------------------------------------------------------------------
    @schritt("Seite einrichten", "seite")
    def seite_setzen(self, index: int | None = None, einrichtung: PageSettings | None = None, **felder) -> None:
        """Ändert die Seiteneinrichtung eines Abschnitts (``index``; ``None``: aller Abschnitte) — entweder ganz (``einrichtung``)
        oder einzelne Felder von ``PageSettings`` (Papier, Ränder, Spalten, Seitenfarbe, Rahmen, Wasserzeichen, Zeilennummern,
        Seitenzahlformat …)."""
        fremd = set(felder) - _SEITENFELDER
        if fremd:
            raise BearbeitungsFehler(f"Unbekanntes Feld der Seiteneinrichtung: {', '.join(sorted(fremd))}")
        ziele = self.dokument.abschnitte if index is None else [self._abschnitt(index)]
        for abschnitt in ziele:
            neu = (einrichtung or abschnitt.seite).copy()
            for name, wert in felder.items():
                setattr(neu, name, wert)
            for name in ("width_mm", "height_mm"):
                if getattr(neu, name) <= 0:
                    raise BearbeitungsFehler("Das Papier braucht eine Breite und eine Höhe")
            if neu.margin_left_mm + neu.margin_right_mm >= neu.width_mm or neu.margin_top_mm + neu.margin_bottom_mm >= neu.height_mm:
                raise BearbeitungsFehler("Die Ränder lassen keinen Platz für Text")
            if int(neu.spalten) < 1:
                raise BearbeitungsFehler("Eine Seite hat mindestens eine Spalte")
            if neu.textrichtung not in TEXTRICHTUNGEN:
                raise BearbeitungsFehler(f"Unbekannte Textrichtung: {neu.textrichtung}")
            if neu.zeilennummern_neu not in ZEILENNUMMERN_NEU:
                raise BearbeitungsFehler(f"Unbekannter Neubeginn der Zeilennummern: {neu.zeilennummern_neu}")
            if int(neu.zeilennummern_start) < 1 or int(neu.zeilennummern_intervall) < 1 or neu.zeilennummern_abstand_mm < 0:
                raise BearbeitungsFehler("Zeilennummern brauchen Startwert und Zählintervall ab 1 und einen Abstand ab 0")
            if neu != abschnitt.seite:
                self._attr(abschnitt, "seite", neu)

    @schritt("Seite einrichten", "seite")
    def seite_ersetzen(self, index: int, einrichtung: PageSettings, ressourcen: dict | None = None) -> None:
        """Setzt die Seiteneinrichtung eines Abschnitts ganz; ``ressourcen`` sind die Bilddaten, auf die sie (Kopf-/Fußzeilenbilder)
        verweist."""
        for name, daten in (ressourcen or {}).items():
            if self.dokument.ressourcen.get(name) != daten:
                self._dict(self.dokument.ressourcen, name, daten)
        self.seite_setzen(index, einrichtung)

    @schritt("Kopf- und Fußzeile", "seite")
    def kopf_fuss_setzen(self, index: int | None, welche: str, text: str | None = None, align: str | None = None,
                         fmt: dict | None = None) -> None:
        """Setzt Text, Ausrichtung oder Format einer Kopf-/Fußzeile (``welche``: header, footer, first_header, first_footer,
        even_header, even_footer). ``index`` ``None``: in allen Abschnitten."""
        if welche not in KOPF_FUSS:
            raise BearbeitungsFehler(f"Unbekannte Kopf-/Fußzeile: {welche}")
        ziele = self.dokument.abschnitte if index is None else [self._abschnitt(index)]
        for abschnitt in ziele:
            alt = getattr(abschnitt.seite, welche)
            neu = alt.kopie(text, align)
            if fmt is not None:
                neu.fmt = dict(fmt)
            if text is not None and text != alt.text:
                neu.runs = []                                    # eigene Textstücke gelten nur zum alten Text
            if neu != alt:
                seite = abschnitt.seite.copy()
                setattr(seite, welche, neu)
                self._attr(abschnitt, "seite", seite)

    @schritt("Text in Kopf- und Fußzeile", "seite")
    def kopf_fuss_text_setzen(self, index: int, welche: str, text: str, tippen: bool = False) -> None:
        """Den Text einer Kopf-/Fußzeile beim Schreiben auf dem Blatt ändern. ``tippen``: ein getipptes Zeichen — folgt es einem ebensolchen in
        derselben Zeile, sind beide ein Rückgängig."""
        self.kopf_fuss_setzen(index, welche, text)
        self._offen.tippen = tippen and self._tiefe == 1
        self._offen.ziel = f"{index}:{welche}"

    # ---- Dokumenteigenschaften ------------------------------------------------------------------------------------------------
    @schritt("Dokumenteigenschaft", "meta")
    def eigenschaft_setzen(self, name: str, wert=None) -> None:
        """Titel, Autor, Sprache, Zitierweise, Kennwort … — ``None`` entfernt die Eigenschaft."""
        if wert is None:
            if name in self.dokument.eigenschaften:
                self._dict(self.dokument.eigenschaften, name)
        elif self.dokument.eigenschaften.get(name, self) != wert:
            self._dict(self.dokument.eigenschaften, name, wert)
