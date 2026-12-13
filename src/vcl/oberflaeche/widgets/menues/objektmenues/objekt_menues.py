"""Die Popups für ein markiertes Bild oder eine Form: Formstile, Füllung, Kontur (wie in der Vorlage).

    FuellMenue()    → gewaehlt(QColor | None), verlauf_gewaehlt(QColor), muster_gewaehlt(str)
    KonturMenue()   → gewaehlt(QColor | None), breite_gewaehlt(float pt), strich_gewaehlt(str), weitere_linien()
    formstile()     → RasterAuswahl mit 6 × 7 Stilen (Raster aus vcl/oberflaeche/rendering/formen/bedienung/formen_stile.py); gewaehlt(Schlüssel); ``formstil_werte(schluessel)`` übersetzt in Füllung und Kontur
    wordart_stile_klappe(parent, waehlen) → die WordArt-Vorlagen mit Farbpunkten; ``waehlen(nummer, füllfarbe oder None)``

Die Menüs bauen auf den vorhandenen Bausteinen auf (``FarbPalette``, ``RasterAuswahl``, ``Linie``, ``muster``) und ändern nichts am Objekt:
sie melden die Wahl, ``vcl/oberflaeche/rendering/formen/bildbearbeitung/bildlayout.py`` schreibt sie ins Bild.
"""
from __future__ import annotations

from PySide6.QtCore import QPointF, QRectF, QSize, QSizeF, Qt, Signal
from PySide6.QtGui import QColor, QIcon, QPainter, QPen, QPixmap
from PySide6.QtWidgets import QMenu

from vcl.oberflaeche.widgets.bausteine.felder import FarbPunkte
from vcl.oberflaeche.widgets.bausteine.farben import KACHEL_GRUND
from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_WORDART_KLAPPE_KACHEL, PT_WORDART_KACHEL, SPALTEN_WORDART_KLAPPE
from vcl.oberflaeche.rendering.wordart import wordart_vorlage_bild
from writer.anbindung import wordart_vorlagen

import vcl.oberflaeche.rendering.formen.flaechen as M
import writer.funktionen.objekte as MW
from writer.anbindung import linienbreiten
from vcl.oberflaeche.rendering.formen.flaechen import Linie
from vcl.oberflaeche.widgets.menues.auswahl import FarbPalette
from vcl.oberflaeche.widgets.menues.objektmenues.linien import linien_menue_zeile, linien_symbol
from vcl.oberflaeche.widgets.menues.auswahl import RasterAuswahl
import vcl.oberflaeche.widgets.bausteine.symbole as symbole

from writer.anbindung import objekt_striche                        # die eine Liste der Strichlinien (vcl/oberflaeche/rendering/formen/linie.py)
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
from vcl.oberflaeche.widgets.bausteine.abstaende import ANTEIL_STIFT_FORMSTIL, STIFT_FORMSTIL_MAX
from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_FORMSTIL_KLAPPE_KACHEL, SPALTEN_FORMSTIL_KLAPPE
from vcl.oberflaeche.widgets.bausteine.abstaende import RADIUS_ZEICHNUNG_GROSS
from vcl.oberflaeche.widgets.bausteine.abstaende import DROPDOWN_INNEN_OBJEKT, GROESSE_SPALTENRASTER_KACHEL, GROESSE_STRICHART_MENUEBILD, GROESSE_STRICHART_MENUESYMBOL, GROESSE_TEXTUR_MUSTER_KACHEL, GROESSE_VERLAUF_KACHEL, ICON_NORMAL
from vcl.oberflaeche.rendering.formen.bedienung import formstil


def _linien_symbol(art: str, breite: float, groesse: QSize = QSize(*GROESSE_STRICHART_MENUEBILD)) -> QIcon:
    """Symbol einer Linie im Menü."""
    return linien_symbol(art, groesse, Farbe.TINTE, breite)                # der vorhandene Baustein


