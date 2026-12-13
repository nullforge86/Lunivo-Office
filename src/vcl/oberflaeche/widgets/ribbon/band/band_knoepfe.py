"""Erzeugung der Menüband-Knöpfe und ihrer Menüs."""
from __future__ import annotations

from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QAction, QFont, QIcon, QPainter, QPalette, QPixmap
from PySide6.QtWidgets import QApplication, QToolButton

from vcl.oberflaeche.widgets.menues.objektmenues import KLAPPEN
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from vcl.oberflaeche.widgets.bausteine.interaktion import DropdownKnopf
import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.bausteine.abstaende import ANTEIL_SCHRIFT_BUCHSTABENSYMBOL, GROESSE_BANDKNOPF_ICON_KLEIN

from vcl.oberflaeche.widgets.ribbon.band.band_bausteine import _kurz, _mit_kuerzel, _zweizeilig

NICHT_DA = "{} — in der nativen Fassung noch nicht umgesetzt"


def _buchstabe_symbol(text: str, schrift: QFont, px: int) -> QIcon:
    """Ein Buchstabe als Symbol eines großen Knopfes: in der Schrift des Knopfes (fett, kursiv, unterstrichen) und der Textfarbe des laufenden
    Themas (nach einem Farbwechsel neu gezeichnet)."""
    def bauen() -> QIcon:
        """Das Bild im laufenden Thema."""
        bild = QPixmap(px, px)
        bild.fill(Qt.transparent)
        f = QFont(schrift)
        f.setPixelSize(round(px * ANTEIL_SCHRIFT_BUCHSTABENSYMBOL))
        p = QPainter(bild)
        p.setRenderHint(QPainter.TextAntialiasing)
        p.setFont(f)
        p.setPen(QApplication.palette().color(QPalette.ButtonText))
        p.drawText(bild.rect(), Qt.AlignCenter, text)
        p.end()
        return QIcon(bild)
    return symbole.themen_symbol(bauen)


