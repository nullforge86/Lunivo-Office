"""Bedienung der Formularfelder beim Ausfüllen."""
from __future__ import annotations
import writer.funktionen.objekte as FW
from writer.funktionen import bearbeiten as ST
from .felder import datum_text
from writer.funktionen.objekte import formular_datumsformat, Feldbeschreibung, meta  # noqa: F401  (Namen der Oberfläche)


# ---- Änderungen am Dokument: Befehle des Frameworks anhand der Kennung des Dokuments ------------------------------------------------------
def formularfeld_einfuegen(ed, m: Feldbeschreibung, wert: str | None = None) -> None:
    """Feld an der Schreibmarke (oder anstelle der Markierung) einfügen."""
    ed.ansicht._befehl(lambda: FW.formularfeld_einfuegen(ed.kennung, m, wert))


def alle_zuruecksetzen(ed) -> int:
    """Alle Felder auf ihren Anfangswert (Platzhalter, leeres Kästchen) zurücksetzen. → Zahl der zurückgesetzten Felder."""
    zahl = [0]

    def f() -> bool:
        """Alle Formularfelder zurücksetzen."""
        zahl[0] = FW.alle_zuruecksetzen(ed.kennung)
        return True
    ed.ansicht._befehl(f)
    return zahl[0]


def schattierung_an(ed) -> bool:
    """Ob die Formularfelder des Dokuments schattiert sind."""
    return FW.schattierung_an(ed.kennung)


def schattierung_setzen(ed, an: bool) -> int:
    """Die Formularfelder schattieren oder die Schattierung entfernen. → Zahl der geänderten Felder."""
    zahl = [0]

    def f() -> bool:
        """Schattierung der Formularfelder setzen."""
        zahl[0] = FW.schattierung_setzen(ed.kennung, an)
        return True
    ed.ansicht._befehl(f)
    return zahl[0]


def feld_bei_marke(ed):
    """Das Feld an der Schreibmarke (Stellen und Beschreibung) oder ``None``."""
    return FW.feld_an(ed.kennung, ed.schreibmarke())


def feld_aendern(ed, treffer, m: Feldbeschreibung) -> None:
    """Die Eigenschaften des Feldes ``treffer`` ersetzen; sein Wert bleibt, ein leeres Feld zeigt den neuen Platzhalter."""
    if treffer.feld.leer:
        text = m.platzhalter or {"text": "Text eingeben", "auswahl": "Auswahl treffen", "datum": "Datum wählen"}.get(m.art, "")
    else:
        text = wert_von(ed, treffer.von, treffer.bis)
    _ersetzen(ed, treffer.von, treffer.bis, m, text, treffer.feld.leer)


def nur_formulardaten(kennung: int) -> int:
    """„Nur Formulardaten drucken“ in der KOPIE hinter ``anschluss`` (Änderungs-Port). → Zahl der Felder."""
    return FW.nur_formulardaten(kennung)


def wert_von(ed, v: int, e: int) -> str:
    """Wert des Formularfelds."""
    return FW.wert_von(ed.kennung, v, e)


def _ersetzen(ed, v: int, e: int, m: Feldbeschreibung, text: str, leer: bool = False) -> None:
    """Inhalt des Feldes ersetzen."""
    ed.ansicht._befehl(lambda: FW.ersetzen(ed.kennung, v, e, m, text, leer))


def _ist_leer(ed, pos: int) -> bool:
    """Wahr, wenn das Feld leer ist."""
    return FW.ist_leer(ed.kennung, pos)


def _klick_kasten(ed, v: int, e: int, m: Feldbeschreibung, fenster) -> None:
    """Kontrollkästchen beim Klick umschalten."""
    ed.ansicht._befehl(lambda: FW.kasten_umschalten(ed.kennung, v, e, m))


def _klick_knopf(ed, v: int, e: int, m: Feldbeschreibung, fenster) -> None:
    """Die Aktion der Schaltfläche: Felder zurücksetzen, Drucken oder als PDF exportieren."""
    fenster = fenster or ed.fenster
    a = m.aktion or "Keine"
    if a == FW.formular_aktion_zuruecksetzen():
        alle_zuruecksetzen(ed)
    elif a == FW.formular_aktion_drucken() and hasattr(fenster, "print_dialog"):
        fenster.print_dialog()
    elif a == FW.formular_aktion_pdf() and hasattr(fenster, "export_pdf_dialog"):
        fenster.export_pdf_dialog()


