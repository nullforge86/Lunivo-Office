"""Einfügen-Befehle für Illustrationen, Text, Symbole und Seiten."""
from __future__ import annotations
from writer.funktionen import bearbeiten as _bearbeiten

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QMenu, QMessageBox
from vcl.qt.fenster.befehle.hilfen import _farbfeld
from vcl.qt.widgets.bausteine.farben import Farbe
import vcl.qt.widgets.bausteine.farben as BF
from vcl.qt.widgets.bausteine.abstaende import GROESSE_OBJEKTKACHEL_INNEN, RADIUS_ZEICHNUNG_MITTEL, STIFT_BILDCHEN_LINIE
from writer.anbindung import einfuegen_hilfen as _einfuegen_hilfen
from writer.anbindung import frei_objekt_text_daten as _frei_objekt_text_daten


class EinfuegenObjektBefehle:
    # ---- Einfügen: Illustrationen, Text, Symbole, Tabellen, Seiten ----------------------------------------------------
    def _bild_einfuegen(self, img, alt, art=None, daten=None):
        from vcl.qt.rendering import formen as BE
        BE.qimage_einfuegen(self.ed, img, alt, art, daten)


    def formenGalerie(self, k=None):
        if self.ed:
            self._popup(self.menue_formenKlappe())


    def menue_formenKlappe(self):
        """Formen wie in der Vorlage: Gruppen (Linie, Rechteck, Standardformen, Blockpfeile, …) mit kleinen Umrissbildern."""
        from PySide6.QtCore import QRectF, QSize
        from PySide6.QtGui import QColor, QPalette, QPen
        from vcl.qt.widgets.bausteine.farben import Farbe
        from vcl.qt.rendering import formen as E
        from vcl.qt.rendering import formen as K
        from vcl.qt.widgets.menues.dropdown.auswahl import RasterAuswahl
        m = None
        for gruppe, formen in K.KATEGORIEN:
            if m is None:
                m = RasterAuswahl(self.w, titel=gruppe, spalten=16, groesse=QSize(22, 22))
            else:
                m.abschnitt(gruppe)
            for name in formen:
                def zeichne(p, r, name=name):
                    from PySide6.QtWidgets import QApplication
                    p.setPen(QPen(QApplication.palette().color(QPalette.WindowText), STIFT_BILDCHEN_LINIE)); p.setBrush(Qt.NoBrush)
                    p.drawPath(K.formen_katalog_pfad(name, QRectF(r).adjusted(2, 3, -2, -3)))
                m.kachel(name, name, zeichne).setCheckable(False)

        m.gewaehlt.connect(lambda f: self.formEinfuegen(None, f))
        bereich = m.fuss("Neuer &Zeichenbereich", self.zeichenbereich)
        bereich.setIcon(self._sym("textrahmen"))
        bereich.setToolTip("Fügt einen Bereich ein, der Formen aufnimmt: Bereich markieren, dann eine Form wählen.")
        return m


    def formEinfuegen(self, k=None, name=None):
        """Die Form ``name`` (Katalog ``formen_katalog``, auch Linien und Pfeile) einfügen: im Zeichenbereich dort, sonst als freies Objekt."""
        from vcl.qt.rendering import formen as F
        from vcl.qt.rendering import formen as K
        import vcl.qt.rendering.formen as FO
        if self.ed and name and K.formen_katalog_hat(name) and not F.in_zeichenbereich(self.ed, name):
            return FO.frei_objekt_einfuegen(self.ed, "form", {**_frei_objekt_text_daten.form_standard(), "form": name}, *((240, 60) if K.ist_linie(name) else (160, 120)))


    def zeichenbereich(self, k=None):
        """Einfügen ▸ Formen ▸ Neuer Zeichenbereich (siehe ``vcl/qt/rendering/formen/formen.py``)."""
        if self.ed and not self.ed.nur_lesen():
            from vcl.qt.rendering import formen as F
            F.zeichenbereich_einfuegen(self.ed)


    def zeichnen(self, k=None):
        if self.ed:
            from vcl.qt.widgets.dialoge.einfuegen import FormDialog
            d = FormDialog(self.w)
            if d.exec():
                from vcl.qt.rendering import formen as FO
                FO.frei_objekt_einfuegen(self.ed, "form", d.daten(), d.breite.value(), d.hoehe.value())


    def smartart(self, k=None):
        if self.ed:
            from vcl.qt.rendering import smartart as SA
            from vcl.qt.widgets.dialoge.einfuegen import SmartArtDialogFoto
            d = SmartArtDialogFoto(self.w)
            if d.exec():
                SA.einfuegen(self.ed, d.daten())


    def smartartText(self, k=None):
        if not self.ed:
            return
        from vcl.qt.rendering import smartart as SA
        from vcl.qt.widgets.dialoge.einfuegen import SmartArtDialog
        daten = SA.daten_der_auswahl(self.ed)
        if daten is None:
            self.w.statusBar().showMessage("Bitte zuerst ein SmartArt-Bild auswählen (Schreibmarke davor oder Bild markieren).", 5000)
            return
        d = SmartArtDialog(self.w, daten)
        if d.exec():
            SA.aendern(self.ed, **d.daten())


    def menue_smartartLayout(self):
        from vcl.qt.rendering import smartart as SA
        import writer.funktionen.objekte as SW
        from vcl.qt.widgets.menues.dropdown import MenueListe
        m = MenueListe()
        for e in SW.katalog().galerie:
            m.eintrag(e.name, lambda n=e.schluessel: self.ed and SA.aendern(self.ed, layout=n))
        return m


    def menue_smartartFarben(self):
        from vcl.qt.rendering import smartart as SA
        import writer.funktionen.objekte as SW
        from vcl.qt.widgets.menues.dropdown import MenueListe
        m = MenueListe()
        for n, f in SW.katalog().farben.items():
            m.eintrag(n, lambda n=n: self.ed and SA.aendern(self.ed, farben=n), symbol=_farbfeld(f[0]))
        return m


    def wordart(self, k=None):
        if self.ed:
            from vcl.qt.rendering import formen as FO
            from vcl.qt.widgets.dialoge.einfuegen import WordArtDialog
            d = WordArtDialog(self.w, self.ed.auswahl_text().replace("\u2029", " ").strip() or "Ihr Text")
            if d.exec():
                daten = {"text": d.text.text() or " ", "vorlage": d.vorlage_nr(), "schrift": d.schrift.text() or "Liberation Sans",
                         "pt": d.pt.value(), "stil": d.stil.currentText(), "farbe": d.farbe.farbe}
                FO.frei_objekt_einfuegen(self.ed, "wordart", daten)


    def wordartVorgabe(self, k=None, nr=0):
        """WordArt aus der Galerie: fügt sofort „Hier Text einfügen“ im gewählten Stil als freies Objekt ein — ausgewählt (Rahmen, acht Griffe,
        Drehgriff, Schnellleiste), der Text grau hinterlegt; Text ändern: Doppelklick oder „WordArt bearbeiten …“."""
        if not self.ed:
            return
        from dataclasses import asdict
        from vcl.qt.rendering import formen as FO
        import writer.funktionen.objekte as FW
        text = self.ed.auswahl_text().replace("\u2029", " ").strip() or FW.wordart_standard().text
        FO.frei_objekt_einfuegen(self.ed, "wordart", {**asdict(FW.wordart_standard()), "text": text, "vorlage": nr})
        self.w._sync_format()


    def wordartBearbeiten(self, k=None):
        """Text und Stil des gewählten WordArt-Objekts im Fenster „WordArt“ ändern."""
        if not self.ed:
            return
        from vcl.qt.rendering import formen as FO
        from vcl.qt.widgets.dialoge.einfuegen import WordArtDialog
        d0 = FO.daten_lesen(self.ed, "wordart")
        if d0 is None:
            self.w.lbl_msg.setText("Bitte zuerst ein WordArt-Objekt markieren.")
            return
        d = WordArtDialog(self.w, d0.get("text", ""), d0.get("stil", "Verlauf"), d0.get("farbe", BF.VORGABE_WORDART), d0.get("vorlage"))
        if d.exec():
            FO.frei_objekt_aendern(self.ed, "wordart", text=d.text.text() or " ", vorlage=d.vorlage_nr(), schrift=d.schrift.text() or "Liberation Sans",
                       pt=d.pt.value(), stil=d.stil.currentText(), farbe=d.farbe.farbe)
            self.w._sync_format()


    def textfeldBearbeiten(self, k=None):
        """Im gewählten Textfeld direkt schreiben (Doppelklick, Enter oder F2 auf das Textfeld)."""
        if self.ed:
            import vcl.qt.widgets.dokumentansicht.bearbeitung as TE
            if not TE.bearbeiten_starten(self.ed):
                self.w.lbl_msg.setText("Bitte zuerst ein Textfeld markieren.")


    def menue_wordartKlappe(self):
        """Galerie „Formatvorlage“: 15 Stile als „A“ auf hellem Kachelgrund (wie in der Vorlage, auch im dunklen Thema gut zu erkennen)."""
        from PySide6.QtCore import QRectF, QSize
        from PySide6.QtGui import QColor, QPainter, QPen, QPixmap
        import vcl.qt.rendering.formen as E
        from vcl.qt.rendering import wordart as WE
        from vcl.qt.widgets.menues.dropdown.auswahl import RasterAuswahl
        m = RasterAuswahl(self.w, titel="Formatvorlage", spalten=9, groesse=QSize(40, 40))
        for i, (name, *_r) in enumerate(_einfuegen_hilfen.wordart_vorlagen()):
            img = WE.wordart_bild("A", vorlage=i, pt=80)
            pm = QPixmap(QSize(40, 40)); pm.fill(Qt.transparent)
            p = QPainter(pm); p.setRenderHint(QPainter.Antialiasing); p.setRenderHint(QPainter.SmoothPixmapTransform)
            p.setBrush(QColor(BF.KACHEL_GRUND)); p.setPen(QPen(QColor(BF.KACHEL_RAND), 1)); p.drawRoundedRect(QRectF(1 / 2, 1 / 2, GROESSE_OBJEKTKACHEL_INNEN, GROESSE_OBJEKTKACHEL_INNEN), RADIUS_ZEICHNUNG_MITTEL, RADIUS_ZEICHNUNG_MITTEL)
            z = img.scaled(34, 34, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            p.drawImage((40 - z.width()) // 2, (40 - z.height()) // 2, z)
            p.end()
            b = m.kachel(str(i), name, pm)
            b.setCheckable(False)
        m.gewaehlt.connect(lambda schl: self.wordartVorgabe(None, int(schl)))
        return m


    def menue_gleichungKlappe(self):
        """Gleichung wie in der Vorlage: eingebaute Gleichungen als große Kacheln mit Namen, darunter „Neue Gleichung einfügen …“."""
        from PySide6.QtCore import QSize
        from PySide6.QtGui import QColor, QPainter, QPixmap
        from vcl.qt.rendering import formen as E
        from vcl.qt.rendering import textfelder as FE
        from vcl.qt.widgets.menues.dropdown.auswahl import RasterAuswahl
        groesse = QSize(380, 54)
        m = RasterAuswahl(self.w, titel="Integriert", spalten=1, groesse=groesse, beschriftet=True)
        for i, (name, formel) in enumerate(E.GLEICHUNGEN):
            img = FE.formel_bild(formel, 13)
            pm = QPixmap(groesse); pm.fill(QColor(Farbe.PAPIER))
            p = QPainter(pm); p.setPen(Qt.lightGray); p.drawRect(0, 0, groesse.width() - 1, groesse.height() - 1)
            bild = img.scaled(groesse.width() - 12, groesse.height() - 8, Qt.KeepAspectRatio, Qt.SmoothTransformation) \
                if img.width() > groesse.width() - 12 or img.height() > groesse.height() - 8 else img
            p.drawImage((groesse.width() - bild.width()) // 2, (groesse.height() - bild.height()) // 2, bild); p.end()
            b = m.kachel(str(i), name, pm)
            b.setCheckable(False)
        m.gewaehlt.connect(lambda schl: self.ed and FE.formel_einfuegen_formel_einfuegen(self.ed, E.GLEICHUNGEN[int(schl)][1]))
        m.fuss("Neue Gleichung einfügen …", self.formel)
        return m


    def menue_deckblattKlappe(self):
        """Deckblätter wie in der Vorlage: die Gestaltungen als Seitenbilder in vier Spalten (rollend), darunter der Knopf für ein eigenes
        Deckblatt aus einer Bilddatei. Ein Klick setzt das Deckblatt als ersten Abschnitt an den Anfang (ersetzt ein vorhandenes)."""
        from PySide6.QtCore import QRectF, QSize
        from PySide6.QtGui import QColor, QPainter
        from vcl.qt.widgets.bausteine.abstaende import DECKBLATT_GALERIE_HOEHE, DECKBLATT_KACHEL, DECKBLATT_SPALTEN
        from vcl.qt.widgets.bausteine.farben import Farbe
        import vcl.qt.rendering.textfelder as DB
        from vcl.qt.widgets.menues.dropdown.auswahl import RasterAuswahl
        import writer.funktionen.objekte as DBW
        from writer.funktionen.objekte import deckblatt_gruppe
        m = RasterAuswahl(self.w, spalten=DECKBLATT_SPALTEN, groesse=QSize(*DECKBLATT_KACHEL), hoehe_max=DECKBLATT_GALERIE_HOEHE)

        def zeichner(name):
            def f(p: QPainter, r: QRectF) -> None:
                p.setPen(QColor(Farbe.LEISTE_RAND)); p.drawRect(r.adjusted(0.5, 0.5, -0.5, -0.5))
                DB.deckblatt_zeichnen(p, name, r.adjusted(1, 1, -1, -1))
            return f

        for name in DBW.deckblatt_namen():
            m.kachel(name, f"{name} ({deckblatt_gruppe(name)})", zeichner(name)).setCheckable(False)
        m.gewaehlt.connect(lambda name: self.deckblattVorlage(name))
        m.fuss("Eigenes Deckblatt aus Datei …", self.deckblattAusDatei, symbol="image-plus", einrechnen=True, als_knopf=True)
        return m


    def deckblattVorlage(self, k=None, vorlage=None, quer=False):
        """Aus der Galerie (``gewaehlt`` liefert den Namen als ``k``) oder als Befehl ``deckblattVorlage:["Sonne"]``."""
        if not self.ed:
            return
        from vcl.qt.rendering import textfelder as DB
        import writer.funktionen.objekte as DBW
        from vcl.qt.widgets.bausteine.abstaende import DECKBLATT_HINWEIS_MS
        name = vorlage or (k if isinstance(k, str) and k in DBW.deckblatt_namen() else DBW.deckblatt_namen()[0])
        DB.deckblatt_einfuegen(self.ed, name, quer)
        self.ed.ansicht.nach_bewegung()
        self.w.statusBar().showMessage(f"Deckblatt „{name}“ eingefügt — die Textfelder lassen sich verschieben, ein Doppelklick ändert den Text.", DECKBLATT_HINWEIS_MS)


    def deckblattAusDatei(self, k=None, quer=False):
        """Eine eigene Bilddatei (z. B. eine heruntergeladene Deckblattvorlage) als Deckblatt an den Anfang setzen (ersetzt ein vorhandenes)."""
        if not self.ed:
            return
        import os
        from vcl.qt.rendering import textfelder as DB
        from vcl.qt.widgets.bausteine.abstaende import DECKBLATT_HINWEIS_MS
        from vcl.qt.widgets.bausteine.symbole.medien import BILD_FILTER
        from vcl.qt.widgets.dialoge.dokument import Dateifenster
        pfad, _ = Dateifenster.getOpenFileName(self.w, "Eigenes Deckblatt aus Datei", self.w.settings.get("last_dir", os.path.expanduser("~")), BILD_FILTER)
        if not pfad:
            return
        if not DB.deckblatt_einfuegen_bild(self.ed, pfad, quer):
            QMessageBox.warning(self.w, "Eigenes Deckblatt", "Die Datei ist kein lesbares Bild.")
            return
        self.ed.ansicht.nach_bewegung()
        self.w.statusBar().showMessage(f"Deckblatt aus „{os.path.basename(pfad)}“ eingefügt — der Text beginnt auf der nächsten Seite.", DECKBLATT_HINWEIS_MS)


    def menue_diagrammKlappe(self):
        """Klappe am Diagramm-Knopf: Diagramm … (Fenster) und Neuer Zeichenbereich."""
        from vcl.qt.widgets.menues.dropdown import MenueListe
        m = MenueListe()
        m.eintrag("Diagramm …", self.diagramm, symbol=self._sym("saeule"))
        m.eintrag("Neuer Zeichenbereich", self.zeichenbereich, symbol=self._sym("textrahmen"))
        return m


    def diagramm(self, k=None):
        if self.ed:
            from vcl.qt.widgets.dialoge.einfuegen import DiagrammDialog
            d = DiagrammDialog(self.w)
            if d.exec():
                import vcl.qt.rendering.formen as FO
                FO.frei_objekt_einfuegen(self.ed, "diagramm", d.daten(), *_frei_objekt_text_daten.standard_mass()["diagramm"])


    def piktogramm(self, k=None):
        if self.ed:
            from vcl.qt.rendering import formen as E
            from vcl.qt.widgets.dialoge.einfuegen import PiktogrammDialog
            d = PiktogrammDialog(self.w)
            if d.exec():
                n, farbe = d.ergebnis()
                if n:
                    from vcl.qt.rendering import formen as FO
                    FO.frei_objekt_einfuegen(self.ed, "piktogramm", {"name": n, "farbe": farbe}, 96, 96)


    def screenshot(self, k=None):
        if not self.ed:
            return
        antwort = QMessageBox(QMessageBox.Question, "Bildschirmfoto", "Was soll aufgenommen werden?", QMessageBox.NoButton, self.w)
        ganz = antwort.addButton("Ganzer Bildschirm", QMessageBox.AcceptRole)
        bereich = antwort.addButton("Bereich wählen …", QMessageBox.AcceptRole)
        antwort.addButton("Abbrechen", QMessageBox.RejectRole)
        antwort.exec()
        if antwort.clickedButton() not in (ganz, bereich):
            return
        nur_bereich = antwort.clickedButton() is bereich
        # Ziel beim Start festhalten: die verzögerte Aufnahme darf später nicht
        # versehentlich in einen inzwischen aktiven anderen Dokumentreiter einfügen.
        self._foto_editor = self.ed
        try:
            self._foto_dokument = self._foto_editor.kennung if self._foto_editor is not None else None
            self._foto_revision = self._foto_editor.revision if self._foto_editor is not None else -1
        except RuntimeError:
            self._foto_editor = self._foto_dokument = None
            self._foto_revision = -1
        from PySide6.QtCore import QTimer
        self.w.hide()
        QTimer.singleShot(500, lambda: self._aufnehmen(nur_bereich))


    def _aufnehmen(self, nur_bereich: bool):
        pm = QApplication.primaryScreen().grabWindow(0)
        if not nur_bereich:
            self.w.show()
            self._foto_einfuegen(pm)
            return
        from vcl.qt.widgets.dialoge.einfuegen import BereichWahl
        self._wahl = BereichWahl(pm)
        self._wahl.fertig.connect(self._bereich_fertig)
        self._wahl.showFullScreen()


    def _bereich_fertig(self, pm):
        self.w.show()
        self._foto_einfuegen(pm)


    def _foto_einfuegen(self, pm):
        ed = getattr(self, "_foto_editor", None)
        try:
            if (ed is None or self.ed is not ed or ed.kennung != getattr(self, "_foto_dokument", None)
                    or ed.revision != getattr(self, "_foto_revision", -1)):
                self.w.statusBar().showMessage("Das ursprüngliche Dokument wurde gewechselt oder geändert — das Bildschirmfoto wurde nicht eingefügt.", 6000)
                return
        except RuntimeError:
            self.w.statusBar().showMessage("Das ursprüngliche Dokument ist nicht mehr verfügbar — das Bildschirmfoto wurde nicht eingefügt.", 6000)
            return
        if pm is not None and not pm.isNull():
            from vcl.qt.rendering import formen as FO
            img = pm.toImage()
            FO.frei_objekt_bild_einfuegen(ed, img, float(img.width()), float(img.height()), alt="Bildschirmfoto")


    def textfeld(self, k=None):
        if self.ed:
            from dataclasses import asdict
            from vcl.qt.rendering import formen as FO
            import writer.funktionen.objekte as FW
            FO.frei_objekt_einfuegen(self.ed, "textfeld", asdict(FW.textfeld_standard()), 240, 60)


    def initiale(self, k=None):
        if self.ed:
            from vcl.qt.rendering import formen as E
            if not E.initiale(self.ed):
                self.w.statusBar().showMessage("Der Absatz ist leer.", 3000)


    def textAusDatei(self, k=None):
        if not self.ed:
            return
        from writer.anbindung import dateiformate as formats
        from writer.werte import Dateifehler
        from vcl.qt.rendering import formen as E
        from vcl.qt.widgets.dialoge.dokument import datei_waehlen
        wahl = datei_waehlen(self.w, "Text aus Datei einfügen", self.w.settings.get("last_dir", "") or "", formats.open_filter())
        if not wahl:
            return
        pfad = wahl[0]
        try:
            hinweise = E.text_aus_datei(self.ed, pfad)
        except Dateifehler as e:
            QMessageBox.warning(self.w, "Einfügen nicht möglich", str(e))
            return
        self.w._zeige_hinweise(hinweise, "Hinweise zur eingefügten Datei", "beim Einfügen")


    def formel(self, k=None):
        if self.ed:
            from vcl.qt.rendering import textfelder as FE
            from vcl.qt.widgets.dialoge.einfuegen import FormelDialog
            d = FormelDialog(self.w)
            if d.exec() and d.eingabe.text().strip():
                FE.formel_einfuegen_formel_einfuegen(self.ed, d.eingabe.text())


    def schnelltabelle(self, k=None):
        if not self.ed:
            return
        from vcl.qt.widgets.menues.dropdown import MenueListe
        import writer.funktionen.objekte as ST
        m = MenueListe()
        for n in ST.schnelltabellen_namen():
            m.eintrag(n, lambda n=n: self.ed.ansicht._befehl(lambda: ST.schnelltabelle_einfuegen(self.ed.kennung, n)))
        self._popup(m)


    def deckblatt(self, k=None):
        if not self.ed:
            return
        from vcl.qt.rendering import formen as E
        from vcl.qt.widgets.dialoge.einfuegen import DeckblattDialog
        d = DeckblattDialog(self.w, self.w.settings.get("benutzer/name", ""))
        if d.exec():
            E.deckblatt_einfuegen(self.ed, d.vorlage.currentText(), d.titel.text(), d.unter.text(), d.autor.text(), d.datum.text())


    def datumUhrzeit(self, k=None):
        if self.ed:
            from vcl.qt.rendering import textfelder as F
            from vcl.qt.widgets.dialoge.einfuegen import DatumDialog
            d = DatumDialog(self.w, self.w.settings.get("einfuegen/datum_sprache", "de_DE") or "de_DE")
            if d.exec() and d.ergebnis():
                self.w.settings.set("einfuegen/datum_sprache", d.sprache.currentData())
                if d.feldanweisung():
                    F.feld_einfuegen(self.ed, d.feldanweisung(), d.ergebnis())
                else:
                    self.ed.text_einfuegen(d.ergebnis())
                    self.ed.geaendert_setzen(True)


    def textbaustein(self, k=None):
        if self.ed:
            from vcl.qt.widgets.dialoge.einfuegen import BausteinDialog
            BausteinDialog(self.w, self.ed).exec()


    def textbausteine(self, k=None):
        self.textbaustein()


    def schnellbaustein(self, k=None):
        """F3: steht vor der Schreibmarke ein Kürzel, kommt der Baustein sofort; sonst die Liste aller Bausteine zum Auswählen."""
        if not self.ed:
            return
        import re
        from writer.werte import Bereich, Stelle
        from writer.anbindung import bausteine
        wahl = _bearbeiten.auswahl(self.ed.kennung)
        if wahl.leer:
            a = _bearbeiten.dok_absatz_an_marke(self.ed.kennung)
            m_ = re.search(r"(\w+)$", a.text()[:wahl.kopf.versatz])
            b = bausteine.finde_kuerzel(m_.group(1)) if m_ else None
            if b is not None:
                start = wahl.kopf.versatz - len(m_.group(1))
                self.ed.ansicht._befehl(lambda: _bearbeiten.aenderung_loeschen_von(self.ed.kennung, (a.id, start)))
                self.ed.ansicht._befehl(lambda: bausteine.einfuegen(self.ed.kennung, b))
                return
        from vcl.qt.widgets.menues.dropdown import MenueListe
        m = MenueListe()
        self._bausteine_fuellen(m)
        self._popup(m)
