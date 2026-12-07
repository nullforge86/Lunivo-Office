"""Die Schreibhilfe: prüft im Hintergrund, hält den Stand, setzt Korrekturen ein.

Die Prüfung besitzt die Regeln, die Brücke den
Zustand — welche Fassung des Textes geprüft wurde, was angenommen oder
weggewinkt wurde. Ein spätes Ergebnis für einen längst geänderten Text wird
verworfen und neu angestoßen.
"""
from __future__ import annotations

import logging

from PySide6.QtCore import QObject, QRunnable, QThreadPool, QTimer, Signal

import re
from writer.anbindung import schalter as _autokorrektur_schalter, verfuegbar_aus_languagetool, Sprachpruefungsfehler, pruefe
from writer.anbindung import (verschieben, einsetzen, abstimmen, markieren, autokorrigiere, finde_probleme, gelernt as fundlib_gelernt, thema_aufnehmen,
    uebernimm_schreibweise, wort_muster, loesen, fund_aus_fund, wort_bekannt)
from writer.anbindung import pruefer_namen
from writer.anbindung import schmutz_abbilden, pruefbereich, lohnt
from writer.anbindung import faengt_an_mit, thema_woerter
from writer.ueberpruefung.korrektur import vorschlaege_fuer

_log = logging.getLogger("lunivo.proofing")
ART_REIHENFOLGE = {"fehler": 0, "tipp": 1, "hinweis": 2}



class _Signale(QObject):
    """Signale der Prüfläufe im Hintergrund."""
    fertig = Signal(int, list, object)


class _Lauf(QRunnable):
    """Prüft den Text im Hintergrund."""
    def __init__(self, rev: int, text: str, gelernt: dict, signale: _Signale, dokument, schalter: dict | None = None):
        """Baut _Lauf auf."""
        super().__init__()
        self.rev, self.text, self.gelernt, self.sig, self.dokument, self.schalter = rev, text, gelernt, signale, dokument, schalter

    def run(self):
        """Probleme suchen und melden."""
        try:
            funde = finde_probleme(self.text, self.gelernt, self.schalter)
        except Exception:        # Eine Prüfung, die abstürzt, darf das Schreiben nie stören
            _log.exception("Prüfung abgestürzt")
            funde = []
        try:
            self.sig.fertig.emit(self.rev, funde, self.dokument)
        except RuntimeError:
            pass                                      # Prüfdienst wurde beim Schließen bereits freigegeben


