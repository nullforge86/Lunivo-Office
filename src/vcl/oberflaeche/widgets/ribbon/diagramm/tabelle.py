"""Diagrammdaten im Tabellenprogramm des Rechners bearbeiten: die vom Framework abgelegte Tabelle dort öffnen und jedes Speichern übernehmen.

Geöffnet wird mit dem Programm, das der Rechner für Tabellen vorsieht. Gibt es keines, bleibt die eingebaute Datentabelle (Rückfall).
Je Diagramm gibt es eine Verbindung; sie endet, wenn das Diagramm oder sein Dokument verschwindet oder das Programm endet."""
from __future__ import annotations

import shiboken6
from PySide6.QtCore import QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import QApplication

from vcl.oberflaeche.widgets.ribbon.diagramm.anzeige import DiagrammAnzeige
from vcl.oberflaeche.widgets.ribbon.diagramm.tabellenverbindung import Tabellenverbindung

GEOEFFNET = "Die Diagrammdaten sind im Tabellenprogramm geöffnet. Speichern dort übernimmt sie ins Diagramm."
KEIN_PROGRAMM = "Auf diesem Rechner ist kein Tabellenprogramm eingerichtet; die Daten lassen sich hier in der Seitenleiste bearbeiten."


class DiagrammTabelle:
    """Bearbeiten der Diagrammdaten in einer externen Tabelle."""
    def _dg_verbindungen(self) -> list[Tabellenverbindung]:
        """Offene Tabellenverbindungen."""
        if getattr(self, "_dg_tabellen", None) is None:
            self._dg_tabellen = []
            QApplication.instance().aboutToQuit.connect(self._dg_tabellen_schliessen)
        return self._dg_tabellen

    def _dg_verbindung(self, editor, objekt_id: int) -> Tabellenverbindung | None:
        """Verbindung zum Objekt."""
        return next((v for v in self._dg_verbindungen() if v.editor is editor and v.objekt_id == objekt_id), None)

    def diagrammDatenExtern(self) -> bool:
        """Die Daten des gewählten Diagramms im Tabellenprogramm öffnen: eine bestehende Verbindung zeigt ihre Tabelle wieder, sonst legt das
        Framework eine neue Tabelle an. → ob es ein Diagramm gab."""
        fw = self._dfw()
        objekt = self.ed.objekt_gewaehlt() if self.ed else None
        if fw is None or objekt is None or not fw.diagramm_gewaehlt():
            return False
        vorhanden = self._dg_verbindung(self.ed, objekt.id)
        if vorhanden is not None:
            self._dg_programm_oeffnen(vorhanden.pfad)
        else:
            fw.daten_extern_bearbeiten()                                    # meldet „tabelle“ → ``_dg_tabelle_oeffnen``
        return True

    def _dg_programm_oeffnen(self, pfad: str) -> bool:
        """Datei im Tabellenprogramm öffnen."""
        offen = QDesktopServices.openUrl(QUrl.fromLocalFile(pfad))
        self.w.lbl_msg.setText(GEOEFFNET if offen else KEIN_PROGRAMM)
        return offen

    def _dg_tabelle_oeffnen(self, pfad: str) -> None:
        """Die neu abgelegte Tabelle im Tabellenprogramm öffnen und beobachten; ohne Tabellenprogramm die eingebaute Datentabelle zeigen."""
        editor = self.ed
        objekt = editor.objekt_gewaehlt() if editor else None
        if objekt is None or not self._dg_programm_oeffnen(pfad):
            self._dg_tabelle_entfernen(pfad)
            if objekt is not None:
                self._dg_daten_eingebaut()
            return
        self._dg_verbindungen().append(Tabellenverbindung(self.w, editor, objekt.id, pfad, self._dg_tabelle_gespeichert))

    def _dg_tabelle_gespeichert(self, verbindung: Tabellenverbindung) -> None:
        """Nach dem Speichern im Tabellenprogramm: das Diagramm der Verbindung wählen und die Tabelle über das Framework übernehmen."""
        editor = verbindung.editor
        if not shiboken6.isValid(editor) or editor.objekt_art_von("frei", verbindung.objekt_id) != "diagramm":
            self._dg_verbindung_beenden(verbindung)                         # das Dokument ist zu oder das Diagramm gelöscht
            return
        gewaehlt = editor.objekt_gewaehlt()
        if gewaehlt is None or gewaehlt.id != verbindung.objekt_id:
            editor._frei_sel = ("o", verbindung.objekt_id)
        fw = self._dfw(DiagrammAnzeige(editor, self.w.band.aktualisieren))
        if fw is not None:
            fw.daten_tabelle_uebernehmen(verbindung.pfad)

    def _dg_verbindung_beenden(self, verbindung: Tabellenverbindung) -> None:
        """Verbindung beenden."""
        self._dg_verbindungen().remove(verbindung)
        verbindung.beenden()
        self._dg_tabelle_entfernen(verbindung.pfad)

    def _dg_tabellen_schliessen(self) -> None:
        """Beim Beenden des Programms: alle Verbindungen lösen und ihre Arbeitsdateien entfernen."""
        for verbindung in list(self._dg_verbindungen()):
            self._dg_verbindung_beenden(verbindung)
