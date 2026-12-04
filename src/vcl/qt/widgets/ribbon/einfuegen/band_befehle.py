"""Baustein „Einfügen“ für ``Befehle`` (``vcl/qt/fenster/fenster/befehlsliste.py``): setzt die feinen Teile zusammen.

Aktionen und Klappen stehen je Funktionsgruppe in ``vcl/qt/widgets/ribbon/einfuegen/aktionen``, die festen Werte Qt-frei in
``writer/werkzeugleisten/reiter/einfuegen_werte.py``; die Objektbefehle (Formen, Diagramme, Bildschirmfoto …) in ``EinfuegenObjektBefehle``."""
from __future__ import annotations

from vcl.qt.fenster.befehle import EinfuegenObjektBefehle
from vcl.qt.widgets.ribbon.einfuegen.bausteine import EinfuegenBausteine
from vcl.qt.widgets.ribbon.einfuegen.dateien import EinfuegenDateien
from vcl.qt.widgets.ribbon.einfuegen.seiten import EinfuegenSeiten
from vcl.qt.widgets.ribbon.einfuegen.seitenzahlen import EinfuegenSeitenzahlen
from vcl.qt.widgets.ribbon.einfuegen.symbolbild import EinfuegenSymbolbild
from vcl.qt.widgets.ribbon.einfuegen.symbole import EinfuegenSymbole
from vcl.qt.widgets.ribbon.einfuegen.tabellen import EinfuegenTabellen
from vcl.qt.widgets.ribbon.einfuegen.textfelder import EinfuegenTextfelder
from vcl.qt.widgets.ribbon.einfuegen.verzeichnisse import EinfuegenVerzeichnisse
from vcl.qt.widgets.ribbon.einfuegen.wasserzeichen import EinfuegenWasserzeichen
from writer.werkzeugleisten.reiter import EinfuegenWerte


class EinfuegenBandBefehle(EinfuegenSeiten, EinfuegenTabellen, EinfuegenDateien, EinfuegenSeitenzahlen, EinfuegenWasserzeichen, EinfuegenSymbole,
                           EinfuegenTextfelder, EinfuegenBausteine, EinfuegenVerzeichnisse, EinfuegenSymbolbild, EinfuegenWerte,
                           EinfuegenObjektBefehle):
    pass
