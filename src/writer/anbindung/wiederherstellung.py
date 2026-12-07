"""Anbindung der Oberfläche an ``framework.dokumentverwaltung.dokumentpflege.wiederherstellung``: Funktionen mit derselben Signatur, Werte als unveränderliche Kopie."""
from __future__ import annotations

import framework.dokumentverwaltung.dokumentpflege as _fw


def new_token() -> str:
    """Reicht ``new_token`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.new_token()


def recovery_dir() -> str:
    """Reicht ``recovery_dir`` mit denselben Angaben an die darunterliegende Schicht weiter."""
    return _fw.recovery_dir()
