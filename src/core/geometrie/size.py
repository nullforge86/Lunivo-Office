"""Größe in Bildpunkten (96 dpi)."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Size:
    """Größe aus Breite und Höhe."""
    width: float = 0.0
    height: float = 0.0

    def is_empty(self) -> bool:
        """Wahr, wenn Breite oder Höhe nicht positiv ist."""
        return self.width <= 0.0 or self.height <= 0.0

    def scaled(self, factor: float) -> "Size":
        """Mit dem Faktor skalierte Größe."""
        return Size(self.width * factor, self.height * factor)