class _Eingabe:
    """Wer fragt den Benutzer nach Datum oder Text eines Formularfeldes? Die Oberfläche setzt ``eingabe_anbieter`` beim Start auf ihr
    ``EingabeFenster``; der Editor kennt die Oberfläche nicht. Ohne Anbieter fragt das Standardfenster von Qt."""

    @staticmethod
    def zeigeKalender(eltern, tag, global_pos, gewaehlt, sprache: str = "") -> None:
        """Ohne Oberfläche: das Datum als Text abfragen; ``tag`` (Jahr, Monat, Tag) ist vorgegeben, ein gültiges Datum ruft ``gewaehlt(jahr, monat, tag)``."""
        from PySide6.QtCore import QDate
        from PySide6.QtWidgets import QInputDialog
        vorgabe = QDate(*tag) if tag is not None else QDate.currentDate()
        text, ok = QInputDialog.getText(eltern, "Datum", "Datum:", text=vorgabe.toString(formular_datumsformat()))
        wahl = QDate.fromString(text, formular_datumsformat())
        if ok and wahl.isValid():
            gewaehlt(wahl.year(), wahl.month(), wahl.day())

    @staticmethod
    def getText(eltern, titel, frage, text="", kennwort=False):
        """Text beim Benutzer abfragen."""
        from PySide6.QtWidgets import QInputDialog
        return QInputDialog.getText(eltern, titel, frage, text=text)

    @staticmethod
    def zeigeAuswahl(eltern, optionen, global_pos, gewaehlt) -> None:
        """Liste der Möglichkeiten an ``global_pos``; ein Eintrag ruft ``gewaehlt(eintrag)``."""
        from PySide6.QtWidgets import QInputDialog
        if not optionen:
            return
        wahl, ok = QInputDialog.getItem(eltern, "Auswahl", "Auswahl:", list(optionen), 0, False)
        if ok:
            gewaehlt(wahl)


eingabe_anbieter = _Eingabe


def anbieter_setzen(anbieter) -> None:
    """Die Oberfläche meldet beim Start ihr Eingabefenster an; die Klicks auf die Felder fragen ab dann dort."""
    global eingabe_anbieter
    eingabe_anbieter = anbieter


def _klick_auswahl(ed, v: int, e: int, m: Feldbeschreibung, fenster) -> None:
    """Auswahlliste des Feldes anzeigen."""
    from PySide6.QtGui import QCursor
    eingabe_anbieter.zeigeAuswahl(ed.ansicht, m.optionen, QCursor.pos(), lambda o: _ersetzen(ed, v, e, m, o))


# Felder mit Klappe: steht die Schreibmarke darin, zeigt die Ansicht einen Rahmen um das Feld und rechts daneben ▼ zum Öffnen
KLAPPEN_ARTEN = ("datum",)


def feld_flaeche(ed, v: int, e: int):
    """Das Feld von ``v`` bis ``e`` als Rechteck (``QRect``) in den Koordinaten der Ansicht; ``None``, wenn es nicht gesetzt ist."""
    anfang, ende = (ed.ansicht.stelle_flaeche(ST.stelle_von(ed.kennung, s)) for s in (v, e))
    if anfang is None or ende is None:
        return None
    return anfang.united(ende).toRect()


def _unter_dem_feld(ed, v: int, e: int):
    """Wo die Klappe des Feldes aufgeht: unter ihm, links bündig (global); ist es nicht gesetzt, an der Maus."""
    from PySide6.QtGui import QCursor
    r = feld_flaeche(ed, v, e)
    return QCursor.pos() if r is None else ed.ansicht.mapToGlobal(r.bottomLeft())


def _anzeige(m: Feldbeschreibung, tag: tuple[int, int, int]) -> str:
    """Der Tag im eigenen Format des Feldes (aus „Datum und Uhrzeit“); leer: den Text bildet der Kern im Format der Formularfelder."""
    return datum_text(m.format, m.sprache, tag) if m.format else ""


