"""Neutrale Übergabetypen der Schreibprüfung: was das Lern-Gedächtnis von einem Fund braucht, und der Zustand der Grammatikprüfung."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class WortFund(Protocol):
    """Die Angaben eines Fundes, aus denen das Gedächtnis lernt: das beanstandete Wort, der Vorschlag und ob der Fund ein einzelnes Wort betrifft."""

    @property
    def alt(self) -> str: ...

    @property
    def neu(self) -> str | None: ...

    @property
    def wort_ebene(self) -> bool: ...


@dataclass(frozen=True)
class PruefdienstStatus:
    """Wer die Grammatikprüfung bedient: ``art`` ist „eigen“ (Prozess von Lunivo), „fremd“ (erlaubter lokaler Dienst) oder „keiner“."""
    art: str
    port: int | None = None
    pid: int | None = None
    jar: str | None = None
