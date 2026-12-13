"""Navigationsleiste, Feld Abschnitte (Seitenlayout ▸ Abschnittsnavigationsbereich) wie in der Vorlage: oben Alle aufklappen, Alle zuklappen,
Abschnitt hinzufügen und Abschnitt entfernen; darunter je Abschnitt eine Kopfzeile „▸ Abschnitt N: Name ⌄“. Aufgeklappt ist die Kopfzeile grau
hinterlegt, darunter stehen die Bilder seiner Seiten mit ihrer Nummer im Abschnitt; die Seite der Schreibmarke ist blau umrandet. Aufgeklappte
Abschnitte teilen sich die Höhe des Feldes, die Kopfzeilen danach stehen unten. Ein Klick auf die Kopfzeile setzt die Schreibmarke an den Anfang
des Abschnitts, ein Klick auf ein Seitenbild springt zur Seite. Die Seitenbilder rendert das Framework; sie entstehen nacheinander.

Das Menü ⌄ der Kopfzeile wie in der Vorlage: Abschnitt hinzufügen, Zusammenführen zu [Der N Abschnitt], Abschnitt löschen, Umbenennen.
Seine Gliederung steht in ``daten/abschnitte.json``, die Texte in ``texte.json``; hier steht nur, was die Zeilen tun.
Umbenennen setzt an Stelle des Titels ein Namensfeld: Eingabetaste oder Klick daneben übernimmt, Esc bricht ab."""
from __future__ import annotations

from PySide6.QtCore import QSize, Qt, QTimer
from PySide6.QtGui import QAction, QColor, QIcon, QImage, QKeySequence, QPixmap
from PySide6.QtWidgets import QLabel, QSizePolicy, QToolButton, QWidget

import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_ABSCHNITT_BILDCHEN, GROESSE_PANELKNOPF, ICON_PFEIL_TITEL
from vcl.oberflaeche.widgets.bausteine.farben import Farbe, eigenschaft, rolle
from vcl.oberflaeche.widgets.bausteine.interaktion import DropdownKnopf, knopf_knopf, werkzeugknopf, zeilenfeld
from vcl.oberflaeche.widgets.bausteine.rahmen import rahmen_rahmen as rahmen
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelRahmen, reihe as _reihe, rollflaeche, spalte as _spalte
from vcl.oberflaeche.widgets.dokumentansicht.dokumentfenster.navigation_werte import TITEL
from vcl.oberflaeche.widgets.menues.dropdown import MenueAnschluss, MenueListe, dropdown_zeile, menue_aus_daten
from writer.dokumentansicht.navigation import gehe_zu_element
from writer.funktionen import ansicht as AN
from writer.funktionen import bearbeiten as _bearbeiten
from writer.werte import mm_zu_px


