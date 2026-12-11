"""Einstellungen für Oberfläche und Funktionen: dünne Hülle um den JSON-Speicher mit festen Lese- und Schreibfunktionen.

Die Oberfläche liest und ändert Einstellungen nur hierüber (und über ``funktionen/<name>/einstellungen.py``). Der Kern liest keine Einstellungen;
das Framework übergibt ihm die Werte als Parameter."""
from __future__ import annotations

import os
from collections.abc import Mapping

from framework.schnittstellen.datentypen import Wert
from system.konfiguration import JsonSpeicher, gemeinsamer_speicher
from system.pfade import ORGANISATION, PROGRAMM  # noqa: F401  (Namen des Programms für Oberfläche und Übernahme)

MAX_ZULETZT = 12
MAX_SCHRIFTEN_ZULETZT = 5
ERSTSTART_MARKE = "_qsettings_uebernommen"


class Einstellungen:
    """Benutzereinstellungen als Schlüssel-Wert-Speicher, mit zuletzt geöffneten Dateien."""
    def __init__(self, speicher: JsonSpeicher | None = None):
        """Einstellungen über dem Speicher anlegen."""
        self.speicher = speicher or gemeinsamer_speicher()

    def datei(self) -> str:
        """Pfad der Einstellungsdatei (zur Anzeige in den Optionen)."""
        return self.speicher.datei

    # Werte
    def get(self, key: str, default: Wert = None) -> Wert:
        """Wert zum Schlüssel; ohne Eintrag der Vorgabewert."""
        return self.speicher.lesen(key, default)

    def set(self, key: str, value: Wert) -> None:
        """Wert setzen."""
        self.speicher.schreiben(key, value)

    def remove(self, key: str) -> None:
        """Eintrag entfernen."""
        self.speicher.entfernen(key)

    def get_bool(self, key: str, default: bool) -> bool:
        """Wahrheitswert zum Schlüssel; Texte wie „1“, „true“ oder „yes“ gelten als wahr."""
        v = self.speicher.lesen(key, default)
        return v if isinstance(v, bool) else str(v).lower() in ("1", "true", "yes")

    def get_int(self, key: str, default: int) -> int:
        """Ganzzahl zum Schlüssel; bei ungültigem Wert der Vorgabewert."""
        try:
            return int(self.speicher.lesen(key, default))
        except (TypeError, ValueError):
            return default

    # Zuletzt verwendete Dokumente
    def recent(self) -> tuple[str, ...]:
        """Zuletzt geöffnete Dateien, neueste zuerst."""
        v = self.speicher.lesen("recent", [])
        if isinstance(v, str):
            v = [v]
        return tuple(p for p in (v or []) if isinstance(p, str))

    def add_recent(self, path: str) -> None:
        """Datei an den Anfang der zuletzt geöffneten Dateien setzen."""
        path = os.path.abspath(path)
        items = [p for p in self.recent() if p != path]
        items.insert(0, path)
        self.set("recent", items[:MAX_ZULETZT])

    def remove_recent(self, path: str) -> None:
        """Datei aus den zuletzt geöffneten entfernen."""
        self.set("recent", [p for p in self.recent() if p != path])

    def favoriten(self) -> tuple[str, ...]:
        """Als Favorit gespeicherte Dateien, neueste zuerst."""
        return tuple(p for p in (self.speicher.lesen("favoriten", []) or []) if isinstance(p, str))

    def favorit_setzen(self, path: str, an: bool) -> None:
        """Datei als Favorit merken oder wieder herausnehmen."""
        path = os.path.abspath(path)
        items = [p for p in self.favoriten() if p != path]
        if an:
            items.insert(0, path)
        self.set("favoriten", items)

    def clear_recent(self) -> None:
        """Liste der zuletzt geöffneten Dateien leeren."""
        self.set("recent", [])

    # Zuletzt verwendete Schriften (Abschnitt „Letzte Schriftarten“ der Schriftklappe)
    def letzte_schriften(self) -> tuple[str, ...]:
        """Zuletzt angewendete Schriftfamilien, neueste zuerst."""
        v = self.speicher.lesen("schriften_zuletzt", [])
        return tuple(s for s in (v or []) if isinstance(s, str))

    def schrift_merken(self, familie: str) -> None:
        """Schriftfamilie an den Anfang der zuletzt verwendeten Schriften setzen."""
        items = [s for s in self.letzte_schriften() if s != familie]
        items.insert(0, familie)
        self.set("schriften_zuletzt", items[:MAX_SCHRIFTEN_ZULETZT])

    # Einmalige Übernahme der früheren QSettings-Werte (die Oberfläche liest sie und übergibt sie hierher)
    def qsettings_uebernommen(self) -> bool:
        """Wahr, wenn die alten Einstellungen schon übernommen wurden."""
        return bool(self.speicher.lesen(ERSTSTART_MARKE, False))

    def uebernehmen(self, werte: Mapping[str, Wert]) -> None:
        """Übernimmt die alten Werte, ohne vorhandene neue Werte zu überschreiben, und setzt die Marke (danach wird QSettings nie mehr gelesen)."""
        neu = {k: v for k, v in werte.items() if k not in self.speicher.schluessel()}
        neu[ERSTSTART_MARKE] = True
        self.speicher.mehrere_schreiben(neu)
