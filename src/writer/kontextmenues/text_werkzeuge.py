"""Kontext-Reiter „Texttools“ nach der Vorlage (erscheint bei markiertem WordArt oder Textfeld, zusammen mit „Zeichentools“).

Gruppiert wie die übrigen Reiter (Zeichentools): zuerst je Gruppe ein Gruppen-Icon, nach dem Klick ihre Befehle. Textfeld (Textfeld ▾, Format
übertragen) · Schriftart (Schriftart/Größe, Schriftgröße ▾, Formatierung löschen, F K U ▾, Durchgestrichen ▾, Hoch/Tief ▾, Hervorhebung ▾,
Schriftfarbe ▾) · Absatz (Aufzählung ▾, Nummerierung ▾, Einzug ▾, Textrichtung ▾, Sortieren, Ausrichtung ▾, Zeilenabstand ▾) · Text (Textfüllung ▾,
Textkontur ▾, Texteffekte ▾) · Form (Füllung ▾, Kontur ▾, Formeffekte ▾) · Verknüpfung (Verknüpfung erstellen ▾, Einstellungen ▾,
Voriges/Nächstes Textobjekt). Die Schnellwahl der WordArt-Stile und der Formstile (je drei Kacheln) bleibt immer sichtbar. Jeder Knopf ist ein ``tt…``-Befehl
(vcl/oberflaeche/widgets/ribbon/texttools/) oder ein Menü des Bandes. Unterstrichen, Hervorhebung, Schriftfarbe, Aufzählung, Nummerierung und
Textrichtung öffnen dieselben Klappen wie Start bzw. Seitenlayout; diese wirken bei gewähltem Textobjekt auf dessen Text."""
from __future__ import annotations

from writer.werkzeugleisten.reiter import k as _k

TEXTTOOLS = {"name": "Texttools", "kontext": "text", "uebersicht": True, "gruppen": [
    {"name": "Textfeld", "symbol": "textrahmen", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("textrahmen", "Textfeld", None, text=True, klappe="textfeldKlappe"),
        _k("pinsel", "Format übertragen", "ttFormatUebertragen", text=True)]},
    {"name": "Schriftart", "symbol": "schriftfarbe", "felder": "tt_zeile", "ohne_titel": True, "knoepfe": [
        # zusammengehörige Befehle hinter je einem Knopf mit Menü: so bleibt neben der Gruppe Platz für die Galerien
        _k("groesserA", "Schriftgröße", None, menue=[{"name": "Schrift vergrößern", "tun": "ttGroesser", "symbol": "groesserA"},
                                                     {"name": "Schrift verkleinern", "tun": "ttKleiner", "symbol": "kleinerA"}]),
        _k("radierer", "Formatierung löschen", "ttSchlicht"),
        {"zeilenumbruch": True},
        _k("F", "Fett", "ttFett"), _k("K", "Kursiv", "ttKursiv"),
        _k("U", "Unterstrichen", "ttUnter", klappe="unterstrichKlappe"),
        _k("durchgestrichen", "Durchgestrichen", "ttDurch", klappe="ttDurch"),
        _k("X²", "Hoch- und Tiefgestellt", None, kurz="Hoch/Tief", menue=[{"name": "Hochgestellt", "tun": "ttHoch", "haken": True, "symbol": "superscript"},
                                                                         {"name": "Tiefgestellt", "tun": "ttTief", "haken": True, "symbol": "subscript"}]),
        _k("marker", "Hervorhebung", "ttHervorJetzt", klappe="hervorhebenKlappe"),
        _k("schriftfarbe", "Schriftfarbe", "ttSchriftfarbeJetzt", klappe="schriftfarbeKlappe")]},
    {"name": "Absatz", "symbol": "absatzlayout", "ohne_titel": True, "knoepfe": [
        _k("punkte", "Aufzählung", "ttPunkte", klappe="aufzaehlungKlappe"),
        _k("zahlen", "Nummerierung", "ttZahlen", klappe="nummerierungKlappe"),
        _k("ebeneHoch", "Einzug", None, menue=[{"name": "Einzug vergrößern", "tun": "ttEinzugMehr", "symbol": "ebeneHoch"},
                                               {"name": "Einzug verringern", "tun": "ttEinzugWeniger", "symbol": "ebeneTief"}]),
        _k("textrichtung", "Textrichtung", None, klappe="ttTextrichtung"),
        _k("sortieren", "Sortieren", "ttSortieren"),
        {"zeilenumbruch": True},
        _k("links", "Ausrichtung", None, menue=[{"name": "Linksbündig", "tun": "ttLinks", "haken": True, "symbol": "links"},
                                                {"name": "Zentriert", "tun": "ttMitte", "haken": True, "symbol": "mitte"},
                                                {"name": "Rechtsbündig", "tun": "ttRechts", "haken": True, "symbol": "rechts"},
                                                {"name": "Blocksatz", "tun": "ttBlock", "haken": True, "symbol": "block"},
                                                {"name": "Verteilt", "tun": "ttVerteilt", "haken": True, "symbol": "verteilt"}]),
        _k("abstand", "Zeilenabstand", None, klappe="ttZeilenabstand")]},
    # Text und Form je mit ihren Effekten: was den Text gestaltet und was die Form gestaltet, steht hinter je einem Gruppen-Icon
    {"name": "Text", "symbol": "texteffekt", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("toenung", "Textfüllung", None, text=True, klappe="ttTextfuellung"),
        _k("linie", "Textkontur", None, text=True, klappe="ttTextkontur"),
        _k("texteffekt", "Texteffekte", None, text=True, klappe="ttTexteffekte")]},
    {"name": "Form", "symbol": "toenung", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("toenung", "Füllung", None, text=True, klappe="ttFormFuellung"),
        _k("linie", "Kontur", None, text=True, klappe="ttFormKontur"),
        _k("flaeche", "Formeffekte", None, text=True, klappe="ttFormEffekte")]},
    {"name": "Verknüpfung", "symbol": "kette", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("kette", "Verknüpfung erstellen", None, text=True, klappe="ttVerknuepfung"),
        _k("zahnrad", "Einstellungen", None, text=True, klappe="ttEinstellungen"),
        _k("voriges", "Voriges Textobjekt", "ttVoriges"),
        _k("naechstes", "Nächstes Textobjekt", "ttNaechstes")]},
    # die Schnellwahl der Stile bleibt in Übersicht und Gruppendetail stehen, wie die Formstile bei Zeichentools mit allen drei Kacheln
    # (Schwarz, Blau, Orange wie in der Vorlage, ``WA_STILKACHELN``/``FORMSTIL_KACHELN``); der Pfeil öffnet die ganze Auswahl
    {"name": "WordArt-Stile", "immer": True, "ohne_titel": True, "galerie": "ttWordartStile", "knoepfe": []},
    {"name": "Formstile", "immer": True, "ohne_titel": True, "galerie": "ttFormstile", "knoepfe": []},
]}
