"""Kontext-Reiter „Kopf- und Fußzeile“, aufgeräumt wie „Einfügen“: je Abschnitt ein Gruppen-Icon. Kopf-/Fußzeile (Kopfzeile, Fußzeile, Seitenzahl,
Kopfzeilenlinie); Felder (Datum, Bild, Felder); Navigation (Wechseln, Blättern, Verknüpfen); Optionen (Tabstopp und die vier Haken); Höhen (die beiden
Höhenfelder). „Schließen“ bleibt immer sichtbar. ``kurz`` ist die Beschriftung der Vorlage."""
from __future__ import annotations

from writer.werkzeugleisten.reiter import k as _k

KOPFFUSS = {"name": "Kopf- und Fußzeile", "kontext": "kopffuss", "uebersicht": True, "gruppen": [
    {"name": "Einfügen", "kachel": "Kopf-/Fußzeile", "symbol": "kopfz", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("kopfz", "Kopfzeile", None, True, klappe="kopfzeileKlappe"),
        _k("fussz", "Fußzeile", None, True, klappe="fusszeileKlappe"),
        _k("seitenzahl", "Seitenzahl", None, True, klappe="seitenzahlKlappe"),
        _k("linie", "Kopfzeilen", None, True, klappe="kopfLinieKlappe")]},
    {"name": "Felder", "kachel": "Datum, Bild & Felder", "symbol": "feld", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("datumuhrzeit", "Datum und Uhrzeit", "datumUhrzeit", True, kurz="Datum und Uhrzeit"),
        _k("bild", "Bild", None, True, klappe="kfBildKlappe"),
        _k("feld", "Felder", "felder", True)]},
    {"name": "Navigation", "symbol": "wechseln", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("wechseln", "Zwischen Kopf- und Fußzeile wechseln", "kfWechseln", True, kurz="Zwischen Kopf- und Fußzeile wechseln"),
        _k("voriges", "Vorige Kopfzeile", "kfVorige", text=True, kurz="Vorige Kopfzeile"),
        _k("naechstes", "Nächste Kopfzeile", "kfNaechste", text=True, kurz="Nächste Kopfzeile"),
        _k("verknuepft", "Mit vorheriger verknüpfen", "kfVerknuepfen", True, kurz="Mit vorheriger verknüpfen")]},
    {"name": "Optionen", "symbol": "optionen", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("optionen", "Optionen für Kopf- und Fußzeile", "kfOptionen", text=True, kurz="Optionen für Kopf- und Fußzeile"),
        _k("tabstopp", "Ausrichtungstabstopp einfügen", "kfTabstopp", text=True, kurz="Ausrichtungstabstopp einfügen"),
        {"feld": "kfHaken", "name": "Erste Seite, gerade Seiten und Verknüpfungen"}]},
    {"name": "Höhen", "symbol": "kopfhoehe", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        {"feld": "kopfHoehe", "name": "Kopfzeilenhöhe"},
        {"feld": "fussHoehe", "name": "Fußzeilenhöhe"}]},
    {"name": "Schließen", "immer": True, "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("schliessen", "Schließen", "kopfFussSchliessen", True)]}]}
