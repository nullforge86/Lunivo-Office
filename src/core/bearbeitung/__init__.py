"""Bearbeiten des Dokumentmodells ohne Qt.

Maßgeblich ist die ``Bearbeitungssitzung`` (kurz ``Sitzung``) über ``core.dokument.Dokument``: Text, Formate, Listen, Tabellen, Objekte, Abschnitte, Zusatzdaten,
Schreibmarke und Auswahl, Schritte mit Rückgängig/Wiederholen und Beobachter. ``SitzungsAenderung`` ist die Änderungsmeldung an die Beobachter.

Tür des Pakets: Aufrufer außerhalb des Pakets importieren nur von hier. Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen.
"""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "BearbeitungsFehler": ("verlauf", "BearbeitungsFehler"),
    "Bearbeitungssitzung": ("bearbeitungssitzung", "Bearbeitungssitzung"),
    "Kontext": ("kontext", "Kontext"),
    "NICHT_ERSETZEN": ("texteingabe", "NICHT_ERSETZEN"),
    "Sitzung": ("bearbeitungssitzung", "Bearbeitungssitzung"),
    "SitzungsAenderung": ("verlauf", "Aenderung"),
    "WORDART_VORLAGEN": ("einfuegen_hilfen", "WORDART_VORLAGEN"),
    "alle_absaetze": ("texteingabe", "alle_absaetze"),
    "schritt": ("verlauf", "schritt"),
    "tippformat_bei": ("texteingabe", "tippformat_bei"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "verlauf":
        from . import verlauf as _datei
    elif datei == "bearbeitungssitzung":
        from . import bearbeitungssitzung as _datei
    elif datei == "kontext":
        from . import kontext as _datei
    elif datei == "texteingabe":
        from . import texteingabe as _datei
    elif datei == "einfuegen_hilfen":
        from . import einfuegen_hilfen as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
