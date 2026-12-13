"""Der Zustand des Fensters „Indexeintrag festlegen“: Felder füllen, Teile nach den Optionen freigeben, den Eintrag lesen. Die Teile stehen in
``d.teile`` (``beschriftung_aufbau``)."""
from __future__ import annotations

from writer.hauptfenster import index_eintrag


def fuellen(d, vorschlag: str, marken: list[str], auswahl: bool) -> None:
    """Vorschlag und Textmarken eintragen; „Alles markieren“ nur mit markiertem Text."""
    t = d.teile
    t["haupt"].setText(vorschlag)
    t["marke"].addItems(list(marken))
    t["alle"].setEnabled(auswahl and bool(vorschlag))                   # nur mit markiertem Text: jede Stelle mit demselben Text


def auffrischen(d) -> None:
    """Teile je nach Option freigeben."""
    t = d.teile
    t["siehe"].setEnabled(t["r_siehe"].isChecked())
    hat_marken = t["marke"].count() > 0
    bereich = t["r_bereich"].isChecked() and hat_marken
    t["marke"].setEnabled(bereich); t["marke_titel"].setEnabled(bereich)
    t["r_bereich"].setEnabled(hat_marken)
    t["markieren"].setEnabled(bool(t["haupt"].text().strip()))


def eintrag(d):
    """Indexeintrag aus den Feldern."""
    t = d.teile
    return index_eintrag(t["haupt"].text().strip(), t["unter"].text().strip(), t["lesung"].text().strip(), t["lesung_unter"].text().strip(),
                         siehe=t["siehe"].text().strip() if t["r_siehe"].isChecked() else "",
                         marke=t["marke"].currentText() if t["r_bereich"].isChecked() else "",
                         fett=t["fett"].isChecked(), kursiv=t["kursiv"].isChecked())
