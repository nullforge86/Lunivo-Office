"""Einfügen ▸ Wasserzeichen: die Galerie (eigene und voreingestellte Wasserzeichen), auch als Untermenü der Seitenfarbe."""
from __future__ import annotations

from PySide6.QtCore import Qt

from vcl.oberflaeche.widgets.bausteine.abstaende import WASSERZEICHEN_GALERIE_HOEHE
from vcl.oberflaeche.widgets.bausteine.farben import VORGABE_WASSERZEICHEN
from vcl.oberflaeche.widgets.menues.auswahl import RasterAuswahl
from vcl.oberflaeche.widgets.menues.vorschaubilder import plus_zeichner, wasserzeichen_vorschau, wasserzeichen_zeichner
from vcl.oberflaeche.widgets.dialoge.einfuegen import WasserzeichenDialog


class EinfuegenWasserzeichen:
    """Befehle „Wasserzeichen“ des Reiters „Einfügen“."""
    def _eigene_wasserzeichen(self) -> list[dict]:
        """Eigene Wasserzeichen (Text oder Bild) aus den Einstellungen."""
        import json
        try:
            d = json.loads(str(self.w.settings.get(self.EIGENE_WASSERZEICHEN, "") or "[]"))
        except ValueError:
            return []
        return [x for x in d if isinstance(x, dict) and (x.get("text") or x.get("bild"))] if isinstance(d, list) else []

    def menue_wasserzeichenKlappe(self):
        """Wasserzeichen wie in der Vorlage: „Benutzerdefiniert“ (eigene + Hinzufügen), „Voreinstellung“, darunter Einfügen … und Entfernen."""
        import json
        from PySide6.QtCore import QSize
        m = RasterAuswahl(self.w, titel="Benutzerdefiniertes Wasserzeichen", spalten=3, groesse=QSize(84, 112), beschriftet=True,
                          hoehe_max=WASSERZEICHEN_GALERIE_HOEHE)
        for i in range(self.EIGENE_ANZAHL):
            m.kachel(f"eigen{i}")
        m.kachel("neu", "Hinzufügen", plus_zeichner())
        m.abschnitt("Voreinstellung")
        for text, winkel in self.WASSERZEICHEN_VORGABEN:
            m.kachel(text, text, wasserzeichen_zeichner(text, winkel))
        for b in m.knoepfe.values():
            b.setCheckable(False)
        m.fuss("Wasserzeichen einfügen …", self.wasserzeichen, einrechnen=True)
        m.fuss("Wasserzeichen entfernen", lambda: self._wasserzeichen_setzen(None), einrechnen=True)

        def auffrischen():
            """Eigene Wasserzeichen zeigen."""
            eigene = self._eigene_wasserzeichen()
            for i in range(self.EIGENE_ANZAHL):
                b = m.knoepfe[f"eigen{i}"]
                b.setVisible(i < len(eigene))
                if i < len(eigene):
                    w = eigene[i]
                    name = w.get("text") or w.get("bild_name") or "Bild"
                    m.bild_setzen(f"eigen{i}", wasserzeichen_vorschau(w), name)
                    b.setText(b.fontMetrics().elidedText(name, Qt.ElideRight, 88))
            m.versetzen("neu", min(len(eigene), self.EIGENE_ANZAHL))          # „Hinzufügen“ steht neben den eigenen
            m.neu_messen()          # eigene Kacheln ändern die Höhe der rollenden Galerie

        def gewaehlt(schl: str):
            """Gewähltes Wasserzeichen anwenden."""
            if schl == "neu":
                d = WasserzeichenDialog(self.w, {"text": "VERTRAULICH", "winkel": -45, "transparenz": 50},
                                        self.ed.abschnitt_seite() if self.ed else None, str(self.w.settings.get("last_dir", "") or ""))
                if d.exec() and d.ergebnis():
                    neu = {k: v for k, v in d.ergebnis().items() if k != "abschnitt"}
                    eigene = [neu] + self._eigene_wasserzeichen()
                    self.w.settings.set(self.EIGENE_WASSERZEICHEN, json.dumps(eigene[:self.EIGENE_ANZAHL], ensure_ascii=False))
                    self._wasserzeichen_setzen(neu, d.bereich())
            elif schl.startswith("eigen"):
                eigene = self._eigene_wasserzeichen()
                i = int(schl[5:])
                if i < len(eigene):
                    self._wasserzeichen_setzen(dict(eigene[i]))
            else:
                winkel = dict(self.WASSERZEICHEN_VORGABEN)[schl]
                self._wasserzeichen_setzen({"text": schl, "farbe": VORGABE_WASSERZEICHEN, "winkel": winkel, "groesse_pt": 0, "transparenz": 50})
        m.aboutToShow.connect(auffrischen)
        m.gewaehlt.connect(gewaehlt)
        auffrischen()
        return m
