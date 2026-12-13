"""Optionen ▸ KI: die Seite mit Modellen je Aufgabe, API-Schlüssel, Standardmodell, eigenen Anbietern, Assistenten und Verbrauch.

``KiSeite(ansicht, titel).bauen()`` liefert die fertige Seite; jeder Abschnitt der Seite ist ein eigener Schritt."""
from __future__ import annotations

from PySide6.QtCore import QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QApplication, QComboBox, QLabel, QLineEdit, QMessageBox, QWidget
import shiboken6

from vcl.oberflaeche.widgets.bausteine.farben import rolle as _rolle
from vcl.oberflaeche.widgets.bausteine.interaktion import zeilenfeld
from vcl.oberflaeche.widgets.bausteine.felder import AssistentenListe
from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.schrift import text_label
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte
from vcl.oberflaeche.widgets.bausteine.zustaende import ausfuehren
from vcl.oberflaeche.widgets.dialoge.ki import KIEinstellungenDialog, modell_felder_fuellen
from vcl.oberflaeche.widgets.dialoge.optionen_seiten.gemeinsam import _Seite
from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
from writer.anbindung import empfaenger
from writer.funktionen import ki as KD


class KiSeite:
    """Baut die Seite „KI“ der Optionen für die Ansicht ``ansicht`` (ihr Fenster ist ``ansicht.w``)."""

    def __init__(self, ansicht, titel) -> None:
        """Baut KiSeite auf."""
        self.ansicht, self.w = ansicht, ansicht.w
        self.p = _Seite(self.w, titel)
        self.k = self.w.ki.konfig
        self.geaendert = self.w.ki.geaendert
        self.f = self.p.gruppe(_t("optionen.lunivo.pruefung_und_ki"))
        self.combos: dict[str, QComboBox] = {}

    def bauen(self):
        """KI-Seite aufbauen."""
        self.aufgaben_bauen()
        self.schluessel_bauen()
        self.modell_bauen()
        self.anbieter_bauen()
        self.assistenten_bauen()
        self.verbrauch_bauen()
        self.alles_neu(); self.schluessel_stand()
        verbindung = self.w.ki.geaendert.connect(lambda: (self.aufgaben_fuellen(), self.modell_fuellen(), self.anbieter_fuellen()))
        self.p.destroyed.connect(lambda *_: self.trennen(verbindung))       # sonst greift die Verbindung nach dem Schließen der Seite auf gelöschte Felder
        self.p.abschluss()
        return self.p

    def trennen(self, verbindung) -> None:
        """Verbindung zum KI-Dienst lösen. Ist der Dienst schon abgebaut (Programmende: er ist das ältere Kind des Fensters), hat Qt sie bereits selbst gelöst."""
        if shiboken6.isValid(self.w.ki):
            self.w.ki.geaendert.disconnect(verbindung)

    # ---- Modelle je Aufgabe ----
    def standard_name(self) -> str:
        """Name des Standardmodells."""
        k = self.k
        mid = k["modell"]
        if not mid:
            return "(keines)"
        for m in k.alle_modelle():
            if m.id == mid:
                return m.name
        return mid[len(KD.ollama_marke()):] if mid.startswith(KD.ollama_marke()) else mid

    def aufgaben_fuellen(self) -> None:
        """Modellauswahl je Aufgabe füllen."""
        for aufgabe, c in self.combos.items():
            modell_felder_fuellen(c, self.k, aufgabe, standard=_t("optionen.lunivo.standard_0").format(self.standard_name()))

    def aufgaben_bauen(self) -> None:
        """Bereich der Aufgabenzuordnung."""
        f, k, geaendert = self.f, self.k, self.geaendert
        f.addRow(text_label(_t("optionen.lunivo.ki_konfiguration"), umbruch=False))
        for aufgabe, name in KD.aufgaben():
            c = Auswahlfeld()
            self.combos[aufgabe] = c
            c.currentIndexChanged.connect(lambda _i, a=aufgabe, c=c: (k.aufgabe_setzen(a, c.currentData() or ""), geaendert.emit()))
            f.addRow(name, c)
        self.mb = knopf("standard", _t("optionen.lunivo.ki_modelle_bearbeiten"), ohne_rand=True, hand=True)
        self.mb.setProperty("akzentSchrift", True); _rolle(self.mb, "link_links")
        f.addRow(self.mb)

    # ---- API-Schlüssel ----
    def schluessel_bauen(self) -> None:
        """Bereich des Zugangsschlüssels."""
        f, k, geaendert = self.f, self.k, self.geaendert
        schluessel = self.schluessel = zeilenfeld("frei", k["apiKey"], platzhalter="sk-ant-…", passwort=True)
        schluessel.setProperty("optName", _t("optionen.lunivo.api_schluessel"))
        f.addRow(_t("optionen.lunivo.api_schluessel"), schluessel)
        self.hinweis = QLabel(); _rolle(self.hinweis, "hinweis"); self.hinweis.setWordWrap(True)
        f.addRow(self.hinweis)
        zeile = QWidget(); h = _reihe("standard", zeile)
        zeigen = knopf("standard", _t("optionen.lunivo.anzeigen"), umschaltbar=True)
        kopie = knopf("standard", _t("optionen.lunivo.kopieren"))
        loeschen = knopf("standard", _t("optionen.lunivo.schluessel_loeschen"))
        erstellen = knopf("standard", _t("optionen.lunivo.schluessel_erstellen"), ohne_rand=True, hand=True)
        erstellen.setProperty("akzentSchrift", True); _rolle(erstellen, "link")
        self.schluessel_knoepfe = (zeigen, kopie, loeschen)
        for b in (zeigen, kopie, loeschen, erstellen):
            h.addWidget(b)
        h.addStretch(1)
        f.addRow(zeile)
        schluessel.editingFinished.connect(lambda: (k.setze("apiKey", schluessel.text().strip()), self.schluessel_stand(), geaendert.emit()))
        schluessel.textChanged.connect(lambda _text: [b.setEnabled(bool(schluessel.text().strip())) for b in (zeigen, kopie, loeschen)])
        zeigen.toggled.connect(lambda an: (schluessel.setEchoMode(QLineEdit.Normal if an else QLineEdit.Password),
                                           zeigen.setText(_t("optionen.lunivo.verbergen") if an else _t("optionen.lunivo.anzeigen"))))
        kopie.clicked.connect(lambda: QApplication.clipboard().setText(schluessel.text().strip()))
        loeschen.clicked.connect(lambda: self.schluessel_loeschen())
        erstellen.clicked.connect(lambda: QDesktopServices.openUrl(QUrl("https://console.anthropic.com/settings/keys")))

    def schluessel_stand(self) -> None:
        """Speicherort und Stand des Schlüssels anzeigen."""
        k = self.k
        self.hinweis.setText(_t("optionen.lunivo.gespeichert_in") + k.pfad + _t("optionen.lunivo.nur_fuer_dich_lesbar_bei_nutzung_von_cla") if k["apiKey"] else
                             _t("optionen.lunivo.kein_schluessel_fuer_das_modell_auf_dies"))
        for b in self.schluessel_knoepfe:
            b.setEnabled(bool(self.schluessel.text().strip()))

    def schluessel_loeschen(self) -> None:
        """Schlüssel nach Rückfrage löschen."""
        if QMessageBox.question(self.ansicht, _t("optionen.lunivo.schluessel_loeschen"), _t("optionen.lunivo.den_gespeicherten_schluessel_wirklich_lo")) == QMessageBox.Yes:
            self.schluessel.clear(); self.k.setze("apiKey", ""); self.schluessel_stand(); self.geaendert.emit()

    # ---- Standardmodell ----
    def modell_bauen(self) -> None:
        """Bereich der Modellwahl."""
        k, geaendert = self.k, self.geaendert
        modell = self.modell = Auswahlfeld()
        self.f.addRow(_t("optionen.lunivo.ki_modell"), modell)
        modell.currentIndexChanged.connect(lambda _i: (k.setze("modell", modell.currentData()), self.aufgaben_fuellen(), geaendert.emit()))

    def modell_fuellen(self) -> None:
        """Modellliste füllen."""
        k, modell = self.k, self.modell
        modell.blockSignals(True); modell.clear()
        modell.addItem("(keines)", "")
        for mid, name in KD.modelle_fest():
            modell.addItem(name, mid)
        for m in self.w.ki.ki.ollama_modelle():
            modell.addItem(_t("optionen.lunivo.auf_diesem_rechner_0").format(m), KD.ollama_marke() + m)
        for a in k.anbieter():
            modell.addItem(f"{a.name} ({a.modell})", KD.eigen_marke() + a.id)
        modell.setCurrentIndex(max(0, modell.findData(k["modell"])))
        modell.blockSignals(False)

    # ---- Eigene Anbieter ----
    def anbieter_bauen(self) -> None:
        """Bereich der Anbieter."""
        f = self.f
        anb = QWidget(); self.av = _spalte("zeile", anb)
        anb.setProperty("optName", _t("optionen.lunivo.eigene_anbieter"))
        f.addRow(QLabel(_t("optionen.lunivo.eigene_anbieter")))
        f.addRow(anb)
        neuer = knopf("standard", _t("optionen.lunivo.anbieter_hinzufuegen"))
        f.addRow(neuer)
        neuer.clicked.connect(lambda: self.einstellungen_bearbeiten())
        self.mb.clicked.connect(lambda: self.einstellungen_bearbeiten())

    def anbieter_fuellen(self) -> None:
        """Anbieterliste neu aufbauen."""
        k, av, geaendert = self.k, self.av, self.geaendert
        while av.count():
            it = av.takeAt(0)
            if it.widget():
                it.widget().deleteLater()
        if not k.anbieter():
            av.addWidget(QLabel(_t("optionen.lunivo.noch_keiner_angelegt_ollama_openai_openr")))
        for a in k.anbieter():
            z = QWidget(); zh = _reihe("standard", z)
            teile = [a.modell, _t("optionen.lunivo.lokaler_anbieter") if KD.ist_lokale_url(a.url) else _t("optionen.lunivo.ueber_das_internet")]
            zh.addWidget(QLabel(f"{a.name}  ·  {' · '.join(t for t in teile if t)}"), 1)
            eb = knopf("standard", _t("optionen.lunivo.entfernen"))
            eb.clicked.connect(lambda _=False, i=a.id: (k.anbieter_entfernen(i), self.alles_neu(), geaendert.emit()))
            zh.addWidget(eb)
            av.addWidget(z)

    def alles_neu(self) -> None:
        """Alle Bereiche neu füllen."""
        self.aufgaben_fuellen(); self.modell_fuellen(); self.anbieter_fuellen()

    def einstellungen_bearbeiten(self) -> None:
        """KI-Einstellungsdialog öffnen."""
        ausfuehren(KIEinstellungenDialog(self.w, 0))
        self.alles_neu(); self.geaendert.emit()

    # ---- Assistenten, Empfänger, Verbrauch ----
    def assistenten_bauen(self) -> None:
        """Bereich der Assistenten."""
        f, w = self.f, self.w
        f.addRow(QLabel(_t("optionen.lunivo.assistenten")))
        ass = AssistentenListe(w); ass.setProperty("optName", _t("optionen.lunivo.assistenten"))
        f.addRow(ass)
        wen = Auswahlfeld(); wen.addItems(empfaenger())
        wen.setCurrentText(w.assistant.thema)
        wen.currentTextChanged.connect(w.assistant.setze_thema)
        w.assistant.themaGeaendert.connect(lambda t: wen.currentText() != t and (wen.blockSignals(True), wen.setCurrentText(t), wen.blockSignals(False)))
        f.addRow(_t("optionen.lunivo.fuer_wen_der_text_ist"), wen)

    def verbrauch_bauen(self) -> None:
        """Bereich des Verbrauchs."""
        k = self.k
        verbrauch = QWidget(); vh = _reihe("zeile", verbrauch)
        vh.addWidget(QLabel(_t("optionen.lunivo.verbrauch")))
        vh.addWidget(QLabel(_t("optionen.lunivo.noch_nichts_verbraucht") if not k["kosten"] else _t("optionen.lunivo.bisherige_kosten_0").format(KD.als_geld(k['kosten']))))
        auf = knopf("standard", _t("optionen.lunivo.guthaben_aufladen"), ohne_rand=True, hand=True)
        auf.setProperty("akzentSchrift", True); _rolle(auf, "link")
        auf.clicked.connect(lambda: QDesktopServices.openUrl(QUrl("https://console.anthropic.com/settings/billing")))
        vh.addWidget(auf); vh.addStretch(1)
        self.f.addRow(verbrauch)
