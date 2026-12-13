"""Formatierung löschen des markierten Textobjekts (WordArt, Textfeld, Form): Start ▸ Formatierung löschen ruft ``ttSchlicht``, wenn ein
Textobjekt gewählt ist. Die übrigen Zeichenbefehle von Start wirken über ``objekt_texteingabe`` auf das Objekt."""
from __future__ import annotations


class TextToolsSchrift:
    """Formatierung löschen im Text des gewählten Objekts."""
    def ttSchlicht(self, k=None):
        """Formatierung löschen: Schrift, Auszeichnungen, Hervorhebung, Effekte, Liste und Absatzwerte zurück auf die Vorgabe der Vorlage."""
        self._wa_set(schrift=None, pt=None, fett=None, kursiv=None, unter=None, durch=None, hoch=None, tief=None, hervor=None, effekt=None,
                     liste=None, einzug=None, richtung=None, zeilenabstand=None, ausr=None, fuell=None, kontur=None, kontur_breite=None)
