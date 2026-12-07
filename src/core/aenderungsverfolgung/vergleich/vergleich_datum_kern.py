"""Zeitstempel für den Dokumentvergleich."""
from datetime import datetime

def _jetzt() -> str:
    """Aktuelle Zeit als ISO-Text ohne Mikrosekunden."""
    return datetime.now().replace(microsecond=0).isoformat()
