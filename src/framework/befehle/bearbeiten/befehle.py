"""Befehle der Funktion „Bearbeiten“: Zwischenablage (einfügen, ausschneiden, kopieren) und Auswahl (alles, Tabelle ohne Rahmen, ähnliche Formatierung).

Der Editor kommt über den ``EditorPort`` herein; Meldungen gehen als Ereignis an den ``Melder``. Die Zwischenablage selbst (Formate, Bild) ist Sache der Oberfläche."""
from __future__ import annotations

from framework.schnittstellen.datentypen import Art, Ereignis
from framework.schnittstellen.anzeigeports import EditorPort
from framework.ereignisse import Melder


class BearbeitenBefehle:
    """Befehle des Bearbeiten-Menüs: Einfügen, Ausschneiden, Kopieren, Alles markieren."""
    def __init__(self, editor: EditorPort, melder: Melder):
        """Befehle über dem Editor-Port anlegen."""
        self._e = editor
        self._melder = melder

    def _melden(self, text: str, dauer_ms: int = 4000) -> None:
        """Meldung für die Oberfläche senden."""
        self._melder.melden(Ereignis(Art.MELDUNG, text, {"dauer_ms": dauer_ms}))

    # ---- Zwischenablage -----------------------------------------------------------------------------------------------------------
    def einfuegen(self) -> None:
        """Zwischenablage einfügen, auch in Kopf- und Fußzeilen."""
        kf = self._e._kf()
        if kf is not None:
            kf.feld.paste()
        else:
            self._e.einsetzen()

    def einfuegen_formatiert(self) -> None:
        """Mit der Formatierung der Zwischenablage einfügen (Fenster „Inhalte einfügen“)."""
        self._e.einsetzen()

    def ausschneiden(self) -> None:
        """Auswahl ausschneiden."""
        kf = self._e._kf()
        if kf is not None:
            kf.feld.cut()
        else:
            self._e.ausschneiden()

    def kopieren(self) -> None:
        """Auswahl kopieren."""
        kf = self._e._kf()
        if kf is not None:
            kf.feld.copy()
        else:
            self._e.kopieren()

    # ---- Auswahl ------------------------------------------------------------------------------------------------------------------
    def alles_markieren(self) -> None:
        """Gesamten Text markieren."""
        self._e.alles_waehlen()

    def tabelle_ohne_rahmen_waehlen(self) -> None:
        """Die nächste Tabelle ohne sichtbaren Rahmen (im Text nur gestrichelt angedeutet) ganz markieren."""
        if not self._e.tabelle_ohne_rahmen_waehlen():
            self._melden("Im Dokument gibt es keine Tabelle mit gestricheltem Rahmen.")

    def aehnliche_formatierung(self) -> None:
        """Alle Stellen mit derselben Zeichenformatierung wie an der Schreibmarke farbig hinterlegen; die erste wird markiert."""
        bereiche = self._e.aehnlich_formatiert()
        self._e.suchtreffer_setzen(bereiche)
        if bereiche:
            self._e.bereich_waehlen(*bereiche[0])
        self._melden(f"{len(bereiche)} Stelle(n) mit derselben Formatierung hervorgehoben.", 6000)