from vcl.oberflaeche.rendering.formen.flaechen import textur_bild as _textur  # noqa: E402
from writer.anbindung import zeilen, spalten as _formen_stile_daten_spalten
from vcl.oberflaeche.widgets.objektwerkzeuge.freiobjekte import art_gewaehlt


TEXTUREN = [("papier", "Papier"), ("granit", "Granit"), ("holz", "Holz"), ("stoff", "Stoff"), ("marmor", "Marmor"), ("sand", "Sand")]


def graduell_pixmap(dunkel: str, hell: str, w: int = 34, h: int = 24) -> QPixmap:
    """Farbverlauf als Bild."""
    from PySide6.QtGui import QLinearGradient
    pm = QPixmap(w, h); p = QPainter(pm)
    g = QLinearGradient(0, 0, 0, h); g.setColorAt(0, QColor(hell)); g.setColorAt(1, QColor(dunkel))
    p.fillRect(pm.rect(), g); p.end()
    return pm


class FuellMenue(FarbPalette):
    """Füllung wie in der Vorlage: Keine Farbe · Thema-Farben · Standard-Farben · Farbverlauf · Automatisch · Weitere Füllfarben · Pipette ·
    Graduell · Textur · Muster · Bild."""
    muster_gewaehlt = Signal(str)
    graduell_gewaehlt = Signal(str, str)        # dunkle, helle Farbe
    textur_gewaehlt = Signal(str)
    bild_gewaehlt = Signal()
    weitere_fuellung = Signal(str)              # „verlauf“, „textur“, „muster“: die Seitenleiste „Formatierung“ mit dieser Füllungsart öffnen

    def __init__(self, parent=None, start=None):
        """Baut FuellMenue auf."""
        super().__init__(parent, keine_text="Keine Farbe", start=start, titel="Füllfarbe", verlauf=True, verlauf_titel="Farbverlauf",
                         weitere_text="Weitere Füllfarben(M)…", automatisch="Automatisch", zuletzt=False)
        self.addSeparator()
        self._raster_untermenue("Graduell", "verlauf", "Weitere Farbverläufe…", [
            (f"{d}|{h}", "Graduell", graduell_pixmap(d, h)) for d, h in Farbe.GRADUELL], QSize(*GROESSE_VERLAUF_KACHEL), 4,
            lambda k: self.graduell_gewaehlt.emit(*k.split("|")))
        self._raster_untermenue("Textur", "textur", "Weitere Texturen…", [(k, n, _textur(k, 30)) for k, n in TEXTUREN], QSize(*GROESSE_TEXTUR_MUSTER_KACHEL), 6,
                                self.textur_gewaehlt.emit)
        muster = [(k, n, M.kachel(k, Farbe.TINTE, Farbe.WEISS).scaled(30, 30)) for k, n, _o in MW.muster_vorlagen() if k != "loeschen"]
        self._raster_untermenue("Muster(N)", "muster", "Weitere Muster…", muster, QSize(*GROESSE_TEXTUR_MUSTER_KACHEL), 8, self.muster_gewaehlt.emit)
        self.eintrag("Bild(P)", lambda: (self.close(), self.bild_gewaehlt.emit()), symbol=symbole.symbolbild("image", ICON_NORMAL))

    def _raster_untermenue(self, text: str, art: str, weitere: str, kacheln: list, groesse: QSize, spalten: int, gewaehlt) -> RasterAuswahl:
        """Ein Untermenü mit Kacheln (Graduell, Textur, Muster) und darunter „Weitere …“, das die Seitenleiste „Formatierung“ öffnet."""
        r = RasterAuswahl(self, spalten=spalten, groesse=groesse)
        for schl, name, bild in kacheln:
            r.kachel(schl, name, bild)
        r.gewaehlt.connect(lambda k: (self.close(), gewaehlt(k)))
        r.fuss(weitere, lambda: (self.close(), self.weitere_fuellung.emit(art)))
        self.einhaengen(text, r, QIcon(kacheln[0][2].scaled(16, 16)))                 # wie in der Vorlage: ein kleines Muster vor dem Eintrag
        return r

    def _untermenue(self, text: str, icon: str) -> QMenu:
        """Untermenü anlegen."""
        m = self.untermenue(text)
        return m

    @staticmethod
    def _einsetzen(menue: QMenu, inhalt: RasterAuswahl) -> None:
        """Das Raster steht als Inhalt des Untermenüs."""
        menue.widget(inhalt._wid)


