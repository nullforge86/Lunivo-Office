"""TextZeichenBefehle: fachlich abgegrenzte Bandbefehle."""
from __future__ import annotations
from PySide6.QtCore import QSize, Qt  # noqa: F401
from PySide6.QtGui import QColor  # noqa: F401
from PySide6.QtWidgets import QMenu, QMessageBox  # noqa: F401
from vcl.qt.rendering.formen.flaechen import Linie  # noqa: F401
from vcl.qt.widgets.menues.auswahl import RasterAuswahl  # noqa: F401
from vcl.qt.widgets.bausteine.farben import Farbe  # noqa: F401
from vcl.qt.fenster.befehle.textzeichen_aktionen import TextZeichenAktionen
from vcl.qt.fenster.befehle.textzeichen_zustaende import TextZeichenZustaende
from vcl.qt.fenster.befehle.klappen import TextZeichenKlappen
from vcl.qt.fenster.befehle.dialoge import TextZeichenDialoge


class TextZeichenBefehle(TextZeichenAktionen, TextZeichenZustaende, TextZeichenKlappen, TextZeichenDialoge):
    """Teilbereich der Textbefehle; wird von TextBefehle zusammengesetzt."""
