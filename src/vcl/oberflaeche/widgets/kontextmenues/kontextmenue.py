"""Das Rechtsklick-Menü des Textes, deutsch und in der Reihenfolge der Vorlage: Zwischenablage, Format übertragen, Schriftart, Absatz,
Aufzählung, Hyperlink, Kommentar. Darunter stehen die Punkte, die nur dort etwas bewirken (Bild, markierter Text, KI).

Die Befehle sind dieselben wie im Band (``fenster.befehle``); das Menü hat keine eigene Logik, es ruft sie nur.
"""
from __future__ import annotations

from PySide6.QtGui import QKeySequence
import vcl.oberflaeche.widgets.menues.objektmenues as OM
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe

import vcl.oberflaeche.widgets.bausteine.symbole as symbole
from vcl.oberflaeche.widgets.bausteine.abstaende import ICON_NORMAL
from vcl.oberflaeche.widgets.kontextmenues.mini_leiste import _symbole as lade
from vcl.oberflaeche.widgets.tabellenwerkzeuge import EINFUEGEN, LOESCHEN
from vcl.oberflaeche.widgets.objektwerkzeuge.diagramme import teil_name
from vcl.oberflaeche.widgets.objektwerkzeuge.freiobjekte import knoten_gewaehlt


def _symbole() -> dict[str, str]:
    """Symbolzuordnung der Menüpunkte laden."""
    return lade()


def menue_bauen(editor, fenster) -> MenueListe:
    """Das Menü für den Editor ``editor`` des Fensters ``fenster``; der Aufrufer zeigt es und löscht es danach."""
    b = fenster.befehle
    sym = _symbole()
    m = MenueListe(editor.ansicht)
    lesen = editor.nur_lesen()
    auswahl = editor.hat_auswahl()

    def punkt(text: str, tun=None, taste: str = "", icon: str = "", an: bool = True, aktion=None):
        """Menüpunkt mit Symbol und Kürzel anlegen."""
        name = icon or (sym.get(tun, "") if isinstance(tun, str) else "")      # icon="-": bewusst ohne Symbol
        return m.eintrag(text, aktion if aktion is not None else (lambda t=tun: b.tun(t)),
                         symbol=symbole.symbolbild(name, ICON_NORMAL) if name and symbole.hat(name) else None,
                         kuerzel=QKeySequence(taste) if taste else "", echt=True, aktiv=an)

    if editor.tabelle_an_marke() is not None:
        _tabellenmenue(m, punkt, b, editor, lesen, auswahl)
        return m

    punkt("Kopieren", "kopieren", "Ctrl+C", "kopie", auswahl)
    punkt("Ausschneiden", "ausschneiden", "Ctrl+X", "schere", auswahl and not lesen)
    punkt("Einfügen", "einfuegen", "Ctrl+V", "kleben", editor.kann_einsetzen() and not lesen)
    punkt("Einfügen ohne Formatierung", "einfuegenOhne", "", "", editor.kann_einsetzen() and not lesen)
    punkt("Inhalte einfügen …", "inhalteEinfuegen", "Ctrl+Alt+V", "", editor.kann_einsetzen() and not lesen)
    m.trenner()
    punkt("Format übertragen", "formatUebertragen", "", "pinsel", not lesen)
    m.trenner()
    punkt("Schriftart …", "schriftartMehr", "Ctrl+D", "", not lesen)
    punkt("Absatz …", None, "", "absatzlayout", not lesen, aktion=fenster.paragraph_dialog)
    punkt("Aufzählungszeichen und Nummerierung …", None, "", "", not lesen, aktion=lambda: b.listeDialog())
    m.trenner()
    punkt("Hyperlink …", "hyperlink", "Ctrl+K", "kette", not lesen)
    punkt("Neuer Kommentar", "kommentar", "", "notiz", not lesen)
    m.trenner()
    punkt("Alles auswählen", None, "Ctrl+A", "", True, aktion=editor.alles_waehlen)
    return m


def _symbol(name: str):
    """Symbolbild zum Namen."""
    return symbole.symbolbild(name, ICON_NORMAL) if name and symbole.hat(name) else None


