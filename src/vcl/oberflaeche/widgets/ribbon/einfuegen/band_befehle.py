"""Baustein „Einfügen“ für ``Befehle`` (``vcl/oberflaeche/fenster/fenster/befehlsliste.py``): setzt die feinen Teile zusammen.

Aktionen und Klappen stehen je Funktionsgruppe in ``vcl/oberflaeche/widgets/ribbon/einfuegen/aktionen``, die festen Werte in
``writer/werkzeugleisten/reiter/einfuegen_werte.py``; die Objektbefehle (Formen, Diagramme, Bildschirmfoto …) in ``EinfuegenObjektBefehle``."""
from __future__ import annotations

from vcl.oberflaeche.fenster.befehle import EinfuegenObjektBefehle
from vcl.oberflaeche.widgets.ribbon.einfuegen.bausteine import EinfuegenBausteine
from vcl.oberflaeche.widgets.ribbon.einfuegen.dateien import EinfuegenDateien
from vcl.oberflaeche.widgets.ribbon.einfuegen.seiten import EinfuegenSeiten
from vcl.oberflaeche.widgets.ribbon.einfuegen.seitenzahlen import EinfuegenSeitenzahlen
from vcl.oberflaeche.widgets.ribbon.einfuegen.symbolbild import EinfuegenSymbolbild
from vcl.oberflaeche.widgets.ribbon.einfuegen.symbole import EinfuegenSymbole
from vcl.oberflaeche.widgets.ribbon.einfuegen.tabellen import EinfuegenTabellen
from vcl.oberflaeche.widgets.ribbon.einfuegen.textfelder import EinfuegenTextfelder
from vcl.oberflaeche.widgets.ribbon.einfuegen.unterschrift import EinfuegenUnterschrift
from vcl.oberflaeche.widgets.ribbon.einfuegen.verzeichnisse import EinfuegenVerzeichnisse
from vcl.oberflaeche.widgets.ribbon.einfuegen.wasserzeichen import EinfuegenWasserzeichen
from writer.werkzeugleisten.reiter import EinfuegenWerte


class EinfuegenBandBefehle(EinfuegenSeiten, EinfuegenTabellen, EinfuegenDateien, EinfuegenSeitenzahlen, EinfuegenWasserzeichen, EinfuegenSymbole,
                           EinfuegenTextfelder, EinfuegenBausteine, EinfuegenUnterschrift, EinfuegenVerzeichnisse, EinfuegenSymbolbild, EinfuegenWerte,
                           EinfuegenObjektBefehle):
    """Alle Befehle des Reiters „Einfügen“."""
    pass
