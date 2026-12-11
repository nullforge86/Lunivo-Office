"""Minisymbolleiste: schwebende Leiste mit den häufigsten Formaten über der Auswahl oder am Rechtsklick.

Optionen ▸ Ansicht: „Minisymbolleiste bei Auswahl“ und „Minisymbolleiste bei Rechtsklick“. Die Knöpfe rufen dieselben Befehle wie das Band.
"""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.abstaende import RasterZeile
from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from PySide6.QtCore import QEvent, QObject, QPoint, QRect, QSize, QTimer, Qt
from PySide6.QtGui import QCursor
from PySide6.QtWidgets import QApplication, QComboBox, QFrame, QMenu, QToolButton, QWidget

from vcl.oberflaeche.widgets.tabellenwerkzeuge import GRUPPEN
from writer.tabellenwerkzeuge import tabelle_gewaehlt_zustaende, tabellen_zustand, tabellenmodus
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from vcl.oberflaeche.widgets.bausteine.abstaende import ICON_KNOPF_GROSS, ICON_NORMAL
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld, Schriftauswahl, menue_lage
from vcl.oberflaeche.widgets.bausteine.interaktion import DropdownKnopf
from writer.werkzeugleisten.reiter import lade_register
from writer.anbindung import schrift as schrift_von

# Zwei Zeilen wie in der Vorlage, je Modus eine eigene Anordnung. Eintrag: Name -> (Tooltip, Art) — Art: "" (Knopf) · "klappe:…" (Pfeil mit Menü des Bandes)
# · "farbe:…" (Palette). Die Namen sind Befehle des Bandes (``fenster.befehle``); "schriftart" und "groesse" sind die beiden Auswahlfelder.
KNOEPFE = {"kopieren": ("Kopieren", ""), "einfuegen": ("Einfügen", "klappe:menue_einfuegenKlappe"), "ausschneiden": ("Ausschneiden", ""),
           "schriftGroesser": ("Schrift vergrößern", ""), "schriftKleiner": ("Schrift verkleinern", ""),
           "formatUebertragen": ("Format übertragen", ""), "fett": ("Fett", ""), "kursiv": ("Kursiv", ""), "unter": ("Unterstrichen", ""),
           "hervorhebenJetzt": ("Hervorheben", "farbe:menue_hervorhebenKlappe"), "schriftfarbeJetzt": ("Schriftfarbe", "farbe:menue_schriftfarbeKlappe"),
           "tabelleRahmen": ("Rahmen", "klappe:_rahmen_menue"), "tabelleSchattierung": ("Zellenschattierung", "farbe:menue_tabelleSchattierung"),
           "ausrichtung": ("Ausrichtung", "klappe:_ausrichtung_menue"), "zeilenabstand": ("Zeilenabstand", "klappe:menue_zeilenabstandKlappe")}
TEXT_MODUS = (("kopieren", "einfuegen", "schriftart", "groesse", "schriftGroesser", "schriftKleiner"),
              ("ausschneiden", "formatUebertragen", "fett", "kursiv", "unter", "hervorhebenJetzt", "schriftfarbeJetzt", "ausrichtung", "zeilenabstand"))
# Tabellenmodus (Vorlage): kein Kopieren/Ausschneiden/Einfügen vorn; Format übertragen ganz rechts; rechts daneben „Einfügen ▾“ und „Löschen ▾“
TABELLEN_MODUS = (("schriftart", "groesse", "schriftGroesser", "schriftKleiner", "zeilenabstand"),
                  ("fett", "kursiv", "unter", "hervorhebenJetzt", "schriftfarbeJetzt", "tabelleSchattierung", "tabelleRahmen", "ausrichtung",
                   "formatUebertragen"))
ICON = 18                      # Symbolgröße der Knöpfe (nie gestaucht)
GROESSEN = [8, 9, 10, 10.5, 11, 12, 14, 16, 18, 20, 22, 24, 26, 28, 36, 48, 72]


def _symbole() -> dict[str, str]:
    """Symbole je Befehl sammeln."""
    out = {}

    def lauf(o):
        """Beschreibung rekursiv durchsuchen."""
        if isinstance(o, dict):
            if isinstance(o.get("tun"), str) and o.get("symbol"):
                out.setdefault(o["tun"], o["symbol"])
            if isinstance(o.get("klappe"), str) and o.get("symbol"):
                out.setdefault(o["klappe"].replace("Klappe", ""), o["symbol"])
            for v in o.values():
                lauf(v)
        elif isinstance(o, list):
            for x in o:
                lauf(x)
    lauf(lade_register())
    out.setdefault("einfuegen", "kleben"); out.setdefault("kopieren", "kopie"); out.setdefault("ausschneiden", "schere")
    out.setdefault("formatUebertragen", "pinsel"); out.setdefault("ausrichtung", "links")
    out.setdefault("tabelleRahmen", "rahmen"); out.setdefault("tabelleSchattierung", "toenung")
    return out