def _tabellenmenue(m: MenueListe, punkt, b, editor, lesen: bool, auswahl: bool) -> None:
    """Das Menü in einer Tabelle (Reihenfolge der Vorlage): Zwischenablage · Zeilen/Spalten/Zellen · Rahmen, Anpassen, Ausrichtung, Eigenschaften.
    Ohne Symbol (wie in der Vorlage): Tabelle teilen, Rahmen und Schattierung, Automatisch anpassen, Tabelleneigenschaften."""
    m.kompakt()
    frei = editor.kann_einsetzen() and not lesen
    punkt("Kopieren", "kopieren", "Ctrl+C", "kopie", auswahl)
    punkt("Ausschneiden", "ausschneiden", "Ctrl+X", "schere", auswahl and not lesen)
    punkt("Einfügen", "einfuegen", "Ctrl+V", "kleben", frei)
    punkt("Inhalte einfügen …", "inhalteEinfuegen", "Ctrl+Alt+V", "inhalteEinfuegen", frei)
    m.trenner()
    for titel, symbol, gruppe in (("Einfügen", "tabelleEinfuegen", EINFUEGEN), ("Löschen", "tabelleLoeschen", LOESCHEN)):
        sub = m.untermenue(titel, _symbol(symbol), not lesen)
        for a in gruppe:
            sub.eintrag(a.name, lambda t=a.befehl: b.tun(t), symbol=_symbol(a.symbol))
    punkt("Tabelle teilen", "tabelleTabelleTeilen", "", "-", not lesen)
    punkt("Zellen zusammenführen", "tabelleVerbinden", "", "tabelleVerbinden", not lesen)
    punkt("Zellen teilen …", "tabelleTeilen", "", "tabelleTeilen", not lesen)
    m.trenner()
    punkt("Rahmen und Schattierung …", "tabelleRahmenSchattierung", "", "-", not lesen)
    quelle = b.menue_tabelleAutoAnpassen()                    # dieselben Einträge wie im Band
    auto = m.untermenue("Automatisch anpassen", aktiv=not lesen)
    for a in quelle.actions():
        auto.vorhanden(a)
    m._auto_quelle = quelle                                   # hält die Aktionen am Leben
    zelle = m.untermenue("Zellausrichtung", _symbol("tabelleZellAusrichtung"), not lesen)
    for eintrag in (("Oben", "zelleOben", "zelleOben"), ("Mittig", "zelleMitte", "zelleMitte"), ("Unten", "zelleUnten", "zelleUnten"), None,
                      ("Links", "zelleLinks", "links"), ("Zentriert", "zelleZentriert", "mitte"), ("Rechts", "zelleRechts", "rechts")):
        if eintrag is None:
            zelle.trenner()
        else:
            zelle.eintrag(eintrag[0], lambda t=eintrag[1]: b.tun(t), symbol=_symbol(eintrag[2]))
    punkt("Textausrichtung …", "tabelleTextrichtung", "", "tabelleTextrichtung", not lesen)
    punkt("Beschriftung …", "tabelleBeschriftung", "", "tabelleBeschriftung", not lesen)
    punkt("Tabelleneigenschaften …", "tabelleEigenschaften", "", "-", not lesen)


