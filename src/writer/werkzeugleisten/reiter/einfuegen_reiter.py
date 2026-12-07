"""Reiter „Einfügen“ in der Anordnung der WPS-Vorlage: Jeder Abschnitt zwischen zwei Trennstrichen der Vorlage ist eine Gruppe
(im schmalen Band ein Sammel-Symbol): Seiten | Tabelle bis WPSArt | Symbol, Gleichung | Kommentar, Umschläge | Hyperlink, Lesezeichen |
Schnellbausteine, Datei, Initial.
Die Klappmenüs baut ``vcl/oberflaeche/fenster/befehle/hauptreiter/einfuegen.py`` (``menue_…Klappe``). Keine Gruppe „Weitere“: was die Vorlage nicht im Band hat, steht in
den Klappen (Bildschirmfoto und Piktogramm unter Bild, Text aus Datei unter Objekt, eigene Form unter
Formen); die Tabellen-Eigenschaften im Kontext-Reiter Tabelle."""
from __future__ import annotations

from writer.werkzeugleisten.reiter.baustein import alle, k as _k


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
            nimm("Seitenumbruch", name="Umbrüche", text=True, klappe="umbruecheKlappe"),
            nimm("Seitenzahl", gross=False, text=True, tun=None),
            nimm("Kopf- und Fußzeile", gross=False, text=True),
            _k("wasserzeichen", "Wasserzeichen", text=True, klappe="wasserzeichenKlappe")]},
        {"name": "Objekte", "kachel": "Tabellen & Bilder", "reihenfolge": True, "knoepfe": [
            nimm("Tabelle einfügen", name="Tabelle", gross=True), nimm("Bild", gross=True, klappe="bildKlappe"),
            _k("objekte", "Dokument", "dateiObjekt", gross=True),
            nimm("Formen", gross=True, tun=None, klappe="formenKlappe"),
            nimm("Textfeld", gross=True, klappe="textfeldKlappe"), nimm("WordArt", gross=True, tun=None, klappe="wordartKlappe"),
            nimm("Diagramm", text=True, klappe="diagrammKlappe"), nimm("SmartArt", text=True)]},
        {"name": "Symbole", "kachel": "Symbole & Formeln", "reihenfolge": True, "knoepfe": [
            nimm("Sonderzeichen", name="Symbol", gross=True, tun=None, klappe="symbolKlappe"),
            nimm("Formel", name="Gleichung", gross=True, klappe="gleichungKlappe"),
            _k("zahl", "Zahl", "zahl", text=True)]},
        {"name": "Kommentar & Post", "reihenfolge": True, "knoepfe": [
            _k("kommentarneu", "Kommentar", "kommentar", True), _k("briefumschlag", "Umschläge", "umschlaege", True)]},
        {"name": "Links", "kachel": "Verknüpfungen", "reihenfolge": True, "knoepfe": [
            nimm("Hyperlink", gross=True), nimm("Lesezeichen / Textmarke", name="Lesezeichen", gross=True)]},
        {"name": "Text", "kachel": "Textobjekte", "reihenfolge": True, "knoepfe": [
            _k("baustein", "Schnellbausteine", gross=True, klappe="schnellbausteineKlappe"),
            _k("objekte", "Datei Objekt", None, text=True, klappe="dateiObjektKlappe"),
            nimm("Initiale", name="Initial", text=True)]},
    ]
    benutzt.update(("Datum und Uhrzeit", "Text aus Datei"))
    return dict(tab, gruppen=gruppen)
