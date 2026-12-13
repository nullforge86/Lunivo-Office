"""Formatvorlagen und Dokumentdesign am Editor: Vorgabe aus der Auswahl, Abgleich mit dem Katalog, Tastenkombinationen, Design."""
from __future__ import annotations

from writer.funktionen import bearbeiten as _bearbeiten
from writer.formatierungswerkzeuge.formatvorlagen import formatvorlage_abgleichen, formatvorlage_aus_auswahl
from writer.anbindung import liste_als_text
from writer.formatierungswerkzeuge.formatvorlagen import namen, definition


class FormatvorlagenTeil:
    """Formatvorlagen im Editor."""
    def stil_aus_auswahl(self) -> dict:
        """Die Werte des Absatzes an der Schreibmarke als Vorgabe für „Neue Formatvorlage“ (aus dem Framework; die Liste ergänzt der Editor)."""
        werte = dict(formatvorlage_aus_auswahl(self.kennung))
        spec = _bearbeiten.liste_spec(self.kennung)              # die Liste des Absatzes, auch wenn ein Objekt gewählt ist
        if spec:
            werte["liste"] = liste_als_text(spec)
        return {k: v for k, v in werte.items() if v not in (None, "", 0, 0.0, False)}

    def stil_neu_anwenden(self, name: str) -> None:
        """Nach dem Ändern einer Vorlage im Katalog: das Dokument übernimmt die neue Definition (über das Framework)."""
        formatvorlage_abgleichen(self.kennung, name)

    def stil_entfernen(self, name: str) -> None:
        """Formatvorlage entfernen."""
        if _bearbeiten.dok_vorlage_vorhanden(self.kennung, name):
            self.ansicht._befehl(lambda: _bearbeiten.aenderung_vorlage_loeschen(self.kennung, name))

    def stil_tasten(self) -> None:
        """Tastenkombinationen der Formatvorlagen (``taste`` im Katalog) auf der Zeichenfläche setzen."""
        from PySide6.QtGui import QKeySequence, QShortcut
        for k in getattr(self, "_stil_kuerzel", []):
            k.setParent(None)
            k.deleteLater()
        self._stil_kuerzel = []
        for name in namen():
            taste = definition(name).get("taste")
            if taste:
                sc = QShortcut(QKeySequence(taste), self.ansicht)
                sc.activated.connect(lambda n=name: self.formatvorlage_anwenden(n))
                self._stil_kuerzel.append(sc)

    def designschriften(self) -> tuple[str, str]:
        """Die Schriften des Dokumentdesigns: (Überschriften, Textkörper) — für die Schriftklappe."""
        return tuple(_bearbeiten.dok_designschriften(self.kennung))

    def design_anwenden(self, text_schrift: str | None, kopf_schrift: str | None, farbe: str | None) -> None:
        """Dokumentdesign (Entwurf ▸ Design): Schrift des Fließtextes, Schrift und Farbe der Überschriften — über die Formatvorlagen des Dokuments."""
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_design_anwenden(self.kennung, text_schrift, kopf_schrift, farbe))
