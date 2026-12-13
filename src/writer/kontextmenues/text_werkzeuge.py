"""Kontext-Reiter „Texttools“ (erscheint bei markiertem WordArt, Textfeld oder Form, zusammen mit „Zeichentools“): nur was es bei Textobjekten gibt.

Jede Funktion hat einen Platz: Schrift, Zeichenformate, Absatz, Listen und Ausrichtung stehen in „Start“ und wirken bei gewähltem Textobjekt auf
dessen Text; Rahmen (Formstile, Füllung, Kontur, Formeffekte), „Format übertragen“ und Anordnen stehen in „Zeichentools“, Textrichtung in
„Seitenlayout“, das Einfügen neuer Textfelder unter „Einfügen“. Gruppiert wie die übrigen Reiter: zuerst je Gruppe ein Gruppen-Icon, nach dem
Klick ihre Befehle. Text (Textfüllung ▾, Textkontur ▾, Texteffekte ▾) · Verknüpfung (Verknüpfung erstellen ▾, Einstellungen ▾, Voriges/Nächstes
Textobjekt). Die Schnellwahl der WordArt-Stile (drei Kacheln) bleibt immer sichtbar."""
from __future__ import annotations

from writer.werkzeugleisten.reiter import k as _k

TEXTTOOLS = {"name": "Texttools", "kontext": "text", "uebersicht": True, "gruppen": [
    {"name": "Text", "symbol": "texteffekt", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("toenung", "Textfüllung", None, text=True, klappe="ttTextfuellung"),
        _k("linie", "Textkontur", None, text=True, klappe="ttTextkontur"),
        _k("texteffekt", "Texteffekte", None, text=True, klappe="ttTexteffekte")]},
    {"name": "Verknüpfung", "symbol": "kette", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("kette", "Verknüpfung erstellen", None, text=True, klappe="ttVerknuepfung"),
        _k("zahnrad", "Einstellungen", None, text=True, klappe="ttEinstellungen"),
        _k("voriges", "Voriges Textobjekt", "ttVoriges"),
        _k("naechstes", "Nächstes Textobjekt", "ttNaechstes")]},
    # die Schnellwahl der WordArt-Stile bleibt in Übersicht und Gruppendetail stehen (Schwarz, Blau, Orange wie in der Vorlage, ``WA_STILKACHELN``);
    # der Pfeil öffnet die ganze Auswahl („Stile voreinstellen“)
    {"name": "WordArt-Stile", "immer": True, "ohne_titel": True, "galerie": "ttWordartStile", "knoepfe": []},
]}
