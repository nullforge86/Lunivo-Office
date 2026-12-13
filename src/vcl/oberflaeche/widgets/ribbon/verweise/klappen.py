"""Klappen (Pfeilmenüs) der Knöpfe im Reiter „Verweise“: Klappe „Inhaltsverzeichnis“ mit der Gliederungsebene des Absatzes."""
from __future__ import annotations

from writer.anbindung import inhaltsverzeichnis_ebenen
from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe


class VerweiseKlappen:
    """Aufklappmenüs des Reiters „Verweise“."""
    def menue_inhaltsverzeichnisKlappe(self):
        """Ebene 1–9 und Textkörper wie in der Vorlage. In Lunivo trägt die Ebene die Formatvorlage „Überschrift N“
        (Textkörper: „Standard“); das Inhaltsverzeichnis nimmt diese Absätze auf. Der Haken zeigt die Ebene am Zeiger."""
        m = MenueListe()
        lo, hi = inhaltsverzeichnis_ebenen()
        stufen = [*range(lo, hi + 1), 0]                                   # die Ebenen aus dem Kern, dann Textkörper (0)
        eintraege = [m.eintrag(_t("verweise.ebene").format(n) if n else _t("verweise.textkoerper"), lambda n=n: self.inhaltsEbene(None, n),
                               haken=False) for n in stufen]

        def auffrischen():
            """Aktuelle Gliederungsebene markieren."""
            fw = self._vw()
            jetzt = fw.gliederungsebene() if fw is not None else -1
            for n, a in zip(stufen, eintraege):
                a.setEnabled(fw is not None)
                a.setChecked(n == jetzt)
        m.aboutToShow.connect(auffrischen)
        return m