class MiniLeiste(QFrame):
    """Kleine Formatleiste neben dem Kontextmenü."""
    def __init__(self, fenster):
        """Baut MiniLeiste auf."""
        super().__init__(fenster, Qt.Tool | Qt.FramelessWindowHint | Qt.WindowDoesNotAcceptFocus)
        self.w = fenster
        self.setAttribute(Qt.WA_ShowWithoutActivating)
        self.setObjectName("miniLeiste")
        self._stil_farbe = ""
        self._stil_setzen()
        aussen = _reihe("leiste", self)
        v = _spalte("eng")
        aussen.addLayout(v)
        self.knoepfe: dict[str, QToolButton] = {}
        self._menues: dict[str, str] = {}
        sym = _symbole()
        self._felder: dict[str, QComboBox] = {}
        self._ikonen: dict[QToolButton, tuple[str, int]] = {}          # Symbolname und -größe je Knopf (Neuzeichnen nach Themenwechsel)
        self.schriftart = Schriftauswahl(); self.schriftart.setFocusPolicy(Qt.NoFocus); self.schriftart.rolle("schrift", "mini")     # Name bleibt lesbar (wie die Textleiste)
        self.schriftart.setEditable(False)                            # Klick aufs Feld öffnet die Klappe (die Leiste nimmt keine Tasten an)
        self.schriftart.klappe_anbinden(self.w.schriftquellen, kompakt=True)   # Schriftklappe des Bands (Letzte, Design-, alle Schriftarten), schmal für die Leiste
        self.schriftart.textActivated.connect(lambda n: self._schrift(n))
        self.groesse = Auswahlfeld(); self.groesse.setFocusPolicy(Qt.NoFocus); self.groesse.rolle("groesse", "mini")
        self.groesse.addItems([f"{g:g}" for g in GROESSEN])
        self.groesse.textActivated.connect(lambda t: self._groesse(t))
        self._felder = {"schriftart": self.schriftart, "groesse": self.groesse}
        self._zeilen: list[RasterZeile] = []
        for _i in range(2):
            h = _reihe("kein")
            self._zeilen.append(h)
            v.addLayout(h)
        for tun, (tip, art) in KNOEPFE.items():
            b = DropdownKnopf()
            b.setIconSize(QSize(ICON, ICON))
            self._ikonen[b] = (sym.get(tun, ""), ICON)
            b.setIcon(symbole.symbolbild(sym.get(tun, ""), ICON))
            if b.icon().isNull():                                  # Fett/Kursiv/Unterstrichen sind im Band Buchstaben, keine Symbole
                b.setText({"fett": "F", "kursiv": "K", "unter": "U"}.get(tun, tip[:1]))
                f = b.font()
                f.setBold(tun == "fett"); f.setItalic(tun == "kursiv"); f.setUnderline(tun == "unter")
                b.setFont(f)
                b.groesse_rolle("knopf", "mini")
            b.setToolTip(tip)
            b.setFocusPolicy(Qt.NoFocus)
            b.setCheckable(self.w.befehle.zustand(tun) is not None)
            if art:                                                # Pfeil mit Menü; Klick auf das Symbol wirkt wie im Band
                self._menues[tun] = art
                self._menue_setzen(b, tun)
            if tun in ("ausrichtung", "zeilenabstand", "tabelleSchattierung"):
                b.clicked.connect(lambda _=False, b=b: b.showMenu())
            else:
                b.clicked.connect(lambda _=False, tun=tun: self._tun(tun))
            self.knoepfe[tun] = b
            b.hide()
        self._ed = None
        self._per_griff = False
        self.tabellenzeile = self._tabellenzeile()
        aussen.addWidget(self.tabellenzeile)                           # rechts neben den zwei Zeilen
        self.tabellenzeile.hide()
        self._anordnen(False)

    def _stil_setzen(self) -> None:
        """Bei Themenwechsel Symbole und Menüs in der neuen Schriftfarbe neu zeichnen (Aussehen der Leiste: ``vcl/oberflaeche/widgets/bausteine/rahmen/thema.py``)."""
        farbe = self.palette().buttonText().color().name()
        if farbe != self._stil_farbe:
            alt, self._stil_farbe = self._stil_farbe, farbe
            if alt:                                                   # Themenwechsel: Symbole in der neuen Farbe zeichnen
                for b, (name, px) in self._ikonen.items():
                    if name:
                        b.setIcon(symbole.symbolbild(name, px))
                for text, b in ((t, self.knoepfe["tabellen_" + t]) for t in GRUPPEN):
                    self._aktionsmenue(b, GRUPPEN[text])

    def _anordnen(self, tabelle: bool) -> None:
        """Die beiden Zeilen für den Text- oder den Tabellenmodus füllen (die Knöpfe sind dieselben, nur Auswahl und Reihenfolge wechseln)."""
        plan = TABELLEN_MODUS if tabelle else TEXT_MODUS
        for h in self._zeilen:
            while h.count():
                h.takeAt(0)
        benutzt = set()
        for h, namen in zip(self._zeilen, plan):
            for n in namen:
                w = self._felder.get(n) or self.knoepfe[n]
                h.addWidget(w); w.show(); benutzt.add(n)
            h.addStretch(1)
        for n, w in (*self._felder.items(), *self.knoepfe.items()):
            if n not in benutzt and not n.startswith("tabellen_"):
                w.hide()

    def _tabellenzeile(self) -> QWidget:
        """„Einfügen ▾“ und „Löschen ▾“ als große Symbolknöpfe mit Beschriftung darunter (wie in der Vorlage); Menüs aus ``kern/tabellenaktionen.py``."""
        z = QWidget()
        h = _reihe("kein", z)
        sym = {"Einfügen": "tabelleEinfuegen", "Löschen": "tabelleLoeschen"}
        for text, aktionen in GRUPPEN.items():
            b = DropdownKnopf(); b.setText(text + " ▾"); b.setToolTip(text); b.setFocusPolicy(Qt.NoFocus)
            b.setToolButtonStyle(Qt.ToolButtonTextUnderIcon); b.setIconSize(QSize(ICON_KNOPF_GROSS, ICON_KNOPF_GROSS))
            self._ikonen[b] = (sym[text], 28)
            b.setIcon(symbole.symbolbild(sym[text], ICON_KNOPF_GROSS))
            b.groesse_rolle("tabelle", "mini")
            self._aktionsmenue(b, aktionen)
            h.addWidget(b)
            self.knoepfe["tabellen_" + text] = b
        return z

    def _aktionsmenue(self, b: QToolButton, aktionen) -> None:
        """Menü aus Aktionen an den Knopf hängen."""
        m = MenueListe(b)
        for a in aktionen:
            m.eintrag(a.name, lambda bf=a.befehl: self._tun(bf), symbol=symbole.symbolbild(a.symbol, ICON_NORMAL) if symbole.hat(a.symbol) else None)
        b.menue_setzen(m, geteilt=False)

    def tabellenmodus(self) -> bool:
        """Tabellenmodus (Regel im Kern, abgefragt über ``writer.funktionen.objekte``): mehrere Zellen oder die ganze Tabelle markiert, über den Verschiebegriff gewählt oder
        Rechtsklick ohne Textmarkierung in einer Zelle. Text in nur einer Zelle oder außerhalb einer Tabelle: Textmodus."""
        return self._ed is not None and tabellenmodus(self._ed.kennung, self._rechtsklick, self._per_griff)

    def _modus_anwenden(self) -> bool:
        """Knöpfe des Modus anordnen; ``True``, wenn sich der Modus geändert hat (Größe und Platz müssen neu gesetzt werden)."""
        modus = self.tabellenmodus()
        alt = getattr(self, "_modus", None)
        self._modus = modus
        if alt != modus:
            self._anordnen(modus)
        self.tabellenzeile.setVisible(modus)
        return alt != modus

    def _ausrichtung_menue(self) -> QMenu:
        """Menü der Ausrichtungen."""
        m = MenueListe()
        for text, tun in (("Linksbündig", "links"), ("Zentriert", "mitte"), ("Rechtsbündig", "rechts"), ("Blocksatz", "block")):
            m.eintrag(text, lambda t=tun: self._tun(t), symbol=symbole.symbolbild(tun, ICON_NORMAL) if symbole.hat(tun) else None)
        return m

    def _rahmen_menue(self) -> QMenu:
        """Menü der Tabellenrahmen."""
        m = MenueListe()
        for text, tun in (("Rahmenlinien ein/aus", "tabelleRahmen"), ("Rahmen und Schattierung …", "tabelleRahmenSchattierung")):
            m.eintrag(text, lambda t=tun: self._tun(t), symbol=symbole.symbolbild("rahmen", ICON_NORMAL))
        return m

    def _menue_setzen(self, b: QToolButton, tun: str) -> None:
        """Das Menü ist dasselbe wie im Band (Einfügen, Farbpaletten mit „Zuletzt benutzt“ und Vorschau, Zeilenabstand); es entsteht nach jeder Wahl neu."""
        art, _, name = self._menues[tun].partition(":")
        quelle = self if name.startswith("_") else self.w.befehle
        m = getattr(quelle, name)()
        alt = getattr(b, "_menue_obj", None)
        b._menue_obj = m                                              # sonst räumt Python das Menü ab, bevor es sich öffnet
        b.menue_setzen(m, geteilt=True)
        if alt is not None:
            alt.deleteLater()
        if hasattr(m, "gewaehlt"):
            m.gewaehlt.connect(lambda _c: self._nach_farbe(b, tun))
        m.aboutToHide.connect(lambda: QTimer.singleShot(0, lambda: self._menue_setzen(b, tun)))

    def _nach_farbe(self, b: QToolButton, tun: str) -> None:
        """Farbe anwenden."""
        if self._ed is not None:
            self._ed.fokus_setzen()

    def _schrift(self, name: str) -> None:
        """Schriftart anwenden."""
        self.w.schrift_anwenden(name)

    def _groesse(self, text: str) -> None:
        """Schriftgröße anwenden."""
        self.w.groesse_anwenden(text)

    def _tun(self, tun: str) -> None:
        """Befehl ausführen und Zustand nachführen."""
        self.w.befehle.tun(tun)
        self.aktualisieren()
        if self._ed is not None:
            self._ed.fokus_setzen()

    def aktualisieren(self) -> None:
        """Zustand der Knöpfe nachführen."""
        for tun, b in self.knoepfe.items():
            z = self.w.befehle.zustand(tun) if not tun.startswith("tabellen_") else None
            if z is not None:
                b.setChecked(bool(z))
        if self._ed is not None:                                      # Schrift und Größe an der Schreibmarke / in der Auswahl
            z = self._ed.zeichenformat()
            grund_fam, grund_pt = self._ed.standardschrift()
            fam = schrift_von(z).family if z.get("schrift") else grund_fam
            pt = z.get("groesse_pt") or grund_pt
            self.schriftart.blockSignals(True); self.groesse.blockSignals(True)
            i = self.schriftart.findText(str(fam))
            self.schriftart.setCurrentIndex(i) if i >= 0 else self.schriftart.setEditText(str(fam)) if self.schriftart.isEditable() else None
            self.groesse.setCurrentText(f"{pt:g}")
            self.schriftart.blockSignals(False); self.groesse.blockSignals(False)

    def zeigen(self, editor, global_pos: QPoint, rechtsklick: bool = False, menue: QSize | None = None) -> None:
        """Über global_pos zeigen; am Rechtsklick richtet sich die Leiste nach dem Menü (menue = dessen Größe) und überlappt es nie.
        Verschwindet bei Tastendruck oder Auswahlende."""
        unter = rechtsklick
        self._rechtsklick = rechtsklick
        self._ed = editor
        self._stil_setzen()
        self._per_griff = bool(getattr(editor, "mini_per_griff", False))          # vom Verschiebegriff der Tabelle gemeldet (``TabellenGriffe._waehlen``)
        editor.mini_per_griff = False
        self.aktualisieren()
        self._modus_anwenden()
        self._pos, self._menue_groesse = global_pos, menue
        self._platzieren()
        self.show()
        if not hasattr(editor, "_mini_filter"):
            editor._mini_filter = _Zu(self, editor)
            editor.ansicht.installEventFilter(editor._mini_filter)        # an der Zeichenfläche kommen Tasten und Maus an
            editor.markeBewegt.connect(lambda: self._pruefen(editor))
            editor.auswahlGeaendert.connect(lambda: self._pruefen(editor))

    def _platzieren(self) -> None:
        """Größe neu messen und die Leiste über (bzw. am Rechtsklick neben) ``_pos`` setzen; überlappt das Menü nie."""
        global_pos, menue, rechtsklick, unter = self._pos, self._menue_groesse, self._rechtsklick, self._rechtsklick
        self.layout().invalidate(); self.adjustSize()
        w, h = self.width(), self.height()
        x = global_pos.x() - w // 2
        y = global_pos.y() + (18 if unter else -h - 8)
        scr = QApplication.screenAt(global_pos) or QApplication.primaryScreen()
        g = scr.availableGeometry() if scr is not None else None
        if rechtsklick and menue is not None and g is not None:
            x, y = self._neben_menue(global_pos, menue, g)
        elif g is not None:
            x = max(g.left(), min(x, g.right() - w))
            y = max(g.top(), min(y, g.bottom() - h))
        self.move(x, y)

    def _neben_menue(self, p: QPoint, menue: QSize, g: QRect) -> tuple[int, int]:
        """Platz für die Leiste um das Kontextmenü: über dem Klickpunkt, sonst unter, sonst neben dem Menü; nie überlappend."""
        w, h = self.width(), self.height()
        m = menue_lage(p, menue)                                               # dort öffnet das Rechtsklickmenü (``kontextmenue_zeigen``)
        nach_oben = m.top() < p.y()
        cx = max(g.left(), min(p.x() - w // 2, g.right() - w + 1))
        k = []
        if nach_oben:
            k.append((cx, p.y() + 4))                                          # Menü steht über dem Klickpunkt: Leiste darunter
        else:
            k.append((cx, p.y() - h - 8))                                      # Leiste über dem Klickpunkt, Menü darunter
        k.append((cx, m.bottom() + 5))                                         # unter dem Menü
        k.append((cx, m.top() - h - 5))                                        # über dem Menü
        k.append((m.right() + 5, max(g.top(), min(p.y(), g.bottom() - h + 1))))   # rechts neben dem Menü
        k.append((m.left() - w - 5, max(g.top(), min(p.y(), g.bottom() - h + 1))))  # links neben dem Menü
        for x, y in k:
            r = QRect(x, y, w, h)
            if g.contains(r) and not r.intersects(m):
                return x, y
        x, y = k[0]                                                            # Notlösung: am Bildschirm halten, dann vom Menü wegschieben
        x = max(g.left(), min(x, g.right() - w + 1)); y = max(g.top(), min(y, g.bottom() - h + 1))
        if QRect(x, y, w, h).intersects(m):
            x = max(g.left(), m.left() - w - 5) if m.left() - w - 5 >= g.left() else min(g.right() - w + 1, m.right() + 5)
        return x, y

    def menue_zu(self) -> None:
        """Das Rechtsklickmenü ist zu: Die Leiste geht mit – außer der Klick, der es schloss, lag in ihr; Qt reicht ihn danach an sie weiter
        (etwa an das Schriftfeld), sie bleibt dafür offen."""
        if not self.frameGeometry().contains(QCursor.pos()):
            self.hide()

    def _pruefen(self, editor) -> None:
        """Leiste schließen, wenn sie nicht mehr passt."""
        if not (self.isVisible() and self._ed is editor):
            return
        if not (editor.hat_auswahl() or editor.objekttext_markiert()) and not self._rechtsklick:
            self.hide()
            return
        if self._per_griff and tabellen_zustand(editor.kennung) not in tabelle_gewaehlt_zustaende():
            self._per_griff = False                                   # die Tabellenwahl über den Griff ist aufgehoben
        if self._modus_anwenden():                                  # Zelle ↔ mehrere Zellen ↔ außerhalb: sofort umschalten
            self._platzieren()

    _rechtsklick = False


class _Zu(QObject):
    """Schließt die Leiste bei Tastendruck, Mausrad, Klick ins Dokument und Fokusverlust des Editors."""

    def __init__(self, leiste: MiniLeiste, editor):
        """Baut _Zu auf."""
        super().__init__(editor)
        self.l = leiste

    def eventFilter(self, o, e):
        """Fängt Ereignisse der überwachten Objekte ab."""
        if e.type() == QEvent.FocusOut and (e.reason() in (Qt.PopupFocusReason, Qt.ActiveWindowFocusReason) or self._in_leiste(QApplication.focusWidget())):
            return False                                           # Palette, Liste (Schrift, Größe) oder Werkzeugfenster der Leiste selbst ging auf: sie bleibt
        if e.type() in (QEvent.KeyPress, QEvent.Wheel, QEvent.FocusOut, QEvent.Hide, QEvent.MouseButtonPress) and self.l.isVisible():   # Klick ins Dokument
            self.l.hide()
        return False

    def _in_leiste(self, w) -> bool:
        """Wahr, wenn der neue Fokus in der Leiste oder einer ihrer Listen liegt (Qt gibt der aufgeklappten Liste den Fokus ohne Popup-Grund)."""
        while w is not None:
            if w is self.l:
                return True
            w = w.parentWidget()
        return False
