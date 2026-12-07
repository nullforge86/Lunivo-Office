"""Suchen und Ersetzen: aus den Feldern den Suchauftrag bilden (Text, Optionen, Formatbedingungen, Ersatzformate, Bereich)."""
from __future__ import annotations

from writer.funktionen import bearbeiten as G
from vcl.oberflaeche.widgets.bausteine.farben import HERVORHEBUNG_GELB
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.suchen_werte import _gleich
from vcl.oberflaeche.widgets.dialoge.formatierung import aus_zeichen, werte_von


class SuchenAuftrag:
    # ---- Auftrag --------------------------------------------------------------------------------------------------------------------
    """Bildet aus den Feldern den Suchauftrag."""
    def auftrag(self):
        """Suchauftrag aus den Eingaben."""
        pl = self.platzhalter.isChecked()
        ein = lambda c: c.isChecked() and c.isEnabled()      # noqa: E731
        zeichen, absaetze = self._bedingungen(self.formate["suchen"])
        return G.suchangabe(self.suchfeld.text(), gross=self.gross.isChecked() or pl, ganz=ein(self.ganz), platzhalter=pl, praefix=ein(self.praefix),
                            suffix=ein(self.suffix), ohne_satzzeichen=ein(self.satzzeichen), ohne_leerzeichen=ein(self.leerzeichen),
                            zeichen=zeichen, absaetze=absaetze)

    def _bedingungen(self, f: dict) -> tuple:
        """Die Bedingungen an die Formatierung als (Schlüssel der passenden Zeichenformate, Ids der passenden Absätze); ``None``: keine Bedingung."""
        ed = self.get_editor()
        zp, ap = self._zeichen_bedingungen(f, ed), self._absatz_bedingungen(f, ed)
        zeichen = absaetze = None
        if zp:
            zeichen = frozenset(k for k, fmt in G.suche_zeichenformate(ed.kennung) if all(p(fmt) for p in zp)) if ed is not None else frozenset()
        if ap:
            absaetze = frozenset(b.id for b in G.suche_absaetze(ed.kennung) if all(p(b) for p in ap)) if ed is not None else frozenset()
        return zeichen, absaetze

    def _zeichen_bedingungen(self, f: dict, ed) -> list:
        """Bedingungen aus dem Zeichenformat."""
        aus = []
        if f.get("zeichen"):
            soll = dict(f["zeichen"])
            fam, gr = ed.standardschrift() if ed is not None else ("", 0.0)
            aus.append(lambda fmt: (lambda w: all(_gleich(w.get(k), v) for k, v in soll.items()))(aus_zeichen(fmt, fam, gr)))
        if f.get("hervor") is not None:
            an = f["hervor"]
            aus.append(lambda fmt: bool(fmt.get("marker")) == an)
        return aus

    def _absatz_bedingungen(self, f: dict, ed) -> list:
        """Bedingungen aus dem Absatzformat."""
        aus = []
        if f.get("absatz"):
            soll_a = dict(f["absatz"])
            aus.append(lambda b: (lambda w: all(_gleich(w.get(k), v) for k, v in soll_a.items()))(werte_von(ed, b)))
        if f.get("tabs"):
            soll_t = list(f["tabs"])
            aus.append(lambda b: all(any(abs(m - t[0]) < 0.6 for t in werte_von(ed, b)["tabs"]) for m in soll_t))
        if f.get("stil") and ed is not None:
            name = f["stil"]
            aus.append(lambda b: b.vorlage == name)
        return aus

    def _ersatz_formate(self):
        """Zeichenformat und Absatzformat (Wörterbücher des Dokumentenmodells) für „Ersetzen durch“ (aus „Format“ am Ersetzen-Feld)."""
        f = self.formate["ersetzen"]
        ed = self.get_editor()
        cf = None
        if f.get("zeichen_format") is not None or f.get("hervor") is not None:
            cf = dict(f["zeichen_format"]) if f.get("zeichen_format") is not None else {}
            if f.get("hervor") is True:
                cf["marker"] = HERVORHEBUNG_GELB
            elif f.get("hervor") is False:
                cf["marker"] = None
        absatz = None
        if f.get("absatz_format") is not None or f.get("tabs") or f.get("stil"):
            absatz = dict(f["absatz_format"]) if f.get("absatz_format") is not None else {}
            if f.get("tabs"):
                absatz["tabstopps"] = [[float(m), 0, ""] for m in f["tabs"]]
        return cf, absatz, f.get("stil") or None

    # ---- Suchen ---------------------------------------------------------------------------------------------------------------------
    def _bereich(self) -> tuple[int, int | None]:
        """Suchbereich."""
        return self.bereich if self.bereich is not None else (0, None)
