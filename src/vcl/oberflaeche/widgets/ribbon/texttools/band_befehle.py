"""Baustein „Texttools“ (Kontext-Reiter für WordArt und Textfeld) für ``Befehle`` (``vcl/oberflaeche/fenster/fenster/befehlsliste.py``).

Alle ``tt…``-Befehle ändern die Angaben des markierten freien Objekts über ``vcl/oberflaeche/rendering/formen``; die Form (Füllung, Kontur,
Effekte, Formstile) und „Format übertragen“ stehen nur im Reiter Zeichentools, Schrift und Absatz nur in Start (bei gewähltem Textobjekt
ruft Start die ``tt…``-Befehle für Liste, Einzug, Sortieren, Verteilt und Formatierung löschen auf). Aktionen und Klappen stehen je Funktionsgruppe in
``vcl/oberflaeche/widgets/ribbon/texttools/aktionen``, die Zustände und festen Werte in ``writer/werkzeugleisten/texttools``."""
from __future__ import annotations

from vcl.oberflaeche.widgets.ribbon.texttools.absatz import TextToolsAbsatz
from vcl.oberflaeche.widgets.ribbon.texttools.anschluss import TextToolsAnschluss
from vcl.oberflaeche.widgets.ribbon.texttools.navigation import TextToolsNavigation
from vcl.oberflaeche.widgets.ribbon.texttools.schrift import TextToolsSchrift
from vcl.oberflaeche.widgets.ribbon.texttools.stile import TextToolsStile
from vcl.oberflaeche.widgets.ribbon.texttools.verknuepfung import TextToolsVerknuepfung
from writer.werkzeugleisten.texttools import TextToolsZustaende


class TextToolsBandBefehle(TextToolsSchrift, TextToolsAbsatz, TextToolsStile, TextToolsVerknuepfung, TextToolsNavigation,
                           TextToolsZustaende, TextToolsAnschluss):
    """Alle Befehle des Reiters „Textwerkzeuge“."""
    pass
