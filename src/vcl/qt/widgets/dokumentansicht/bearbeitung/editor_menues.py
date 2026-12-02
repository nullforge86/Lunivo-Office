"""Rechtsklickmenü und Minileiste am Editor: was sich einsetzen lässt, Minileiste über der Auswahl, Kontextmenü an der Stelle."""
from __future__ import annotations


class MenueTeil:
    def kann_einsetzen(self) -> bool:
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
        from vcl.qt.widgets.bausteine.symbole.bauteile.leisten import menue_bauen
        if self.objekt_gewaehlt() is not None:
            from vcl.qt.widgets.bausteine.symbole.bauteile.leisten import objektmenue_bauen
            m = objektmenue_bauen(self, self.fenster)
        else:
            m = menue_bauen(self, self.fenster)
            if callable(self.kontext_hook):
                self.kontext_hook(m, self.schreibmarke())
        if callable(self.mini_hook) and not self.nur_lesen() and self.objekt_art() not in ("diagramm", "smartart"):     # dort gilt das Objektmenü, nicht die Textleiste
            self.mini_hook(self, pos, True, m.sizeHint())
        m.exec(pos)
        m.deleteLater()
        if callable(self.mini_hook):
            self.mini_hook(None, None)
