"""Einfügen-Befehle für Illustrationen, Text, Symbole und Seiten."""
from __future__ import annotations
from writer.funktionen import bearbeiten as _bearbeiten
from writer.funktionen.kopffuss import blatttexte as KopfFussTexte

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QMenu, QMessageBox
from vcl.oberflaeche.fenster.befehle.hilfen import farbfeld
from vcl.oberflaeche.widgets.bausteine.farben import Farbe
import vcl.oberflaeche.widgets.bausteine.farben as BF
from vcl.oberflaeche.widgets.bausteine.abstaende import (
    GROESSE_OBJEKTKACHEL_INNEN, RADIUS_ZEICHNUNG_MITTEL, STIFT_BILDCHEN_LINIE, DECKBLATT_GALERIE_HOEHE, DECKBLATT_KACHEL, DECKBLATT_SPALTEN,
    DECKBLATT_HINWEIS_MS,
)
from writer.anbindung import wordart_vorlagen, open_filter, finde_kuerzel, einfuegen as bausteine_einfuegen
from writer.anbindung import form_standard, standard_mass
from vcl.oberflaeche.rendering import wordart as WE, textfelder as FE, textfelder as F_rendering
import vcl.oberflaeche.rendering.formen.bildbearbeitung as BE
import vcl.oberflaeche.rendering.formen.katalog as K
from vcl.oberflaeche.widgets.menues.auswahl import RasterAuswahl
from vcl.oberflaeche.widgets.objektwerkzeuge.freiobjekte import (einfuegen_aus_frei_objekt as FO_einfuegen, daten_lesen, aendern_aus_frei_objekt,
    bild_einfuegen_aus_frei_objekt)
from writer.objektwerkzeuge.smartart import katalog
import writer.funktionen.objekte as FW
import vcl.oberflaeche.widgets.dokumentansicht.bearbeitung as TE
from vcl.oberflaeche.rendering.textfelder import einfuegen as DB_einfuegen, einfuegen_bild, zeichnen as DB_zeichnen
import writer.funktionen.objekte as DBW
from writer.tabellenwerkzeuge import schnelltabellen_namen, schnelltabelle_einfuegen
from vcl.oberflaeche.widgets.dialoge.einfuegen import (
    FormDialog, SmartArtDialogFoto, SmartArtDialog, WordArtDialog, DiagrammDialog, PiktogrammDialog, BereichWahl, FormelDialog, DeckblattDialog, DatumDialog,
    BausteinDialog, InitialeDialog,
)
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from writer.funktionen.objekte import deckblatt_gruppe
from vcl.oberflaeche.widgets.bausteine.symbole import BILD_FILTER
from vcl.oberflaeche.widgets.dialoge.dokument import Dateifenster, datei_waehlen
from writer.werte import Dateifehler, Bereich, Stelle
from vcl.oberflaeche.rendering.formen.bedienung import (
    zeichenbereich_einfuegen, in_zeichenbereich, deckblatt_einfuegen, text_aus_datei, initiale_lesen, initiale_setzen, GLEICHUNGEN,
)
from vcl.oberflaeche.widgets.objektwerkzeuge.freiobjekte import aendern, daten_der_auswahl, einfuegen_aus_smartart_bedienung as einfuegen