class KonturMenue(FarbPalette):
    """Kontur wie in der Vorlage: Keine Linie · Thema-Farben · Standard-Farben · Farbverlauf · Weitere Linienfarben · Pipette · Linienart ▸ · Strichart ▸ · Pfeilart ▸."""
    breite_gewaehlt = Signal(float)
    strich_gewaehlt = Signal(str)
    weitere_linien = Signal()

    def __init__(self, parent=None, start=None):
        """Baut KonturMenue auf."""
        super().__init__(parent, keine_text="Keine Linie", start=start, titel="Linienfarbe", verlauf=True, verlauf_titel="Farbverlauf",
                         weitere_text="Weitere Linienfarben(M)…", zuletzt=False)
        self.verlauf_gewaehlt.connect(self.gewaehlt)               # in der Kontur ist der „Farbverlauf“ eine Reihe Farben
        self.addSeparator()
        art = self.untermenue("Linienart(W)"); art.setIcon(symbole.symbolbild("linie", ICON_NORMAL))
        for b in linienbreiten():                                    # „0,25 pt.“ und die Linie in dieser Stärke, wie in der Vorlage
            linien_menue_zeile(art, f"{b:g}".replace(".", ",") + " pt.", "einfach", b, lambda b=b: self.breite_gewaehlt.emit(b))
        art.addSeparator()
        art.eintrag("Weitere Linien(M)…", self.weitere_linien.emit)
        strich = self.untermenue("Strichart"); strich.setIcon(_linien_symbol("gestrichelt", 1.5, QSize(*GROESSE_STRICHART_MENUESYMBOL)))
        for schl, _name in objekt_striche():                            # nur die Linie in ihrer Art, ohne Text — alle Strichlinien des Bausteins ``Linie``
            linien_menue_zeile(strich, "", schl, 1.5, lambda s=schl: self.strich_gewaehlt.emit(s))
        pfeil = self.untermenue("Pfeilart"); pfeil.setIcon(symbole.symbolbild("linie", ICON_NORMAL)); pfeil.setEnabled(False)                # wie in der Vorlage: nur für Linien und Pfeile, nicht für Bilder


# ---- Formstile (das eine Raster: vcl/oberflaeche/rendering/formen/bedienung/formen_stile.py, 6 Zeilen × 7 Spalten) -----------------------------------------------------------
def formstil_werte(schluessel: str) -> dict:
    """Füllung und Kontur des Stils ``z{Zeile}{Spalte}`` für Bilder und Textfelder: {"fuell": …, "rand": …} (``None`` = keine). Die Werte kommen aus
    ``formen_stile.formstil`` (dasselbe Raster wie ``formStilRaster`` bei Formen); Effekte (3D) und Glanz gelten nur bei Formen."""
    w = formstil(int(schluessel[1]), int(schluessel[2]))
    fuell = None
    if w["fuell"]:
        fuell = {"art": "verlauf" if w["fuell_art"] in ("verlauf", "glanz") else "farbe", "farbe": w["fuell"]}
    return {"fuell": fuell, "rand": {"b": w["strich"] * 96 / 72, "farbe": w["linie"], "art": "einfach"}}


