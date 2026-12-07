"""XML-Struktur: Schemadateien lesen, Schemas an ein Dokument anfügen und eine Dokumentvorlage anfügen (ihre Formatvorlagen kommen ins Dokument)."""
from __future__ import annotations

import dataclasses
import os
import xml.etree.ElementTree as ET
from dataclasses import dataclass

from core.dokument.austausch import DocumentIOError
from framework.befehle.ausfuehrung import ausfuehren, lesen
from framework.dokumentverwaltung.dateizugriff import lade_modell

_SCHEMA_WURZEL = "{http://www.w3.org/2001/XMLSchema}schema"
_GRENZE_BYTES = 5_000_000
SCHEMAS = "xml_schemas"                  # Dokumenteigenschaft: Namensräume der angefügten Schemas
VORLAGE = "dokumentvorlage"              # Dokumenteigenschaft: Pfad der angefügten Dokumentvorlage


@dataclass(frozen=True)
class SchemaDatei:
    """XML-Schema-Datei mit Namensraum und Pfad."""
    uri: str = ""                        # Zielnamensraum; ohne Angabe im Schema steht hier der Dateiname
    pfad: str = ""
    fehler: str = ""


def schema_lesen(pfad: str) -> SchemaDatei:
    """Die Angaben einer XML-Schemadatei (``.xsd``) oder der Grund, warum sie keine ist."""
    name = os.path.basename(pfad)
    try:
        if os.path.getsize(pfad) > _GRENZE_BYTES:
            return SchemaDatei(pfad=pfad, fehler=f"„{name}“ ist für ein Schema zu groß.")
        wurzel = ET.parse(pfad).getroot()
    except (OSError, ET.ParseError) as ex:
        return SchemaDatei(pfad=pfad, fehler=f"„{name}“ lässt sich nicht als XML lesen: {ex}")
    if wurzel.tag != _SCHEMA_WURZEL:
        return SchemaDatei(pfad=pfad, fehler=f"„{name}“ ist kein XML-Schema (das Wurzelelement ist nicht „schema“).")
    return SchemaDatei(uri=wurzel.get("targetNamespace") or name, pfad=pfad)


def dokument_schemas(kennung: int) -> tuple[str, ...]:
    """Angehängte XML-Schemas des Dokuments."""
    return lesen(kennung, lambda s: tuple(s.dokument.eigenschaften.get(SCHEMAS) or ())) or ()


def dokument_schemas_setzen(kennung: int, uris: tuple[str, ...]) -> bool:
    """→ ``True``, wenn sich etwas geändert hat."""
    if tuple(uris) == dokument_schemas(kennung):
        return False

    def tun(s):
        """Schemas in der Sitzung speichern."""
        s.eigenschaft_setzen(SCHEMAS, list(uris) or None)
        return 1
    return bool(ausfuehren(kennung, tun))


def dokumentvorlage(kennung: int) -> str:
    """Angehängte Dokumentvorlage."""
    return lesen(kennung, lambda s: str(s.dokument.eigenschaften.get(VORLAGE) or "")) or ""


def absatzvorlagen_im_dokument(kennung: int) -> tuple[str, ...]:
    """Die Namen der Absatzvorlagen, die das Dokument selbst führt."""
    return lesen(kennung, lambda s: tuple(n for n, v in s.dokument.vorlagen.items() if v.art == "absatz")) or ()


def vorlage_anfuegen(kennung: int, pfad: str) -> str:
    """Die Formatvorlagen der Datei ins Dokument übernehmen (gleichnamige werden ersetzt) und die Datei als Dokumentvorlage merken; ein
    Rückgängig-Schritt. → Grund, wenn es nicht geht, sonst leer."""
    try:
        quelle = lade_modell(pfad).document
    except DocumentIOError as ex:
        return str(ex)

    def tun(s):
        """Vorlagen aus der Datei an das Dokument anfügen."""
        with s.gruppe("Dokumentvorlage anfügen"):
            offen = dict(quelle.vorlagen)
            while offen:                                # Basisvorlagen zuerst
                name = next((n for n, v in offen.items() if v.basis not in offen or v.basis == n), next(iter(offen)))
                s.vorlage_setzen(dataclasses.replace(offen.pop(name)))
            s.eigenschaft_setzen(VORLAGE, pfad)
        return 1
    return "" if ausfuehren(kennung, tun) else "Die Vorlage lässt sich nicht anfügen: Das Dokument ist geschützt oder die Vorlage ist fehlerhaft."
