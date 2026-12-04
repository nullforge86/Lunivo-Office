"""Die Reiterleiste nach der Struktur „LUNIVO WRITER“: Datei, Start, Einfügen, Seitenlayout, Verweise, Überprüfen,
Schreibhilfe, Ansicht (+ „Sendungen“ nach Register anpassen) und die Kontext-Reiter für Tabellen, Bilder/Formen, Kopf-/Fußzeile und Seriendruck („Mailings“).

Jeder Reiter hat sein Modul unter band/reiter/ bzw. kontext/; hier werden sie in der Reihenfolge der Struktur zusammengesetzt.
Die Prüfungen der Schreibhilfe stehen zusätzlich in der rechten Seitenleiste.
"""
from __future__ import annotations

from writer.werkzeugleisten.diagramm import DIAGRAMMTOOLS
from writer.werkzeugleisten.kopffuss import KOPFFUSS
from writer.werkzeugleisten.ansicht import bauen as ansicht_reiter_bauen
from writer.serienbriefwerkzeuge.band import bauen as sendungen_reiter_bauen
from writer.werkzeugleisten.reiter import bauen as ueberpruefen_reiter_bauen
from writer.referenzwerkzeuge.band import bauen as verweise_reiter_bauen
from writer.serienbriefwerkzeuge.band import SERIENDRUCK
from writer.kontextmenues import BILDTOOLS, SMARTARTTOOLS, ZEICHENTOOLS
from writer.tabellenwerkzeuge import TABELLENTOOLS
from writer.werkzeugleisten.tabellenstil import TABELLENSTIL
from writer.kontextmenues import TEXTTOOLS
from writer.werkzeugleisten.reiter import (abschnitt_reiter_bauen, datei_reiter_bauen, einfuegen_reiter_bauen, ki_reiter_bauen, layout_reiter_bauen,
    start_reiter_bauen)


def reiterplan(register: dict) -> list[dict]:
    """Die Reiter in der Reihenfolge der Struktur; Kontext-Register stehen am Ende (zunächst verborgen)."""
    start = start_reiter_bauen(next(t for t in register["register"] if t["name"] == "Start"))
    reiter = [datei_reiter_bauen(register), start, einfuegen_reiter_bauen(register), layout_reiter_bauen(register),
              verweise_reiter_bauen(register), ueberpruefen_reiter_bauen(register), ki_reiter_bauen(register), ansicht_reiter_bauen(register),
              abschnitt_reiter_bauen(register), sendungen_reiter_bauen(register)]
    return reiter + [TABELLENTOOLS, TABELLENSTIL, BILDTOOLS, SMARTARTTOOLS, DIAGRAMMTOOLS, ZEICHENTOOLS, TEXTTOOLS, KOPFFUSS, SERIENDRUCK]