def formstil_zeichner(schluessel: str):
    """Zeichnet die Kachel „Abc“ des Stils: Füllung (auch Verlauf), Rand und Schrift in passender Farbe."""

    def zeichne(p: QPainter, r: QRectF) -> None:
        """Formstilkachel zeichnen."""
        w = formstil(int(schluessel[1]), int(schluessel[2]))
        kachel = r.adjusted(DROPDOWN_INNEN_OBJEKT, DROPDOWN_INNEN_OBJEKT, -DROPDOWN_INNEN_OBJEKT, -DROPDOWN_INNEN_OBJEKT)
        p.save(); p.setRenderHint(QPainter.Antialiasing)
        if w["fuell"]:
            c = QColor(w["fuell"])
            if w["fuell_art"]:
                from PySide6.QtGui import QLinearGradient
                g = QLinearGradient(kachel.topLeft(), kachel.bottomLeft()); g.setColorAt(0, c.lighter(135)); g.setColorAt(1, c.darker(115) if w["fuell_art"] != "abgestuft" else c)
                p.setBrush(g)
            else:
                p.setBrush(c)
        else:
            p.setBrush(QColor(Farbe.PAPIER))
        p.setPen(QPen(QColor(w["linie"]), min(STIFT_FORMSTIL_MAX, max(1.0, w["strich"] * ANTEIL_STIFT_FORMSTIL))))
        p.drawRoundedRect(kachel, RADIUS_ZEICHNUNG_GROSS, RADIUS_ZEICHNUNG_GROSS)
        hell = not w["fuell"] or QColor(w["fuell"]).lightness() > 150
        p.setPen(QColor(Farbe.TINTE_DUNKEL) if hell else QColor(Farbe.PAPIER)); p.drawText(kachel, Qt.AlignCenter, "Abc")
        p.restore()
    return zeichne


AKZENT = 1   # die erste Themenfarbe nach Schwarz (Blau): wie in der Vorlage zuerst gezeigt


def _formstile_klappe(parent=None) -> RasterAuswahl:
    """Die Formstile als Klappe (Schnellleiste im Dokument und Band) wie in der Vorlage: die sechs Stile einer Themenfarbe als große Kacheln,
    darunter die Themenfarben als Punkte – ein Punkt färbt die Kacheln um. Die Schlüssel bleiben ``z{Zeile}{Spalte}``. Im Band groß
    (``GROESSE_FORMSTIL_KLAPPE_KACHEL``), im Dokument macht ``einheitsmass()`` sie kompakt."""
    farben = _formen_stile_daten_spalten()
    m = RasterAuswahl(parent, titel="Voreingestellte Stile", spalten=SPALTEN_FORMSTIL_KLAPPE, groesse=QSize(*GROESSE_FORMSTIL_KLAPPE_KACHEL))

    def faerben(s: int) -> None:
        """Die Kacheln in der Themenfarbe ``s`` zeigen."""
        m.leeren()
        for z, name in enumerate(zeilen()):
            m.kachel(f"z{z}{s}", f"{name} – {farben[s][0]}", formstil_zeichner(f"z{z}{s}"))
    punkte = FarbPunkte([(name, [farbe]) for name, farbe in farben], an=AKZENT, titel="Themenfarbe")
    punkte.gewaehlt.connect(faerben)
    m.zeile(punkte)
    faerben(AKZENT)
    return m


def formstile(parent=None, einheitlich: bool = False) -> RasterAuswahl:
    """Das Popup „Formstile“: sechs Zeilen zu sieben Stilen; ``gewaehlt`` meldet ``z{Zeile}{Spalte}`` (Namen im Tipp). Darunter steht „Weitere Effekte …“.
    ``einheitlich``: die Klappe der Schnellleiste im Dokument (danach ``einheitsmass()``), siehe ``_formstile_klappe``."""
    if einheitlich:
        return _formstile_klappe(parent)
    m = RasterAuswahl(parent, spalten=len(_formen_stile_daten_spalten()), groesse=QSize(*GROESSE_SPALTENRASTER_KACHEL))
    for z in range(len(zeilen())):
        for s in range(len(_formen_stile_daten_spalten())):
            m.kachel(f"z{z}{s}", f"{zeilen()[z]} – {_formen_stile_daten_spalten()[s][0]}", formstil_zeichner(f"z{z}{s}"))
    return m


