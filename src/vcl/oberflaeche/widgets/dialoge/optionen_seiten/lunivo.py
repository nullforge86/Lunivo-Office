"""Optionen: KI, Gedächtnis, Erweitert."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.interaktion import knopf_knopf as knopf
from vcl.oberflaeche.widgets.bausteine.rahmen import rahmen_rahmen as rahmen_baustein

from writer.anbindung import hat_familie, jar_finden, ordner
from vcl.oberflaeche.widgets.bausteine.farben import rolle as _rolle

from vcl.oberflaeche.widgets.bausteine.zustaende import reihe as _reihe, spalte as _spalte

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t

import json
import os
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QListWidget, QMessageBox, QWidget
from vcl.oberflaeche.widgets.bausteine.schrift import text_label
from writer.anbindung import piper_programm, piper_stimmen
from system import pfade
from vcl.oberflaeche.widgets.dialoge.optionen_seiten.gemeinsam import LESESCHRIFTEN, _Seite
from vcl.oberflaeche.widgets.bausteine.abstaende import BREITE_KNOPF_KLEIN, HOEHE_VORSCHAU_KLEIN
from vcl.oberflaeche.widgets.dialoge.dokument import Dateifenster
from writer.anbindung import data_dir
from vcl.oberflaeche.widgets.dialoge.optionen_seiten.ki_seite import KiSeite


class LunivoSeiten:
    """Optionen: KI, Gedächtnis, Erweitert. Baustein von ``OptionenAnsicht`` (siehe ``vcl/oberflaeche/widgets/dialoge/optionen/optionen.py``)."""


    # ================= Nur bei Lunivo =================
    def _ki(self, titel):
        """Seite KI."""
        return KiSeite(self, titel).bauen()


    def _gedaechtnis(self, titel):
        """Seite Gelerntes."""
        from PySide6.QtWidgets import QListWidget
        p = _Seite(self.w, titel)
        g = self.w.assistant.gelernt
        f = p.gruppe(_t("optionen.lunivo.gelernte_schreibweisen"))
        zeile = QWidget(); h = _reihe("zeile", zeile)
        lab = QLabel(); _rolle(lab, "text")
        vergessen = knopf("standard", "vergessen")
        h.addWidget(lab, 1); h.addWidget(vergessen)
        f.addRow(zeile)
        zeile.setProperty("optName", _t("optionen.lunivo.gelernte_schreibweisen"))
        liste = QListWidget(); liste.setMinimumHeight(HOEHE_VORSCHAU_KLEIN); liste.setAccessibleName(_t("optionen.lunivo.gelernte_schreibweisen"))

        def fuellen():
            """Gelerntes anzeigen."""
            d = g.daten
            lab.setText(_t("optionen.lunivo.0_eigene_schreibweisen_1_woerter_in_ruhe").format(len(d['woerter']), len(d['inRuhe'])))
            liste.clear()
            for alt, neu in sorted(d["woerter"].items()):
                liste.addItem(f"{alt} → {neu}")
            for w_ in sorted(d["inRuhe"]):
                liste.addItem(_t("optionen.lunivo.0_in_ruhe_lassen").format(w_))
            vergessen.setEnabled(bool(d["woerter"] or d["inRuhe"] or d["gezeigt"] or d["ki"]))
        f.addRow(liste)
        eb = knopf("standard", _t("optionen.lunivo.markierten_eintrag_entfernen"))

        def eintrag_weg():
            """Gewählten Eintrag entfernen."""
            it = liste.currentItem()
            if not it:
                return
            t = it.text()
            if " → " in t:
                g.daten["woerter"].pop(t.split(" → ")[0], None)
            else:
                g.daten["inRuhe"].pop(t.replace(_t("optionen.lunivo.in_ruhe_lassen"), ""), None)
            g.speichern(); fuellen(); self.w.assistant.pruefen(voll=True)
        eb.clicked.connect(eintrag_weg)

        def weg():
            """Alles Gelernte nach Rückfrage vergessen."""
            if QMessageBox.question(self, _t("optionen.lunivo.vergessen"), _t("optionen.lunivo.wirklich_alles_gelernte_loeschen")) == QMessageBox.Yes:
                g.vergessen(); fuellen(); self.w.assistant.pruefen(voll=True)
        vergessen.clicked.connect(weg)

        def sichern():
            """Gelerntes in eine Datei sichern."""
            pfad, _ = Dateifenster.getSaveFileName(self, _t("optionen.lunivo.gelerntes_sichern"), "gelernt.json", _t("optionen.lunivo.json_json"))
            if pfad:
                try:
                    with open(pfad, "w", encoding="utf-8") as fh:
                        json.dump(g.daten, fh, ensure_ascii=False, indent=1)
                except OSError as ex:
                    QMessageBox.warning(self, _t("optionen.lunivo.sichern"), _t("optionen.lunivo.die_sicherung_wurde_nicht_angelegt_grund").format(ex))

        def einspielen():
            """Gelerntes aus einer Datei laden."""
            pfad, _ = Dateifenster.getOpenFileName(self, _t("optionen.lunivo.gelerntes_einspielen"), "", _t("optionen.lunivo.json_json"))
            if not pfad:
                return
            try:
                with open(pfad, encoding="utf-8") as fh:
                    neu = json.load(fh)
                for key in g.daten:
                    if isinstance(neu.get(key), dict):
                        g.daten[key].update(neu[key])
            except (OSError, ValueError) as ex:
                QMessageBox.warning(self, _t("optionen.lunivo.einspielen"), _t("optionen.lunivo.die_datei_wurde_nicht_eingespielt_pruefe").format(ex))
                return
            g.speichern(); fuellen(); self.w.assistant.pruefen(voll=True)
        z2 = QWidget(); h2 = _reihe("zeile", z2)
        b1 = knopf("standard", _t("optionen.lunivo.sichern")); b2 = knopf("standard", _t("optionen.lunivo.einspielen"))
        b1.clicked.connect(sichern); b2.clicked.connect(einspielen)
        h2.addWidget(b1); h2.addWidget(b2); h2.addWidget(eb); h2.addStretch(1)
        f.addRow(z2)
        fuellen()
        p.hinweis(_t("optionen.lunivo.das_gedaechtnis_liegt_als_datei_auf_dies"))
        p.abschluss()
        return p


    def _erweitert(self, titel):
        """Seite Erweitert."""
        p = _Seite(self.w, titel)

        def groesse(pfad) -> str:
            """Größe eines Ordners als Text."""
            gesamt = 0
            if pfad and os.path.exists(pfad):
                if os.path.isfile(pfad):
                    gesamt = os.path.getsize(pfad)
                for wurzel, _d, dateien in os.walk(pfad):
                    for n in dateien:
                        try:
                            gesamt += os.path.getsize(os.path.join(wurzel, n))
                        except OSError:
                            pass
            mb = gesamt / 1048576
            return "" if not gesamt else (_t("optionen.lunivo.0_0f_mb").format(mb) if mb >= 10 else _t("optionen.lunivo.0_1f_mb").format(mb).replace(".", ","))

        lt = jar_finden()
        _prog, piper = piper_programm()
        stimmen = piper_stimmen() if piper else []
        schriften = [n for n in LESESCHRIFTEN if hat_familie(n)]
        schr_ordner = pfade.schriften_dir()
        karten = [
            ("LanguageTool", _t("optionen.lunivo.gruendlich_pruefen_grammatik_ueber_die_e"), bool(lt), ordner(), _t("optionen.lunivo.holen")),
            (_t("optionen.lunivo.stimmen_zum_vorlesen_0").format(len(stimmen)), _t("optionen.lunivo.aufgenommene_stimmen_statt_der_blecherne"), bool(stimmen), piper, "stimme-holen.sh"),
            (_t("optionen.lunivo.schriften_zum_leichteren_lesen_0").format(len(schriften)), ", ".join(schriften) or _t("optionen.lunivo.opendyslexic_lexend_atkinson_hyperlegibl"),
             bool(schriften), schr_ordner, "schrift-holen.sh"),
        ]
        f = p.gruppe(_t("optionen.lunivo.was_zusaetzlich_geholt_wurde"))
        for name, beschr, da, pfad, fehlt in karten:
            k = rahmen_baustein("flach", name="optSchriftkarte")
            h = _reihe("karte", k)
            badge = QLabel("DA" if da else "—")
            badge.setAlignment(Qt.AlignCenter); badge.setFixedWidth(BREITE_KNOPF_KLEIN)
            _rolle(badge, "plakette", status="an" if da else "aus")
            h.addWidget(badge, 0, Qt.AlignTop)
            v = _spalte("eng")
            v.addWidget(text_label(name, fett=True, umbruch=False))
            b = QLabel(beschr if da else _t("optionen.lunivo.0_nicht_vorhanden_1").format(beschr, fehlt))
            b.setWordWrap(True); _rolle(b, "kursiv")
            v.addWidget(b)
            h.addLayout(v, 1)
            gr = QLabel(groesse(pfad) if da else ""); _rolle(gr, "hinweis")
            h.addWidget(gr, 0, Qt.AlignTop)
            f.addRow(k)
        f = p.gruppe(_t("optionen.lunivo.daten"))
        p.zeile(f, data_dir())
        p.abschluss()
        return p
