"""Websuche panel: aus dem früheren Modul „ki_einstellungen_panels“ herausgelöst."""
from __future__ import annotations
from vcl.oberflaeche.widgets.bausteine.interaktion import zeilenfeld
from vcl.oberflaeche.widgets.bausteine.interaktion import haken_haken as haken
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.zustaende import spalte as _spalte
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QWidget
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_stil
from writer.funktionen import ki as KD, ki as W
from vcl.oberflaeche.widgets.bausteine.zustaende import FormularGitter


class WebsuchePanel(QWidget):
    """Websuche für den KI-Chat: Anbieter, Adresse oder Schlüssel, Zahl der Treffer. Ein: die Frage geht an den Suchanbieter."""

    def __init__(self, konfig):
        """Baut WebsuchePanel auf."""
        super().__init__()
        from PySide6.QtWidgets import QCheckBox, QSpinBox
        self.k = konfig
        o = konfig.websuche_optionen()
        v = _spalte("oben", self)
        self.an = haken("standard", "Websuche im KI-Chat verwenden", an=bool(o.an))
        v.addWidget(self.an)
        h = QLabel("Ist die Websuche an, geht Ihre Frage an den Suchanbieter (bei einer SearXNG-Instanz auf diesem Rechner bleibt sie hier). "
                   "Die Treffer werden der KI als Quellen mitgegeben.")
        h.setWordWrap(True); hinweis_stil(h)
        v.addWidget(h)
        f = FormularGitter()
        self.anbieter = Auswahlfeld()
        for schl, name in W.websuche_anbieter():
            self.anbieter.addItem(name, schl)
        self.anbieter.setCurrentIndex(max(0, self.anbieter.findData(o.anbieter)))
        self.url = zeilenfeld("frei", o.url, platzhalter="https://searx.example.org")
        self.schluessel = zeilenfeld("frei", o.schluessel, passwort=True)
        self.anzahl = QSpinBox(); self.anzahl.setRange(1, 10); self.anzahl.setValue(int(o.anzahl))
        f.zeile("Anbieter", self.anbieter); f.zeile("Adresse (SearXNG)", self.url); f.zeile("API-Schlüssel (Brave)", self.schluessel)
        f.zeile("Treffer", self.anzahl)
        v.addLayout(f)
        t = knopf("standard", "Testen", aktion=self._testen)
        self.stand = QLabel(""); self.stand.setWordWrap(True)
        v.addWidget(t, 0, Qt.AlignLeft); v.addWidget(self.stand); v.addStretch(1)

    def werte(self) -> dict:
        """Einstellungen der Websuche."""
        return {"an": self.an.isChecked(), "anbieter": self.anbieter.currentData(), "url": self.url.text().strip(),
                "schluessel": self.schluessel.text().strip(), "anzahl": self.anzahl.value()}

    def _testen(self) -> None:
        """Websuche testen."""
        try:
            t = W.websuche("Lunivo Writer", **self.werte())
            self.stand.setText(f"Verbunden — {len(t)} Treffer.")
        except (OSError, ValueError) as e:
            self.stand.setText(f"Nicht erreichbar: {getattr(e, 'reason', e)}")

    def uebernehmen(self) -> None:
        """Einstellungen speichern."""
        self.k.websuche_setzen(**self.werte())
