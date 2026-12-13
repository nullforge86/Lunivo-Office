"""Einfügen ▸ Unterschrift: das Fenster „Unterschrift“ (zeichnen, tippen oder ein Bild wählen), die Klappe mit den auf diesem Rechner
gespeicherten Unterschriften (Klick fügt ein, Rechtsklick bietet „Entfernen“) und die Unterschriftszeile (Platzhalter mit Name und Funktion).

Eingefügt wird an der Schreibmarke, vor dem Text: gezeichnet oder getippt als freie Form des Kerns, sonst als Bild. Ist eine Unterschriftszeile
gewählt oder doppelt angeklickt (``unterschreiben``), kommt die Unterschrift über ihre Linie."""
from __future__ import annotations

from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QImage

from vcl.oberflaeche.widgets.bausteine.abstaende import GROESSE_UNTERSCHRIFT_KACHEL
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
from vcl.oberflaeche.widgets.dialoge.einfuegen import UnterschriftDialog, UnterschriftszeileDialog
from vcl.oberflaeche.widgets.menues.auswahl import RasterAuswahl
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe
from vcl.oberflaeche.widgets.menues.vorschaubilder import plus_zeichner, unterschrift_zeichner
from vcl.oberflaeche.widgets.objektwerkzeuge.freiobjekte import bild_einfuegen_aus_frei_objekt
import writer.funktionen.objekte as FW

_NEU = "neu"
_GESPEICHERT = "u"                                                    # Schlüssel der Kacheln: u0, u1, …


