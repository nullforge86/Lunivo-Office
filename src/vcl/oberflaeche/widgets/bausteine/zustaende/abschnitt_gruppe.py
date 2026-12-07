"""Aufklappbare Abschnitte als Gruppe: höchstens einer ist offen.

    EinzelOffen(abschnitt_a, abschnitt_b, …)      # Abschnitt = ``texteffekt_dialog.Abschnitt`` (Pfeilknopf ``knopf``, ``toggled``)
    gruppe.schliesse_alle()                        # alle zuklappen (ohne Rückmeldung nach außen)

Beim Aufklappen eines Abschnitts (``knopf.toggled``) klappt die Gruppe die anderen zu. Zuklappen ändert die anderen nicht.
Die Gruppe merkt sich nichts außer den Abschnitten; wer sie anlegt, hält sie (z. B. als Attribut).
"""
from __future__ import annotations


class EinzelOffen:
    """Sorgt dafür, dass nur ein Abschnitt der Gruppe offen ist."""
    def __init__(self, *abschnitte) -> None:
        """Baut EinzelOffen auf."""
        self._abschnitte = list(abschnitte)
        for a in self._abschnitte:
            a.knopf.toggled.connect(lambda an, a=a: self._geoeffnet(a) if an else None)

    def _geoeffnet(self, offen) -> None:
        """Andere Abschnitte schließen."""
        for a in self._abschnitte:
            if a is not offen and a.knopf.isChecked():
                a.knopf.setChecked(False)

    def schliesse_alle(self) -> None:
        """Alle Abschnitte schließen."""
        for a in self._abschnitte:
            if a.knopf.isChecked():
                a.knopf.setChecked(False)