def _datum_setzen(ed, v: int, e: int, m: Feldbeschreibung, jahr: int, monat: int, tag: int) -> None:
    """Den Tag in das Datumsfeld eintragen, im Format des Feldes."""
    ed.ansicht._befehl(lambda: FW.datum_setzen(ed.kennung, v, e, m, jahr, monat, tag, _anzeige(m, (jahr, monat, tag))))


def _klick_datum(ed, v: int, e: int, m: Feldbeschreibung, fenster) -> None:
    """Kalender-Klappe unter dem Feld öffnen, mit dem Tag des Feldes gewählt; ein Klick auf einen Tag trägt ihn ein."""
    eingabe_anbieter.zeigeKalender(ed.ansicht, FW.datum_von(ed.kennung, v, e), _unter_dem_feld(ed, v, e),
                                   lambda jahr, monat, tag: _datum_setzen(ed, v, e, m, jahr, monat, tag), sprache=m.sprache)


def datum_einfuegen(ed, tag: tuple[int, int, int], fmt: str, sprache: str) -> None:
    """„Datum und Uhrzeit“: den Tag als Datumsfeld im Format ``fmt`` und in der Sprache ``sprache`` einfügen. Ein Klick darauf oder ▼ öffnet wieder
    den Kalender; der neue Tag erscheint im selben Format."""
    m = Feldbeschreibung(art="datum", format=fmt, sprache=sprache)
    ed.ansicht._befehl(lambda: FW.datum_einfuegen(ed.kennung, m, *tag, _anzeige(m, tag)))


def datumsfeld_einfuegen(ed) -> None:
    """„Formulare ▸ Datumsfeld“ wie in der Vorlage: das Feld steht sofort mit „Datum wählen“ im Text, darunter geht gleich der Kalender auf.
    Ein Tag wird eingetragen; ein Klick daneben lässt den Hinweis stehen. Name und Hinweis ändert „Formularfeld-Optionen …“."""
    formularfeld_einfuegen(ed, meta("datum"))
    treffer = FW.feld_an(ed.kennung, ed.schreibmarke() - 1)
    if treffer is not None:
        _klick_datum(ed, treffer.von, treffer.bis, treffer.feld, None)


def klappe_oeffnen(ed) -> bool:
    """▼ am Feld der Schreibmarke: seine Klappe öffnen. → True, wenn dort ein Feld mit Klappe steht."""
    treffer = feld_bei_marke(ed)
    if treffer is None or treffer.feld.art not in KLAPPEN_ARTEN:
        return False
    _KLICK[treffer.feld.art](ed, treffer.von, treffer.bis, treffer.feld, None)
    return True


def _klick_text(ed, v: int, e: int, m: Feldbeschreibung, fenster) -> None:
    """Texteingabe des Feldes öffnen."""
    alt = "" if _ist_leer(ed, v) else wert_von(ed, v, e)
    t, ok = eingabe_anbieter.getText(fenster or ed.ansicht.window(), m.name or "Textfeld", m.name or "Wert:", text=alt)
    if not ok:
        return
    if t:
        _ersetzen(ed, v, e, m, t)
    else:                                                  # geleert: das Feld zeigt wieder seinen Platzhalter
        _ersetzen(ed, v, e, m, m.platzhalter or "Text eingeben", leer=True)


# Art des Feldes → was ein Klick darauf tut
_KLICK = {"kasten": _klick_kasten, "auswahl": _klick_auswahl, "datum": _klick_datum, "text": _klick_text, "knopf": _klick_knopf}


def klick(ed, pos: int, fenster=None) -> bool:
    """Klick in ein Feld: Kontrollkästchen wechselt, Auswahl zeigt die Liste, Datum den Kalender, Text fragt nach dem Wert, die Schaltfläche löst
    ihre Aktion aus. → True, wenn der Klick ein Feld getroffen hat."""
    treffer = FW.feld_an(ed.kennung, pos)
    if treffer is None:
        return False
    m = treffer.feld
    if m.art in KLAPPEN_ARTEN:                                 # die Schreibmarke kommt ins Feld: Rahmen und ▼ erscheinen
        ed.bereich_waehlen(pos, pos)
    tun = _KLICK.get(m.art)
    if tun is not None:
        tun(ed, treffer.von, treffer.bis, m, fenster)
    return True
