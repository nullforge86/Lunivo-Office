"""Reiter „Einfügen“ in der Anordnung der WPS-Vorlage: Jeder Abschnitt zwischen zwei Trennstrichen der Vorlage ist eine Gruppe
(im schmalen Band ein Sammel-Symbol): Seiten | Tabelle bis WPSArt | Symbol, Gleichung | Kommentare | Umschläge |
Hyperlink, Lesezeichen | Schnellbausteine (mit den Textbausteinen), Unterschrift, Initial. „Datei Objekt“ ist das Pfeilmenü am Knopf „Dokument“.
Die Klappmenüs baut ``vcl/oberflaeche/fenster/befehle/hauptreiter/einfuegen.py`` (``menue_…Klappe``). Keine Gruppe „Weitere“: was die Vorlage nicht im Band hat, steht in
den Klappen (Bildschirmfoto und Piktogramm unter Bild, Text aus Datei unter Objekt, eigene Form unter
Formen); die Tabellen-Eigenschaften im Kontext-Reiter Tabelle. Wie in Word steht unter Seiten der Seitenumbruch (der Pfeil öffnet die
übrigen Umbrüche); Wasserzeichen steht nur im Seitenlayout."""
from __future__ import annotations

from writer.werkzeugleisten.reiter.baustein import alle, k as _k


def _kommentare() -> list[dict]:
    """Kommentare: einfügen, von Hand anmerken (Freihand), löschen und von einem zum nächsten gehen."""
    return [
        _k("kommentarneu", "Kommentar einfügen", "kommentar", True),
        _k("freihand", "Freihand", gross=True),
        _k("kommentarloeschen", "Löschen", "kommentarWeg", True, klappe="kommentarLoeschenKlappe"),
        _k("zurueck", "Vorherige", "kommentarZurueck", text=True),
        _k("vor", "Weiter", "kommentarWeiter", text=True)]


def einfuegen_reiter_bauen(register: dict) -> dict:
    """Reiter Einfügen aus dem Register aufbauen."""
    tab = next(t for t in register["register"] if t["name"] == "Einfügen")
    kn = alle(tab)
    benutzt: set = set()

    def nimm(_name, **kw):
        """Knopf übernehmen, als benutzt merken und Angaben ändern."""
        benutzt.add(_name)
        return {s: w for s, w in dict(kn[_name], **kw).items() if w is not None}

    gruppen = [
        {"name": "Seiten", "reihenfolge": True, "knoepfe": [
            nimm("Leere Seite", gross=True, tun="leereSeite", klappe="leereSeiteKlappe", menue=None),
            nimm("Deckblatt", name="Deckblätter", gross=False, text=True, klappe="deckblattKlappe", tun=None),
            nimm("Seitenumbruch", text=True, klappe="umbruecheKlappe"),
            nimm("Seitenzahl", gross=False, text=True, tun=None),
            nimm("Kopf- und Fußzeile", gross=False, text=True)]},
        {"name": "Objekte", "kachel": "Tabellen & Bilder", "reihenfolge": True, "knoepfe": [
            nimm("Tabelle einfügen", name="Tabelle", gross=True), nimm("Bild", gross=True, klappe="bildKlappe"),
            _k("objekte", "Dokument", "dateiObjekt", gross=True, klappe="dateiObjektKlappe"),
            nimm("Formen", gross=True, tun=None, klappe="formenKlappe"),
            nimm("Textfeld", gross=True, klappe="textfeldKlappe"), nimm("WordArt", gross=True, tun=None, klappe="wordartKlappe"),
            nimm("Diagramm", text=True), nimm("SmartArt", text=True)]},
        {"name": "Symbole", "kachel": "Symbole & Formeln", "reihenfolge": True, "knoepfe": [
            nimm("Sonderzeichen", name="Symbol", gross=True, tun=None, klappe="symbolKlappe"),
            nimm("Formel", name="Gleichung", gross=True, klappe="gleichungKlappe")]},
        {"name": "Kommentare", "reihenfolge": True, "knoepfe": _kommentare()},
        {"name": "Umschläge", "reihenfolge": True, "knoepfe": [
            _k("briefumschlag", "Umschläge", "umschlaege", True)]},
        {"name": "Links", "kachel": "Verknüpfungen", "reihenfolge": True, "knoepfe": [
            nimm("Hyperlink", gross=True), nimm("Lesezeichen / Textmarke", name="Lesezeichen", gross=True)]},
        {"name": "Text", "kachel": "Textobjekte", "reihenfolge": True, "knoepfe": [
            _k("baustein", "Schnellbausteine", gross=True, klappe="schnellbausteineKlappe"),
            _k("signature", "Unterschrift", "unterschrift", True, klappe="unterschriftKlappe"),
            nimm("Initiale", name="Initial", text=True)]},
    ]
    benutzt.update(("Datum und Uhrzeit", "Text aus Datei"))
    return dict(tab, gruppen=gruppen)
