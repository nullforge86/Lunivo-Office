"""JSON-Werte als neutrale, schreibgeschützte Übergabetypen: Anfragen an KI-Anbieter und deren Antworten.

Wer einen ``JsonWert`` erhält, liest ihn nur. Wer ihn liefert, gibt eine eigene, entkoppelte Kopie heraus."""
from __future__ import annotations

from collections.abc import Mapping, Sequence

type JsonWert = str | int | float | bool | None | Sequence[JsonWert] | Mapping[str, JsonWert]
type JsonObjekt = Mapping[str, JsonWert]
type JsonFolge = tuple[JsonObjekt, ...]
type Kopfzeilen = Mapping[str, str]
