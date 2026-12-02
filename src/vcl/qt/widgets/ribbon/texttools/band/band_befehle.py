"""Baustein „Texttools“ (Kontext-Reiter für WordArt und Textfeld) für ``Befehle`` (``vcl/qt/widgets/menues/befehle/befehlsliste.py``).

Alle ``tt…``-Befehle ändern die Angaben des markierten freien Objekts über ``vcl/qt/rendering/formen``; die Form (Füllung, Kontur,
Effekte, Formstile) nutzt dieselben Wege und Menüs wie der Reiter Zeichentools. Aktionen und Klappen stehen je Funktionsgruppe in
``vcl/qt/widgets/ribbon/texttools/aktionen``, die Zustände und festen Werte Qt-frei in ``writer/werkzeugleisten/texttools/aktionen``."""
from __future__ import annotations

from vcl.qt.widgets.ribbon.texttools.aktionen import (TextToolsAbsatz, TextToolsAnschluss, TextToolsForm, TextToolsNavigation, TextToolsSchrift,
                                                       TextToolsStile, TextToolsVerknuepfung)
from writer.werkzeugleisten.texttools.aktionen import TextToolsZustaende


class TextToolsBandBefehle(TextToolsSchrift, TextToolsAbsatz, TextToolsStile, TextToolsForm, TextToolsVerknuepfung, TextToolsNavigation,
                           TextToolsZustaende, TextToolsAnschluss):
    pass
