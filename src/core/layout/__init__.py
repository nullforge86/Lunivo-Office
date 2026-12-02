"""Layout ohne Qt: Absatzzeilen, Objektpositionen und Seitenumbruch des Dokumentenmodells.

Maßgeblich ist ``LayoutEngine`` (``seitenlayout.py``) über dem Modell aus ``core.dokument.Dokument``; ``LayoutErgebnis`` ist deren Ergebnis (``AbsatzOrt``,
``Platz`` und ``Seite`` stehen in ``ergebnis.py``), die Schreibmarken- und Auswahlgeometrie in ``schreibmarke.py``. Es gibt keinen zweiten Seitenumbruch.
"""
from core.layout.drucklayout import AbsatzOrt, Ergebnis, Platz, Seite
from core.layout.drucklayout import Ergebnis as LayoutErgebnis
from core.layout.drucklayout import objekte_objekt_rechteck as objekt_rechteck
from core.layout.drucklayout import LayoutEngine
from core.textsatz import Absatzsatz, SatzZeile

__all__ = ["AbsatzOrt", "Absatzsatz", "Ergebnis", "LayoutEngine", "LayoutErgebnis", "Platz", "SatzZeile", "Seite", "objekt_rechteck"]
