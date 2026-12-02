"""Baustein „Einfügen“ für ``Befehle`` (``vcl/qt/widgets/menues/befehle/befehlsliste.py``): setzt die feinen Teile zusammen.

Aktionen und Klappen stehen je Funktionsgruppe in ``vcl/qt/widgets/ribbon/einfuegen/aktionen``, die festen Werte Qt-frei in
``writer/werkzeugleisten/einfuegen/aktionen``; die Objektbefehle (Formen, Diagramme, Bildschirmfoto …) in ``EinfuegenObjektBefehle``."""
from __future__ import annotations

from vcl.qt.fenster.befehle.hauptreiter import EinfuegenObjektBefehle
from vcl.qt.widgets.ribbon.einfuegen.aktionen import (EinfuegenBausteine, EinfuegenDateien, EinfuegenSeiten, EinfuegenSeitenzahlen, EinfuegenSymbolbild,
                                                       EinfuegenSymbole, EinfuegenTabellen, EinfuegenTextfelder, EinfuegenVerzeichnisse,
                                                       EinfuegenWasserzeichen)
from writer.werkzeugleisten.einfuegen.aktionen import EinfuegenWerte


class EinfuegenBandBefehle(EinfuegenSeiten, EinfuegenTabellen, EinfuegenDateien, EinfuegenSeitenzahlen, EinfuegenWasserzeichen, EinfuegenSymbole,
                           EinfuegenTextfelder, EinfuegenBausteine, EinfuegenVerzeichnisse, EinfuegenSymbolbild, EinfuegenWerte,
                           EinfuegenObjektBefehle):
    pass