def formstil_anwenden(ed, schluessel: str) -> None:
    """Formstil ``z{Zeile}{Spalte}`` auf das gewählte freie Objekt: bei einer Form Füllung, Verlauf, Linie und Effekt des Rasters (``formStilRaster``),
    bei Bild, Textfeld und WordArt Füllung und Rand. Dieselbe Wahl für die Kacheln im Band und das Raster dahinter."""
    if ed is None:
        return
    if art_gewaehlt(ed) == "form" and hasattr(ed.fenster, "befehle"):
        ed.fenster.befehle.formStilRaster(None, int(schluessel[1]), int(schluessel[2]))
    else:
        w = formstil_werte(schluessel)
        ed._frei_wirken(fuell=w["fuell"], rand=w["rand"])


def formstile_menue(parent, editor_holen, einheitlich: bool = False) -> RasterAuswahl:
    """Das Raster der Formstile als Menü; ``editor_holen()`` liefert den Editor, auf den die Wahl wirkt (zur Wahlzeit, nicht zur Bauzeit).
    ``einheitlich``: die Klappe der Schnellleiste im Dokument (siehe ``formstile``)."""
    m = formstile(parent, einheitlich)

    def waehlen(k: str) -> None:
        """Formstil anwenden."""
        formstil_anwenden(editor_holen(), k)
        m.close()
    m.gewaehlt.connect(waehlen)
    m.fuss("Weitere Effekte(O)…", lambda: editor_holen()._frei_effekte())
    return m


def _wordart_zeichner(nr: int, fuell: str | None):
    """Zeichner einer WordArt-Kachel: „A“ in der Vorlage ``nr`` auf hellem Kachelgrund (auch im dunklen Thema gut zu sehen), auf Wunsch mit der
    Füllfarbe ``fuell`` statt des Verlaufs."""

    def zeichne(p: QPainter, r: QRectF) -> None:
        """Kachel zeichnen."""
        p.fillRect(r, QColor(KACHEL_GRUND))
        bild = wordart_vorlage_bild("A", nr, pt=PT_WORDART_KACHEL, fuell=fuell)
        ziel = QSizeF(bild.size()).scaled(r.size(), Qt.KeepAspectRatio)
        p.drawImage(QRectF(r.center() - QPointF(ziel.width() / 2, ziel.height() / 2), ziel), bild)
    return zeichne


def wordart_stile_klappe(parent, waehlen) -> RasterAuswahl:
    """Die WordArt-Formatvorlagen als große Klappe des Bandes („Textwerkzeuge“ und Einfügen ▸ WordArt): alle Vorlagen als „A“, darunter die
    Themenfarben als Punkte – ein Punkt färbt die Kacheln um, der erste zeigt die Farben der Vorlagen. ``waehlen(nummer, füllfarbe oder None)``
    bekommt die Wahl."""
    vorlagen = wordart_vorlagen()
    themen = _formen_stile_daten_spalten()
    farben = [("Farben der Vorlage", [f for _n, f in themen])] + [(name, [farbe]) for name, farbe in themen]
    zustand: dict[str, str | None] = {"fuell": None}
    m = RasterAuswahl(parent, titel="Formatvorlage", spalten=SPALTEN_WORDART_KLAPPE, groesse=QSize(*GROESSE_WORDART_KLAPPE_KACHEL))

    def faerben(n: int) -> None:
        """Die Kacheln mit dem Farbpunkt ``n`` zeigen."""
        zustand["fuell"] = farben[n][1][0] if n else None
        m.leeren()
        for i, (name, *_rest) in enumerate(vorlagen):
            m.kachel(str(i), name, _wordart_zeichner(i, zustand["fuell"])).setCheckable(False)
    punkte = FarbPunkte(farben, titel="Themenfarbe", an=0)
    punkte.gewaehlt.connect(faerben)
    m.zeile(punkte)
    faerben(0)
    m.gewaehlt.connect(lambda schl: waehlen(int(schl), zustand["fuell"]))
    return m
