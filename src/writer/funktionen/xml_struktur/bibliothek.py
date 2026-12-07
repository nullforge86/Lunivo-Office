"""Die Schemabibliothek (in den Einstellungen gemerkt): lesen, hinzufügen, umbenennen, entfernen. Qt-frei."""
from __future__ import annotations

import dataclasses
import json
import os
from dataclasses import dataclass

from framework.befehle import bearbeiten as _befehle


@dataclass(frozen=True)
class Schema:
    """XML-Schema der Bibliothek mit Adresse, Pfad und Alias."""
    uri: str
    pfad: str = ""
    alias: str = ""

    @property
    def anzeige(self) -> str:
        """Anzeigename: Alias, sonst die Adresse."""
        return self.alias or self.uri


def laden(text: str) -> tuple[Schema, ...]:
    """Bibliothek aus dem gespeicherten Text lesen."""
    try:
        daten = json.loads(text or "[]")
        return tuple(Schema(str(d["uri"]), str(d.get("pfad", "")), str(d.get("alias", ""))) for d in daten if d.get("uri"))
    except (ValueError, TypeError, KeyError, AttributeError):
        return ()


def als_text(bibliothek: tuple[Schema, ...]) -> str:
    """Bibliothek als Text speichern."""
    return json.dumps([dataclasses.asdict(s) for s in bibliothek], ensure_ascii=False)


def hinzufuegen(bibliothek: tuple[Schema, ...], pfad: str) -> tuple[tuple[Schema, ...], str, str]:
    """→ (Bibliothek, URI des Schemas, Grund). Ein Schema mit derselben URI wird ersetzt, sein Anzeigename bleibt."""
    datei = _befehle.schema_lesen(pfad)
    if datei.fehler:
        return bibliothek, "", datei.fehler
    alias = next((s.alias for s in bibliothek if s.uri == datei.uri), "") or os.path.splitext(os.path.basename(pfad))[0]
    neu = Schema(datei.uri, datei.pfad, alias)
    if any(s.uri == neu.uri for s in bibliothek):
        return tuple(neu if s.uri == neu.uri else s for s in bibliothek), neu.uri, ""
    return (*bibliothek, neu), neu.uri, ""


def entfernen(bibliothek: tuple[Schema, ...], uri: str) -> tuple[Schema, ...]:
    """Schema mit der Adresse entfernen."""
    return tuple(s for s in bibliothek if s.uri != uri)


def umbenennen(bibliothek: tuple[Schema, ...], uri: str, alias: str) -> tuple[Schema, ...]:
    """Alias des Schemas ändern."""
    return tuple(dataclasses.replace(s, alias=alias.strip()) if s.uri == uri else s for s in bibliothek)


def mit_angefuegten(bibliothek: tuple[Schema, ...], angefuegt: tuple[str, ...]) -> tuple[Schema, ...]:
    """Die Liste für das Fenster: die Bibliothek und die Schemas des Dokuments, die sie (auf diesem Rechner) nicht kennt."""
    bekannt = {s.uri for s in bibliothek}
    return (*bibliothek, *(Schema(u) for u in angefuegt if u not in bekannt))
