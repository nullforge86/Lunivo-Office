"""Einfügen ▸ Bild, Hyperlink, Objekt und Datei-Objekt und die Klappen „Objekt“ und „Bild“."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.symbole import BILD_ENDUNGEN, BILD_MUSTER, datei_symbol
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from writer.werkzeugleisten.reiter import EinfuegenWerte
import writer.referenzwerkzeuge.steuerung as RW
from vcl.oberflaeche.widgets.dialoge.einfuegen import HyperlinkDialog, ObjektDialog
from writer.werte import Bildfehler, Dateifehler
import vcl.oberflaeche.rendering.formen.bildbearbeitung as BE
from vcl.oberflaeche.widgets.dialoge.dokument import datei_waehlen
from vcl.oberflaeche.rendering.formen.bedienung import text_aus_datei


class EinfuegenDateien:
    # Dateitypen im Fenster „Dateiobjekt einfügen“
    """Befehle „Dateien“ des Reiters „Einfügen“."""
    DATEIOBJEKT_TYPEN = EinfuegenWerte.DATEIOBJEKT_TYPEN_OHNE_BILDER + [("Bilder", BILD_MUSTER)]

    def bild(self, k=None):
        """Bedienaktion »bild«."""
        self.w.insert_image()

    def hyperlink(self, k=None):
        """Fenster „Hyperlink“ (Datei oder Webseite, Aktuelles Dokument, E-Mail-Adresse)."""
        e = self.ed
        if not e:
            return
        import json
        try:
            adressen = json.loads(str(self.w.settings.get("einfuegen/mail_zuletzt", "") or "[]"))
        except ValueError:
            adressen = []
        markiert = e.auswahl_text().replace(" ", " ").strip()
        vw = RW.verweise_befehle(e.kennung)
        d = HyperlinkDialog(self.w, text=markiert, ziele=vw.querverweis_ziele(), anfang=vw.dokumentanfang(), ordner=self.w.settings.get("last_dir", ""),
                            adressen=[a for a in adressen if isinstance(a, str)])
        if not d.exec():
            return
        r = d.ergebnis()
        if r["art"] == "dokument":
            href = "#" + RW.verweise_befehle(e.kennung).marke_sichern(r["ziel"])
        else:
            href = r["href"]
        if r["art"] == "mail":
            liste = [r["adresse"]] + [a for a in adressen if a != r["adresse"]]
            self.w.settings.set("einfuegen/mail_zuletzt", json.dumps(liste[:10], ensure_ascii=False))
        if e.hat_auswahl() and r["text"] != markiert:
            e.auswahl_loeschen()
        e.verknuepfung_einfuegen(href, r["text"], r["tipp"])

    def objekt(self, k=None, als_symbol=False):
        """Fenster „Objekt einfügen“: Inhalt einer Datei (Text, Bild) oder ein Dateisymbol mit Link."""
        e = self.ed
        if not e:
            return
        d = ObjektDialog(self.w, als_symbol=bool(als_symbol), ordner=self.w.settings.get("last_dir", ""))
        if not d.exec():
            return
        self._datei_einsetzen(d.datei.text().strip(), d.art())

    def _datei_einsetzen(self, pfad: str, art: str) -> None:
        """Bild ins Dokument, Text (DOCX, ODT, RTF, TXT, MD) mit seinem Inhalt, alles andere als Dateisymbol mit Link."""
        import os
        e = self.ed
        if art == "bild":
            try:
                if e.bild_einfuegen(pfad):
                    return
            except Bildfehler as fehler:
                self.w.lbl_msg.setText(str(fehler))
                return
        if art == "text":
            try:
                self.w._zeige_hinweise(text_aus_datei(e, pfad), "Hinweise zum eingefügten Objekt", "beim Einfügen")
                return
            except Dateifehler:
                pass                                            # nicht lesbar: dann als Symbol
        from PySide6.QtCore import QUrl
        symbol = datei_symbol(os.path.basename(pfad)).pixmap(48, 48).toImage()
        self._bild_einfuegen(BE.datei_symbol_bild(os.path.basename(pfad), symbol), f"Datei: {os.path.basename(pfad)}")
        e.bereich_waehlen(e.auswahl_anker(), max(0, e.schreibmarke() - 1))        # das eben eingefügte Symbol auswählen
        e.verknuepfung_einfuegen(QUrl.fromLocalFile(pfad).toString(), None, pfad)               # das eingefügte Symbol öffnet die Datei

    def dateiObjekt(self, k=None):
        """„Datei-Objekt“ wie in der Vorlage: gleich das Fenster „Dateiobjekt einfügen“ (Lunivos Dateifenster); die gewählte Datei kommt
        ins Dokument — Text und Bilder mit Inhalt, andere Dateien als Symbol mit Link."""
        if not self.ed:
            return
        import os
        filter_text = ";;".join(f"{n} ({m})" for n, m in self.DATEIOBJEKT_TYPEN)
        gewaehlt = datei_waehlen(self.w, "Dateiobjekt einfügen", self.w.settings.get("last_dir", ""), filter_text)
        if not gewaehlt:
            return
        pfad = gewaehlt[0]
        endung = os.path.splitext(pfad)[1].lower()
        art = ("bild" if endung in tuple("." + e for e in BILD_ENDUNGEN)
               else "text" if endung in (".docx", ".odt", ".rtf", ".txt", ".md") else "symbol")
        self._datei_einsetzen(pfad, art)

    def menue_dateiObjektKlappe(self):
        """Datei Objekt wie in der Vorlage: Datei Objekt …, Objekt …, Text aus Datei einfügen …"""
        m = MenueListe()
        m.eintrag("Datei Objekt …", self.dateiObjekt, symbol=self._sym("objekte"))
        m.eintrag("Objekt …", self.objekt, symbol=self._sym("objekte"))
        m.eintrag("Text aus Datei einfügen …", self.textAusDatei, symbol=self._sym("ausdatei"))
        return m

    def menue_objektKlappe(self):
        """Klappe „Objekt“."""
        m = MenueListe()
        m.eintrag("Objekt …", self.objekt, symbol=self._sym("objekte"))
        m.eintrag("Text aus Datei …", self.textAusDatei, symbol=self._sym("ausdatei"))
        return m

    def menue_bildKlappe(self):
        """Klappe „Bild“."""
        m = MenueListe()
        m.eintrag("Bild aus Datei einfügen …", self.bild, symbol=self._sym("bild"))
        m.eintrag("Bildschirmfoto …", self.screenshot, symbol=self._sym("bildfoto"))
        m.eintrag("Piktogramm …", self.piktogramm, symbol=self._sym("piktogramm"))
        return m
