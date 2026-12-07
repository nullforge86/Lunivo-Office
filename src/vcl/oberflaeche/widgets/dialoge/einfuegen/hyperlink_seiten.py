"""Hyperlink-Fenster, die Seiten je Ziel: Datei oder Webseite, Aktuelles Dokument, E-Mail-Adresse.

Jede Seite ist ein Widget mit ``gut()`` (reicht die Eingabe für OK?) und ``werte()`` (Art und Ziel für ``ergebnis()``; ``standardtext`` ist der
Text, den der Link bekommt, wenn „Anzuzeigender Text“ leer bleibt). Texte und Gruppennamen kommen aus ``texte.json`` und ``hyperlink.json``."""
from __future__ import annotations

from PySide6.QtCore import Qt, QUrl, QUrlQuery
from PySide6.QtWidgets import QListWidget, QTreeWidget, QTreeWidgetItem, QWidget

from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_aus_daten, zeilenfeld
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte
from vcl.oberflaeche.widgets.dialoge.einfuegen.einfuegen_fenster_hilfen import _titel


def adresse_zu_href(adresse: str) -> str:
    """Eingabe → Linkziel: Dateipfad → file://…, „www.…“ → https://…, sonst unverändert."""
    import os
    a = adresse.strip()
    if a.startswith(("/", "~")):
        return QUrl.fromLocalFile(os.path.expanduser(a)).toString()
    if "://" not in a and not a.startswith(("mailto:", "#")) and "." in a and " " not in a:
        return "https://" + a
    return a


class DateiSeite(QWidget):
    """Ordnerzeile und Dateiansicht des Öffnen-Fensters (vom Fenster gestellt), darunter „Adresse“ und „Lesezeichen …“."""

    def __init__(self, ordnerzeile, ansichten, geaendert):
        """Baut DateiSeite auf."""
        super().__init__()
        v = _spalte("standard", self)
        v.addLayout(ordnerzeile.zeile)
        v.addWidget(ansichten.widget, 1)
        z = _reihe("standard")
        self.adresse = zeilenfeld("standard", platzhalter=_t("hyperlink.adresse_platzhalter"))
        marken = knopf_aus_daten(lade("hyperlink")["knoepfe"]["lesezeichen"])
        marken.setEnabled(False)
        z.addWidget(_titel(_t("hyperlink.adresse"), self.adresse)); z.addWidget(self.adresse, 1); z.addWidget(marken)
        v.addLayout(z)
        self.adresse.textChanged.connect(lambda _t_: geaendert())

    def gut(self) -> bool:
        """Wahr, wenn eine Adresse eingegeben ist."""
        return bool(self.adresse.text().strip())

    def werte(self) -> dict:
        """Angaben eines Datei- oder Webverweises."""
        return {"art": "datei", "href": adresse_zu_href(self.adresse.text()), "standardtext": self.adresse.text().strip()}


class DokumentSeite(QWidget):
    """Eine Stelle im eigenen Dokument: Anfang, Überschriften und Textmarken."""

    def __init__(self, ziele, anfang, geaendert):
        """Baut DokumentSeite auf."""
        super().__init__()
        v = _spalte("standard", self)
        self.stellen = QTreeWidget(); self.stellen.setHeaderHidden(True); self.stellen.setAccessibleName(_t("hyperlink.stelle_name"))
        v.addWidget(_titel(_t("hyperlink.stelle_waehlen"), self.stellen)); v.addWidget(self.stellen, 1)
        self._anfang_text = _t("hyperlink.anfang_des_dokuments")
        anfang_zeile = QTreeWidgetItem([self._anfang_text]); anfang_zeile.setData(0, Qt.UserRole, anfang)
        self.stellen.addTopLevelItem(anfang_zeile)
        gruppen = {}
        for art, name in lade("hyperlink")["gruppen"].items():             # alle Gruppen stehen immer da, auch ohne Einträge
            gruppen[art] = QTreeWidgetItem([_t(name)]); gruppen[art].setFlags(Qt.ItemIsEnabled)
            self.stellen.addTopLevelItem(gruppen[art])
        for z in ziele or []:
            if z.art in gruppen:
                zeile = QTreeWidgetItem([z.text]); zeile.setData(0, Qt.UserRole, z); gruppen[z.art].addChild(zeile)
        self.stellen.expandAll(); self.stellen.setCurrentItem(anfang_zeile)
        self.stellen.currentItemChanged.connect(lambda *_a: geaendert())

    def gut(self) -> bool:
        """Wahr, wenn eine Stelle gewählt ist."""
        it = self.stellen.currentItem()
        return it is not None and it.data(0, Qt.UserRole) is not None

    def werte(self) -> dict:
        """Angaben eines Verweises im Dokument."""
        ziel = self.stellen.currentItem().data(0, Qt.UserRole)
        return {"art": "dokument", "ziel": ziel, "standardtext": (ziel.text if ziel is not None else "") or self._anfang_text}


class MailSeite(QWidget):
    """E-Mail-Adresse, Betreff und die zuletzt benutzten Adressen."""

    def __init__(self, adressen, geaendert):
        """Baut MailSeite auf."""
        super().__init__()
        v = _spalte("standard", self)                                       # Beschriftung jeweils über dem Feld
        self.mail = zeilenfeld("standard"); self.betreff = zeilenfeld("standard")
        self.zuletzt = QListWidget(); self.zuletzt.addItems(adressen or []); self.zuletzt.setAccessibleName(_t("hyperlink.mail_zuletzt_name"))
        for beschriftung, feld, dehnung in (("hyperlink.mail", self.mail, 0), ("hyperlink.betreff", self.betreff, 0), ("hyperlink.mail_zuletzt", self.zuletzt, 1)):
            v.addWidget(_titel(_t(beschriftung), feld)); v.addWidget(feld, dehnung)
        self.zuletzt.currentTextChanged.connect(self.mail.setText)
        self.mail.textChanged.connect(lambda _t_: geaendert())

    def gut(self) -> bool:
        """Wahr, wenn eine Mailadresse eingegeben ist."""
        return "@" in self.mail.text()

    def werte(self) -> dict:
        """Angaben eines Mailverweises."""
        adresse, betreff = self.mail.text().strip(), self.betreff.text().strip()
        u = QUrl("mailto:" + adresse)
        if betreff:
            q = QUrlQuery(); q.addQueryItem("subject", betreff); u.setQuery(q)
        return {"art": "mail", "href": u.toString(), "adresse": adresse, "standardtext": adresse}
