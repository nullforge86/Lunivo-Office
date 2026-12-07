"""Das eine Speichern-Fenster (Speichern unter, Öffnen, Ordner wählen) nach dem WPS-Vorbild.

Links die farbig abgesetzte Seitenleiste mit Titel und Orten, rechts auf weißem Grund Kopfzeile, Werkzeugzeile, Dateiliste und Fußbereich.
Die Teile stehen in eigenen Dateien: ``speichern_huelle`` (Fensterrahmen), ``speichern_orte`` (Seitenleiste), ``speichern_leiste``
(Werkzeugzeile), ``speichern_ansichten`` (Liste/Kacheln), ``speichern_fuss`` (Name, Typ, Knöpfe), ``speichern_ordnername``
(Neuer Ordner). Diese Datei verbindet sie und führt Navigation und Bestätigung. Die Aufrufe stehen in ``speichern_aufrufe``."""
from __future__ import annotations

import os
import re

from PySide6.QtCore import QDir, QModelIndex, QStandardPaths
from PySide6.QtWidgets import QDialog, QMessageBox, QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import BREITE_NAVIGATION_OPTIONEN
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.bausteine.zustaende import ZweiSpalter, spalte
from vcl.oberflaeche.widgets.dialoge.dokument.speichern_ansichten import Ansichten
from vcl.oberflaeche.widgets.dialoge.dokument.speichern_fuss import Fussbereich
from vcl.oberflaeche.widgets.dialoge.dokument.speichern_huelle import FensterHuelle
from vcl.oberflaeche.widgets.dialoge.dokument.speichern_leiste import Werkzeugzeile
from vcl.oberflaeche.widgets.dialoge.dokument.speichern_navigation import Ordnernavigation
from vcl.oberflaeche.widgets.dialoge.dokument.speichern_orte import Seitenleiste, ordner_von


