"""Der Anschluss der XML-Struktur an Einstellungen und Dokument."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.skalierung import lade
from writer.funktionen.xml_struktur import schemabibliothek, schemadokument


def bibliothek(fenster) -> tuple:
    """Gespeicherte Schemabibliothek."""
    return schemabibliothek.laden(fenster.settings.get(lade("xml_struktur")["einstellung"], ""))


def bibliothek_merken(fenster, schemas: tuple) -> None:
    """Schemabibliothek speichern."""
    fenster.settings.set(lade("xml_struktur")["einstellung"], schemabibliothek.als_text(schemas))


def schemas_anfuegen(ed, uris: tuple) -> None:
    """Schemata an das Dokument anfügen."""
    if uris != schemadokument.dokument_schemas(ed.kennung):
        ed.ansicht._befehl(lambda: schemadokument.dokument_schemas_setzen(ed.kennung, uris))


def vorlage_anfuegen(ed, pfad: str) -> str:
    """→ Grund, wenn es nicht geht, sonst leer."""
    grund: list[str] = []

    def anfuegen() -> bool:
        """Vorlage anfügen und Fehlergrund merken."""
        grund.append(schemadokument.vorlage_anfuegen(ed.kennung, pfad))
        return not grund[0]
    return "" if ed.ansicht._befehl(anfuegen) else (grund[0] if grund else "")
