"""Live-Vorschau: Beim Überfahren einer Formatvorlage, Schrift, Größe oder Farbe zeigt das Dokument das Ergebnis schon — ohne dass etwas
übernommen wird. Technik: Die Vorschau wird wirklich angewendet (ein Rückgängig-Schritt) und beim Verlassen wieder zurückgenommen;
Wiederholen-Schritte und der „geändert“-Zustand werden danach wiederhergestellt. Abschaltbar: Optionen ▸ Ansicht ▸ Live-Vorschau."""
from __future__ import annotations
from writer.funktionen import bearbeiten as _bearbeiten

from PySide6.QtCore import QEvent, QObject

from vcl.oberflaeche.widgets.menues.dropdown import Auswahlfeld
from vcl.oberflaeche.widgets.menues.dropdown import Schriftauswahl


class LiveVorschau:
    """Zeigt eine Formatierung beim Überfahren probeweise an."""
    def __init__(self, fenster):
        """Baut LiveVorschau auf."""
        self.w = fenster
        self._ed = None
        self._schritte = 0
        self._vorher = 0
        self._modified = False
        self._format = None

    @property
    def aktiv(self) -> bool:
        """Wahr, solange eine Vorschau läuft."""
        return self._ed is not None

    def zeigen(self, anwenden) -> None:
        """anwenden(editor) wendet das Format an; es wird beim nächsten `ende()` zurückgenommen."""
        if not self.w.settings.get_bool("ui/live_vorschau", True):
            return
        self.ende()
        ed = self.w.current_editor()
        if ed is None or ed.nur_lesen() or ed.schreibt_im_objekt():     # im Eingabefeld eines Objekts nähme das Zurücknehmen auch Getipptes mit
            return
        _bearbeiten.vorschau_beginnen(ed.kennung)
        self._ed, self._modified = ed, ed.ist_geaendert()
        try:
            anwenden(ed)
        except Exception:                                    # noqa: BLE001 — eine Vorschau darf nie etwas kaputt machen
            self._schritte = _bearbeiten.vorschau_schritte(ed.kennung)
            self.ende()
            return
        self._schritte = _bearbeiten.vorschau_schritte(ed.kennung)

    def ende(self) -> None:
        """Vorschau zurücknehmen."""
        ed, self._ed = self._ed, None
        if ed is None:
            return
        try:
            if self._schritte and _bearbeiten.vorschau_schritte(ed.kennung) != self._schritte:
                self._schritte = 0           # seit der Vorschau wurde weiter bearbeitet: nichts zurücknehmen, sonst ginge das Getippte verloren
            _bearbeiten.vorschau_beenden(ed.kennung, self._schritte)     # mit Schritten der Stand davor, sonst nur das Format am Zeiger
            if self._schritte:
                ed.ansicht.nach_aenderung()
            ed.geaendert_setzen(self._modified)
        except (RuntimeError, KeyError):                             # Editor oder Dokument schon geschlossen
            pass
        self._schritte = 0


class Ueberfahren(QObject):
    """Event-Filter: Zeiger über dem Knopf → Vorschau, Zeiger weg oder Klick → Vorschau beenden."""

    def __init__(self, vorschau: LiveVorschau, anwenden):
        """Baut Ueberfahren auf."""
        super().__init__()
        self.v, self.f = vorschau, anwenden

    def eventFilter(self, o, e):
        """Fängt Ereignisse der überwachten Objekte ab."""
        t = e.type()
        if t == QEvent.Enter:
            self.v.zeigen(self.f)
        elif t in (QEvent.Leave, QEvent.MouseButtonPress, QEvent.Hide):
            self.v.ende()
        return False


class VorschauCombo(Auswahlfeld):
    """Auswahlfeld, dessen Einträge beim Überfahren (highlighted) als Vorschau gezeigt werden."""

    def __init__(self, vorschau_fn, ende_fn, parent=None):
        """Baut VorschauCombo auf."""
        super().__init__(parent)
        self._ende = ende_fn
        self._schliesst = False                      # beim Schließen der Liste meldet Qt noch ein „highlighted“: das darf keine Vorschau mehr starten
        self.highlighted.connect(lambda i: None if self._schliesst else vorschau_fn(self.itemText(i)))

    def showPopup(self) -> None:
        """Liste öffnen und Vorschau erlauben."""
        self._schliesst = False
        super().showPopup()

    def hidePopup(self) -> None:
        """Liste schließen und Vorschau beenden."""
        self._schliesst = True
        self._ende()
        super().hidePopup()


class VorschauFontCombo(Schriftauswahl):
    """Schriftauswahl mit Live-Vorschau."""
    def __init__(self, vorschau_fn, ende_fn, parent=None):
        """Baut VorschauFontCombo auf."""
        super().__init__(parent)
        self._ende = ende_fn
        self._schliesst = False
        self.highlighted.connect(lambda i: None if self._schliesst else vorschau_fn(self.itemText(i)))

    def showPopup(self) -> None:
        """Liste öffnen und Vorschau erlauben."""
        self._schliesst = False
        super().showPopup()

    def hidePopup(self) -> None:
        """Liste schließen und Vorschau beenden."""
        self._schliesst = True
        self._ende()
        super().hidePopup()
