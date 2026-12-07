"""Hyperlink-Fenster: setzt die Teile zusammen und führt Auswahl, Prüfung und Ergebnis. Die Seiten stehen in ``hyperlink_seiten``,
Texte in ``texte.json``, Reihenfolge und Knöpfe in ``hyperlink.json``."""
from __future__ import annotations

from PySide6.QtWidgets import QDialog, QInputDialog, QStackedWidget, QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import BREITE_NAVIGATION_OPTIONEN
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_aus_daten, zeilenfeld
from vcl.oberflaeche.widgets.bausteine.rahmen import rahmen_rahmen
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import ZweiSpalter, reihe as _reihe, spalte as _spalte
from vcl.oberflaeche.widgets.dialoge.dokument import Ansichten, FensterHuelle, Ordnernavigation, Ordnerzeile, Seitenleiste, knopfzeile, symbol
from vcl.oberflaeche.widgets.dialoge.einfuegen.einfuegen_fenster_hilfen import _titel
from vcl.oberflaeche.widgets.dialoge.einfuegen.hyperlink_seiten import DateiSeite, DokumentSeite, MailSeite, adresse_zu_href


class HyperlinkDialog(FensterHuelle, Ordnernavigation, QDialog):
    """„Hyperlink“ im Rahmen des Öffnen-Fensters: links die Ziele, rechts oben „Anzuzeigender Text“ und „QuickInfo …“, darunter die Seite des
    gewählten Ziels. Das Fenster fügt nichts ein; ``ergebnis()`` liefert, was der Aufrufer braucht.

        d = HyperlinkDialog(parent, text="markierter Text", ziele=verweise.querverweis_ziele(), anfang=verweise.dokumentanfang(), ordner=..., adressen=[...])
        if d.exec(): d.ergebnis()   # {"art": "datei"|"dokument"|"mail", "href" | "ziel", "text", "tipp"}
    """

    def __init__(self, parent=None, *, text: str = "", ziele=None, anfang=None, ordner: str = "", adressen: list[str] | None = None):
        """Baut HyperlinkDialog auf."""
        super().__init__(parent)
        import os
        from PySide6.QtCore import QDir
        daten = lade("hyperlink")
        self.huelle_einrichten(_t(daten["titel"]))
        self.navigation_vorbereiten()
        self.tipp = ""
        self._art = 0
        self.seitenleiste = Seitenleiste(_t(daten["titel"]), self.art_waehlen,
                                         [(_t(z["text"]), i, symbol(z["symbol"])) for i, z in enumerate(daten["ziele"])])
        self.leiste = Ordnerzeile(self.zurueck, self.neuer_ordner, self.gehe_zu)
        self.ansichten = Ansichten(self, self._angeklickt, self._doppelklick)
        self.ansichten.als_fliessliste()
        # Kopf: Anzuzeigender Text und QuickInfo
        rechts_box = QWidget(); rechts_box.setObjectName("sfRechts")
        rechts = _spalte("fenster", rechts_box)
        rechts.addLayout(self.huelle_kopfzeile(maximieren=False))
        kopf = _reihe("standard")
        self.text = zeilenfeld("standard", text, platzhalter=_t("hyperlink.anzuzeigender_text_platzhalter"))
        quickinfo = knopf_aus_daten(daten["knoepfe"]["quickinfo"], self._quickinfo)
        kopf.addWidget(_titel(_t("hyperlink.anzuzeigender_text"), self.text)); kopf.addWidget(self.text, 1); kopf.addWidget(quickinfo)
        rechts.addLayout(kopf)
        # Seiten, in der Reihenfolge der Ziele
        self.datei = DateiSeite(self.leiste, self.ansichten, self._pruefen)
        self.dokument = DokumentSeite(ziele, anfang, self._pruefen)
        self.mail_seite = MailSeite(adressen, self._pruefen)
        seiten = {"datei": self.datei, "dokument": self.dokument, "mail": self.mail_seite}
        self.seiten = QStackedWidget(); rechts.addWidget(self.seiten, 1)
        self._reihenfolge = [z["schluessel"] for z in daten["ziele"]]
        for schluessel in self._reihenfolge:
            self.seiten.addWidget(seiten[schluessel])
        self.adresse, self.stellen = self.datei.adresse, self.dokument.stellen
        self.mail, self.betreff, self.zuletzt = self.mail_seite.mail, self.mail_seite.betreff, self.mail_seite.zuletzt
        # Fuß: Abbrechen und Bestätigen wie im Öffnen-Fenster
        fuss, self.ok, abbrechen = knopfzeile(_t("hyperlink.bestaetigen"))
        rechts.addWidget(rahmen_rahmen("linie_waagerecht"))
        rechts.addLayout(fuss)
        self.ok.clicked.connect(self.accept); abbrechen.clicked.connect(self.reject)
        self.spalten = ZweiSpalter(self.seitenleiste.widget, rechts_box, breit_ab=0, links_breite=BREITE_NAVIGATION_OPTIONEN)
        _spalte("kein", self).addWidget(self.spalten)
        self.ansicht(1)
        self.gehe_zu(ordner if ordner and os.path.isdir(ordner) else QDir.homePath(), merken=False)
        self.art_waehlen(0)

    # ---- Dateiansicht --------------------------------------------------------------------------------------------------------
    def _angeklickt(self, i) -> None:
        """Angeklickte Datei als Adresse übernehmen."""
        if not self.ansichten.modell.isDir(i):
            self.adresse.setText(self.ansichten.modell.filePath(i))

    def _doppelklick(self, i) -> None:
        """Ordner betreten oder Datei übernehmen."""
        pfad = self.ansichten.modell.filePath(i)
        if self.ansichten.modell.isDir(i):
            self.gehe_zu(pfad)
        else:
            self.adresse.setText(pfad); self._pruefen()
            if self.ok.isEnabled():
                self.accept()

    # ---- Auswahl und Prüfung -------------------------------------------------------------------------------------------------
    def _quickinfo(self) -> None:
        """QuickInfo eingeben."""
        t, ok = QInputDialog.getText(self, _t("hyperlink.quickinfo_titel"), _t("hyperlink.quickinfo_frage"), text=self.tipp)
        if ok:
            self.tipp = t.strip()

    def art_waehlen(self, i: int) -> None:
        """Art des Verweises wählen."""
        self._art = i
        self.seiten.setCurrentIndex(i); self.seitenleiste.markieren(i); self._pruefen()

    def _pruefen(self) -> None:
        """OK nur bei gültiger Eingabe erlauben."""
        self.ok.setEnabled(self.seiten.currentWidget().gut())

    # ---- Ergebnis ------------------------------------------------------------------------------------------------------------
    @staticmethod
    def adresse_zu_href(adresse: str) -> str:
        """Eingabe in eine Verweisadresse wandeln."""
        return adresse_zu_href(adresse)

    def ergebnis(self) -> dict:
        """Angaben des Verweises."""
        r = self.seiten.currentWidget().werte()
        vorgabe = r.pop("standardtext")
        r.update(text=self.text.text().strip() or vorgabe, tipp=self.tipp)
        return r
