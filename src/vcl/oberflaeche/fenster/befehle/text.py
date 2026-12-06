"""Kompatible Fassade für Zeichen-, Absatz- und Formatvorlagenbefehle."""
from __future__ import annotations

from vcl.oberflaeche.fenster.befehle.text_zeichen import TextZeichenBefehle
from vcl.oberflaeche.fenster.befehle.text_absatz import TextAbsatzBefehle
from vcl.oberflaeche.fenster.befehle.text_vorlagen import TextVorlagenBefehle
from vcl.oberflaeche.fenster.befehle.text_absatz import ZEILENABSTAENDE  # noqa: F401


class TextBefehle(TextZeichenBefehle, TextAbsatzBefehle, TextVorlagenBefehle):
    """Befehle des Bandes: Zeichen und Absatz; öffentliche Fassade."""
