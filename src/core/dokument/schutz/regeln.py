"""Was ein geschütztes Dokument zulässt. Die Bearbeitungssitzung fragt hier jede Operation und jeden fertigen Schritt ab."""
from __future__ import annotations

from core.dokument.dokument import Absatz, Rahmen, Tabelle

from .schutz import AENDERUNGEN, FORMULARE, FREI, KOMMENTARE, LESEN, Schutz

IMMER = ("Dokument ersetzen",)
DIREKT_FORMATIERT = ("Zeichenformat", "Absatzformat")
VORLAGEN_AENDERN = ("Formatvorlage", "Formatvorlage löschen", "Formatvorlage umbenennen")
ENTSCHEIDEN = ("Änderungen annehmen", "Änderungen ablehnen")
FORMULAR_SCHRITTE = ("Formularfeld", "Felder zurücksetzen")

MELDUNG = {LESEN: "Das Dokument ist schreibgeschützt.", KOMMENTARE: "In diesem Dokument sind nur Kommentare erlaubt.",
           FORMULARE: "In diesem Dokument lassen sich nur Formularfelder ausfüllen.",
           AENDERUNGEN: "Solange die Nachverfolgung geschützt ist, werden Änderungen nicht angenommen oder abgelehnt."}
MELDUNG_FORMAT = "Die Formatierung ist auf ausgewählte Formatvorlagen beschränkt."
MELDUNG_RUECKGAENGIG = "Schritte aus der Zeit vor dem Dokumentschutz lassen sich nicht rückgängig machen."


def operation_verboten(s: Schutz, name: str) -> str:
    """Vor der Operation. → Meldung, wenn sie nicht erlaubt ist, sonst leer."""
    if s.formate and (name in DIREKT_FORMATIERT or name in VORLAGEN_AENDERN):
        return MELDUNG_FORMAT
    if s.art == AENDERUNGEN and name in ENTSCHEIDEN:
        return MELDUNG[AENDERUNGEN]
    return ""


def _frei(block) -> bool:
    """Wahr, wenn der Block als frei bearbeitbar markiert ist."""
    return isinstance(block, Absatz) and bool(block.format.get(FREI))


def _nur_in_freien_absaetzen(dokument, schritt) -> bool:
    """Berührt der Schritt ausschließlich freigegebene Absätze (und fügt oder entfernt nur solche)?"""
    if not schritt.bloecke or not schritt.bereiche <= {"text", "format"}:
        return False
    for e in schritt.eintraege:
        if e[0] == "l" and any(isinstance(b, (Absatz, Tabelle, Rahmen)) and not _frei(b) for b in [*e[3], *e[4]]):
            return False
        if e[0] == "a" and e[2] == "format" and isinstance(e[1], Absatz) and bool(e[3].get(FREI)) != bool(e[4].get(FREI)):
            return False                                                  # die Freigabe selbst ändert man nur ohne Schutz
    for nummer in schritt.bloecke:
        f = dokument.finde(nummer)
        if f is not None and not _frei(f[3]):
            return False
    return True


def _fremde_vorlage(s: Schutz, schritt) -> bool:
    """Wahr, wenn der Schritt eine nicht erlaubte Vorlage verwendet."""
    for e in schritt.eintraege:
        if e[0] == "a" and e[2] == "format" and isinstance(e[1], Absatz):
            neu = e[4].get("vorlage", "")
            if neu != e[3].get("vorlage", "") and not s.erlaubt_vorlage(neu):
                return True
    return False


def schritt_verboten(s: Schutz, dokument, schritt) -> str:
    """Nach dem Schritt, vor seiner Übernahme. → Meldung, wenn er zurückgenommen werden muss, sonst leer."""
    if schritt.name in IMMER or not schritt.eintraege or schritt.bereiche <= {"meta"}:
        return ""
    if s.formate and _fremde_vorlage(s, schritt):
        return MELDUNG_FORMAT
    if s.art == FORMULARE and schritt.name not in FORMULAR_SCHRITTE:
        return MELDUNG[FORMULARE]
    if s.art == KOMMENTARE and schritt.name.startswith("Kommentar"):
        return ""
    if s.art in (LESEN, KOMMENTARE) and not _nur_in_freien_absaetzen(dokument, schritt):
        return MELDUNG[s.art]
    return ""