class NavigationAbschnitte:
    """Seite Abschnitte der Seitenleiste."""
    def _bau_abschnitte(self) -> PanelRahmen:
        """Seite aufbauen."""
        r = PanelRahmen(TITEL["abschnitte"], kopf=self._reiterzeile("abschnitte"))
        leiste = _reihe("eng")
        for sym, tipp, fn in (("chevron-down", "Alle aufklappen", lambda: self._abschnitte_klappen(True)),
                              ("chevron-up", "Alle zuklappen", lambda: self._abschnitte_klappen(False)),
                              ("plus", "Neuen Abschnitt hinzufügen", lambda: self._befehl("abschnittsumbruch")),
                              ("minus", "Abschnitt entfernen", lambda: self._befehl("abschnittLoeschen"))):
            b = werkzeugknopf("fest", symbol=sym, tooltip=tipp, name=tipp, groesse=GROESSE_PANELKNOPF, flach=False, aktion=fn)
            leiste.addWidget(b)
        leiste.addStretch(1)
        self._abschn_weg = b                                          # „Abschnitt entfernen“ geht erst ab zwei Abschnitten
        r.inhalt.addLayout(leiste)
        self._abschn_rahmen = r
        self._abschn_feld = QWidget()                                 # Kopfzeilen und Seitenbilder; bei jedem Neuaufbau ersetzt
        r.inhalt.addWidget(self._abschn_feld, 1)
        self._abschn_offen: set[int] | None = None                   # aufgeklappte Abschnitte; beim ersten Füllen der an der Schreibmarke
        self._abschn_umbenennen: tuple[int, int] | None = None       # (Abschnitt mit Namensfeld, Anzahl der Abschnitte bei Beginn)
        self._abschn_bilder: tuple = (None, {})                       # (Layoutstand, Seite → Bild)
        self._abschn_warte: list = []                                 # (Stand, Seite): Bilder, die noch gerendert werden
        self._abschn_stand = 0
        self._abschn_t = QTimer(self); self._abschn_t.setSingleShot(True); self._abschn_t.setInterval(0)
        self._abschn_t.timeout.connect(self._abschnitt_bild_rendern)
        return r

    # ---- Füllen -------------------------------------------------------------------------------------------------------------------------
    def _abschnitte(self) -> None:
        """Kopfzeilen und Seitenbilder neu aufbauen, solange das Feld vorn steht."""
        if self.aktuelle_seite != "abschnitte":
            return
        alt, self._abschn_feld = self._abschn_feld, QWidget()
        self._abschn_rahmen.inhalt.replaceWidget(alt, self._abschn_feld)   # sofort ersetzen; gelöscht wird, sobald Qt wieder frei ist
        alt.hide(); alt.deleteLater()
        liste = _spalte("kein", self._abschn_feld)
        self._abschn_stand += 1
        self._abschn_warte = []
        ed = self.get_editor()
        anzahl = ed.abschnitte_anzahl() if ed is not None else 0
        self._abschn_weg.setEnabled(anzahl > 1)
        if self._abschn_umbenennen is not None and self._abschn_umbenennen[1] != anzahl:
            self._abschn_umbenennen = None                             # Abschnitte dazu oder weg: die Nummer gilt nicht mehr
        if ed is None:
            return
        jetzt = ed.abschnitt_nr()
        if self._abschn_offen is None:
            self._abschn_offen = {jetzt}
        erg = ed.ansicht.ergebnis()
        if self._abschn_bilder[0] is not erg:
            self._abschn_bilder = (erg, {})
        seite_jetzt = ed.aktuelle_seite() - 1
        for n, seiten in enumerate(self._abschnitt_seiten(ed, erg, anzahl)):
            offen = n in self._abschn_offen
            liste.addWidget(self._abschnitt_kopf(n, anzahl, n == jetzt, offen))
            if offen:                                                  # aufgeklappte Abschnitte teilen sich die Höhe
                liste.addWidget(self._abschnitt_seitenbilder(seiten, seite_jetzt), 1)
        if not self._abschn_offen & set(range(anzahl)):
            liste.addStretch(1)                                        # alles zugeklappt: die Kopfzeilen stehen oben
        if self._abschn_warte:
            self._abschn_t.start()

    @staticmethod
    def _abschnitt_seiten(ed, erg, anzahl: int) -> list[range]:
        """Je Abschnitt die Seiten von seiner ersten bis vor die erste des nächsten (beginnt er auf derselben Seite: nur diese)."""
        anfang = []
        for n in range(anzahl):
            aid = _bearbeiten.dok_abschnitt_erster_absatz(ed.kennung, n)
            s = erg.seite_von(aid) if aid is not None else None
            anfang.append(s if s is not None else (anfang[-1] if anfang else 0))
        ende = anfang[1:] + [len(erg.seiten)]
        return [range(a, max(a + 1, e)) for a, e in zip(anfang, ende)]

    def _abschnitt_kopf(self, n: int, anzahl: int, jetzt: bool, offen: bool) -> QWidget:
        """Kopfzeile „▸ Abschnitt N: Name ⌄“; aufgeklappt grau hinterlegt, der Abschnitt der Schreibmarke fett. Beim Umbenennen steht an Stelle des
        Titels das Namensfeld."""
        kopf = rahmen("flach")
        zeile = _reihe("kein", kopf)
        klappen = _t("abschnitte.zuklappen" if offen else "abschnitte.aufklappen")
        pfeil = werkzeugknopf("fest", "▾" if offen else "▸", groesse=GROESSE_PANELKNOPF, tooltip=klappen, name=klappen,
                              aktion=lambda: self._abschnitt_klappen(n))
        titel = self._abschnitt_namensfeld(n) if self._abschn_umbenennen == (n, anzahl) else self._abschnitt_titel(n, jetzt)
        weitere = _t("abschnitte.weitere")
        menue = DropdownKnopf(); menue.setAutoRaise(True); menue.setIcon(symbole.symbolbild("chevron-down", ICON_PFEIL_TITEL))
        menue.setToolTip(weitere); menue.setAccessibleName(weitere)
        menue.menue_setzen(self._abschnitt_menue(kopf, n, anzahl), geteilt=False)
        for w, dehnung in ((pfeil, 0), (titel, 1), (menue, 0)):
            zeile.addWidget(w, dehnung)
        if offen:
            eigenschaft(kopf, rolle="abschnittsband")
        return kopf

    def _abschnitt_titel(self, n: int, jetzt: bool) -> QWidget:
        """Titel „Abschnitt N: Name“ als flache Zeile, Text links wie in der Vorlage; ein Klick setzt die Schreibmarke an den Anfang."""
        ed = self.get_editor()
        name = (ed.abschnitt_name(n) if ed is not None else "") or _t("abschnitte.unbenannt")
        titel = dropdown_zeile(knopf_knopf("standard", _t("abschnitte.kopf").format(n + 1, name.replace("&", "&&")), tooltip=_t("abschnitte.zum_anfang"),
                                           name=_t("abschnitte.kurz").format(n + 1), aktion=lambda: self._abschnitt_waehlen(n)))
        titel.setSizePolicy(QSizePolicy.Expanding, titel.sizePolicy().verticalPolicy())
        f = titel.font(); f.setBold(jetzt); titel.setFont(f)
        return titel

    def _abschnitt_namensfeld(self, n: int) -> QWidget:
        """Namensfeld an Stelle des Titels; es bekommt den Fokus, sobald Qt wieder frei ist (das Menü gibt ihn beim Schließen zurück)."""
        ed = self.get_editor()
        feld = zeilenfeld("standard", ed.abschnitt_name(n) if ed is not None else "", platzhalter=_t("abschnitte.unbenannt"), name=_t("abschnitte.name"))
        feld.setSizePolicy(QSizePolicy.Expanding, feld.sizePolicy().verticalPolicy())
        feld.editingFinished.connect(lambda: self._abschnitt_name_fertig(n, feld.text()))
        abbruch = QAction(feld)
        abbruch.setShortcut(QKeySequence(QKeySequence.StandardKey.Cancel)); abbruch.setShortcutContext(Qt.WidgetShortcut)
        abbruch.triggered.connect(self._abschnitt_umbenennen_abbrechen)
        feld.addAction(abbruch)
        QTimer.singleShot(0, feld, lambda: (feld.setFocus(), feld.selectAll()))
        return feld

    def _abschnitt_menue(self, kopf: QWidget, n: int, anzahl: int) -> MenueListe:
        """Menü ⌄ des Abschnitts ``n`` aus ``daten/abschnitte.json``. „Zusammenführen zu“ zählt wie die Kopfzeilen ab 1 und überspringt den
        eigenen Abschnitt; vorgeschlagen ist der davor (beim ersten der danach)."""
        aktionen = {"hinzufuegen": lambda: self._abschnitt_anhaengen(n),
                    "zusammenfuehren": lambda ziel: self._abschnitte_zusammenfuehren(n, ziel - 1),
                    "loeschen": lambda: (self._abschnitt_waehlen(n), self._befehl("abschnittLoeschen")),
                    "umbenennen": lambda: self._abschnitt_umbenennen_beginnen(n)}
        zustaende = {"mehrere": lambda: anzahl > 1,
                     "ziel": lambda: (n if n > 0 else min(n + 2, anzahl), 1, anzahl, n + 1)}
        m = MenueListe(kopf)
        menue_aus_daten(m, lade("abschnitte")["menue"], MenueAnschluss(aktionen, zustaende))
        return m

    def _abschnitt_seitenbilder(self, seiten: range, seite_jetzt: int) -> QWidget:
        """Die Bilder der Seiten eines Abschnitts untereinander, mit eigener Rollleiste."""
        host = QWidget(); v = _spalte("inhalt", host)
        for k, i in enumerate(seiten):
            v.addWidget(self._seitenbild(i, k + 1, i == seite_jetzt), 0, Qt.AlignHCenter)
        v.addStretch(1)
        return rollflaeche(host)

    def _seitenbild(self, i: int, nummer: int, jetzt: bool) -> QWidget:
        """Blatt der Seite ``i`` als Papierkachel (die Seite der Schreibmarke blau umrandet), darunter ihre Nummer im Abschnitt.
        Zuerst ein leeres Blatt, das Bild folgt."""
        bild = self._abschn_bilder[1].get(i)
        if bild is None:
            bild = QPixmap(*GROESSE_ABSCHNITT_BILDCHEN); bild.fill(QColor(Farbe.WEISS))
            self._abschn_warte.append((self._abschn_stand, i))
        b = werkzeugknopf("standard", symbolbild=QIcon(bild), bildgroesse=QSize(*GROESSE_ABSCHNITT_BILDCHEN), tooltip=f"Seite {i + 1}",
                          name=f"Seite {i + 1}", umschaltbar=True, an=jetzt, aktion=lambda: self._seite_waehlen(i))
        rolle(b, "papierkachel")
        b.setProperty("abschnittSeite", i)
        zahl = QLabel(str(nummer)); zahl.setAlignment(Qt.AlignCenter)
        feld = QWidget(); v = _spalte("eng", feld)
        v.addWidget(b, 0, Qt.AlignHCenter); v.addWidget(zahl)
        return feld

    def _abschnitt_bild_rendern(self) -> None:
        """Das nächste wartende Seitenbild rendern und einsetzen."""
        if not self._abschn_warte:
            return
        stand, i = self._abschn_warte.pop(0)
        ed = self.get_editor()
        erg = self._abschn_bilder[0]
        if stand != self._abschn_stand or ed is None or erg is None or i >= len(erg.seiten):
            return
        dpr = self.devicePixelRatioF()
        breite, hoehe, roh = AN.seitenbild(ed.kennung, i, self._abschnitt_faktor(erg.seiten[i]) * dpr, ed.ansicht.papier)
        bild = QImage(roh, breite, hoehe, QImage.Format_RGBA8888).copy()
        bild.setDevicePixelRatio(dpr)
        pixmap = self._abschn_bilder[1][i] = QPixmap.fromImage(bild)
        for b in self._abschn_feld.findChildren(QToolButton):
            if b.property("abschnittSeite") == i:
                b.setIcon(QIcon(pixmap))
        if self._abschn_warte:
            self._abschn_t.start()

    @staticmethod
    def _abschnitt_faktor(seite) -> float:
        """Maßstab, mit dem das Blatt in ``GROESSE_ABSCHNITT_BILDCHEN`` passt."""
        e = seite.einrichtung
        breite, hoehe = (mm_zu_px(e.width_mm), mm_zu_px(e.height_mm)) if e is not None else (seite.breite_px, seite.hoehe_px)
        rahmen_b, rahmen_h = GROESSE_ABSCHNITT_BILDCHEN
        return min(rahmen_b / max(breite, 1), rahmen_h / max(hoehe, 1))

    # ---- Bedienung ----------------------------------------------------------------------------------------------------------------------
    def _abschnitte_klappen(self, auf: bool) -> None:
        """Alle Abschnitte auf- oder zuklappen."""
        ed = self.get_editor()
        self._abschn_offen = set(range(ed.abschnitte_anzahl())) if auf and ed is not None else set()
        self._abschnitte()

    def _abschnitt_klappen(self, n: int) -> None:
        """Einen Abschnitt auf- oder zuklappen."""
        self._abschn_offen ^= {n}
        self._abschnitte()

    def _abschnitt_waehlen(self, n: int) -> None:
        """Schreibmarke an den Anfang des Abschnitts."""
        ed = self.get_editor()
        if ed is not None:
            ed.abschnitt_gehe(n)
            ed.marke_zeigen()
            self._abschnitte()

    def _abschnitt_anhaengen(self, n: int) -> None:
        """Hinter dem Abschnitt einen neuen, leeren beginnen und aufklappen; die Schreibmarke steht darin."""
        ed = self.get_editor()
        if ed is not None and ed.abschnitt_anhaengen(n):
            self._abschn_offen = {i + (i > n) for i in self._abschn_offen} | {n + 1}
            ed.marke_zeigen()
            self._abschnitte()

    def _abschnitte_zusammenfuehren(self, n: int, ziel: int) -> None:
        """Den Abschnitt ``n`` mit dem Abschnitt ``ziel`` zusammenführen; die Abschnitte dahinter rücken auf."""
        ed = self.get_editor()
        if ed is None or ziel == n or not ed.abschnitte_zusammenfuehren(n, ziel):
            return
        vorn, hinten = sorted((n, ziel))
        self._abschn_offen = {i for i in self._abschn_offen if i < vorn} | {vorn} | {i - (hinten - vorn) for i in self._abschn_offen if i > hinten}
        self._abschnitte()

    def _abschnitt_umbenennen_beginnen(self, n: int) -> None:
        """An Stelle des Titels das Namensfeld zeigen; kommen Abschnitte dazu oder fallen weg, schließt es ohne Übernahme."""
        ed = self.get_editor()
        if ed is not None:
            self._abschn_umbenennen = (n, ed.abschnitte_anzahl())
            self._abschnitte()

    def _abschnitt_name_fertig(self, n: int, name: str) -> None:
        """Eingabe beendet: übernehmen, sobald Qt wieder frei ist — das Feld kann gerade beim Neuaufbau verschwinden."""
        QTimer.singleShot(0, self, lambda: self._abschnitt_umbenannt(n, name))

    def _abschnitt_umbenannt(self, n: int, name: str) -> None:
        """Den Namen übernehmen und das Namensfeld schließen; schon abgebrochen, übernommen oder die Abschnitte haben sich verschoben: nichts."""
        ed = self.get_editor()
        if ed is None or self._abschn_umbenennen != (n, ed.abschnitte_anzahl()):
            return
        self._abschn_umbenennen = None
        if name.strip() != ed.abschnitt_name(n):
            ed.abschnitt_umbenennen(n, name)
        self._abschnitte()

    def _abschnitt_umbenennen_abbrechen(self) -> None:
        """Umbenennen abbrechen (Esc)."""
        self._abschn_umbenennen = None
        self._abschnitte()

    def _seite_waehlen(self, i: int) -> None:
        """Zur Seite springen."""
        ed = self.get_editor()
        if ed is not None and gehe_zu_element(ed.kennung, "Seite", str(i + 1)):
            ed.fokus_setzen()
            self._abschnitte()
