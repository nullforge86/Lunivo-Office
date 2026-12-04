"""Anwendungskern: Befehle (commands), Pfade — ohne Oberflächenlogik."""
from framework.dokumentverwaltung.kerndienste import anmelden as _orte_anmelden

_orte_anmelden()                                 # der Kern bekommt seine Orte vom Framework, nicht aus ``system``
