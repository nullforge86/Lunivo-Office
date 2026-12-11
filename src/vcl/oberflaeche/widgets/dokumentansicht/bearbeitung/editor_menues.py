"""Rechtsklickmenü und Minileiste am Editor: was sich einsetzen lässt, Minileiste über der Auswahl, Kontextmenü an der Stelle."""
from __future__ import annotations
from vcl.oberflaeche.widgets.kontextmenues import menue_bauen, objektmenue_bauen
from vcl.oberflaeche.widgets.menues.dropdown import menue_lage


class MenueTeil:
    """Kontextmenüs des Editors."""
    def kann_einsetzen(self) -> bool:
        """Wahr, wenn »einsetzen« derzeit möglich ist."""
        from PySide6.QtGui import QGuiApplication
        m = QGuiApplication.clipboard().mimeData()
        return m is not None and (m.hasText() or m.hasImage() or m.hasFormat("application/x-lunivo-ausschnitt") or m.hasHtml())

    def mini_zeigen(self, pos) -> None:
        """Minileiste über der Auswahl (nach dem Auswählen mit der Maus)."""
        if callable(self.mini_hook) and not self.nur_lesen():
            self.mini_hook(self, pos)

    def kontextmenue_zeigen(self, pos) -> None:
        """Das Rechtsklickmenü an der Stelle zeigen (Text, Tabelle oder gewähltes Objekt); die Schreibhilfe ergänzt Vorschläge, die Minileiste steht daneben."""
        if self.fenster is None:
            return
        if self.objekt_gewaehlt() is not None:
            m = objektmenue_bauen(self, self.fenster)
        else:
            m = menue_bauen(self, self.fenster)
            if callable(self.kontext_hook):
                self.kontext_hook(m, self.schreibmarke())
        if callable(self.mini_hook) and not self.nur_lesen() and self.objekt_art() not in ("diagramm", "smartart"):     # dort gilt das Objektmenü, nicht die Textleiste
            self.mini_hook(self, pos, True, m.sizeHint())
        m.exec(menue_lage(pos, m.sizeHint()).topLeft())          # dieselbe Lage, nach der sich die Minileiste richtet
        m.deleteLater()
        if callable(self.mini_hook):
            self.mini_hook(None, None)                            # Menü zu: die Leiste geht mit, außer der Klick lag in ihr
