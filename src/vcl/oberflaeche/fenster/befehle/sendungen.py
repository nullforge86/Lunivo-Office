"""Band „Sendungen“: Umschlag und Etiketten."""
from __future__ import annotations

from vcl.oberflaeche.widgets.dialoge.sendungen import EtikettenDialog, UmschlagDialog
import writer.serienbriefwerkzeuge.band as sendungen


class PruefenSendungen:
    """Befehle für Umschläge und Etiketten."""
    def _neues_blatt(self, titel: str):
        """Neues Dokument mit dem Titel anlegen."""
        self.w.new_document()
        t = self.w.current_tab()
        t.title = titel
        self.w._update_tab_titles()
        return t

    def umschlag(self, k=None):
        """Bedienaktion »umschlag«."""
        b = self.w.benutzerdaten()
        absender = "\n".join(x for x in (b["name"], b["strasse"], b["plz_ort"]) if x)
        d = UmschlagDialog(self.w, absender)
        if d.exec():
            t = self._neues_blatt("Umschlag")
            sendungen.umschlag_aufbauen(t.editor.kennung, d.format.currentText(), d.absender.toPlainText(), d.empfaenger.toPlainText())
            self.w.statusBar().showMessage(f"Umschlag im Format {d.format.currentText()} angelegt.", 5000)

    def umschlaege(self, k=None):
        """„Umschläge …“: die Seite der rechten Seitenleiste."""
        if self.w.sidebar.isHidden():
            self.w.toggle_sidebar()
        self.w.sidebar.zeige_umschlag()

    def etiketten(self, k=None):
        """Bedienaktion »etiketten«."""
        d = EtikettenDialog(self.w)
        if d.exec():
            t = self._neues_blatt("Etiketten")
            sendungen.etiketten_aufbauen(t.editor.kennung, d.bogen.currentText(), d.text.toPlainText(), d.gleich.currentIndex() == 0)
            self.w.statusBar().showMessage("Bogen angelegt.", 5000)

