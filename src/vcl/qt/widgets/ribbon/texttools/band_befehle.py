"""Baustein „Texttools“ (Kontext-Reiter für WordArt und Textfeld) für ``Befehle`` (``vcl/qt/fenster/fenster/befehlsliste.py``).

Alle ``tt…``-Befehle ändern die Angaben des markierten freien Objekts über ``vcl/qt/rendering/formen``; die Form (Füllung, Kontur,
Effekte, Formstile) nutzt dieselben Wege und Menüs wie der Reiter Zeichentools. Aktionen und Klappen stehen je Funktionsgruppe in
``vcl/qt/widgets/ribbon/texttools/aktionen``, die Zustände und festen Werte Qt-frei in ``writer/werkzeugleisten/texttools``."""
from __future__ import annotations

from vcl.qt.widgets.ribbon.texttools.absatz import TextToolsAbsatz
from vcl.qt.widgets.ribbon.texttools.anschluss import TextToolsAnschluss
from vcl.qt.widgets.ribbon.texttools.form import TextToolsForm
from vcl.qt.widgets.ribbon.texttools.navigation import TextToolsNavigation
from vcl.qt.widgets.ribbon.texttools.schrift import TextToolsSchrift
from vcl.qt.widgets.ribbon.texttools.stile import TextToolsStile
from vcl.qt.widgets.ribbon.texttools.verknuepfung import TextToolsVerknuepfung
from writer.werkzeugleisten.texttools import TextToolsZustaende


class TextToolsBandBefehle(TextToolsSchrift, TextToolsAbsatz, TextToolsStile, TextToolsForm, TextToolsVerknuepfung, TextToolsNavigation,
                           TextToolsZustaende, TextToolsAnschluss):
    pass
