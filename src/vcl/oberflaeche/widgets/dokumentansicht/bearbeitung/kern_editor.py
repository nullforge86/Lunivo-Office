"""Der Editor eines Dokuments: verbindet die Zeichenfläche (``DokumentAnsicht``) mit den Befehlen des Frameworks (über ``writer``).

``KernEditor`` setzt sich aus Teilen zusammen, je Zuständigkeit eine Datei in diesem Ordner (``editor_*.py``): Zeichenformat, Absatzformat,
Formatvorlagen, Tabellen (Inhalt, Gestaltung, Mausbedienung), Kommentare und Änderungsverfolgung, Fuß- und Endnoten, Kopf- und Fußzeilen,
Objekte und Bilder, Ansichtsoptionen, Seite, Abschnitte, Suchen und Ersetzen, Auswahl, Dokumentstand, Verknüpfungen, Quellen, Menüs;
dazu die Objektbedienung (``kern_objekte.py``). Hier stehen nur die Signale, der Anschluss an Ansicht und Framework und die allgemeinen
Bearbeitungsbefehle."""
from __future__ import annotations
from PySide6.QtCore import QObject, Signal
from writer import hauptfenster as _dokumente
from writer.funktionen import bearbeiten as _bearbeiten
from vcl.oberflaeche.widgets.dokumentansicht.ansicht import DokumentAnsicht, AbsatzSymbol
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.editor_absatzformat import AbsatzformatTeil
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.editor_abschnitte import AbschnitteTeil
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.editor_anmerkungen import AnmerkungenTeil
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.editor_ansicht import AnsichtsoptionenTeil
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.editor_auswahl import AuswahlTeil
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.editor_bildobjekte import BildObjekteTeil
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.editor_dokumentstand import DokumentstandTeil
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.editor_formatvorlagen import FormatvorlagenTeil
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.editor_kopffuss import KopfFussTeil
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.editor_menues import MenueTeil
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.editor_noten import NotenTeil
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.editor_quellen import QuellenTeil
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.editor_seite import SeiteTeil
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.editor_suche import SucheTeil
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.editor_tabellen import TabellenTeil
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.editor_tabellenformat import TabellenformatTeil
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.editor_tabellenmaus import TabellenMausTeil
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.editor_verknuepfungen import VerknuepfungenTeil
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.editor_zeichenformat import ZeichenformatTeil
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.feld_rahmen import FeldRahmen
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.freie_bilder_knoepfe import FreieBilderKnoepfeMixin
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.freie_bilder_knoten import FreieBilderKnotenMixin
from vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.kern_objekte import KernObjekte
import vcl.oberflaeche.widgets.dokumentansicht.bearbeitung.objekt_texteingabe as TE
from writer.formatierungswerkzeuge.formatvorlagen import eingebaute_namen


STYLES = dict.fromkeys(eingebaute_namen())         # Namen der eingebauten Formatvorlagen (selbst angelegte: ``stile.namen()``)


EINFUEGE_MODI = ["Quellformatierung beibehalten", "Zielformatierung verwenden", "Nur Text"]


INS_STILE = ["Unterstrichen", "Doppelt unterstrichen", "Fett", "Kursiv", "Keine"]


DEL_STILE = ["Durchgestrichen", "Fett", "Kursiv", "Keine"]


