"""Die Liste der Assistenten (Schnelle KI-Aktionen und fortlaufende Assistenten) mit Hauptschalter — EIN Baustein für KI-Einstellungen und Optionen.

    AssistentenListe(fenster)      # liest ``fenster.ki.konfig``, schaltet über ``fenster.ki`` (``assistent_an_setzen``, ``dauerbetrieb_setzen``),
                                   # legt über die Befehle ``w.kiAssistentErstellen`` / ``w.schnelleAktionErstellen`` an; folgt ``ki.geaendert``
"""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.interaktion import haken_haken as haken
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QCheckBox, QLabel, QPushButton, QWidget

from vcl.oberflaeche.widgets.bausteine.zustaende import FlussLayout
from vcl.oberflaeche.widgets.bausteine.zustaende import UmbruchSchalter, abschnittstitel
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_NORMAL, RAND_KEIN, RAND_ZEILE
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_stil

ART_TEXTE = {"aktion": "Aktion", "fortlaufend": "Fortlaufend"}
TEXT_DAUERBETRIEB = "Fortlaufende Assistenten einschalten"
TEXT_DATENSCHUTZ = ("Fortlaufende Assistenten senden den geänderten Absatz automatisch an das gewählte KI-Modell. Bei einem Anbieter im Internet "
                    "verlässt der Text dabei den Rechner und es können Kosten entstehen. Lokale Modelle (Ollama) kosten nichts und bleiben auf diesem Rechner.")
TEXT_LEER = "Noch keiner angelegt."


class AssistentenListe(QWidget):
    """Liste der KI-Assistenten mit Schaltern."""
    def __init__(self, fenster, parent=None):
        """Baut AssistentenListe auf."""
        super().__init__(parent)
        self.fenster = fenster
        v = _spalte("standard", self)
        self.haupt = UmbruchSchalter(TEXT_DAUERBETRIEB)
        self.haupt.clicked.connect(self._haupt_geklickt)
        v.addWidget(self.haupt)
        info = QLabel(TEXT_DATENSCHUTZ); info.setWordWrap(True); hinweis_stil(info)
        v.addWidget(info)
        v.addWidget(abschnittstitel("Assistenten"))
        self._zeilen = _spalte("standard")
        v.addLayout(self._zeilen)
        knoepfe = FlussLayout()
        self.neu_assistent = knopf("standard", "Neuen Assistenten erstellen …")
        self.neu_aktion = knopf("standard", "Schnelle KI-Aktion erstellen …")
        self.neu_assistent.clicked.connect(lambda: fenster.befehle.tun("w.kiAssistentErstellen"))
        self.neu_aktion.clicked.connect(lambda: fenster.befehle.tun("w.schnelleAktionErstellen"))
        knoepfe.addWidget(self.neu_assistent); knoepfe.addWidget(self.neu_aktion)
        v.addLayout(knoepfe)
        fenster.ki.geaendert.connect(self.neu_lesen)
        self.neu_lesen()

    def _haupt_geklickt(self, an: bool) -> None:
        """Dauerbetrieb insgesamt ein- oder ausschalten."""
        self.fenster.ki.dauerbetrieb_setzen(an)
        self.neu_lesen()                                                  # lehnt der Dienst ab (z. B. keine Einwilligung), zeigt der Haken den echten Stand

    def neu_lesen(self) -> None:
        """Liste neu aufbauen."""
        ki = self.fenster.ki
        self.haupt.setChecked(ki.dauerbetrieb())
        while self._zeilen.count():
            it = self._zeilen.takeAt(0)
            w = it.widget()
            if w is not None:
                w.setParent(None); w.deleteLater()
        liste = ki.konfig.assistenten()
        if not liste:
            self._zeilen.addWidget(QLabel(TEXT_LEER))
        for a in liste:
            z = QWidget(); h = _reihe("zeile", z)
            art = a.art
            if art == "fortlaufend":
                an = haken("standard", an=bool(a.an), tooltip="Assistent einschalten")
                an.clicked.connect(lambda c, i=a.id: (ki.assistent_an_setzen(i, c), self.neu_lesen()))
                h.addWidget(an)
            name = QLabel(f"{a.name}  ·  {ART_TEXTE.get(art, art)}"); name.setWordWrap(True)
            h.addWidget(name, 1)
            e = knopf("standard", "Entfernen")
            e.clicked.connect(lambda _=False, i=a.id: (ki.konfig.assistent_entfernen(i), ki.geaendert.emit()))
            h.addWidget(e, 0, Qt.AlignTop)
            self._zeilen.addWidget(z)
