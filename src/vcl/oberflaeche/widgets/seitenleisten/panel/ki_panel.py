"""KI-Chat in der Seitenleiste (Bereich „KI“): nur Verdrahtung — Zustand und Logik liegen im Dienst (``dienst.chat_modell``), die Bausteine in ``vcl/oberflaeche/widgets/seitenleisten/chat/``."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.zustaende import spalte as _spalte

from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtWidgets import QWidget

from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf

from writer.funktionen.ki import kern_von
from writer.anbindung import hat_struktur, normalisieren
from vcl.oberflaeche.widgets.seitenleisten.chat import TITEL_DOKUMENT, TITEL_KI, FehlerKarte, KiBlase, NutzerBlase
from vcl.oberflaeche.widgets.seitenleisten.chat import ChatEingabeKasten      # ChatEingabe bleibt hier importierbar
from vcl.oberflaeche.widgets.seitenleisten.chat import ChatLeerzustand
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from vcl.oberflaeche.widgets.bausteine.abstaende import ABSTAND_MITTEL, RAND_CHAT
from vcl.oberflaeche.widgets.bausteine.zustaende import PanelRahmen, rollflaeche
from vcl.oberflaeche.widgets.bausteine.schrift import hinweis_label



class ChatPanel(QWidget):
    """KI-Chat: Kopf (Neues Gespräch, Verlauf, Übersetzen, KI-Einstellungen, Schließen), darunter je nach Phase Leerzustand mit Chips oder Nachrichten, Eingabekasten (mit Befehlen, Modell, Fußzeile). Ohne verbundenes Modell steht der Hinweis „KI-Modell verbinden“ mit dem Weg zu den KI-Einstellungen, die Eingabe ist gesperrt. ``oben`` (optional)
    steht unter dem Hinweis, etwa das Angebot, ein gefundenes Ollama zu nehmen. Die Übersetzungsansicht öffnet der Knopf „Übersetzen“ im Kopf — immer
    erreichbar, auch während eines Gesprächs — und, solange der Chat leer ist, der Chip „Text übersetzen“."""
    zurueck = Signal()

    def __init__(self, dienst, fenster, oben: QWidget | None = None):
        """Baut ChatPanel auf."""
        super().__init__()
        self.d, self.w = dienst, fenster
        self._phase = "leer"
        aussen = _spalte("kein", self)
        rahmen = PanelRahmen("KI-Chat", knoepfe=(("plus", "Neues Gespräch", self._neu), ("clock", "Verlauf", lambda: None),
                                                 ("languages", "Übersetzen", self._uebersetzen),
                                                 ("settings", "KI-Einstellungen", self._einstellungen)))
        rahmen.schliessen.connect(self.zurueck.emit)
        self.neu_knopf, self.verlauf_knopf = rahmen.knoepfe[0], rahmen.knoepfe[1]
        self.verlauf_menue = MenueListe(self.verlauf_knopf)
        self.verlauf_menue.aboutToShow.connect(self._verlauf_fuellen)
        self.verlauf_knopf.menue_setzen(self.verlauf_menue, geteilt=False)
        aussen.addWidget(rahmen)
        v = rahmen.inhalt
        v.setContentsMargins(*RAND_CHAT)              # der Chat nutzt die Breite der Seitenleiste; die anderen Panels behalten PANEL_INHALT_RAND
        # Hinweis, solange kein Modell verbunden ist
        self.hinweis = QWidget()
        hv = _spalte("standard", self.hinweis)
        hv.addWidget(hinweis_label("KI-Modell verbinden, um den KI-Chat zu aktivieren"))
        hb = knopf("standard", "KI-Einstellungen …", aktion=self._einstellungen)
        hv.addWidget(hb, 0, Qt.AlignLeft)
        v.addWidget(self.hinweis)
        if oben is not None:
            v.addWidget(oben)
        # Leerzustand (Chips) oder Nachrichten
        self.leerzustand = ChatLeerzustand(dienst)
        self.leerzustand.gewaehlt.connect(lambda t: self.eingabe.setText(t))
        self.leerzustand.uebersetzen.connect(self._uebersetzen)
        v.addWidget(self.leerzustand, 1)
        self.blasen = _spalte("standard"); self.blasen.setAlignment(Qt.AlignTop); self.blasen.setSpacing(ABSTAND_MITTEL)
        host = QWidget(); host.setLayout(self.blasen)
        self.scroll = rollflaeche(host)
        v.addWidget(self.scroll, 1)
        # Eingabe
        self.eingabezeile = QWidget()
        ev = _spalte("eng", self.eingabezeile)
        self.eingabe = ChatEingabeKasten(dienst)
        self.eingabe.senden.connect(self._senden)
        self.eingabe.bild.connect(self._bild)
        self.eingabe.meldung.connect(self._melden)
        self.eingabe.stopp.connect(dienst.chat_abbrechen)
        self.eingabe.neue_aktion.connect(lambda: self.w.befehle.tun("w.schnelleAktionErstellen"))
        self.eingabe.neuer_assistent.connect(lambda: self.w.befehle.tun("w.kiAssistentErstellen"))
        ev.addWidget(self.eingabe)
        v.addWidget(self.eingabezeile)
        dienst.chatGeaendert.connect(self.anzeige)
        dienst.chatTeil.connect(self._teil_zeigen)
        dienst.kontextGeaendert.connect(self._kontext)
        dienst.laeuft.connect(lambda _an: self.zustand())
        dienst.geaendert.connect(self._geaendert)
        self.anzeige()

    # ---- Zustand -> Anzeige
    def _geaendert(self) -> None:
        """KI-Einstellungen oder Modell geändert: Modellfeld, Chips und Zustand neu lesen."""
        self.eingabe.modelle_neu()
        self.leerzustand.neu_aufbauen()
        self.zustand()

    def _kontext(self) -> None:
        """Markierung oder Dokumentinhalt haben sich geändert: Chips neu, Ersetzen-Knöpfe nachziehen."""
        self.leerzustand.neu_aufbauen()
        self.zustand()
        for i in range(self.blasen.count()):
            w = self.blasen.itemAt(i).widget()
            if isinstance(w, KiBlase):
                w.kontext_neu()

    def zustand(self) -> None:
        """Verbunden ja/nein, Phase und Beschäftigung bestimmen, was sichtbar und bedienbar ist."""
        verbunden = self.d.kontext()[2]
        phase = self.d.chat_modell.phase
        self.hinweis.setVisible(not verbunden)
        self.leerzustand.setVisible(phase == "leer")
        self.scroll.setVisible(phase != "leer")
        self.neu_knopf.setVisible(phase != "leer")
        self.verlauf_knopf.setEnabled(True)
        self.eingabe.zustand_setzen(verbunden, self.d.chat_beschaeftigt)

    def anzeige(self) -> None:
        """Nachrichten aus ``dienst.chat_modell`` neu aufbauen."""
        m = self.d.chat_modell
        while self.blasen.count():
            it = self.blasen.takeAt(0)
            w = it.widget()
            if w is not None:
                w.hide(); w.setParent(None); w.deleteLater()
        for i, n in enumerate(m.nachrichten):
            if n.rolle == "mensch":
                b = NutzerBlase(n.text, n.bilder); b.inEingabe.connect(self.eingabe.setText)
            elif n.fehler:
                b = FehlerKarte(self.d, n.fehler); b.einstellungen.connect(self._einstellungen)
            else:
                self._ki_blasen(i, n)
                continue
            self.blasen.addWidget(b)
        self._teil_label = None
        if m.phase == "laufend":
            self._teil_label = hinweis_label(m.teil or "Die KI schreibt …", klein=not m.teil)
            self._teil_label.setWordWrap(True)
            self._teil_label_format(m.teil)
            self.blasen.addWidget(self._teil_label)
        if self._phase == "laufend" and m.phase == "bereit" and self.d.konfig.chat_optionen().direkt:
            ok, meldung = self.d.antwort_einfuegen(len(m.nachrichten) - 1)           # Option „direkt ins Dokument einfügen“ (derselbe Weg wie der Knopf)
            if not ok:
                self._melden(meldung)
        self._phase = m.phase
        self.zustand()
        QTimer.singleShot(0, self._zum_ende_scrollen)

    def _ki_blasen(self, i: int, n) -> None:
        """Eine KI-Antwort als getrennte Blasen: Notiz, Einleitung, Dokumenttext, Erklärung, Fundstellen/Kürzung. Ohne Trennung genau eine Blase."""
        einl, erkl = n.einleitung, n.erklaerung
        if n.notiz:
            self.blasen.addWidget(hinweis_label(n.notiz, klein=True))
        if einl:
            self.blasen.addWidget(KiBlase(self.d, einl, index=i, dokument=False, titel=TITEL_KI))
        kern = KiBlase(self.d, kern_von(n), n.cent, i, titel=TITEL_DOKUMENT if (einl or erkl) else TITEL_KI)
        kern.vergleichOeffnen.connect(lambda nr: self.w.befehle.tun(f"w.kiVergleich:[{nr}]"))
        self.blasen.addWidget(kern)
        if erkl:
            self.blasen.addWidget(KiBlase(self.d, erkl, index=i, dokument=False, titel=TITEL_KI))
        nach = "\n\n".join(t for t in (n.fundstellen, n.kuerzung) if t)
        if nach:
            self.blasen.addWidget(hinweis_label(nach, klein=True))

    def _zum_ende_scrollen(self) -> None:
        """Scrollt nach dem Neuaufbau nach unten, sofern das Panel noch existiert."""
        try:
            scrollbar = self.scroll.verticalScrollBar()
            scrollbar.setValue(scrollbar.maximum())
        except RuntimeError:
            # Das Panel bzw. seine Qt-Scrollfläche kann vor dem Timer gelöscht sein.
            return

    def _teil_label_format(self, teil: str) -> None:
        """Streaming-Text wie die fertige Antwort: mit Struktur als Markdown (Qt, ``ki_markdown``), sonst einfacher Text — nie Markup."""
        lb = self._teil_label
        if teil and hat_struktur(teil):
            lb.setTextFormat(Qt.MarkdownText); lb.setText(normalisieren(teil))
        else:
            lb.setTextFormat(Qt.PlainText); lb.setText(teil or "Die KI schreibt …")

    def _teil_zeigen(self) -> None:
        """Streaming: nur das Textfeld der laufenden Antwort nachziehen — kein Neuaufbau aller Blasen."""
        lb = getattr(self, "_teil_label", None)
        if lb is None or self.d.chat_modell.phase != "laufend":
            return
        try:
            self._teil_label_format(self.d.chat_modell.teil)
        except RuntimeError:
            self._teil_label = None
            return
        try:
            sb = self.scroll.verticalScrollBar()
            if sb.value() >= sb.maximum() - 40:
                sb.setValue(sb.maximum())
        except RuntimeError:
            # Das Panel oder seine Scrollfläche kann während des Streamings verschwinden.
            self._teil_label = None
            return

    # ---- Aktionen
    def _verlauf_fuellen(self) -> None:
        """Menü der früheren Gespräche füllen."""
        self.verlauf_menue.clear()
        for i, g in enumerate(self.d.chat_modell.gespraeche):
            self.verlauf_menue.eintrag(g.titel, lambda i=i: self._gespraech(i))
        if not self.d.chat_modell.gespraeche:
            self.verlauf_menue.eintrag("Noch keine früheren Gespräche", aktiv=False)

    def _gespraech(self, index: int) -> None:
        """Gespräch laden."""
        if self.d.chat_modell.gespraech_laden(index):
            self._phase = self.d.chat_modell.phase
            self.d.chatGeaendert.emit()

    def _neu(self) -> None:
        """Neues Gespräch beginnen."""
        self.eingabe.anhang_entfernen()
        self.d.chat_neu()

    def _uebersetzen(self) -> None:
        """Die Übersetzungsansicht öffnen (sie legt sich über den Chat)."""
        self.w.befehle.tun("w.kiUebersetzen")

    def _einstellungen(self) -> None:
        """KI-Einstellungen öffnen."""
        self.w.befehle.tun("w.kiEinstellungen")             # derselbe Befehl wie in Band und Schreibhilfe, kein zweites Öffnen
        self.d.geaendert.emit()

    def _melden(self, text: str) -> None:
        """Meldung anzeigen."""
        self.w.lbl_msg.setText(text)

    def _senden(self, text: str) -> None:
        """Nachricht senden."""
        if self.d.chat_senden(text, self.eingabe.anhang()):
            self.eingabe.leeren()

    def _bild(self, text: str) -> None:
        """Bild aus Text erzeugen."""
        self.eingabe.leeren()
        self.d.bild_aus_text(text or None)