class BandKnopfBaustein:
    """Baut einzelne Menüband-Knöpfe, Klappen und Menüeinträge."""

    def _knopf(self, e: dict, gross: bool) -> QToolButton:
        """Knopf aus seiner Beschreibung bauen."""
        name = e["name"]
        sym = e.get("symbol", "")
        k = DropdownKnopf()
        k.setAutoRaise(True)
        tun, klappe, menue = e.get("tun"), e.get("klappe"), e.get("menue")
        akt = QAction(k)
        anzeige = e.get("kurz") or _kurz(name)                 # „kurz“ am Knopf: die Beschriftung der Vorlage dieses Reiters
        self._knopf_aktion(k, akt, name, sym, gross, anzeige)
        self._tausch_rechtsklick(k, sym)
        if not symbole.hat(sym):
            self._knopf_buchstabe(k, sym)
        self._knopf_darstellung(k, akt, e, gross)
        ok, menu = self._knopf_menue(k, akt, e, gross)
        if tun:
            ok = ok or self.b.hat(tun)
            akt.triggered.connect(lambda _=False, t=tun, kk=k: (self.b.tun(t, kk), self.aktualisieren()))
        elif not menu:
            ok = False
        self._knopf_zustand(k, akt, e)
        for n in (tun, klappe):
            if n and not self.b.hat(n) and not (n == klappe and (n in KLAPPEN or self.b.hat_klappe(n))):
                self.fehlend.append(n)
        if not ok:
            k.setProperty("fehlt", True)
            k.setEnabled(False)
            k.setToolTip(NICHT_DA.format(name))
        # Ausgrauen: ein Knopf mit Befehl fragt ``kann_<Befehl>``, ein reiner Menüknopf ``kann_klappe_<Klappe>``
        self.knoepfe.append((k, tun or ("klappe_" + klappe if klappe else None), True))
        return k

    def _knopf_aktion(self, k: QToolButton, akt: QAction, name: str, sym: str, gross: bool, anzeige: str) -> None:
        """Text, Tipp, Symbol und Größe des Symbols."""
        akt.setText(sym if not symbole.hat(sym) else anzeige)
        akt.setToolTip(_mit_kuerzel(name))
        if symbole.hat(sym):
            gi = self.GROSS_ICON[self.kompakt]
            akt.setIcon(symbole.symbolbild(sym, gi if gross else 21))
            k.setIconSize(QSize(gi, gi) if gross else QSize(*GROESSE_BANDKNOPF_ICON_KLEIN))
        k.setDefaultAction(akt)
        k.setToolTip(_mit_kuerzel(name))
        k.setAccessibleName(name)                      # Screenreader lesen den vollen Namen, nicht den Kurztext

    @staticmethod
    def _knopf_buchstabe(k: QToolButton, sym: str) -> None:
        """Knöpfe ohne Symbol zeigen den Buchstaben (F fett, K kursiv, U unterstrichen)."""
        f = k.font()
        if sym == "F":
            f.setBold(True)
        if sym == "K":
            f.setItalic(True)
        if sym == "U":
            f.setUnderline(True)
        k.setFont(f)

    def _knopf_darstellung(self, k: QToolButton, akt: QAction, e: dict, gross: bool) -> None:
        """Textstellung und Größenrolle je nach Art des Knopfes."""
        sym = e.get("symbol", "")
        anzeige = e.get("kurz") or _kurz(e["name"])
        if gross:
            if not symbole.hat(sym):                                    # Buchstabe statt Symbol (F, K, U, x², x₂): groß gezeichnet wie ein Symbol
                gi = self.GROSS_ICON[self.kompakt]
                akt.setIcon(_buchstabe_symbol(sym, k.font(), gi))
                k.setIconSize(QSize(gi, gi))
                schlicht = QFont(k.font())                              # die Beschriftung darunter schlicht wie bei den übrigen Knöpfen
                schlicht.setBold(False); schlicht.setItalic(False); schlicht.setUnderline(False)
                k.setFont(schlicht)
            k.setToolButtonStyle(Qt.ToolButtonTextUnderIcon)
            k.setText(_zweizeilig(anzeige))
            akt.setText(_zweizeilig(anzeige))                   # der Knopf übernimmt später den Text der Aktion
            breit = max(k.fontMetrics().horizontalAdvance(z) for z in _zweizeilig(anzeige).split("\n"))
            k.gross(breit, self.kompakt)
        elif symbole.hat(sym) and e.get("text"):
            k.setToolButtonStyle(Qt.ToolButtonTextBesideIcon)
            k.setText(anzeige)
        elif symbole.hat(sym):
            k.setToolButtonStyle(Qt.ToolButtonIconOnly)
            k.groesse_rolle("symbol", "band")                           # ein Quadrat, so hoch wie jedes Dropdown der Zeile
        else:
            k.groesse_rolle("symbol", "band")                           # Buchstabe statt Symbol (F, K, U): dasselbe Quadrat

    def _knopf_menue(self, k: QToolButton, akt: QAction, e: dict, gross: bool) -> tuple:
        """Menü oder Klappe des Knopfes. → (vorhanden?, Menü)."""
        tun, klappe, menue = e.get("tun"), e.get("klappe"), e.get("menue")
        ok = False
        menu = None
        if menue:
            menu = MenueListe(k)
            ok = self._menue_fuellen(menu, menue)
            akt.triggered.connect(lambda _=False, kk=k: kk.showMenu())
        elif klappe and (menu := self._klappe(klappe)) is not None:
            if not tun:
                akt.triggered.connect(lambda _=False, kk=k: kk.showMenu())
            ok = True
        if menu is not None:
            k.menue_setzen(menu, geteilt=True, gross=gross, fuellend=not gross, besitzen=bool(klappe and not menue))         # Symbol und Pfeil getrennt; gestapelte Knöpfe füllen die Spalte
            if not gross:                                    # Dropdown-Knopf in einer Bandzeile: Höhe wie jedes Dropdown; ohne Text bleibt das Symbol ein Quadrat, der Pfeil kommt daneben
                k.groesse_rolle("menue" if k.toolButtonStyle() == Qt.ToolButtonIconOnly else "zeile", "band")
        return ok, menu

    def _knopf_zustand(self, k: QToolButton, akt: QAction, e: dict) -> None:
        """Wechselsymbol und Schaltzustand (Haken) des Befehls."""
        tun = e.get("tun")
        if tun and self.b.symbolname(tun) is not None:
            self.wechsler.append((k, tun))
            akt.setIcon(symbole.symbolbild(self.b.symbolname(tun), k.iconSize().width()))
        if e.get("haken") or (tun and self.b.zustand(tun) is not None):
            akt.setCheckable(True)
            self.schalter.append((k, tun))

    def _klappe(self, name: str):
        """Das Menü einer Klappe: erst die Bausteine der Oberfläche (``KLAPPEN``), sonst ``menue_<name>`` des Befehlsbausteins."""
        bau = KLAPPEN.get(name)
        return bau(self.b) if bau else self.b.klappe(name)

    def _menue_fuellen(self, menu: MenueListe, items: list) -> bool:
        """Aufklappmenü des Knopfs füllen."""
        ok = False
        for it in items:
            if it.get("trenner"):
                menu.trenner()
            elif it.get("menue"):
                sub = menu.untermenue(it["name"])
                ok |= self._menue_fuellen(sub, it["menue"])
            elif it.get("klappe"):                           # das vorhandene Klappmenü eines anderen Knopfes als Untermenü (mehrere Knöpfe hinter einem)
                sub = self._klappe(it["klappe"])
                if sub is not None:
                    menu.untermenue_einhaengen(sub, it["name"])
                    if symbole.hat(it.get("symbol", "")):                # Symbol der Menüzeile wie in der Vorlage
                        sub.setIcon(symbole.symbolbild(it["symbol"]))
                    ok = True
                else:
                    self.fehlend.append(it["klappe"])
            elif it.get("name"):
                t = it.get("tun")
                sym = symbole.symbolbild(it["symbol"]) if symbole.hat(it.get("symbol", "")) else None     # Symbol der Menüzeile, sofern angegeben
                if t and self.b.hat(t):
                    if it.get("haken") is True:                      # Schalter (z. B. Vertikales Lineal): jeder Klick schaltet um, der Haken zeigt den Zustand des Befehls
                        a = menu.eintrag(it["name"], lambda t=t: (self.b.tun(t), self.aktualisieren()), symbol=sym, haken=False)
                        menu.aboutToShow.connect(lambda a=a, t=t: a.setChecked(bool(self.b.zustand(t))))
                    elif it.get("haken"):
                        a = menu.eintrag(it["name"], lambda t=t, it=it: self.b.haken_wert(it) or self.b.tun(t), symbol=sym, haken=False)
                        menu.aboutToShow.connect(lambda a=a, it=it: a.setChecked(bool(self.b.haken_wert(it))))
                    else:
                        menu.eintrag(it["name"], lambda t=t: self.b.tun(t), symbol=sym)
                    ok = True
                else:
                    menu.eintrag(it["name"], symbol=sym, aktiv=False, tip=NICHT_DA.format(it["name"]))
                    if t:
                        self.fehlend.append(t)
        return ok