class EinfuegenObjektBefehle:
    # ---- Einfügen: Illustrationen, Text, Symbole, Tabellen, Seiten ----------------------------------------------------
    """Befehle zum Einfügen von Objekten (Bilder, Formen, Diagramme, Felder)."""
    def _bild_einfuegen(self, img, alt, art=None, daten=None):
        """Bild in den Editor einfügen."""
        BE.qimage_einfuegen(self.ed, img, alt, art, daten)


    def formenGalerie(self, k=None):
        """Bedienaktion »formen Galerie«."""
        if self.ed:
            self._popup(self.menue_formenKlappe())


    def _formen_raster(self, ohne: tuple = ()):
        """Das Raster aller Formen des Katalogs nach Gruppen (Linie, Rechteck, Standardformen, Blockpfeile, …) mit kleinen Umrissbildern; ``ohne``: Gruppen,
        die fehlen. Die Wahl meldet ``gewaehlt`` (Katalogname)."""
        from PySide6.QtCore import QRectF, QSize
        from PySide6.QtGui import QColor, QPalette, QPen
        m = None
        for gruppe, formen in K.KATEGORIEN:
            if gruppe in ohne:
                continue
            if m is None:
                m = RasterAuswahl(self.w, titel=gruppe, spalten=16, groesse=QSize(22, 22))
            else:
                m.abschnitt(gruppe)
            for name in formen:
                def zeichne(p, r, name=name):
                    """Vorschau einer Form in der Galerie zeichnen."""
                    from PySide6.QtWidgets import QApplication
                    p.setPen(QPen(QApplication.palette().color(QPalette.WindowText), STIFT_BILDCHEN_LINIE)); p.setBrush(Qt.NoBrush)
                    p.drawPath(K.form_pfad(name, QRectF(r).adjusted(2, 3, -2, -3)))
                m.kachel(name, name, zeichne).setCheckable(False)
        return m

    def menue_formAendernRaster(self):
        """„Form bearbeiten ▸ Form ändern“ wie in der Vorlage: dasselbe Formenraster ohne Linien; die Wahl ersetzt die gewählte Form."""
        m = self._formen_raster(ohne=("Linie",))
        m.gewaehlt.connect(lambda f: self.formAendern(None, f))
        return m

    def menue_formenKlappe(self):
        """Formen wie in der Vorlage: das Formenraster zum Einfügen, darunter „Neuer Zeichenbereich“."""
        m = self._formen_raster()
        m.gewaehlt.connect(lambda f: self.formEinfuegen(None, f))
        bereich = m.fuss("Neuer &Zeichenbereich", self.zeichenbereich)
        bereich.setIcon(self._sym("textrahmen"))
        bereich.setToolTip("Fügt einen Bereich ein, der Formen aufnimmt: Bereich markieren, dann eine Form wählen.")
        return m


    def formEinfuegen(self, k=None, name=None):
        """Die Form ``name`` (Katalog ``formen_katalog``, auch Linien und Pfeile) einfügen: im Zeichenbereich dort, sonst als freies Objekt."""
        if self.ed and name and K.form_vorhanden(name) and not in_zeichenbereich(self.ed, name):
            return FO_einfuegen(self.ed, "form", {**form_standard(), "form": name}, *((240, 60) if K.ist_linie(name) else (160, 120)))


    def zeichenbereich(self, k=None):
        """Einfügen ▸ Formen ▸ Neuer Zeichenbereich (siehe ``vcl/oberflaeche/rendering/formen/bedienung/formen.py``)."""
        if self.ed and not self.ed.nur_lesen():
            zeichenbereich_einfuegen(self.ed)


    def zeichnen(self, k=None):
        """Bedienaktion »zeichnen«."""
        if self.ed:
            d = FormDialog(self.w)
            if d.exec():
                FO_einfuegen(self.ed, "form", d.daten(), d.breite.value(), d.hoehe.value())


    def smartart(self, k=None):
        """Bedienaktion »smartart«."""
        if self.ed:
            d = SmartArtDialogFoto(self.w)
            if d.exec():
                einfuegen(self.ed, d.daten())


    def smartartText(self, k=None):
        """Bedienaktion »smartart Text«."""
        if not self.ed:
            return
        daten = daten_der_auswahl(self.ed)
        if daten is None:
            self.w.statusBar().showMessage("Bitte zuerst ein SmartArt-Bild auswählen (Schreibmarke davor oder Bild markieren).", 5000)
            return
        d = SmartArtDialog(self.w, daten)
        if d.exec():
            aendern(self.ed, **d.daten())


    def menue_smartartLayout(self):
        """Menü der SmartArt-Layouts."""
        m = MenueListe()
        for e in katalog().galerie:
            m.eintrag(e.name, lambda n=e.schluessel: self.ed and aendern(self.ed, layout=n))
        return m


    def menue_smartartFarben(self):
        """Menü der SmartArt-Farben."""
        m = MenueListe()
        for n, f in katalog().farben.items():
            m.eintrag(n, lambda n=n: self.ed and aendern(self.ed, farben=n), symbol=farbfeld(f[0]))
        return m


    def wordart(self, k=None):
        """Bedienaktion »wordart«."""
        if self.ed:
            d = WordArtDialog(self.w, self.ed.auswahl_text().replace("\u2029", " ").strip() or "Ihr Text")
            if d.exec():
                daten = {"text": d.text.text() or " ", "vorlage": d.vorlage_nr(), "schrift": d.schrift.text() or "Liberation Sans",
                         "pt": d.pt.value(), "stil": d.stil.currentText(), "farbe": d.farbe.farbe}
                FO_einfuegen(self.ed, "wordart", daten)


    def wordartVorgabe(self, k=None, nr=0):
        """WordArt aus der Galerie: fügt sofort „Hier Text einfügen“ im gewählten Stil als freies Objekt ein — ausgewählt (Rahmen, acht Griffe,
        Drehgriff, Schnellleiste), der Text grau hinterlegt; Text ändern: Doppelklick oder „WordArt bearbeiten …“."""
        if not self.ed:
            return
        from dataclasses import asdict
        text = self.ed.auswahl_text().replace("\u2029", " ").strip() or FW.wordart_standard().text
        FO_einfuegen(self.ed, "wordart", {**asdict(FW.wordart_standard()), "text": text, "vorlage": nr})
        self.w._sync_format()


    def wordartBearbeiten(self, k=None):
        """Text und Stil des gewählten WordArt-Objekts im Fenster „WordArt“ ändern."""
        if not self.ed:
            return
        d0 = daten_lesen(self.ed, "wordart")
        if d0 is None:
            self.w.lbl_msg.setText("Bitte zuerst ein WordArt-Objekt markieren.")
            return
        d = WordArtDialog(self.w, d0.get("text", ""), d0.get("stil", "Verlauf"), d0.get("farbe", BF.VORGABE_WORDART), d0.get("vorlage"))
        if d.exec():
            aendern_aus_frei_objekt(self.ed, "wordart", text=d.text.text() or " ", vorlage=d.vorlage_nr(), schrift=d.schrift.text() or "Liberation Sans",
                       pt=d.pt.value(), stil=d.stil.currentText(), farbe=d.farbe.farbe)
            self.w._sync_format()


    def textfeldBearbeiten(self, k=None):
        """Im gewählten Textfeld direkt schreiben (Doppelklick, Enter oder F2 auf das Textfeld)."""
        if self.ed:
            if not TE.bearbeiten_starten(self.ed):
                self.w.lbl_msg.setText("Bitte zuerst ein Textfeld markieren.")


    def menue_wordartKlappe(self):
        """Galerie „Formatvorlage“: 15 Stile als „A“ auf hellem Kachelgrund (wie in der Vorlage, auch im dunklen Thema gut zu erkennen)."""
        from PySide6.QtCore import QRectF, QSize
        from PySide6.QtGui import QColor, QPainter, QPen, QPixmap
        m = RasterAuswahl(self.w, titel="Formatvorlage", spalten=9, groesse=QSize(40, 40))
        for i, (name, *_r) in enumerate(wordart_vorlagen()):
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
        groesse = QSize(380, 54)
        m = RasterAuswahl(self.w, titel="Integriert", spalten=1, groesse=groesse, beschriftet=True)
        for i, (name, formel) in enumerate(GLEICHUNGEN):
            img = FE.formel_bild(formel, 13)
            pm = QPixmap(groesse); pm.fill(QColor(Farbe.PAPIER))
            p = QPainter(pm); p.setPen(Qt.lightGray); p.drawRect(0, 0, groesse.width() - 1, groesse.height() - 1)
            bild = img.scaled(groesse.width() - 12, groesse.height() - 8, Qt.KeepAspectRatio, Qt.SmoothTransformation) \
                if img.width() > groesse.width() - 12 or img.height() > groesse.height() - 8 else img
            p.drawImage((groesse.width() - bild.width()) // 2, (groesse.height() - bild.height()) // 2, bild); p.end()
            b = m.kachel(str(i), name, pm)
            b.setCheckable(False)
        m.gewaehlt.connect(lambda schl: self.ed and FE.formel_als_text_einfuegen(self.ed, GLEICHUNGEN[int(schl)][1]))
        m.fuss("Neue Gleichung einfügen …", self.formel)
        return m


    def menue_deckblattKlappe(self):
        """Deckblätter wie in der Vorlage: die Gestaltungen als Seitenbilder in vier Spalten (rollend), darunter der Knopf für ein eigenes
        Deckblatt aus einer Bilddatei. Ein Klick setzt das Deckblatt als ersten Abschnitt an den Anfang (ersetzt ein vorhandenes)."""
        from PySide6.QtCore import QRectF, QSize
        from PySide6.QtGui import QColor, QPainter
        m = RasterAuswahl(self.w, spalten=DECKBLATT_SPALTEN, groesse=QSize(*DECKBLATT_KACHEL), hoehe_max=DECKBLATT_GALERIE_HOEHE)

        def zeichner(name):
            """Zeichenfunktion für die Vorschau eines Deckblatts."""
            def f(p: QPainter, r: QRectF) -> None:
                """Deckblattvorschau in das Rechteck zeichnen."""
                p.setPen(QColor(Farbe.LEISTE_RAND)); p.drawRect(r.adjusted(0.5, 0.5, -0.5, -0.5))
                DB_zeichnen(p, name, r.adjusted(1, 1, -1, -1))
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
        name = vorlage or (k if isinstance(k, str) and k in DBW.deckblatt_namen() else DBW.deckblatt_namen()[0])
        DB_einfuegen(self.ed, name, quer)
        self.ed.ansicht.nach_bewegung()
        self.w.statusBar().showMessage(f"Deckblatt „{name}“ eingefügt — die Textfelder lassen sich verschieben, ein Doppelklick ändert den Text.", DECKBLATT_HINWEIS_MS)


    def deckblattAusDatei(self, k=None, quer=False):
        """Eine eigene Bilddatei (z. B. eine heruntergeladene Deckblattvorlage) als Deckblatt an den Anfang setzen (ersetzt ein vorhandenes)."""
        if not self.ed:
            return
        import os
        pfad, _ = Dateifenster.getOpenFileName(self.w, "Eigenes Deckblatt aus Datei", self.w.settings.get("last_dir", os.path.expanduser("~")), BILD_FILTER)
        if not pfad:
            return
        if not einfuegen_bild(self.ed, pfad, quer):
            QMessageBox.warning(self.w, "Eigenes Deckblatt", "Die Datei ist kein lesbares Bild.")
            return
        self.ed.ansicht.nach_bewegung()
        self.w.statusBar().showMessage(f"Deckblatt aus „{os.path.basename(pfad)}“ eingefügt — der Text beginnt auf der nächsten Seite.", DECKBLATT_HINWEIS_MS)


    def menue_diagrammKlappe(self):
        """Klappe am Diagramm-Knopf: Diagramm … (Fenster) und Neuer Zeichenbereich."""
        m = MenueListe()
        m.eintrag("Diagramm …", self.diagramm, symbol=self._sym("saeule"))
        m.eintrag("Neuer Zeichenbereich", self.zeichenbereich, symbol=self._sym("textrahmen"))
        return m


    def diagramm(self, k=None):
        """Bedienaktion »diagramm«."""
        if self.ed:
            d = DiagrammDialog(self.w)
            if d.exec():
                FO_einfuegen(self.ed, "diagramm", d.daten(), *standard_mass()["diagramm"])


    def piktogramm(self, k=None):
        """Bedienaktion »piktogramm«."""
        if self.ed:
            d = PiktogrammDialog(self.w)
            if d.exec():
                n, farbe = d.ergebnis()
                if n:
                    FO_einfuegen(self.ed, "piktogramm", {"name": n, "farbe": farbe}, 96, 96)


    def screenshot(self, k=None):
        """Bedienaktion »screenshot«."""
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
        """Bildschirmfoto aufnehmen, ganz oder als Ausschnitt."""
        pm = QApplication.primaryScreen().grabWindow(0)
        if not nur_bereich:
            self.w.show()
            self._foto_einfuegen(pm)
            return
        self._wahl = BereichWahl(pm)
        self._wahl.fertig.connect(self._bereich_fertig)
        self._wahl.showFullScreen()


    def _bereich_fertig(self, pm):
        """Fenster wieder zeigen und den Ausschnitt einfügen."""
        self.w.show()
        self._foto_einfuegen(pm)


    def _foto_einfuegen(self, pm):
        """Aufnahme in das Dokument einfügen."""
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
            img = pm.toImage()
            bild_einfuegen_aus_frei_objekt(ed, img, float(img.width()), float(img.height()), alt="Bildschirmfoto")


    def textfeld(self, k=None):
        """Bedienaktion »textfeld«."""
        if self.ed:
            from dataclasses import asdict
            FO_einfuegen(self.ed, "textfeld", asdict(FW.textfeld_standard()), 240, 60)


    def initiale(self, k=None):
        """Fenster „Initiale“: der erste Buchstabe des Absatzes an der Schreibmarke wird groß, im Text oder im Rand."""
        if not self.ed:
            return
        bisher = initiale_lesen(self.ed)
        d = InitialeDialog(self.w, bisher.get("art", "ohne"), int(bisher.get("zeilen", 3)), str(bisher.get("schrift", "")),
                           float(bisher.get("abstand_mm", 0.0)))
        if d.exec():
            initiale_setzen(self.ed, d.ergebnis())


    def textAusDatei(self, k=None):
        """Bedienaktion »text Aus Datei«."""
        if not self.ed:
            return
        wahl = datei_waehlen(self.w, "Text aus Datei einfügen", self.w.settings.get("last_dir", "") or "", open_filter())
        if not wahl:
            return
        pfad = wahl[0]
        try:
            hinweise = text_aus_datei(self.ed, pfad)
        except Dateifehler as e:
            QMessageBox.warning(self.w, "Einfügen nicht möglich", str(e))
            return
        self.w._zeige_hinweise(hinweise, "Hinweise zur eingefügten Datei", "beim Einfügen")


    def formel(self, k=None):
        """Bedienaktion »formel«."""
        if self.ed:
            d = FormelDialog(self.w)
            if d.exec() and d.eingabe.text().strip():
                FE.formel_als_text_einfuegen(self.ed, d.eingabe.text())


    def schnelltabelle(self, k=None):
        """Bedienaktion »schnelltabelle«."""
        if not self.ed:
            return
        m = MenueListe()
        for n in schnelltabellen_namen():
            m.eintrag(n, lambda n=n: self.ed.ansicht._befehl(lambda: schnelltabelle_einfuegen(self.ed.kennung, n)))
        self._popup(m)


    def deckblatt(self, k=None):
        """Bedienaktion »deckblatt«."""
        if not self.ed:
            return
        d = DeckblattDialog(self.w, self.w.settings.get("benutzer/name", ""))
        if d.exec():
            deckblatt_einfuegen(self.ed, d.vorlage.currentText(), d.titel.text(), d.unter.text(), d.autor.text(), d.datum.text())


    def datumUhrzeit(self, k=None):
        """Bedienaktion »datum Uhrzeit«."""
        if self.ed:
            d = DatumDialog(self.w, self.w.settings.get("einfuegen/datum_sprache", "de_DE") or "de_DE")
            if d.exec() and d.ergebnis():
                self.w.settings.set("einfuegen/datum_sprache", d.sprache.currentData())
                zeile = self.ed.kopffuss()
                if zeile.aktiv and zeile.im_feld:                   # die Schreibmarke steht in der Kopf- oder Fußzeile
                    zeile.text_einfuegen(d.ergebnis())
                    if d.feldanweisung():
                        self.w.statusBar().showMessage(KopfFussTexte.HINWEIS_DATUM_FEST, 6000)
                elif d.feldanweisung():
                    F_rendering.feld_einfuegen(self.ed, d.feldanweisung(), d.ergebnis())
                else:
                    self.ed.text_einfuegen(d.ergebnis())
                    self.ed.geaendert_setzen(True)


    def textbaustein(self, k=None):
        """Bedienaktion »textbaustein«."""
        if self.ed:
            BausteinDialog(self.w, self.ed).exec()


    def textbausteine(self, k=None):
        """Bedienaktion »textbausteine«."""
        self.textbaustein()


    def schnellbaustein(self, k=None):
        """F3: steht vor der Schreibmarke ein Kürzel, kommt der Baustein sofort; sonst die Liste aller Bausteine zum Auswählen."""
        if not self.ed:
            return
        import re
        wahl = _bearbeiten.auswahl(self.ed.kennung)
        if wahl.leer:
            a = _bearbeiten.dok_absatz_an_marke(self.ed.kennung)
            m_ = re.search(r"(\w+)$", a.text()[:wahl.kopf.versatz])
            b = finde_kuerzel(m_.group(1)) if m_ else None
            if b is not None:
                start = wahl.kopf.versatz - len(m_.group(1))
                self.ed.ansicht._befehl(lambda: _bearbeiten.aenderung_loeschen_von(self.ed.kennung, (a.id, start)))
                self.ed.ansicht._befehl(lambda: bausteine_einfuegen(self.ed.kennung, b))
                return
        m = MenueListe()
        self._bausteine_fuellen(m)
        self._popup(m)
