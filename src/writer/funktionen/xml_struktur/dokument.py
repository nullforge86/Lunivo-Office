"""Was die Seite und die Fenster der XML-Struktur am Dokument abfragen und tun."""
from __future__ import annotations

from framework.befehle import bearbeiten as _befehle


def dokument_schemas(kennung: int) -> tuple[str, ...]:
    return _befehle.dokument_schemas(kennung)


def dokument_schemas_setzen(kennung: int, uris: tuple[str, ...]) -> bool:
    return _befehle.dokument_schemas_setzen(kennung, uris)


def dokumentvorlage(kennung: int) -> str:
    return _befehle.dokumentvorlage(kennung)


def vorlage_anfuegen(kennung: int, pfad: str) -> str:
    """→ Grund, wenn es nicht geht, sonst leer."""
    return _befehle.vorlage_anfuegen(kennung, pfad)


def absatzvorlagen_im_dokument(kennung: int) -> tuple[str, ...]:
    return _befehle.absatzvorlagen_im_dokument(kennung)
