"""Dokument-, Druck- und Exportbausteine. Tür des Pakets: Aufrufer außerhalb des Pakets importieren nur von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen (keine zusätzlichen Importzyklen)."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "AenderungsFenster": ("aenderungs_fenster", "AenderungsFenster"),
    "Dateifenster": ("speichern_fenster", "Dateifenster"),
    "DruckAnsicht": ("druck_dialog", "DruckAnsicht"),
    "DruckDialog": ("druck_dialog", "DruckDialog"),
    "DruckVorschau": ("druckvorschau", "DruckVorschau"),
    "EingabeFenster": ("eingabe_fenster", "EingabeFenster"),
    "ErstellenFenster": ("erstellen_fenster", "ErstellenFenster"),
    "ListenDialog": ("listen_dialog", "ListenDialog"),
    "PdfExportAnsicht": ("pdf_export", "PdfExportAnsicht"),
    "SortierenDialog": ("sortieren_dialog", "SortierenDialog"),
    "StimmeDialog": ("stimme_dialog", "StimmeDialog"),
    "TabstoppDialog": ("tabstopp_dialog", "TabstoppDialog"),
    "TastenDialog": ("tasten_dialog", "TastenDialog"),
    "aufzaehlungen": ("liste_dialog", "aufzaehlungen"),
    "aus_absatz": ("tabstopp_dialog", "aus_absatz"),
    "datei_waehlen": ("speichern_fenster", "datei_waehlen"),
    "kachel_bild": ("liste_dialog", "kachel_bild"),
    "layout_dialog_fuer": ("layout_dialog_objekt", "layout_dialog_fuer"),
    "nummerierungen": ("liste_dialog", "nummerierungen"),
    "ordner_waehlen": ("speichern_fenster", "ordner_waehlen"),
    "speicherort_waehlen": ("speichern_fenster", "speicherort_waehlen"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "speichern_fenster":
        from . import speichern_fenster as _datei
    elif datei == "eingabe_fenster":
        from . import eingabe_fenster as _datei
    elif datei == "listen_dialog":
        from . import listen_dialog as _datei
    elif datei == "liste_dialog":
        from . import liste_dialog as _datei
    elif datei == "aenderungs_fenster":
        from . import aenderungs_fenster as _datei
    elif datei == "druck_dialog":
        from . import druck_dialog as _datei
    elif datei == "druckvorschau":
        from . import druckvorschau as _datei
    elif datei == "erstellen_fenster":
        from . import erstellen_fenster as _datei
    elif datei == "layout_dialog_objekt":
        from . import layout_dialog_objekt as _datei
    elif datei == "pdf_export":
        from . import pdf_export as _datei
    elif datei == "sortieren_dialog":
        from . import sortieren_dialog as _datei
    elif datei == "stimme_dialog":
        from . import stimme_dialog as _datei
    elif datei == "tabstopp_dialog":
        from . import tabstopp_dialog as _datei
    elif datei == "tasten_dialog":
        from . import tasten_dialog as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
