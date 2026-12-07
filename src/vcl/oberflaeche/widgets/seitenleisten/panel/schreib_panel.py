"""Bereich „Schreibhilfe“ der Seitenleiste: die Karten für Funde, Vorschläge und Hinweise."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.farben import eigenschaft

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QLabel, QPushButton

from vcl.oberflaeche.widgets.bausteine.zustaende import FlussLayout
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.rahmen import rahmen_rahmen as rahmen

from vcl.oberflaeche.widgets.bausteine.schrift import md_escape, md_label, text_label, marke_faerben
import vcl.oberflaeche.widgets.bausteine.symbole as symbole

import re

from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.bausteine.farben import als_karte
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_label
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_NORMAL, ICON_GROSS, PADDING_MARKE, RADIUS_MARKE, RAND_FUNDKARTE, RAND_KEIN, RAND_VORSCHLAGKARTE, SCHRIFT_KLEIN, SCHRIFT_LISTE
from writer.anbindung import verfuegbar_aus_vorlesen, lies_vor
_LAUF = re.compile(r"(.)\1{5,}")


def kurz(text: str) -> str:
    """Lange gleiche Zeichenfolgen (viele Leerzeichen hintereinander) kurz zeigen: „␣×34“ — sonst wird die Karte breiter als die Seitenleiste."""
    return _LAUF.sub(lambda m: f"{m.group(1)}×{len(m.group(0))}", text)


def farbe_je_art() -> dict:
    """Farbe je Fundart."""
    return {"fehler": Farbe.ORANGE, "tipp": Farbe.AUSWAHL, "hinweis": Farbe.GRAU}


# Marke oben auf der Karte: Schrift, Hintergrund (nach der Vorlage der ersten Fassung)
def _marken() -> dict:
    """Beschriftung und Farben der Marken."""
    return {"fehler": ("SICHER FALSCH", Farbe.WARNUNG_HELL, Farbe.TINTE_DUNKEL), "tipp": ("KOMMT DRAUF AN", Farbe.AKZENT, Farbe.AUF_AKZENT),
            "hinweis": ("NUR ZUM NACHDENKEN", Farbe.GRAU, Farbe.AUF_AKZENT),
            "ki": ("KI-VORSCHLAG", Farbe.AKZENT_HELL, Farbe.TINTE_DUNKEL)}   # dunkle Schrift auf Hellblau: Kontrast ca. 5 : 1


def marke(art: str, quelle: str = "") -> QLabel:
    """Marke eines Funds."""
    marken = _marken()
    text, grund, schrift = marken["ki"] if quelle == "ki" else marken.get(art, marken["hinweis"])
    m = QLabel(text)
    marke_faerben(m, grund, schrift, "border: none; border-radius: " f"{RADIUS_MARKE}" "px; padding: " f"{PADDING_MARKE}" "; font-size: " f"{SCHRIFT_KLEIN}" "pt; font-weight: 700; letter-spacing: 0.5px;")
    return m


class FundKarte(QFrame):
    """Karte eines Funds der Schreibhilfe."""
    def __init__(self, fund, assistent, parent=None, dienst=None):
        """Baut FundKarte auf."""
        super().__init__(parent)
        self.fund, self.a, self.d = fund, assistent, dienst
        self.setObjectName("FundKarte")
        als_karte(self, "ki" if fund.quelle == "ki" else "karte")
        v = _spalte("karte", self)
        kopf = FlussLayout(6)
        kopf.addWidget(marke(fund.art, fund.quelle))
        v.addLayout(kopf)
        if fund.art != "hinweis" and fund.neu:
            t = md_label(f"~~{md_escape(kurz(fund.zeige_alt))}~~  →  **{md_escape(kurz(fund.zeige_neu))}**")
        else:
            t = text_label(f"„{kurz(fund.zeige_alt)[:80]}“" if fund.alt else "")
        eigenschaft(t, rolle="listentext")
        v.addWidget(t)
        g = hinweis_label(fund.grund, klein=True, zusatz="border: none; background: transparent;")
        v.addWidget(g)
        z = FlussLayout(6)
        z.addWidget(knopf("standard", "Zeigen", aktion=self._zeigen))
        if fund.art != "hinweis" and fund.neu:
            z.addWidget(knopf("standard", "Ändern", aktion=lambda: self.a.aendern(self.fund)))
        if verfuegbar_aus_vorlesen():                                        # gleich neben den anderen Knöpfen: immer sichtbar
            z.addWidget(knopf("standard", symbol="vorlesen", symbolgroesse="gross", hand=True, tooltip="Das Wort anhören", name="Das Wort anhören",
                              aktion=self._hoeren))
        if fund.art == "hinweis" and fund.stelle and dienst is not None and fund.quelle != "ki":           # ein Hinweis auf einen Satz: die KI macht einen Vorschlag
            self.vorschlag_knopf = knopf("standard", "Vorschlag", name="Vorschlag", aktion=self._vorschlag_holen,
                                         tooltip="Die KI schreibt den Satz kürzer — Sie nehmen es an oder verwerfen es")
            z.addWidget(self.vorschlag_knopf)
        self._aktionen = z
        for k in self.findChildren(QPushButton):
            pass
        v.addLayout(z)
        # Der Vorschlag der KI, erst sichtbar, wenn er da ist
        self.vorschlag_feld = rahmen("flach"); eigenschaft(self.vorschlag_feld, rolle="transparent")
        vv = _spalte("standard", self.vorschlag_feld)
        self.vorschlag_text = QLabel(); self.vorschlag_text.setWordWrap(True); eigenschaft(self.vorschlag_text, rolle="listentext_fett")
        vv.addWidget(self.vorschlag_text)
        vz = FlussLayout(6)
        self.annehmen = knopf("standard", "Annehmen", aktion=self._annehmen)
        self.verwerfen = knopf("standard", "Verwerfen", aktion=self._verwerfen)
        for k in (self.annehmen, self.verwerfen):
            vz.addWidget(k)
        vv.addLayout(vz)
        self.vorschlag_feld.hide()
        v.addWidget(self.vorschlag_feld)

    def _vorschlag_holen(self):
        """KI-Vorschlag anfordern."""
        self.vorschlag_knopf.setEnabled(False); self.vorschlag_knopf.setText("Die KI schreibt …")
        self.d.satz_vorschlag(self.fund, self._vorschlag_da)
        if not self.d.beschaeftigt:                       # es kam nicht zum Lauf (kein Modell, kein Text): der Knopf bleibt bedienbar
            self.vorschlag_knopf.setEnabled(True); self.vorschlag_knopf.setText("Vorschlag")

    def _vorschlag_da(self, v: dict):
        """Vorschlag anzeigen."""
        try:
            self._v = v
            self.vorschlag_text.setText(v["neu"])
            self.vorschlag_feld.show()
            self.vorschlag_knopf.hide()
        except RuntimeError:                                 # die Karte gibt es nicht mehr (die Funde wurden inzwischen neu geholt)
            pass

    def _annehmen(self):
        """Vorschlag übernehmen."""
        if self.d.vorschlag_einsetzen(self._v):
            self.d.assistant.gelernt.ki_vermerken(self._v.get("konfidenz", 0.5), True)
            self.a.pruefen(voll=True)                        # der Hinweis verschwindet, wenn der Satz kürzer ist

    def _verwerfen(self):
        """Fund verwerfen."""
        if not self.a.fund_aktuell(self.fund):
            self.d.status.emit("Dieser Fund ist veraltet — die Lernstatistik wurde nicht verändert.")
            self.vorschlag_feld.hide()
            return
        self.d.assistant.gelernt.ki_vermerken(self._v.get("konfidenz", 0.5), False)
        self.vorschlag_feld.hide()
        self.vorschlag_knopf.setEnabled(True); self.vorschlag_knopf.setText("Vorschlag"); self.vorschlag_knopf.show()

    def _zeigen(self):
        """Fundstelle im Dokument zeigen."""
        if not self.a.fund_aktuell(self.fund):
            return
        ed = self.a.editor
        if ed is not None:
            ed.bereich_waehlen(self.fund.von, self.fund.bis)
            ed.fokus_setzen()

    def _hoeren(self):
        """Text vorlesen."""
        f = self.fund
        lies_vor(f.zeige_neu if f.art != "hinweis" and f.neu else f.zeige_alt)

    def mousePressEvent(self, e):
        """Reagiert auf das Drücken einer Maustaste."""
        self._zeigen()
        super().mousePressEvent(e)


class VorschlagKarte(QFrame):
    """Karte eines Änderungsvorschlags."""
    def __init__(self, v: dict, dienst, panel):
        """Baut VorschlagKarte auf."""
        super().__init__()
        self.v, self.d, self.p = v, dienst, panel
        self.setObjectName("VorschlagKarte")
        als_karte(self, "karte")
        lay = _spalte("panel", self)
        sicher = f" · Sicherheit {round(v['konfidenz'] * 100)} %" if "konfidenz" in v else ""
        g = hinweis_label(v.get("grund", "") + sicher, klein=True)
        t = md_label(f"~~{md_escape(v['alt'])}~~\n\n**{md_escape(v['neu'])}**")
        lay.addWidget(g); lay.addWidget(t)
        z = FlussLayout(6)
        b1 = knopf("standard", "Annehmen", aktion=self._einsetzen)
        b2 = knopf("standard", "Verwerfen", aktion=self._lassen)
        for k in (b1, b2):
            z.addWidget(k)
        lay.addLayout(z)

    def _lassen(self):
        """Vorschlag ablehnen."""
        if not self.d.vorschlag_aktuell(self.v):
            self.d.status.emit("Das Dokument wurde gewechselt oder geändert — der KI-Vorschlag ist veraltet. Die Lernstatistik wurde nicht verändert.")
            self._weg()
            return
        self.d.assistant.gelernt.ki_vermerken(self.v.get("konfidenz", 0.5), False)
        self._weg()

    def _einsetzen(self):
        """Vorschlag einsetzen."""
        if self.d.vorschlag_einsetzen(self.v):
            self.d.assistant.gelernt.ki_vermerken(self.v.get("konfidenz", 0.5), True)
            self._weg()

    def _weg(self):
        """Karte entfernen."""
        self.hide(); self.setParent(None); self.deleteLater()


class HinweisKarte(QFrame):
    """Antworten, die den Text nicht ersetzen sollen (Zusammenfassung, Analyse)."""
    def __init__(self, titel, text, cent, fenster, panel):
        """Baut HinweisKarte auf."""
        super().__init__()
        self.text, self.w = text, fenster
        self._editor = fenster.current_editor()
        try:
            self._dokument = self._editor.kennung if self._editor is not None else None
            self._revision = self._editor.revision if self._editor is not None else -1
        except RuntimeError:
            self._dokument, self._revision = None, -1
        self.setObjectName("HinweisKarte")
        als_karte(self, "karte")
        lay = _spalte("standard", self)
        t = text_label(titel, fett=True, umbruch=False)
        body = text_label(text, auswaehlbar=True)
        lay.addWidget(t); lay.addWidget(body)
        z = FlussLayout(6)
        for name, fn in (("Kopieren", self._kopieren), ("Am Ende einfügen", self._ende), ("Schließen", self._weg)):
            z.addWidget(knopf("standard", name, aktion=fn))
        lay.addLayout(z)

    def _kopieren(self):
        """Text kopieren."""
        from PySide6.QtWidgets import QApplication
        QApplication.clipboard().setText(self.text)

    def _ende(self):
        """Text am Dokumentende einfügen."""
        e = self.w.current_editor()
        try:
            if (e is None or e is not self._editor or e.kennung != self._dokument
                    or e.revision != self._revision):
                self.w.statusBar().showMessage("Das Dokument wurde gewechselt oder geändert — das Ergebnis wurde nicht eingefügt.", 6000)
                return
            ende = len(e.rohtext())
            e.bereich_ersetzen(ende, ende, "\n" + self.text)           # als neuer Absatz am Ende des Dokuments
        except RuntimeError:
            self.w.statusBar().showMessage("Das ursprüngliche Dokument ist nicht mehr verfügbar — das Ergebnis wurde nicht eingefügt.", 6000)

    def _weg(self):
        """Karte entfernen."""
        self.hide(); self.setParent(None); self.deleteLater()
