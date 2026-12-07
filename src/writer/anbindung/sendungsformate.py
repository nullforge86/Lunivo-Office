"""Anbindung der Oberfläche an ``framework.serienbriefe.erstellung.formate``: Funktionen mit derselben Signatur, Werte als unveränderliche Kopie."""
from __future__ import annotations

from framework.serienbriefe.erstellung import etiketten_boegen as _fw_etiketten_boegen, umschlag_formate as _fw_umschlag_formate


def etiketten_boegen() -> tuple[str, ...]:
    """Namen der Etikettenbögen."""
    return _fw_etiketten_boegen()


def umschlag_formate() -> tuple[str, ...]:
    """Namen der Umschlagformate."""
    return _fw_umschlag_formate()
