"""Eigener Anbieter (OpenAI-kompatible Schnittstelle): Anfrage bauen, senden, Antwort lesen."""
from __future__ import annotations

import urllib.error

import framework.ki.ki_transport as T
from framework.schnittstellen.datentypen import AnbieterAntwort, JsonObjekt, KiAnbieter, KiOptionen


def _optionen_uebernehmen(bitte: dict, o: dict) -> None:
    """Optionen (Temperatur, Länge, …) in die Anfrage übernehmen."""
    if o.get("temperatur") is not None:
        bitte["temperature"] = float(o["temperatur"])
    if o.get("topP") is not None:
        bitte["top_p"] = float(o["topP"])
    if o.get("maxLaenge"):
        bitte["max_tokens"] = int(o["maxLaenge"])
    stopp = T.stopp_liste(o)
    if stopp:
        bitte["stop"] = stopp


def bitte_bauen(a: KiAnbieter, anweisung, text, bauplan, optionen: KiOptionen | None = None) -> JsonObjekt:
    """Anfrage an einen eigenen Anbieter aufbauen."""
    bitte = {"model": a.modell, "messages": [{"role": "system", "content": anweisung}, *T.nachrichten(text, "openai")]}
    effort = T.stufe(optionen)["openai"]
    if effort is not None:
        bitte["reasoning_effort"] = effort       # nur bei ausdrücklicher Wahl
    _optionen_uebernehmen(bitte, optionen or {})
    if bauplan:
        bitte["response_format"] = {"type": "json_schema", "json_schema": {"name": "antwort", "schema": bauplan, "strict": True}}
    return bitte


def antwort_lesen(daten: JsonObjekt) -> AnbieterAntwort:
    """Antwort eines eigenen Anbieters in eine Anbieterantwort umsetzen."""
    erg = T.erste_nachricht(daten).get("content")
    return AnbieterAntwort(ergebnis=erg) if isinstance(erg, str) and erg else AnbieterAntwort(fehler="Es kam keine Antwort zurück.")


def _senden(a: KiAnbieter, bitte: JsonObjekt) -> AnbieterAntwort:
    """Anfrage senden und Antwort lesen."""
    bitte = dict(bitte)                                        # eigene Kopie: die Denktiefe wird beim zweiten Versuch entfernt
    kopf = T.bearer_kopf(a.schluessel)
    for _versuch in (1, 2):
        try:
            with T.post(a.url + "/chat/completions", kopf, bitte, 90) as r:
                return antwort_lesen(T.json_dict(r))
        except urllib.error.HTTPError as e:
            if e.code != 400 or "reasoning_effort" not in bitte:
                return AnbieterAntwort(fehler=f"„{a.name}“ meldet Fehler {e.code}")
            del bitte["reasoning_effort"]                      # das Modell kennt keine Denktiefe: ohne sie noch einmal
        except TimeoutError:
            return AnbieterAntwort(fehler=f"„{a.name}“ hat zu lange gebraucht. Bitte noch einmal versuchen.")
        except (urllib.error.URLError, OSError, ValueError):
            return AnbieterAntwort(fehler=f"„{a.name}“ ist unter {a.url} nicht zu erreichen. Stimmt die URL?")
    return AnbieterAntwort(fehler="Es kam keine Antwort zurück.")


def eigen_anfrage(a: KiAnbieter | None, anweisung, text, bauplan, optionen: KiOptionen | None = None) -> AnbieterAntwort:
    """Anfrage an einen selbst eingerichteten Anbieter stellen."""
    if not a:
        return AnbieterAntwort(fehler="Der gewählte Anbieter ist nicht mehr da. In den Optionen neu wählen oder anlegen.")
    if not a.modell:
        return AnbieterAntwort(fehler=f"Für „{a.name}“ ist kein Modell eingetragen.")
    return _senden(a, bitte_bauen(a, anweisung, text, bauplan, optionen))
