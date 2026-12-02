"""Klappen des Kontext-Reiters „Diagrammtools“ als Datenbeschreibung. Die Oberfläche baut daraus die Menüs und Galerien.

``elemente``    das Menü „Diagrammelement hinzufügen“: je Element ein Untermenü mit seinen Varianten (mit Haken) und „Weitere Optionen …“
``typgruppen``  die Galerie eines Typ-Knopfes: Abschnitte mit Überschrift und den Untertypen als Kacheln
Welche Elemente, Varianten und Untertypen es gibt, steht im Kern; hier stehen nur Aufbau, Überschriften und die Aktionen der Einträge."""
from __future__ import annotations

from collections.abc import Mapping

from framework.anbindung import diagramm_zusatz as _elemente
from framework.anbindung import diagrammtypen as _typen
from framework.befehle.diagramm.typen import Typgruppe, Typkachel
from framework.schnittstellen.datentypen import Menueeintrag

WEITERE_OPTIONEN = "Weitere Optionen …"
# Überschrift über den Kacheln eines Typ-Knopfes (Schlüssel: Symbol der Typgruppe)
ABSCHNITT = {"saeule": "2D-Säule", "balkenquer": "2D-Balken", "linie": "2D-Linie", "flaeche": "2D-Fläche", "kreis": "2D-Kreis",
             "kombination": "Kombination", "netz": "Netz", "punktwolke": "X Y (Punkt)", "kurs": "Kurs"}
# Untertypen, die in der Galerie ihrer Gruppe einen eigenen Abschnitt bekommen: Untertyp → Überschrift
EIGENER_ABSCHNITT = {"kreis_3d": "3D-Kreis", "punkte_blase": "Blase", "punkte_blase_3d": "Blase"}
# Element → Diagrammteil, den „Weitere Optionen …“ in der Seitenleiste „Formatierung“ zeigt (sonst der Diagrammbereich)
ELEMENT_TEIL = {"achsen": "achse_horizontal", "achsentitel": "achse_horizontal", "titel": "titel", "datenbeschriftung": "datenbeschriftung",
                "gitter": "gitter_haupt", "legende": "legende"}
TEIL_VORGABE = "diagrammbereich"


def elemente(daten: Mapping) -> tuple[Menueeintrag, ...]:
    """Das Menü „Diagrammelement hinzufügen“ für das Diagramm mit den Daten ``daten``. Das Symbol eines Eintrags nennt sein Sinnbild
    (``<Element>`` oder ``<Element>:<Wahl>``), die Aktion ist ein Name für ``DiagrammBefehle.ausfuehren``."""
    schalter = _elemente.element_schalter()
    zeilen = []
    for element, name, wahl in _elemente.element_menue():
        stand = _elemente.element_stand(daten, element)
        unter = tuple(Menueeintrag(text=text, symbol=f"{element}:{schluessel}", befehl=f"element:{element}:{schluessel}",
                                   haken=bool(stand[schluessel]) if element in schalter else stand == schluessel) for schluessel, text in wahl)
        zeilen.append(Menueeintrag(text=name, symbol=element, unter=unter + (Menueeintrag(text=WEITERE_OPTIONEN, befehl=f"optionen:{element}"),)))
    return tuple(zeilen)


def typgruppen(symbol: str, art: str) -> tuple[Typgruppe, ...]:
    """Die Galerie des Typ-Knopfes ``symbol`` (z. B. ``saeule``): Abschnitte in der Reihenfolge des Katalogs; ``art`` ist der geltende Untertyp."""
    abschnitte: dict[str, list[Typkachel]] = {}
    for _gruppe, gruppen_symbol, untertypen in _typen.typen():
        if gruppen_symbol != symbol:
            continue
        for untertyp, name in untertypen:
            titel = EIGENER_ABSCHNITT.get(untertyp, ABSCHNITT.get(symbol, _gruppe))
            abschnitte.setdefault(titel, []).append(Typkachel(untertyp, name, f"typ:{untertyp}", untertyp == art))
    return tuple(Typgruppe(titel, tuple(kacheln)) for titel, kacheln in abschnitte.items())