def objektmenue_bauen(editor, fenster) -> MenueListe:
    """Das Rechtsklick-Menü eines gewählten Objekts (Bild, Form, Textfeld, Diagramm, SmartArt …): Zwischenablage, Layout, Anordnen, Größe, Alternativtext,
    Formatieren. Die Befehle sind die des Bandes (``fenster.befehle``)."""
    b = fenster.befehle
    sym = _symbole()
    m = MenueListe(editor.ansicht)
    lesen = editor.nur_lesen()
    art = editor.objekt_art_von("frei", editor.ansicht.gewaehltes_objekt) if editor.ansicht.gewaehltes_objekt is not None else None
    art = art or (editor.inline_gewaehlt().art if editor.inline_gewaehlt() is not None else "bild")

    def punkt(text: str, tun=None, taste: str = "", icon: str = "", an: bool = True, aktion=None):
        """Menüpunkt mit Symbol und Kürzel anlegen."""
        name = icon or (sym.get(tun, "") if isinstance(tun, str) else "")
        return m.eintrag(text, aktion if aktion is not None else (lambda t=tun: b.tun(t)), symbol=symbole.symbolbild(name, ICON_NORMAL) if name and symbole.hat(name) else None,
                         kuerzel=QKeySequence(taste) if taste else "", echt=True, aktiv=an)

    punkt("Ausschneiden", "ausschneiden", "Ctrl+X", "schere", not lesen and editor.inline_gewaehlt() is not None)
    punkt("Kopieren", "kopieren", "Ctrl+C", "kopie", editor.inline_gewaehlt() is not None)
    punkt("Einfügen", "einfuegen", "Ctrl+V", "kleben", editor.kann_einsetzen() and not lesen)
    m.trenner()
    formatieren = "Objekt formatieren …"
    if art == "smartart":                                       # Arbeitsmodus des Objekts: die Befehle seines Kontextreiters zuerst
        formatieren = _smartartmenue(m, punkt, b, editor, lesen)
    elif art == "diagramm":
        formatieren = _diagrammmenue(m, punkt, editor, lesen)
    punkt("Layoutoptionen …", None, "", "-", not lesen, aktion=editor.bild_layout_dialog)
    ebene = m.untermenue("Anordnen", None, not lesen)
    ebene.eintrag("In den Vordergrund", lambda: editor.objekt_ebene("vorn"))
    ebene.eintrag("In den Hintergrund", lambda: editor.objekt_ebene("hinten"))
    ebene.eintrag("Eine Ebene nach vorne", lambda: editor.objekt_ebene("vor"))
    ebene.eintrag("Eine Ebene nach hinten", lambda: editor.objekt_ebene("zurueck"))
    drehen = m.untermenue("Drehen", None, not lesen and editor.ansicht.gewaehltes_objekt is not None)
    drehen.eintrag("90° nach rechts", lambda: editor.objekt_drehen(90.0))
    drehen.eintrag("90° nach links", lambda: editor.objekt_drehen(-90.0))
    drehen.eintrag("Horizontal spiegeln", lambda: editor.objekt_spiegeln(True))
    drehen.eintrag("Vertikal spiegeln", lambda: editor.objekt_spiegeln(False))
    m.trenner()
    if art in ("bild", "piktogramm"):
        punkt("Zuschneiden", "bildZuschneiden", "", "", not lesen)
        punkt("Bild ändern …", "bildAendern", "", "", not lesen)
    punkt("Größe und Position …", None, "", "-", not lesen, aktion=editor.bild_layout_dialog)
    punkt("Alternativtext …", "bildAltText", "", "", not lesen)
    punkt(formatieren, None, "", "-", True, aktion=editor._frei_formatierung)
    m.trenner()
    punkt("Löschen", None, "Del", "", not lesen, aktion=editor.objekt_loeschen)
    return m


def _smartartmenue(m: MenueListe, punkt, b, editor, lesen: bool) -> str:
    """Arbeitsmodus SmartArt: Text und Bildfeld des gewählten Knotens, Formen, Ebenen, Aufzählung und Layout — die Befehle und Klappen des Bandes
    (``smartarttools.py``, ``smartart_menues.py``). → Text der Zeile „Formatieren“."""
    knoten = knoten_gewaehlt(editor) is not None
    punkt("Text bearbeiten", None, "", "-", knoten and not lesen, aktion=editor.frei_knoten_edit_starten)
    if editor.frei_bildfeld_gewaehlt():
        punkt("Bild einfügen …", None, "", "-", not lesen, aktion=editor.frei_knoten_bild_waehlen)
        punkt("Bild entfernen", None, "", "-", not lesen and editor.frei_knoten_hat_bild(), aktion=editor.frei_knoten_bild_entfernen)
    m.trenner()
    m.untermenue_einhaengen(OM.smartart_form_menue(b), "Form einfügen").setEnabled(not lesen)
    m.untermenue_einhaengen(OM.smartart_level_menue(b), "Ebene und Reihenfolge").setEnabled(not lesen)
    punkt("Aufzählungszeichen einfügen", "smartartAufzaehlung", "", "", not lesen and bool(b.kann_smartartAufzaehlung()))
    m.untermenue_einhaengen(OM.smartart_layout_menue(b), "Layout ändern").setEnabled(not lesen)
    m.untermenue_einhaengen(OM.smartart_hierarchie_menue(b, True), "Hierarchie und Richtung").setEnabled(not lesen)
    m.trenner()
    return "Form formatieren …" if knoten else "SmartArt formatieren …"


def _diagrammmenue(m: MenueListe, punkt, editor, lesen: bool) -> str:
    """Arbeitsmodus Diagramm: Zurücksetzen, Diagrammtyp und Daten — die Befehle des Bandes (``diagrammtools.py``). → Text der Zeile „Formatieren“
    mit dem Namen des gewählten Teils."""
    punkt("Formatvorlage zurücksetzen", "diagrammZuruecksetzen", "", "", not lesen)
    m.trenner()
    punkt("Diagrammtyp ändern …", "diagrammTypAendern", "", "", not lesen)
    punkt("Daten bearbeiten …", "diagrammDatenBearbeiten", "", "", not lesen)
    m.trenner()
    return (teil_name(editor) or "Diagrammbereich") + " formatieren …"
