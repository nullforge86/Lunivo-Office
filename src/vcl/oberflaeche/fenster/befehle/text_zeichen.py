"""TextZeichenBefehle: fachlich abgegrenzte Bandbefehle."""
from __future__ import annotations
from PySide6.QtCore import QSize, Qt  # noqa: F401
from PySide6.QtGui import QColor  # noqa: F401
from PySide6.QtWidgets import QMenu, QMessageBox  # noqa: F401
from vcl.oberflaeche.rendering.formen.flaechen import Linie  # noqa: F401
from vcl.oberflaeche.widgets.menues.auswahl import RasterAuswahl  # noqa: F401
from vcl.oberflaeche.widgets.bausteine.farben import Farbe  # noqa: F401
from vcl.oberflaeche.fenster.befehle.textzeichen_aktionen import TextZeichenAktionen
from vcl.oberflaeche.fenster.befehle.textzeichen_zustaende import TextZeichenZustaende
from vcl.oberflaeche.fenster.befehle.klappen import TextZeichenKlappen
from vcl.oberflaeche.fenster.befehle.dialoge import TextZeichenDialoge


class TextZeichenBefehle(TextZeichenAktionen, TextZeichenZustaende, TextZeichenKlappen, TextZeichenDialoge):
    """Teilbereich der Textbefehle; wird von TextBefehle zusammengesetzt."""