class KernEditor(ZeichenformatTeil, AbsatzformatTeil, FormatvorlagenTeil, TabellenTeil, TabellenformatTeil, TabellenMausTeil, AnmerkungenTeil,
                 NotenTeil, KopfFussTeil, BildObjekteTeil, AnsichtsoptionenTeil, SeiteTeil, AbschnitteTeil, SucheTeil, AuswahlTeil,
                 DokumentstandTeil, VerknuepfungenTeil, QuellenTeil, MenueTeil, KernObjekte, FreieBilderKnoepfeMixin, FreieBilderKnotenMixin,
                 QObject):
    """Editor eines Dokuments: bündelt alle Bearbeitungsteile um die Dokumentansicht."""
    pageInfoChanged = Signal(int, int)       # aktuelle Seite, Seitenzahl
    formatChanged = Signal()                 # Format an der Schreibmarke hat sich geändert
    zoomChanged = Signal(float)
    freiAuswahlGeaendert = Signal()
    pageApplied = Signal()
    leseschutzGeaendert = Signal(bool)
    auswahlGeaendert = Signal()              # die Auswahl hat sich geändert
    markeBewegt = Signal()                   # die Schreibmarke steht an einer anderen Stelle
    textGeaendert = Signal()                 # der Inhalt des Dokuments hat sich geändert
    textErsetzt = Signal(int, int, int)      # Stelle, entfernte und hinzugekommene Zeichen: nach einer Änderung gilt der ganze Text als ersetzt
    aenderungsstandGeaendert = Signal(bool)  # „geändert seit dem Speichern“ ist ein- oder ausgegangen
    zusatzGeaendert = Signal()               # Kommentare, Noten oder Änderungen haben sich geändert
    noteAngeklickt = Signal(str, int)        # Art und Id der Note, deren Zeichen angeklickt wurde
    unterschriftszeileGewaehlt = Signal(int) # Doppelklick auf eine Unterschriftszeile (Id): das Hauptfenster lässt unterschreiben

    autor = None                             # Rückruf des Hauptfensters: (Name, Initialen) des Benutzers
    mini_per_griff = False                   # vom Verschiebegriff der Tabelle gesetzt: die Minileiste erscheint dann am Griff

    def __init__(self, kennung: int, parent=None):
        """Baut KernEditor auf."""
        super().__init__(parent)
        self.kennung = kennung
        self.meta = _bearbeiten.dokument_metadaten(kennung)
        self.ansicht = DokumentAnsicht(self.kennung, True)
        self._textlaenge = len(_bearbeiten.dok_dokumenttext(kennung))
        self.revision = 0                    # zählt jede Änderung des Dokuments (auch Rückgängig und Wiederholen); gleiche Zahl heißt gleicher Inhalt
        self.ansicht.zoomChanged.connect(self.zoomChanged)
        self.ansicht.geaendert.connect(self._geaendert)
        self.ansicht.cursorBewegt.connect(self._bewegt)
        self.ansicht.layoutOptionGeaendert.connect(lambda name, wert: _dokumente.layout_option_setzen(self.kennung, name, wert))
        self.ansicht.vor_aenderung = self.vor_aenderung
        self.objekte_verbinden()
        self.tabellen_verbinden()
        self.ansicht.formular_hook = self._formular_klick
        self.ansicht.gliederung_hook = lambda d: self.gliederung and self.gliederung_ebene(d)
        self._absatz_symbol = AbsatzSymbol(self)
        self._feld_rahmen = FeldRahmen(self)
        self.ansicht.freiAuswahlGeaendert.connect(self.freiAuswahlGeaendert)
        self.ansicht.noteAngeklickt.connect(self.noteAngeklickt)
        self.ansicht.linkAngeklickt.connect(self.verknuepfung_folgen)
        self.ansicht.kontextGewuenscht.connect(self.kontextmenue_zeigen)
        self.ansicht.auswahlBeendet.connect(self.mini_zeigen)
        self.fenster = None                  # das Hauptfenster; setzt der Dokument-Tab beim Anschließen
        self._kopffuss = None                # Bearbeiter für Kopf- und Fußzeile auf der Seite (``kopffuss()``)
        self.mini_hook = None
        self.kontext_hook = None
        abmelden = _dokumente.bei_aenderung(self._im_framework_geaendert)    # Rückweg: das Framework meldet, die Ansicht zeichnet neu
        abmelden_auswahl = _dokumente.bei_auswahl(self._im_framework_bewegt)
        abmelden_anzeige = _dokumente.bei_anzeige(self._im_framework_anzeige)
        self.destroyed.connect(lambda *_: (abmelden(), abmelden_auswahl(), abmelden_anzeige()))

    def _im_framework_bewegt(self, kennung: int) -> None:
        """Auf bewegte Schreibmarke reagieren."""
        if kennung == self.kennung:
            self.ansicht.nach_bewegung()

    def _im_framework_geaendert(self, kennung: int) -> None:
        """Auf Dokumentänderungen reagieren."""
        if kennung == self.kennung:
            self.ansicht.nach_aenderung()
            self.zusatzGeaendert.emit()                  # Kommentare, Noten, Änderungen: die Seitenleisten lesen neu
            self.pageApplied.emit()                      # Seiteneinrichtung (Umschlag, Etiketten …): das Lineal folgt

    # ---- Signale der Ansicht ----------------------------------------------------------------------------------------------------
    def _geaendert(self) -> None:
        """Änderung zählen und melden."""
        self.revision += 1
        self._aenderungsstand_melden()
        neu = len(_bearbeiten.dok_dokumenttext(self.kennung))
        self.textErsetzt.emit(0, self._textlaenge, neu)
        self._textlaenge = neu
        self.textGeaendert.emit()
        self.formatChanged.emit()
        self._seite_melden()

    def _bewegt(self) -> None:
        """Bewegung der Schreibmarke melden."""
        self.markeBewegt.emit()
        self.auswahlGeaendert.emit()
        self.formatChanged.emit()
        self._seite_melden()

    # ---- Allgemeines ------------------------------------------------------------------------------------------------------------------
    def fokus_setzen(self) -> None:
        """Fokus auf die Ansicht setzen (auch beim Schreiben in einem Objekt: die Ansicht nimmt die Tasten)."""
        self.ansicht.setFocus()

    def schreibt_im_objekt(self) -> bool:
        """Wahr, solange im Text eines Objekts geschrieben wird (WordArt, Textfeld, Form)."""
        return TE.laufend(self)

    def nur_lesen_setzen(self, an: bool) -> None:
        """Nur-Lesen schalten."""
        alt = self.ansicht.isReadOnly()
        self.ansicht.setReadOnly(an)
        _dokumente.nur_lesen_setzen(self.kennung, bool(an))
        if alt != bool(an):
            self.leseschutzGeaendert.emit(bool(an))

    def nur_lesen(self) -> bool:
        """Wahr bei Nur-Lesen."""
        return self.ansicht.isReadOnly()

    def ablegen_erlauben(self, an: bool) -> None:
        """Ziehen und Ablegen erlauben."""
        self.ansicht.setAcceptDrops(bool(an))

    def marke_zeigen(self) -> None:
        """Rollt die Ansicht so, dass die Schreibmarke zu sehen ist."""
        self.ansicht._sichtbar_machen()

    def opt(self, schluessel: str, standard=None):
        """Eine Einstellung des Hauptfensters (``ui/…``, ``bearbeiten/…``); ohne Hauptfenster oder Eintrag der Standardwert."""
        einst = getattr(self.fenster, "settings", None)
        return einst.get(schluessel, standard) if einst is not None else standard

    # ---- Bearbeiten ---------------------------------------------------------------------------------------------------------------------------------
    def klartext_einfuegen(self, text: str) -> None:
        """Fügt reinen Text an der Schreibmarke ein, so als wäre er getippt (eine Auswahl wird ersetzt)."""
        self.ansicht.einfuegen(text)

    def rueckgaengig(self) -> None:
        """Rückgängig."""
        self.ansicht.rueckgaengig()

    def wiederholen(self) -> None:
        """Wiederholen."""
        self.ansicht.wiederholen()

    def ausschneiden(self) -> None:
        """Ausschneiden (beim Schreiben in einem Objekt: aus dessen Text)."""
        self.ansicht.ausschneiden()

    def kopieren(self) -> None:
        """Kopieren (beim Schreiben in einem Objekt: aus dessen Text)."""
        self.ansicht.kopieren()

    def einsetzen(self) -> None:
        """Einfügen (beim Schreiben in einem Objekt: als Text in dessen Text)."""
        self.ansicht.einsetzen()

    def alles_waehlen(self) -> None:
        """Alles auswählen."""
        self.ansicht.alles_auswaehlen()

    # ---- Vorlagen ---------------------------------------------------------------------------------------------------------------------------------
    def geruest_aufbauen(self, zeilen: list, benutzer: dict, heute: str) -> None:
        """Schreibt das Gerüst einer Dokumentvorlage in das (leere) Dokument: Absätze, Auszeichnungen und die Lücken « … » zum Ausfüllen."""
        self.ansicht._befehl(lambda: _bearbeiten.geruest_schreiben(self.kennung, zeilen, benutzer, heute))
        self.geaendert_setzen(True)
