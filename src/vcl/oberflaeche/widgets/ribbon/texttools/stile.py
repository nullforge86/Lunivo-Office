"""Texttools ▸ WordArt-Stile, Textfüllung, Textkontur und Texteffekte des markierten Textobjekts."""
from __future__ import annotations

from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QColor, QPainter, QPixmap

from vcl.oberflaeche.widgets.menues.auswahl import FarbPalette
from vcl.oberflaeche.widgets.bausteine.farben import KACHEL_GRUND, Farbe
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe, VoreinstellungMenue
from writer.anbindung import wordart_vorlagen
from writer.werkzeugleisten.texttools import STRICHE, WA_STILKACHELN
from vcl.oberflaeche.rendering import wordart as WE, wordart as textfx
from vcl.oberflaeche.widgets.menues.auswahl import RasterAuswahl


class TextToolsStile:
    """Befehle „Stile“ des Reiters „Textwerkzeuge“."""
    def ttStil(self, nr: int):
        """WordArt-Formatvorlage (0–14) auf das markierte WordArt anwenden; die Textfüllung, Kontur und Effekte setzen sich neu."""
        self._wa_set(vorlage=int(nr), fuell=None, kontur=None, kontur_breite=None, effekt=None)

    def galerie_ttWordartStile(self):
        """Galerie der WordArt-Stile."""
        kacheln = [(wordart_vorlagen()[i][0], self._wa_kachel(i), lambda i=i: self.ttStil(i)) for i in WA_STILKACHELN]
        return {"kacheln": kacheln, "menue": self.menue_ttStile(), "name": "WordArt-Stile"}

    @staticmethod
    def _wa_kachel(i: int) -> QPixmap:
        """Kachel eines WordArt-Stils."""
        pm = QPixmap(QSize(40, 40)); pm.fill(QColor(KACHEL_GRUND))              # heller Kachelgrund: auch das schwarze „A“ ist im dunklen Thema zu sehen
        img = WE.wordart_bild("A", vorlage=i, pt=80).scaled(34, 34, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        p = QPainter(pm); p.setRenderHint(QPainter.Antialiasing)
        p.drawImage((40 - img.width()) // 2, (40 - img.height()) // 2, img)
        p.end()
        return pm

    def menue_ttStile(self):
        """Alle 15 Stile als „A“ auf hellem Grund (wie das Menü neben Einfügen ▸ WordArt), wirkt auf das markierte WordArt."""
        m = RasterAuswahl(self.w, titel="Formatvorlage", spalten=5, groesse=QSize(40, 40))
        for i, (name, *_r) in enumerate(wordart_vorlagen()):
            pm = QPixmap(QSize(40, 40)); pm.fill(QColor(KACHEL_GRUND))
            p = QPainter(pm); p.setRenderHint(QPainter.Antialiasing)
            img = WE.wordart_bild("A", vorlage=i, pt=80).scaled(34, 34, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            p.drawImage((40 - img.width()) // 2, (40 - img.height()) // 2, img); p.end()
            m.kachel(str(i), name, pm).setCheckable(False)
        m.gewaehlt.connect(lambda schl: self.ttStil(int(schl)))
        return m

    def menue_ttTextfuellung(self):
        """Klappe „Textfüllung“."""
        m = FarbPalette(self.w, keine_text="Keine Füllung", titel="Textfüllung")
        m.gewaehlt.connect(lambda c: self._wa_set(fuell=c.name() if c is not None else ""))
        return m

    def menue_ttTextkontur(self):
        """Klappe „Textkontur“."""
        m = FarbPalette(self.w, keine_text="Keine Kontur", titel="Textkontur")
        m.gewaehlt.connect(lambda c: self._wa_set(kontur=c.name() if c is not None else "", **({} if c is None else {"kontur_breite": self._wa().get("kontur_breite") or 1.5})))
        m.addSeparator()
        st = m.untermenue("Linienstärke")
        for w in STRICHE:
            st.eintrag(f"{w:g} pt".replace(".", ","), lambda w=w: self._wa_set(kontur_breite=w, kontur=self._wa().get("kontur") or Farbe.SCHWARZ))
        return m

    def menue_ttTexteffekte(self):
        """Klappe „Texteffekte“."""
        return self._effekt_menue(lambda **t: self._wa_effekt(**t), "effekt")

    def _wa_effekt(self, **teile):
        """Texteffekt setzen."""
        alt = dict(self._wa().get("effekt") or {})
        for k, v in teile.items():
            if v is None:
                alt.pop(k, None)
            else:
                alt[k] = v
        self._wa_set(effekt=alt or None)

    def _effekt_menue(self, setzen, _schl):
        """Schatten, Spiegelung und Leuchteffekt mit Bildchen (wie bei Start ▸ Texteffekte); ``setzen(**teil)`` schreibt den Teil."""
        m = MenueListe()

        def untermenue(titel, keine):
            """Untermenü eines Effekts."""
            u = VoreinstellungMenue(m, keine=keine); u.setTitle(titel); m.addMenu(u)
            return u
        sc = untermenue("Schatten", ("Kein Schatten", textfx.voreinstellung_icon({})))
        sv = textfx.schatten_vorgaben()
        for abschnitt in ("Außen", "Innen", "Perspektive"):
            sc.abschnitt(abschnitt, [(str(i), textfx.voreinstellung_icon({"schatten": s}), n) for i, (a, n, s) in enumerate(sv) if a == abschnitt], 3)
        sc.gewaehlt.connect(lambda k: setzen(schatten=sv[int(k)][2] if k else None))
        sp = untermenue("Spiegelung", ("Keine Spiegelung", textfx.voreinstellung_icon({})))
        rv = textfx.reflektion_vorgaben()
        sp.abschnitt("Spiegelungsvarianten", [(str(i), textfx.voreinstellung_icon({"reflektion": r}), n) for i, (n, r) in enumerate(rv)], 3)
        sp.gewaehlt.connect(lambda k: setzen(reflektion=rv[int(k)][1] if k else None))
        le = untermenue("Leuchteffekt", ("Kein Leuchteffekt", textfx.voreinstellung_icon({})))
        lv = textfx.leuchten_vorgaben()
        le.abschnitt("Leuchtvarianten", [(str(i), textfx.voreinstellung_icon({"leuchten": g}), n) for i, (n, g) in enumerate(lv)], 6)
        le.gewaehlt.connect(lambda k: setzen(leuchten=lv[int(k)][1] if k else None))
        return m
