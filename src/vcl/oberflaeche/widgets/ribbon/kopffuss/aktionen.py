"""Aktionen der Knöpfe im Reiter „Kopf- und Fußzeile“: ruft die Befehle des Frameworks auf."""
from __future__ import annotations

from vcl.oberflaeche.widgets.dialoge.seite import optionen_fragen, tabstopp_fragen


class KopfFussAktionen:
    """Bedienaktionen des Reiters „Kopf- und Fußzeile“."""
    def fusszeileBearbeiten(self, k=None):
        """Bedienaktion »fusszeile Bearbeiten«."""
        self.w.edit_header_footer(False)

    def kopfFussSchliessen(self, k=None):
        """Bedienaktion »kopf Fuss Schliessen«."""
        fw = self._fw()
        if fw is not None:
            fw.schliessen()

    def kfWechseln(self, k=None):
        """Bedienaktion »kf Wechseln«."""
        fw = self._fw()
        if fw is not None:
            fw.wechseln()

    def kfVorige(self, k=None):
        """Bedienaktion »kf Vorige«."""
        fw = self._fw()
        if fw is not None:
            fw.springen(-1)

    def kfNaechste(self, k=None):
        """Bedienaktion »kf Naechste«."""
        fw = self._fw()
        if fw is not None:
            fw.springen(1)

    def kfVerknuepfen(self, k=None):
        """Bedienaktion »kf Verknuepfen«."""
        fw = self._fw()
        if fw is not None:
            fw.bearbeiter_verknuepfen()

    def kfTabstopp(self, k=None):
        """Seitenleistenfenster „Ausrichtungstabstopp“: Ausrichtung, Bezug, Füllzeichen; dann steht der Tabstopp an der Schreibmarke."""
        fw = self._fw()
        if fw is None or not fw.bearbeitung_aktiv():
            return
        antwort = tabstopp_fragen(self.w)
        if antwort is not None:
            fw.tabstopp_einfuegen(*antwort)

    def kfOptionen(self, k=None):
        """Seitenleistenfenster „Kopf- und Fußzeile“: unterschiedliche Seiten, Linie, Verknüpfung, Seitenzahl; auf Wunsch danach „Seite einrichten“."""
        fw = self._fw()
        if fw is None:
            return
        antwort = optionen_fragen(self.w, fw.optionen())
        if antwort is None:
            return
        neu, einrichten = antwort
        fw.optionen_uebernehmen(neu)
        if einrichten:
            fw.ausfuehren("seite_einrichten")

    def kopfVerknuepfen(self, k=None):
        """Bedienaktion »kopf Verknuepfen«."""
        fw = self._fw()
        if fw is not None:
            fw.verknuepfung_umschalten("kopf")

    def fussVerknuepfen(self, k=None):
        """Bedienaktion »fuss Verknuepfen«."""
        fw = self._fw()
        if fw is not None:
            fw.verknuepfung_umschalten("fuss")

    def ersteSeiteAnders(self, k=None):
        """Bedienaktion »erste Seite Anders«: schaltet um, danach lädt eine offene Kopf- oder Fußzeile neu (sie kann jetzt eine andere sein)."""
        fw = self._fw()
        if fw is not None:
            fw.optionen_setzen(not fw.erste_seite_anders(), fw.gerade_ungerade())

    def geradeUngerade(self, k=None):
        """„Gerade und ungerade Seiten sind unterschiedlich“: gerade Seiten bekommen eine eigene Kopf-/Fußzeile (zuerst eine Kopie der gewöhnlichen)."""
        fw = self._fw()
        if fw is not None:
            fw.gerade_ungerade_umschalten()
