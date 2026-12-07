"""Suchen und Ersetzen im Editor: Stellen im Rohtext auswählen, Fundstellen und Wellenlinien zeigen, eine oder alle Fundstellen ersetzen.

``SucheTeil`` ist ein Teil von ``KernEditor`` (``kern_editor.py``)."""
from __future__ import annotations

from writer.anbindung import markdown_bloecke
from writer.funktionen import bearbeiten as _bearbeiten


class SucheTeil:
    """Suchen und Ersetzen im Editor."""
    def position_im_text(self, pos) -> int:
        """Die Zeichenstelle im Gesamttext (Absätze durch je ein Zeichen getrennt)."""
        n = 0
        for aid, laenge in _bearbeiten.dok_absatzlaengen(self.kennung):
            if aid == pos.absatz_id:
                return n + pos.versatz
            n += laenge + 1
        return n

    def bereich_waehlen(self, von: int, bis: int) -> None:
        """Wählt die Stellen [von, bis) des Rohtextes (Absätze durch ein Zeichen getrennt) aus."""
        k = self.kennung
        _bearbeiten.auswahl_setzen(k, _bearbeiten.stelle_von(k, von), _bearbeiten.stelle_von(k, bis))
        self.ansicht.nach_bewegung()

    def wellen_setzen(self, funde: list) -> None:
        """Zeigt die Funde der Schreibhilfe als Wellenlinien unter dem Text."""
        self.ansicht.wellen_setzen(funde)

    def suchtreffer_setzen(self, treffer: list) -> None:
        """Hebt die Fundstellen (Rohtext-Stellen) in der Zeichenfläche hervor; eine leere Liste nimmt sie weg."""
        self.ansicht.suchtreffer_setzen(treffer)

    def ersetze_roh(self, von: int, bis: int, neu: str, zeichen: dict | None = None, absatz: dict | None = None, vorlage: str | None = None) -> None:
        """Ersetzt eine Fundstelle; die Schreibmarke steht danach hinter dem eingesetzten Text."""
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_fundstelle_ersetzen(self.kennung, von, bis, neu, zeichen, absatz, vorlage))

    def alle_ersetzen_roh(self, auftrag, ersatz: str, von: int = 0, bis: int | None = None, zeichen: dict | None = None, absatz: dict | None = None,
                          vorlage: str | None = None, zwischenablage: str = "") -> int:
        """Alle Treffer ersetzen und Anzahl liefern."""
        zaehler = [0]

        def f() -> bool:
            """Ersetzung ausführen und zählen."""
            n = _bearbeiten.suche_alle_ersetzen(self.kennung, auftrag, ersatz, von, bis, zeichen, absatz, zwischenablage)
            zaehler[0] = max(n, 0)
            return n >= 0
        self.ansicht._befehl(f)
        return zaehler[0]

    # ---- Ersetzen im Rohtext ---------------------------------------------------------------------------------------------------------------
    def rohtext(self) -> str:
        """Der Text des Dokuments mit U+2029 zwischen den Absätzen (Stellen wie bei ``schreibmarke()``)."""
        return _bearbeiten.rohtext(self.kennung)

    def bereich_ersetzen(self, von: int, bis: int, neu: str, erwartet: str | None = None, markdown: bool = False) -> bool:
        """Ersetzt [von, bis) des Rohtextes durch ``neu``; mit ``erwartet`` nur, wenn dort noch dieser Text steht. ``markdown``: Auszeichnungen
        (Überschriften, Listen, Fett) werden als Formate umgesetzt."""
        roh = _bearbeiten.rohtext(self.kennung)
        if erwartet is not None and roh[von:bis] != erwartet:
            return False
        if markdown:
            return self._markdown_ersetzen(von, bis, neu)
        self.ersetze_roh(von, bis, neu)
        return True

    def _markdown_ersetzen(self, von: int, bis: int, neu: str) -> bool:
        """Bereich durch Markdown-Inhalt ersetzen."""
        bloecke = markdown_bloecke(neu)
        anfang = _bearbeiten.stelle_von(self.kennung, von)
        for b in bloecke:
            if b["vorlage"]:
                self.stil_neu_anwenden(b["vorlage"])

        return self.ansicht._befehl(lambda: _bearbeiten.aenderung_markdown_ersetzen(self.kennung, von, bis, bloecke, (anfang.absatz_id, anfang.versatz)))

    def ersetze_verfolgt(self, von: int, bis: int, neu: str, autor: str = "") -> bool:
        """Wie ``bereich_ersetzen``, aber als nachverfolgte Änderung des Bearbeiters ``autor``."""
        return self.ansicht._befehl(lambda: _bearbeiten.aenderung_ersetzen_verfolgt(self.kennung, von, bis, neu, autor))
