"""Layout ohne Qt: Absatzzeilen, Objektpositionen und Seitenumbruch des Dokumentenmodells.

Maßgeblich ist ``LayoutEngine`` (``seitenlayout.py``) über dem Modell aus ``core.dokument.Dokument``; ``LayoutErgebnis`` ist deren Ergebnis (``AbsatzOrt``,
``Platz`` und ``Seite`` stehen in ``ergebnis.py``), die Schreibmarken- und Auswahlgeometrie in ``schreibmarke.py``. Es gibt keinen zweiten Seitenumbruch.
"""
from core.layout.drucklayout.grundlagen import AbsatzOrt, Ergebnis, Platz, Seite
from core.layout.drucklayout.grundlagen import Ergebnis as LayoutErgebnis
from core.layout.drucklayout.objektlage import objekt_rechteck
from core.layout.drucklayout.satzlauf import LayoutEngine

__all__ = ["AbsatzOrt", "Ergebnis", "LayoutEngine", "LayoutErgebnis", "Platz", "Seite", "objekt_rechteck"]
