"""Der Zustand der Seite „XML-Struktur“: die angefügten Schemas des Dokuments."""
from __future__ import annotations

from vcl.oberflaeche.widgets.bausteine.skalierung import text as _t
from writer.funktionen.xml_struktur import schemadokument

from .anschluss import bibliothek


def nachziehen(seite) -> None:
    """Anzeige an das Dokument angleichen."""
    eigen = seite.daten["seite"]
    ed = seite.fenster.current_editor()
    seite.teile["oeffnen"].setEnabled(ed is not None)
    uris = schemadokument.dokument_schemas(ed.kennung) if ed is not None else ()
    namen = {s.uri: s.anzeige for s in bibliothek(seite.fenster)}
    zeilen = (_t(eigen["angefuegt"]), *(_t(eigen["aufzaehlung"]).format(namen.get(u, u)) for u in uris))
    seite.teile["stand"].setText("\n".join(zeilen) if uris else _t(eigen["kein_schema"]))
