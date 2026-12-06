"""Tür des Pakets ``writer.funktionen.lokalsuche``: Aufrufer außerhalb importieren ``suchwerte`` und ``suchaktionen`` von hier."""
from writer.funktionen.lokalsuche import werte as suchwerte
from writer.funktionen.lokalsuche import aktionen as suchaktionen

__all__ = ["suchaktionen", "suchwerte"]
