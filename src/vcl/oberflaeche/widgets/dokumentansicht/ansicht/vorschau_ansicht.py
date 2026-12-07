"""Vorschau im Dokumentfenster: statt des Dokuments steht eine schreibgeschützte Zeichenfläche mit einer abgeleiteten Fassung da — der Brief eines
Datensatzes (Seriendruck-Vorschau) oder das Original ohne die verfolgten Änderungen. Das Dokument selbst bleibt unverändert.

    zeigen(tab, kennung, art)   → Vorschau mit dem Nebendokument ``kennung`` zeigen (oder ersetzen); art "serien" oder "original"
    beenden(tab)                → wieder das Dokument zeigen
    aktiv(tab, art=None)        → True, solange eine Vorschau (dieser Art) steht
"""
from __future__ import annotations
from vcl.oberflaeche.widgets.dokumentansicht.ansicht.dokument_ansicht import DokumentAnsicht
from writer.funktionen import ansicht as AN


def aktiv(tab, art: str | None = None) -> bool:
    """Wahr, wenn eine Vorschauansicht läuft."""
    return getattr(tab, "_vorschau_ansicht", None) is not None and art in (None, getattr(tab, "_vorschau_art", None))


def zeigen(tab, kennung: int, art: str = "serien") -> None:
    """``kennung``: ein Nebendokument des Frameworks; die Vorschau gibt es beim Beenden wieder frei."""
    beenden(tab)
    v = DokumentAnsicht(kennung)
    v.setReadOnly(True)
    v.zoom_setzen(tab.editor.zoom)
    tab._vorschau_ansicht, tab._vorschau_art = v, art
    tab.takeWidget()
    tab.setWidget(v)


def beenden(tab) -> None:
    """Vorschauansicht beenden."""
    v = getattr(tab, "_vorschau_ansicht", None)
    if v is None:
        return
    tab._vorschau_ansicht = None
    tab.takeWidget()
    v._blink.stop()                                    # die Ansicht fragt nichts mehr ab, bevor ihr Nebendokument freigegeben wird
    v.deleteLater()
    AN.vorschau_schliessen(v.kennung)
    tab.setWidget(tab.editor.ansicht)
    tab.editor.ansicht.show()
    tab.editor.fokus_setzen()