class SpeichernFenster(FensterHuelle, Ordnernavigation, QDialog):
    """``typen``: Liste (Endung, Filtertext) wie („.docx“, „DOCX-Dokument (*.docx)“). ``ergebnis()`` → (Pfad, Endung).
    Ohne ``typen`` wählt das Fenster einen Ordner; mit ``oeffnen=True`` eine vorhandene Datei, dann sind ``typen`` Paare
    (Muster-Liste, Beschriftung)."""

    def __init__(self, parent, titel: str, startpfad: str, typen: list[tuple], vorwahl: str, oeffnen: bool = False,
                 mehrere: bool = False):
        """Baut SpeichernFenster auf."""
        super().__init__(parent)
        self.huelle_einrichten(titel)
        self.typen = list(typen)
        self.nur_ordner = not self.typen
        self.oeffnen = oeffnen
        self._muster = [list(e) if oeffnen else [f"*{e}"] for e, _f in self.typen]
        self._dateien: list[str] = []
        self.navigation_vorbereiten()
        self._ergebnis: tuple[str, str] | None = None

        ordner, name = os.path.split(startpfad)
        if not ordner or not os.path.isdir(ordner):
            ordner = ordner_von(QStandardPaths.DocumentsLocation) or QDir.homePath()

        self.seitenleiste = Seitenleiste(titel, self.gehe_zu)
        self.leiste = Werkzeugzeile(self.zurueck, self.vor, self.hoch, self.neuer_ordner,
                                    lambda: self.ansicht(0), lambda: self.ansicht(1))
        self.ansichten = Ansichten(self, self._angeklickt, self._doppelklick)
        self.fuss = Fussbereich(name, vorwahl, self.typen, oeffnen)
        self.fuss.modus(oeffnen, self.nur_ordner)
        if self.nur_ordner:
            self.ansichten.modell.setFilter(QDir.AllDirs | QDir.NoDotAndDotDot)
        if oeffnen and mehrere:
            self.ansichten.mehrfachwahl(self._auswahl_geaendert)

        rechts = QWidget(); rechts.setObjectName("sfRechts")
        rv = spalte("fenster", rechts)
        rv.addLayout(self.huelle_kopfzeile())
        rv.addLayout(self.leiste.zeile)
        rv.addWidget(self.ansichten.widget, 1)
        rv.addLayout(self.fuss.formular)
        rv.addLayout(self.fuss.knoepfe)
        self.spalten = ZweiSpalter(self.seitenleiste.widget, rechts, links_breite=BREITE_NAVIGATION_OPTIONEN, oben="links", gestapelt_stretch=(1, 3))
        haupt = spalte("kein", self); haupt.addWidget(self.spalten)

        self.fuss.k_speichern.clicked.connect(self.speichern)
        self.fuss.k_abbrechen.clicked.connect(self.reject)
        self.fuss.typ.currentIndexChanged.connect(self._typ_gewechselt)
        self.fuss.name.lineEdit().textChanged.connect(lambda s: self.fuss.k_speichern.setEnabled(bool(s.strip())))
        self.fuss.k_speichern.setEnabled(bool(name.strip()))

        self._filter_setzen()
        self.ansicht(0)
        self.gehe_zu(ordner, merken=False)
        self.fuss.name.lineEdit().setFocus()
        self.fuss.name.lineEdit().setSelection(0, len(os.path.splitext(name)[0]))

    @property
    def name(self):
        """Feld für den Dateinamen."""
        return self.fuss.name

    @property
    def typ(self):
        """Feld für den Dateityp."""
        return self.fuss.typ

    @property
    def modell(self):
        """Dateimodell."""
        return self.ansichten.modell

    @property
    def endung(self) -> str:
        """Endung des gewählten Typs."""
        return self.typ.currentData() or ""

    # ---- Navigation: ``Ordnernavigation`` ----------------------------------------------------------------------------------
    def ordner_gewechselt(self, pfad: str) -> None:
        """Anzeige nach Ordnerwechsel anpassen."""
        if self.nur_ordner:
            self.name.setEditText(pfad)

    # ---- Dateien -----------------------------------------------------------------------------------------------------------
    def _filter_setzen(self) -> None:
        """Dateifilter nach dem Typ setzen."""
        if self.nur_ordner:
            return
        muster = self._muster[self.typ.currentIndex()] if 0 <= self.typ.currentIndex() < len(self._muster) else []
        self.modell.setNameFilters([] if "*" in muster else muster)

    def _typ_gewechselt(self) -> None:
        """Auf geänderten Dateityp reagieren."""
        self._filter_setzen()
        if self.oeffnen:
            return
        text = self.name.currentText().strip()
        stamm, alte = os.path.splitext(text)
        if text and alte.lower() in {e for e, _f in self.typen}:
            self.name.setEditText(stamm + self.endung)

    def _angeklickt(self, idx: QModelIndex) -> None:
        """Angeklickten Eintrag übernehmen."""
        if self.nur_ordner:
            self.name.setEditText(self.modell.filePath(idx))
        elif not self.modell.isDir(idx):
            self.name.setEditText(self.modell.fileName(idx))

    def _auswahl_geaendert(self, *_a) -> None:
        """Namen der Auswahl ins Namensfeld schreiben."""
        ansicht = self.ansichten.widget.currentWidget()
        namen = [self.modell.fileName(i) for i in ansicht.selectionModel().selectedRows() if not self.modell.isDir(i)]
        if len(namen) > 1:
            self.name.setEditText(" ".join(f"\"{n}\"" for n in namen))

    def _doppelklick(self, idx: QModelIndex) -> None:
        """Ordner betreten oder Datei bestätigen."""
        if self.modell.isDir(idx):
            self.gehe_zu(self.modell.filePath(idx))
        else:
            self.name.setEditText(self.modell.fileName(idx))
            self.speichern()

    def zielpfad(self) -> str:
        """Pfad aus Ordner und Dateiname; die Endung des gewählten Dateityps gilt (eine andere bekannte wird ersetzt)."""
        text = os.path.expanduser(self.name.currentText().strip())
        pfad = text if os.path.isabs(text) else os.path.join(self.ordner, text)
        stamm, alte = os.path.splitext(pfad)
        if alte.lower() in {e for e, _f in self.typen}:
            pfad = stamm
        return pfad + self.endung

    # ---- Bestätigen --------------------------------------------------------------------------------------------------------
    def speichern(self) -> None:
        """Die Eingabe im Namensfeld bestätigen: je nach Art des Fensters Dateien öffnen, einen Ordner wählen oder den Speicherort festlegen."""
        text = self.name.currentText().strip()
        if not text:
            return
        if self.oeffnen:
            self._oeffnen_bestaetigen(text)
        elif self.nur_ordner:
            self._ordner_bestaetigen(text)
        else:
            self._speicherort_bestaetigen(text)

    def _warnen(self, text: str) -> None:
        """Warnung zeigen."""
        QMessageBox.warning(self, self.windowTitle(), text)

    def _hinein(self, ordner: str) -> None:
        """Ein Ordnername wurde eingegeben: hineingehen statt bestätigen."""
        self.gehe_zu(ordner)
        self.name.setEditText("")

    def _oeffnen_bestaetigen(self, text: str) -> None:
        """Dateien zum Öffnen prüfen und übernehmen."""
        namen = re.findall(r'"([^"]+)"', text) or [text]
        pfade = [os.path.join(self.ordner, os.path.expanduser(n)) if not os.path.isabs(os.path.expanduser(n)) else os.path.expanduser(n)
                 for n in namen]
        if len(pfade) == 1 and os.path.isdir(pfade[0]):
            self._hinein(pfade[0])
            return
        fehlt = [p for p in pfade if not os.path.isfile(p)]
        if fehlt:
            self._warnen(_t("speichern.0_gibt_es_in_diesem_ordner_nicht").format(os.path.basename(fehlt[0])))
            return
        self._dateien = pfade
        self._ergebnis = (pfade[0], "")
        self.accept()

    def _ordner_bestaetigen(self, text: str) -> None:
        """Ordner prüfen und übernehmen."""
        ziel = os.path.expanduser(text) if os.path.isabs(os.path.expanduser(text)) else os.path.join(self.ordner, text)
        if not os.path.isdir(ziel):
            self._warnen(_t("speichern.den_ordner_0_gibt_es_nicht").format(ziel))
            return
        self._ergebnis = (os.path.abspath(ziel), "")
        self.accept()

    def _speicherort_bestaetigen(self, text: str) -> None:
        """Speicherort prüfen und übernehmen."""
        ziel = os.path.join(self.ordner, os.path.expanduser(text)) if not os.path.isabs(text) else text
        if os.path.isdir(ziel):
            self._hinein(ziel)
            return
        pfad = self.zielpfad()
        if not os.path.isdir(os.path.dirname(pfad)):
            self._warnen(_t("speichern.den_ordner_0_gibt_es_nicht").format(os.path.dirname(pfad)))
            return
        if os.path.exists(pfad) and not self._ersetzen_erlaubt(pfad):
            return
        self._ergebnis = (pfad, self.endung)
        self.accept()

    def _ersetzen_erlaubt(self, pfad: str) -> bool:
        """Fragt, ob die vorhandene Datei ersetzt werden darf (Vorgabe: Abbrechen)."""
        frage = QMessageBox(QMessageBox.Question, self.windowTitle(),
                            _t("speichern.0_gibt_es_schon_ersetzen_die_bisherige_f").format(os.path.basename(pfad)),
                            QMessageBox.Cancel, self)
        ersetzen = frage.addButton(_t("speichern.ersetzen"), QMessageBox.AcceptRole)
        frage.setDefaultButton(QMessageBox.Cancel)
        frage.exec()
        return frage.clickedButton() is ersetzen

    def ergebnis(self) -> tuple[str, str] | None:
        """Gewählter Pfad."""
        return self._ergebnis

    def dateien(self) -> list[str]:
        """Gewählte Dateien."""
        return list(self._dateien)
