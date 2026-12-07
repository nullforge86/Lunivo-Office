"""Abschnitte für die Dokumentensuche: aus den Absätzen eines Dokuments durchsuchbare Stücke mit Titel bilden."""
from __future__ import annotations

MAX_ABSCHNITT = 1500                     # Zeichen je Abschnitt; längere werden an Absatzgrenzen geteilt
MIN_ABSCHNITT = 40                       # kürzere Stücke werden dem vorigen Abschnitt angehängt


def abschnitte_bilden(zeilen) -> tuple[tuple[str, str], ...]:
    """Aus ``(ebene, text)`` je Absatz (ebene > 0 = Überschrift) die Abschnitte ``(titel, text)``: ein neuer Abschnitt beginnt bei jeder Überschrift
    und wird bei zu großer Länge an Absatzgrenzen geteilt; sehr kurze Reste hängen am Vorgänger."""
    aus: list[list] = []
    titel, teile, laenge = "Anfang", [], 0

    def abschliessen() -> None:
        """Gesammelte Teile als einen Abschnitt abschließen."""
        nonlocal teile, laenge
        text = "\n".join(teile).strip()
        if text:
            if aus and len(text) < MIN_ABSCHNITT and aus[-1][0] == titel:
                aus[-1][1] += "\n" + text
            else:
                aus.append([titel, text])
        teile, laenge = [], 0

    for ebene, text in zeilen:
        text = (text or "").strip()
        if not text:
            continue
        if ebene:
            abschliessen()
            titel = text[:120]
            teile.append(text)                         # die Überschrift gehört auch in den durchsuchbaren Text
            laenge = len(text)
            continue
        if len(text) > MAX_ABSCHNITT:                  # ein einzelner sehr langer Absatz: für sich, am Satzende oder Leerzeichen geteilt
            abschliessen()
            while len(text) > MAX_ABSCHNITT:
                schnitt = max(text.rfind(". ", 0, MAX_ABSCHNITT), text.rfind(" ", 0, MAX_ABSCHNITT), MAX_ABSCHNITT // 2) + 1
                teile.append(text[:schnitt].strip())
                abschliessen()
                text = text[schnitt:].strip()
        if laenge + len(text) > MAX_ABSCHNITT:
            abschliessen()
        teile.append(text); laenge += len(text)
    abschliessen()
    return tuple((t, x) for t, x in aus)