class EinfuegenUnterschrift:
    """Befehle „Unterschrift“ des Reiters „Einfügen“."""
    def unterschrift(self, k=None):
        """Fenster „Unterschrift“; mit „Unterschrift speichern“ kommt sie vorn in die Klappe."""
        if not self.ed:
            return
        u = self._unterschrift_fragen()
        if u is not None:
            self._unterschrift_setzen(u)

    def unterschreiben(self, zeile_id: int) -> None:
        """Doppelklick auf eine Unterschriftszeile: das Fenster „Unterschrift“, danach steht die Unterschrift über ihrer Linie."""
        if not self.ed:
            return
        u = self._unterschrift_fragen()
        if u is not None:
            self._auf_zeile(zeile_id, u)

    def unterschriftszeile(self, k=None):
        """Fenster „Unterschriftszeile“; der Platzhalter kommt an die Schreibmarke und ist danach gewählt."""
        if not self.ed:
            return
        d = UnterschriftszeileDialog(self.w)
        if not d.exec():
            return
        name, funktion = d.ergebnis()
        neu: list[int] = []

        def einfuegen() -> bool:
            """Platzhalter einfügen und seine Id merken."""
            oid = FW.unterschriftszeile_einfuegen(self.ed.kennung, name, funktion, d.farbe())
            if oid is not None:
                neu.append(oid)
            return oid is not None
        if self.ed.ansicht._befehl(einfuegen) and neu:
            self._waehlen(neu[0])

    def _unterschrift_fragen(self) -> FW.GespeicherteUnterschrift | None:
        """Das Fenster „Unterschrift“; mit „Unterschrift speichern“ kommt sie vorn in die Klappe. → die Unterschrift oder ``None``."""
        d = UnterschriftDialog(self.w, str(self.w.settings.get("last_dir", "") or ""))
        if not d.exec():
            return None
        u = d.ergebnis()
        if u is not None and d.speichern():
            FW.unterschrift_speichern(self.w.settings, u, lade("unterschrift")["klappe"]["hoechstens"])
        return u

    def _unterschrift_setzen(self, u: FW.GespeicherteUnterschrift) -> None:
        """Die Unterschrift auf die gewählte Unterschriftszeile setzen, sonst an der Schreibmarke einfügen."""
        if not self.ed:
            return
        gewaehlt = self.ed.objekt_gewaehlt()
        if gewaehlt is not None and FW.ist_unterschriftszeile(self.ed.kennung, gewaehlt.id):
            self._auf_zeile(gewaehlt.id, u)
            return
        alt = _t("unterschrift.alt")
        if u.art == FW.UNTERSCHRIFT_FORM:
            bild_einfuegen_aus_frei_objekt(self.ed, None, u.breite, u.hoehe, "form", FW.unterschrift_formdaten(u), alt=alt)
        else:
            bild_einfuegen_aus_frei_objekt(self.ed, QImage.fromData(u.png), u.breite, u.hoehe, alt=alt)

    def _auf_zeile(self, zeile_id: int, u: FW.GespeicherteUnterschrift) -> None:
        """Die Unterschrift über die Linie der Zeile setzen (eine dort schon sitzende ersetzt sie) und wählen."""
        neu: list[int] = []

        def setzen() -> bool:
            """Unterschreiben und die Id merken."""
            oid = FW.unterschreiben(self.ed.kennung, zeile_id, u, _t("unterschrift.alt"))
            if oid is not None:
                neu.append(oid)
            return oid is not None
        if self.ed.ansicht._befehl(setzen) and neu:
            self._waehlen(neu[0])

    def _waehlen(self, objekt_id: int) -> None:
        """Das frei positionierte Objekt im Dokument wählen."""
        self.ed.ansicht.gewaehltes_objekt = objekt_id
        self.ed.freiAuswahlGeaendert.emit()
        self.ed.ansicht.update()

    def menue_unterschriftKlappe(self):
        """Die gespeicherten Unterschriften als Kacheln, neueste zuerst, dahinter „Neue Unterschrift …“; darunter „Unterschriftszeile einfügen …“."""
        daten = lade("unterschrift")
        anzahl = daten["klappe"]["hoechstens"]
        m = RasterAuswahl(self.w, titel=_t(daten["klappe"]["titel"]), spalten=daten["klappe"]["spalten"], groesse=QSize(*GROESSE_UNTERSCHRIFT_KACHEL))

        def auffrischen():
            """Kacheln der gespeicherten Unterschriften zeigen; „Neu“ steht direkt dahinter."""
            gespeichert = FW.gespeicherte_unterschriften(self.w.settings)
            for i in range(anzahl):
                schl = f"{_GESPEICHERT}{i}"
                m.knoepfe[schl].setVisible(i < len(gespeichert))
                if i < len(gespeichert):
                    m.bild_setzen(schl, unterschrift_zeichner(gespeichert[i]), _t(daten["klappe"]["eintrag"]))
            m.versetzen(_NEU, min(len(gespeichert), anzahl))
            m.neu_messen()

        def entfernen(i: int, knopf) -> None:
            """Kontextmenü einer Kachel: die Unterschrift aus der Liste nehmen."""
            k = MenueListe()
            k.eintrag(_t(daten["klappe"]["entfernen"]), lambda: (FW.unterschrift_vergessen(self.w.settings, i), auffrischen()))
            k.exec(knopf.mapToGlobal(knopf.rect().center()))

        def gewaehlt(schl: str):
            """Gespeicherte Unterschrift einfügen oder das Fenster öffnen."""
            if schl == _NEU:
                self.unterschrift()
                return
            gespeichert = FW.gespeicherte_unterschriften(self.w.settings)
            i = int(schl[len(_GESPEICHERT):])
            if i < len(gespeichert):
                self._unterschrift_setzen(gespeichert[i])

        for i in range(anzahl):
            b = m.kachel(f"{_GESPEICHERT}{i}", _t(daten["klappe"]["eintrag"]))
            b.setCheckable(False)
            b.setContextMenuPolicy(Qt.CustomContextMenu)
            b.customContextMenuRequested.connect(lambda _p, i=i, b=b: entfernen(i, b))
        m.kachel(_NEU, _t(daten["klappe"]["neu"]), plus_zeichner()).setCheckable(False)
        m.fuss(_t(daten["zeile"]["menue"]), self.unterschriftszeile, einrechnen=True)
        m.aboutToShow.connect(auffrischen)
        m.gewaehlt.connect(gewaehlt)
        auffrischen()
        return m
