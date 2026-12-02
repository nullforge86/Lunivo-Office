"""Tür des Pakets ``framework.schnittstellen.datentypen``: alle öffentlichen Namen seiner Dateien. Aufrufer außerhalb des Pakets importieren nur von hier.

Die Dateien werden erst beim ersten Zugriff auf einen ihrer Namen geladen. Gibt es einen Namen in mehreren Dateien, heißt er hier
``<datei>_<name>``."""
from __future__ import annotations

_NAMEN: dict[str, tuple[str, str]] = {
    "AnbieterAntwort": ("kidaten", "AnbieterAntwort"),
    "ChatOptionen": ("kikonfigdaten", "ChatOptionen"),
    "DokumentsucheOptionen": ("kikonfigdaten", "DokumentsucheOptionen"),
    "Einwilligung": ("kikonfigdaten", "Einwilligung"),
    "KiAnbieter": ("kikonfigdaten", "KiAnbieter"),
    "KiAssistent": ("kikonfigdaten", "KiAssistent"),
    "KiModell": ("kikonfigdaten", "KiModell"),
    "McpServer": ("kikonfigdaten", "McpServer"),
    "WebsucheOptionen": ("kikonfigdaten", "WebsucheOptionen"),
    "ChatBezug": ("chatdaten", "ChatBezug"),
    "ChatBild": ("chatdaten", "ChatBild"),
    "ChatFehler": ("chatdaten", "ChatFehler"),
    "ChatGespraech": ("chatdaten", "ChatGespraech"),
    "ChatNachricht": ("chatdaten", "ChatNachricht"),
    "ChatVorschlag": ("chatdaten", "ChatVorschlag"),
    "Fundstelle": ("suchdaten", "Fundstelle"),
    "IndexBericht": ("suchdaten", "IndexBericht"),
    "Baustein": ("bausteindaten", "Baustein"),
    "BausteinAbsatz": ("bausteindaten", "BausteinAbsatz"),
    "BausteinLauf": ("bausteindaten", "BausteinLauf"),
    "Stimme": ("bausteindaten", "Stimme"),
    "PruefdienstStatus": ("pruefdaten", "PruefdienstStatus"),
    "WortFund": ("pruefdaten", "WortFund"),
    "Sprachpakete": ("sprachdaten", "Sprachpakete"),
    "Sprachrichtung": ("sprachdaten", "Sprachrichtung"),
    "Webtreffer": ("suchdaten", "Webtreffer"),
    "KiAntwort": ("kidaten", "KiAntwort"),
    "KiOptionen": ("kidaten", "KiOptionen"),
    "KiVorschlag": ("kidaten", "KiVorschlag"),
    "JsonFolge": ("jsondaten", "JsonFolge"),
    "JsonObjekt": ("jsondaten", "JsonObjekt"),
    "JsonWert": ("jsondaten", "JsonWert"),
    "Kopfzeilen": ("jsondaten", "Kopfzeilen"),
    "Art": ("ereignisdaten", "Art"),
    "Auswahlansicht": ("dokumentdaten", "Auswahlansicht"),
    "Befehl": ("befehlsdaten", "Befehl"),
    "DeckblattTextfeld": ("objektdaten", "DeckblattTextfeld"),
    "EffektDaten": ("effektdaten", "EffektDaten"),
    "EffektVorgabe": ("effektdaten", "EffektVorgabe"),
    "EffektWert": ("effektdaten", "EffektWert"),
    "Ereignis": ("ereignisdaten", "Ereignis"),
    "Ergebnis": ("befehlsdaten", "Ergebnis"),
    "Farbwert": ("farben", "Farbwert"),
    "FeldTreffer": ("formulardaten", "FeldTreffer"),
    "Feldbeschreibung": ("formulardaten", "Feldbeschreibung"),
    "Geoeffnet": ("geoeffnet", "Geoeffnet"),
    "Menueeintrag": ("menuedaten", "Menueeintrag"),
    "Rechteck": ("dokumentdaten", "Rechteck"),
    "Schreibmarke": ("cursordaten", "Schreibmarke"),
    "Seitenansicht": ("layoutdaten", "Seitenansicht"),
    "Seitenuebersicht": ("layoutdaten", "Seitenuebersicht"),
    "TextfeldVorgabe": ("objektdaten", "TextfeldVorgabe"),
    "Wasserzeichenangabe": ("wasserzeichendaten", "Wasserzeichenangabe"),
    "Wert": ("einstellungsdaten", "Wert"),
    "WordartVorgabe": ("objektdaten", "WordartVorgabe"),
    "Zeichenbefehl": ("zeichenliste", "Zeichenbefehl"),
    "Zeichenliste": ("zeichenliste", "Zeichenliste"),
    "grundfarben": ("farben", "grundfarben"),
}

__all__ = sorted(_NAMEN)


def __getattr__(name: str):
    datei, original = _NAMEN.get(name, (None, None))
    if datei == "befehlsdaten":
        from . import befehlsdaten as _datei
    elif datei == "chatdaten":
        from . import chatdaten as _datei
    elif datei == "cursordaten":
        from . import cursordaten as _datei
    elif datei == "dokumentdaten":
        from . import dokumentdaten as _datei
    elif datei == "effektdaten":
        from . import effektdaten as _datei
    elif datei == "einstellungsdaten":
        from . import einstellungsdaten as _datei
    elif datei == "ereignisdaten":
        from . import ereignisdaten as _datei
    elif datei == "farben":
        from . import farben as _datei
    elif datei == "formulardaten":
        from . import formulardaten as _datei
    elif datei == "geoeffnet":
        from . import geoeffnet as _datei
    elif datei == "layoutdaten":
        from . import layoutdaten as _datei
    elif datei == "jsondaten":
        from . import jsondaten as _datei
    elif datei == "kikonfigdaten":
        from . import kikonfigdaten as _datei
    elif datei == "kidaten":
        from . import kidaten as _datei
    elif datei == "menuedaten":
        from . import menuedaten as _datei
    elif datei == "objektdaten":
        from . import objektdaten as _datei
    elif datei == "bausteindaten":
        from . import bausteindaten as _datei
    elif datei == "pruefdaten":
        from . import pruefdaten as _datei
    elif datei == "sprachdaten":
        from . import sprachdaten as _datei
    elif datei == "suchdaten":
        from . import suchdaten as _datei
    elif datei == "wasserzeichendaten":
        from . import wasserzeichendaten as _datei
    elif datei == "zeichenliste":
        from . import zeichenliste as _datei
    else:
        raise AttributeError(f"Das Paket {__name__!r} hat keinen Namen {name!r}")
    wert = getattr(_datei, original)
    globals()[name] = wert
    return wert


def __dir__() -> list[str]:
    return __all__