class Schreibassistent(QObject):
    """Prüft den Text beim Schreiben, zeigt Funde an und wendet Korrekturen an."""
    fundeGeaendert = Signal(list)         # sichtbare Funde (ohne die weggewinkten)
    status = Signal(str)
    schalterGeaendert = Signal(str, bool)  # „wellen“, „vorhersage“, „autokorr“ — aus der Seitenleiste oder den Optionen
    themaGeaendert = Signal(str)

    def __init__(self, settings, gelernt=None, parent=None):
        """Baut Schreibassistent auf."""
        super().__init__(parent)
        self.settings = settings
        self.gelernt = gelernt or fundlib_gelernt()
        self.editor = None
        self.funde: list = []
        self._funde_doc = None
        self._funde_rev = -1
        self._roh: list = []
        self._geprueft: dict[str, list[tuple[int, int]]] = {}   # Quelle → Bereiche, die sie vollständig geprüft hat
        self._pruef_laenge: int | None = None            # Länge des Textes, der gerade geprüft wird (für die Bereichsprüfung der Funde)
        self._weg: set[tuple] = set()
        self._alle_weg: set[str] = set()            # Wörter, die im ganzen Dokument in Ruhe bleiben (nur diese Sitzung)
        self._geprueft_rev = -1
        self._laeuft = False
        self._voll = False                          # liegt eine vollständige Prüfung des aktuellen Dokuments vor?
        self._schmutz: tuple[int, int] | None = None    # seit der letzten Prüfung geänderter Bereich
        self._region: tuple[int, int] | None = None     # Bereich der laufenden Teilprüfung (None = ganzer Text)
        self._doc = None
        self._pool = QThreadPool(self)
        self._pool.setMaxThreadCount(1)
        self._sig = _Signale()
        self._sig.fertig.connect(self._fertig)
        self._timer = QTimer(self)
        self._timer.setSingleShot(True)
        self._timer.setInterval(900)
        self._timer.timeout.connect(lambda: self.pruefen())
        self.thema = settings.thema()
        if self.thema != "egal":                       # Wörterbuch (~0,4 s) erst nach dem ersten Zeichnen des Fensters laden
            QTimer.singleShot(0, lambda t=self.thema: thema_aufnehmen(thema_woerter(t)))

    # ---- Schalter ---------------------------------------------------------
    def an(self, name: str) -> bool:
        """Wahr, wenn die Funktion eingeschaltet ist."""
        std = {"wellen": True, "vorhersage": True, "autokorr": True}.get(name, True)
        return self.settings.schalter(name, std)

    def setze(self, name: str, wert: bool) -> None:
        """Funktion ein- oder ausschalten."""
        self.settings.schalter_setzen(name, wert)
        if name == "wellen":
            if wert:
                self.pruefen(voll=True)
            elif self.editor is not None:
                self.editor.wellen_setzen([])
        an, aus = {
            "wellen": ("Rote Wellenlinien an — von Lunivo, beim Schreiben.",
                       "Rote Wellenlinien aus. Die Funde bleiben in der Seitenleiste."),
            "vorhersage": ("Wortvorhersage an — ab drei Buchstaben. Strg+1 bis Strg+6 nimmt einen Vorschlag.", "Wortvorhersage aus."),
            "autokorr": ("AutoKorrektur an.", "AutoKorrektur aus."),
        }.get(name, (f"{name.capitalize()} an.", f"{name.capitalize()} aus."))
        self.status.emit(an if wert else aus)
        self.schalterGeaendert.emit(name, bool(wert))

    def setze_thema(self, name: str) -> None:
        """Thema für die Vorschläge setzen."""
        self.thema = name
        self.settings.thema_setzen(name)
        if name != "egal":
            thema_aufnehmen(thema_woerter(name))
        self.themaGeaendert.emit(name)

    def ak_an(self, name: str) -> bool:
        """Wahr, wenn die Autokorrektur-Regel eingeschaltet ist."""
        return self.settings.schalter(name, _autokorrektur_schalter()[name][0])

    # ---- Anbindung an den Editor ---------------------------------------------
    def attach(self, editor) -> None:
        """Assistenten an den Editor binden."""
        doc = editor.kennung if editor is not None else None           # die Kennung des Dokuments: der Bezug aller Funde und Antworten
        if self.editor is editor and self._doc == doc:
            return
        if self.editor is not None:
            try:
                self.editor.textErsetzt.disconnect(self._geaendert)
            except (RuntimeError, TypeError):
                pass
        self.editor = editor
        self._doc = doc
        self._voll, self._schmutz, self._roh = False, None, []
        self._geprueft = {}
        if editor is not None:
            editor.textErsetzt.connect(self._geaendert)
        self._weg.clear()
        self._alle_weg.clear()                      # beim Wechsel des Dokuments fangen die Ausnahmen bei null an
        if editor is not None:
            editor.vorhersage = self.vorschlaege
            editor.autokorr = self.autokorr
            editor.kontext_hook = self.erweitere_menue
            self.anzeigen([])
            if editor.textlaenge() > 0:
                self._timer.start()
        else:
            self.anzeigen([])

    def _geaendert(self, pos: int, entfernt: int, hinzu: int) -> None:
        """Bereichs-Invalidierung: Funde hinter der Änderung verschieben, Funde an der Änderung verwerfen, Bereich merken."""
        self._geprueft = {}
        # Bereits angezeigte Funde gehören zum Textstand vor dieser Änderung.
        # Die Revision allein ist bei Undo-/Redo- und Dokumentwechselpfaden
        # kein ausreichender Identitätsnachweis.
        if self._funde_doc == self._doc:
            self._funde_rev = -1
        if not self._voll:
            return
        self._roh = verschieben(self._roh, pos, entfernt, hinzu)
        self._schmutz = schmutz_abbilden(self._schmutz, pos, entfernt, hinzu)

    def dokument_geaendert(self) -> None:
        """Nach Änderungen erneut prüfen lassen."""
        if self.editor is not None:
            self._timer.start()

    # ---- Prüfen --------------------------------------------------------------------
    def pruefen(self, zaehlen: bool = False, voll: bool = False) -> None:
        """zaehlen=True nur bei ausdrücklichem Prüfen (Knopf): dann zählt das Gedächtnis mit und es wird alles geprüft.
        voll=True erzwingt die Prüfung des ganzen Textes (Einstellungen oder Wörterbuch haben sich geändert)."""
        if zaehlen is not True:
            zaehlen = False
        if zaehlen:
            self._zaehlen = True
            voll = True
        ed = self.editor
        if ed is None:
            return
        if self._laeuft:
            self._timer.start()
            return
        doc = ed.kennung
        text = self._text()
        self._region = None
        if voll:
            self._voll, self._schmutz = False, None
        elif self._voll and self._schmutz is not None:
            von, bis = pruefbereich(text, *self._schmutz)
            if lohnt(len(text), von, bis):
                self._region = (von, bis)
            else:
                self._voll = False
        elif self._voll:
            self._zeigen()                               # nichts geändert — nichts zu prüfen
            return
        self._laeuft = True
        schalter = self.pruef_schalter()
        pruef_text = text[self._region[0]:self._region[1]] if self._region else text
        self._pruef_laenge = len(pruef_text)
        self._pool.start(_Lauf(ed.revision, pruef_text, self.gelernt.daten, self._sig, doc, schalter))

    def pruef_schalter(self) -> dict:
        """Die Schalter für `pruefung.finde_probleme`: Optionen der Rechtschreibung und je Prüfer „schreibhilfe/pruefer_<name>“."""
        schalter = {k: self.settings.get_bool(k, True) for k in ("rsGrossIgnorieren", "rsZahlenIgnorieren", "rsPfadeIgnorieren", "rsGrammatik")}
        for n in pruefer_namen():
            schalter["pruefer_" + n] = self.settings.pruefer_aktiv(n)
        return schalter

    def _fertig_veraltet(self, rev: int, doc) -> bool:
        """Der Text (oder das Dokument) hat sich seit dem Start der Prüfung geändert."""
        ed = self.editor
        return (doc is not None and (doc != self._doc or doc != ed.kennung)) or rev != ed.revision

    def _eigene_funde_uebernehmen(self, roh: list) -> None:
        """Eigene Funde (ganz oder nur die geprüfte Region) einsetzen; LanguageTool/KI gehen dabei nicht verloren."""
        fremd = [f for f in self._roh if f.quelle != "eigen"]
        if self._region is None:
            self._roh = self._abstimmen(loesen(roh + fremd) if fremd else roh)
            return
        von, bis = self._region
        eigene = einsetzen([f for f in self._roh if f.quelle == "eigen"], von, bis, roh)
        fremd = [f for f in fremd if f.bis <= von or f.von >= bis]
        self._roh = self._abstimmen(loesen(eigene + fremd) if fremd else eigene)   # ohne fremde Funde nichts auflösen: Satz-Hinweise überlappen Wort-Funde gewollt

    def _fertig(self, rev: int, roh: list, doc=None) -> None:
        """Ergebnis eines Prüflaufs übernehmen."""
        self._laeuft = False
        ed = self.editor
        if ed is None:
            return
        if self._fertig_veraltet(rev, doc):          # Text hat sich inzwischen geändert
            self._timer.start()
            return
        self._geprueft_rev = rev
        self._eigene_funde_uebernehmen(markieren(roh, "eigen", self._pruef_laenge))
        self._region, self._schmutz, self._voll = None, None, True
        if getattr(self, "_zaehlen", False):
            self._zaehlen = False
            self.gelernt.merke_gezeigt([f for f in self._roh if self._key(f) not in self._weg and f.alt.lower() not in self._alle_weg])
        n = ed.textlaenge()
        self._zeigen(f"{n} Zeichen geprüft, {len([f for f in self._roh if self._key(f) not in self._weg])} Funde.")

    def _abstimmen(self, funde: list) -> list:
        """Konsens zwischen den Quellen (``fund.abstimmen``) mit den gelernten Daten und dem Schalter der Gegenprobe."""
        return abstimmen(funde, self._geprueft, self.gelernt.daten["inRuhe"], self.gelernt.daten["woerter"],
                                 self.settings.konsens_gegenprobe())

    def _text(self) -> str:
        """Dokumenttext, je Dokumentrevision nur einmal gebildet (``dokumenttext`` kopiert das ganze Dokument)."""
        ed = self.editor
        if ed is None:
            return ""
        doc = ed.kennung
        rev = ed.revision
        zw = getattr(self, "_text_zw", None)
        if zw is None or zw[0] != doc or zw[1] != rev:
            zw = self._text_zw = (doc, rev, ed.dokumenttext())
        return zw[2]

    def _key(self, f) -> tuple:
        """Schlüssel eines Fundes samt Umgebung, um Ignoriertes wiederzuerkennen."""
        t = self._text()
        return (f.alt, f.neu, f.grund, t[max(0, f.von - 12):f.von])

    def _zeigen(self, meldung: str | None = None) -> None:
        """Sichtbare Funde anzeigen."""
        sichtbar = [f for f in self._roh if self._key(f) not in self._weg and f.alt.lower() not in self._alle_weg]
        sichtbar.sort(key=lambda f: (ART_REIHENFOLGE.get(f.art, 3), f.von))
        self.anzeigen(sichtbar)
        if meldung:
            self.status.emit(meldung)

    def anzeigen(self, funde: list) -> None:
        """Funde im Editor markieren."""
        self.funde = funde
        try:
            self._funde_doc = self.editor.kennung if self.editor is not None else None
            self._funde_rev = self.editor.revision if self.editor is not None else -1
        except RuntimeError:
            self._funde_doc, self._funde_rev = None, -1
        if self.editor is not None:
            self.editor.wellen_setzen(funde if self.an("wellen") else [])
        self.fundeGeaendert.emit(funde)

    def fund_aktuell(self, fund=None) -> bool:
        """Nur Karten/Funde der aktuellen Dokumentrevision dürfen Aktionen auslösen."""
        ed = self.editor
        try:
            doc = ed.kennung if ed is not None else None
            if doc is None or doc != self._funde_doc or ed.revision != self._funde_rev:
                return False
            return fund is None or any(f is fund for f in self.funde)
        except RuntimeError:
            return False

    # ---- Rechtsklick-Menü ------------------------------------------------------------------
    def funde_an(self, pos: int) -> list:
        """Funde an der Textstelle."""
        return [f for f in self.funde if f.von <= pos <= f.bis and f.von < f.bis]

    def _menue_vorschlaege(self, gefunden: list, wort) -> list:
        """(Text, Fund)-Paare: erst die Funde an der Stelle, dann Wörterbuch-/Klangvorschläge für ein unbekanntes Wort."""
        # auch bei Hinweisen („Textiler → Textil er“): was die Seitenleiste mit „Ändern“ anbietet
        vorschlaege: list = [(f.neu, f) for f in gefunden if f.neu]
        if not (wort and self.settings.vorschlaege_anzeigen()):
            return vorschlaege
        schon = {t for t, _f in vorschlaege}
        eigenes = (self.gelernt.daten.get("woerter") or {}).get(str(wort[0]).lower()) or ""
        for k in vorschlaege_fuer(wort[0], 6, eigenes):
            text = uebernimm_schreibweise(wort[0], k)
            if text not in schon:
                vorschlaege.append((text, fund_aus_fund(von=wort[1], bis=wort[2], alt=wort[0], neu=k,
                                                       wort_ebene=True, art="tipp", grund="Vorschlag")))
        return vorschlaege

    def _menue_aktionen(self, menu, gefunden: list, vorschlaege: list, wort) -> list:
        """Kopf, fette Vorschläge und die Ignorieren-/Wörterbuch-Aktionen als QActions."""
        from PySide6.QtGui import QAction, QFont
        neu = []
        if gefunden:
            k = QAction(gefunden[0].grund, menu); k.setEnabled(False); neu.append(k)
        for text, fund in vorschlaege:
            a = QAction(text, menu)
            f = a.font() if hasattr(a, "font") else QFont()
            f.setBold(True); a.setFont(f)
            a.triggered.connect(lambda _=False, fd=fund: self.aendern(fd))
            neu.append(a)
        ziel = gefunden[0] if gefunden else (vorschlaege[0][1] if vorschlaege else None)
        n1 = QAction("Einmal ignorieren", menu)
        n2 = QAction("Alle ignorieren", menu)
        if ziel is not None:
            n1.triggered.connect(lambda _=False, fd=ziel: self.lassen(fd))
            n2.triggered.connect(lambda _=False, fd=ziel: self.alle_ignorieren(fd.alt))
        else:
            n1.setEnabled(False); n2.setEnabled(False)
        neu += [n1, n2]
        if wort:
            n3 = QAction("Zum Wörterbuch hinzufügen", menu)
            n3.triggered.connect(lambda _=False, w=wort[0]: self.zum_woerterbuch(w))
            neu.append(n3)
        return neu

    def erweitere_menue(self, menu, pos: int) -> None:
        """Ein Kopf, ein Vorschlag je Möglichkeit, drei Aktionen — wie im Prüfbogen (Kontextmenü für Fehler-Aktionen)."""
        if self.editor is None:
            return
        gefunden = self.funde_an(pos)
        wort = self._wort_an(pos)
        vorschlaege = self._menue_vorschlaege(gefunden, wort)
        if not vorschlaege and not gefunden and not wort:
            return
        erste = menu.actions()[0] if menu.actions() else None
        for a in self._menue_aktionen(menu, gefunden, vorschlaege, wort):
            menu.insertAction(erste, a)
        menu.insertSeparator(erste)

    def _wort_an(self, pos: int):
        """(Wort, von, bis), wenn an der Stelle ein Wort steht, das das Wörterbuch nicht kennt."""
        text = self._text()
        for m in re.finditer(wort_muster(), text):
            if m.start() <= pos <= m.end():
                w = m.group(0)
                if len(w) > 1 and not wort_bekannt(w.lower()) and not self.gelernt.daten["inRuhe"].get(w.lower()):
                    return w, m.start(), m.end()
        return None

    def alle_ignorieren(self, wort: str) -> None:
        """Wort überall ignorieren."""
        self._alle_weg.add(wort.lower())
        self._zeigen()

    def zum_woerterbuch(self, wort: str) -> None:
        """Wort ins Wörterbuch aufnehmen."""
        self.gelernt.daten["inRuhe"][wort.lower()] = True
        self.gelernt.speichern()
        self.pruefen(voll=True)

    def ignorierte_wieder_pruefen(self) -> int:
        """Ignorierte Funde erneut prüfen."""
        n = len(self._weg) + len(self._alle_weg)
        self._weg.clear(); self._alle_weg.clear()
        self._zeigen()
        return n

    # ---- Gründlich prüfen (eigene Regeln + LanguageTool, wenn eingerichtet) -------------------
    def gruendlich(self) -> None:
        """Gründliche Prüfung, zusätzlich mit LanguageTool."""
        self.pruefen(voll=True)
        if not verfuegbar_aus_languagetool():
            self.status.emit("Gründlich: LanguageTool ist nicht eingerichtet — es gelten die eigenen Regeln. "
                             "Hinweise dazu: dokumentation/benutzerhandbuch/installation.md")
            return
        ed = self.editor
        if ed is None:
            return
        text = self._text()
        pool = QThreadPool.globalInstance()

        class _LT(QRunnable):
            """Hintergrundlauf für LanguageTool."""
            def __init__(self, sig, doc, rev):
                """Baut _LT auf."""
                super().__init__(); self.sig, self.doc, self.rev = sig, doc, rev

            def run(self):
                """Text mit LanguageTool prüfen und das Ergebnis melden."""
                try:
                    funde = list(pruefe(text))
                except Sprachpruefungsfehler as e:
                    try:
                        self.sig.fertig.emit(-1, [str(e)], self.doc)
                    except RuntimeError:
                        pass                          # Prüfdienst wurde beim Schließen bereits freigegeben
                    return
                try:
                    self.sig.fertig.emit(self.rev, funde, self.doc)
                except RuntimeError:
                    pass                              # Prüfdienst wurde beim Schließen bereits freigegeben

        self._lt_sig = _Signale()
        self._lt_sig.fertig.connect(self._lt_fertig)
        self.status.emit("LanguageTool prüft …")
        pool.start(_LT(self._lt_sig, ed.kennung, ed.revision))

    def _lt_ignorieren(self, rev: int, funde: list, doc) -> bool:
        """Antwort verwerfen (True): anderes Dokument, Fehlermeldung (mit Status) oder geänderter Text."""
        ed = self.editor
        if ed is None:
            return True
        try:
            aktuell = ed.kennung
        except RuntimeError:
            return True
        if doc is not None and (doc != self._doc or doc != aktuell):
            return True
        if rev == -1:
            self.status.emit(str(funde[0]) if funde else "LanguageTool-Fehler.")
            return True
        return rev != ed.revision

    def _lt_fertig(self, rev: int, funde: list, doc=None) -> None:
        """Funde von LanguageTool übernehmen."""
        if self._lt_ignorieren(rev, funde, doc):
            return
        ed = self.editor
        vorher = len(self._roh)
        # Konflikte nach Konfidenz, Art und Quelle auflösen: ein sicherer eigener Fund wird nicht von LanguageTool überschrieben
        laenge = ed.textlaenge()
        self._geprueft["languagetool"] = [(0, laenge)]
        self._roh = self._abstimmen(loesen([f for f in self._roh if f.quelle != "languagetool"]
                                                   + markieren(funde, "languagetool", laenge)))
        lt = len([f for f in self._roh if f.quelle == "languagetool"])
        self._zeigen(f"Gründlich geprüft: {lt} zusätzliche Hinweise von LanguageTool ({vorher} eigene Funde vorher).")

    @staticmethod
    def _ki_roh(text: str, vorschlaege: list) -> list:
        """KI-Vorschläge als Fund-Dicts, der Reihe nach im Text verortet; nicht auffindbare entfallen."""
        pos, roh = 0, []
        for v in vorschlaege or []:
            alt = str(v.get("alt") or "")
            von = text.find(alt, pos) if alt else -1
            if von < 0:
                continue
            pos = von + len(alt)
            neu = v.get("neu") or None
            d = {"von": von, "bis": pos, "alt": alt, "neu": neu, "grund": str(v.get("grund") or ""),
                 "art": "tipp" if neu else "hinweis", "wortEbene": False, "stelle": alt}
            if v.get("konfidenz") is not None:
                d["konfidenz"] = v["konfidenz"]
            roh.append(d)
        return roh

    def ki_fertig(self, rev: int, vorschlaege: list, dokument=None) -> int:
        """KI-Vorschläge übernehmen; Antworten für ein gewechseltes oder geändertes Dokument verwerfen."""
        ed = self.editor
        if ed is None or (dokument is not None and dokument != ed.kennung) or rev != ed.revision:
            return 0
        ki = markieren(self._ki_roh(self._text(), vorschlaege), "ki", ed.textlaenge())
        if vorschlaege:
            self._geprueft["ki"] = [(0, ed.textlaenge())]
        self._roh = self._abstimmen(loesen([f for f in self._roh if f.quelle != "ki"] + ki))
        n = len([f for f in self._roh if f.quelle == "ki"])
        self._zeigen(f"{n} Vorschläge der KI.")
        return n

    # ---- Annehmen / weglassen ----------------------------------------------------------
    def aendern(self, fund) -> bool:
        # Wort-Vorschläge aus dem Rechtsklick-Menü entstehen live am Text und stehen nicht in ``funde``; ``bereich_ersetzen(erwartet=…)`` schützt sie.
        """Fund im Text korrigieren."""
        ed = self.editor
        if ed is None or not (fund.wort_ebene or self.fund_aktuell(fund)) or not fund.neu and fund.art == "hinweis":
            self.status.emit("Dieser Fund ist veraltet — bitte das Dokument neu prüfen.")
            return False
        if not ed.bereich_ersetzen(fund.von, fund.bis, fund.neu or "", erwartet=fund.alt):
            self.status.emit("Der Text hat sich an dieser Stelle geändert — bitte neu prüfen.")
            return False
        if fund.quelle == "ki":
            self.gelernt.ki_vermerken(fund.konfidenz if fund.konfidenz is not None else 0.5, True)
        else:
            self.gelernt.gewaehlt(fund)
        self.pruefen(voll=self.gelernt.wort_ebene(fund))
        return True

    def lassen(self, fund: dict) -> None:
        """Fund ignorieren."""
        if not self.fund_aktuell(fund):
            self.status.emit("Dieser Fund ist veraltet — bitte das Dokument neu prüfen.")
            return
        if getattr(fund, "quelle", None) == "ki":
            self.gelernt.ki_vermerken(fund.konfidenz if fund.konfidenz is not None else 0.5, False)
        self._weg.add(self._key(fund))
        self._zeigen()

    def alle_aendern(self) -> int:
        """Alle Funde korrigieren."""
        if not self.fund_aktuell():
            self.status.emit("Die Funde sind veraltet — bitte das Dokument neu prüfen.")
            return 0
        n = 0
        for f in sorted((f for f in self.funde if f.art == "fehler" and f.neu), key=lambda f: -f.von):
            if self.editor.bereich_ersetzen(f.von, f.bis, f.neu, erwartet=f.alt):
                self.gelernt.gewaehlt(f)
                n += 1
        self.pruefen(voll=True)
        return n

    # ---- Vorhersage und AutoKorrektur (vom Editor aufgerufen) --------------------------
    def vorschlaege(self, anfang: str) -> list[str]:
        """Wortvorschläge zum Wortanfang."""
        if not self.an("vorhersage"):
            return []
        return faengt_an_mit(anfang, 8, self.gelernt.daten, thema_woerter(self.thema))

    def autokorr(self, text_vor_cursor: str) -> str:
        """Autokorrektur auf den Text vor der Schreibmarke anwenden."""
        if not self.an("autokorr"):
            return text_vor_cursor
        return autokorrigiere(text_vor_cursor, {name: self.ak_an(name) for name in _autokorrektur_schalter()})
