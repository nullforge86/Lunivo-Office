"""Bericht über das, was beim Öffnen/Speichern nicht verlustfrei ging."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class IOReport:
    """Bericht über Lesen oder Schreiben einer Datei: gesammelte Warnungen."""
    warnings: list[str] = field(default_factory=list)

    def warn(self, text: str) -> None:
        """Warnung vermerken, wenn sie noch nicht vorhanden ist."""
        if text not in self.warnings:
            self.warnings.append(text)

    def __bool__(self) -> bool:
        """Wahr, wenn es Warnungen gibt."""
        return bool(self.warnings)


class DocumentIOError(Exception):
    """Datei nicht lesbar oder nicht schreibbar — Text ist für Anwender gedacht."""


class PasswortNoetig(DocumentIOError):
    """Das Dokument ist verschlüsselt; ohne (richtiges) Kennwort lässt es sich nicht öffnen."""
    def __init__(self, falsch: bool = False):
        """Fehler „Kennwort nötig“; ``falsch`` zeigt an, dass ein angegebenes Kennwort nicht stimmt."""
        super().__init__("Das Kennwort ist falsch." if falsch else "Das Dokument ist durch ein Kennwort geschützt.")
        self.falsch = falsch
