"""Die Nadel im Kopf der Seitenleistenfelder: angeheftet bleibt die Seitenleiste offen, gelöst schließt sie sich beim Klick ins Dokument.
Sie wirkt auf das Feld mit der Eigenschaft ``anheftung``; Symbole und Text stehen in ``ressourcen/daten/seitenleiste.json``."""
from __future__ import annotations

from collections.abc import Callable

from PySide6.QtCore import QEvent, QObject
from PySide6.QtWidgets import QAbstractButton, QWidget

from vcl.oberflaeche.widgets.bausteine.abstaende import ICON_NORMAL
from vcl.oberflaeche.widgets.bausteine.skalierung import lade, text as _t
import vcl.oberflaeche.widgets.bausteine.symbole as symbole


def anheft_nadel(bauen: Callable[[str, str], QAbstractButton]) -> QAbstractButton:
    """``bauen(symbol, hinweis)`` liefert den Kopfzeilenknopf des Rahmens; hier kommen Zustand und Wirkung dazu."""
    daten = lade("seitenleiste")["nadel"]
    taste = bauen(daten["symbol_an"], _t(daten["text"]))
    taste.setCheckable(True)
    taste.clicked.connect(lambda an: _umschalten(taste, an))
    taste.installEventFilter(_Anschluss(taste))
    return taste


def _anheftbar(w: QWidget) -> QWidget | None:
    """Die anheftbare Seitenleiste, in der ``w`` steht: das Feld mit der Eigenschaft ``anheftung`` (``None``: ein Feld ohne Nadel)."""
    while w is not None and not hasattr(w, "anheftung"):
        w = w.parentWidget()
    return w


def _zeigen(taste: QAbstractButton, angeheftet: bool, moeglich: bool) -> None:
    """Zustand der Anheftnadel anzeigen."""
    daten = lade("seitenleiste")["nadel"]
    taste.setChecked(angeheftet)
    taste.setEnabled(moeglich)
    taste.setIcon(symbole.symbolbild(daten["symbol_an" if angeheftet else "symbol_aus"], ICON_NORMAL))


def _umschalten(taste: QAbstractButton, an: bool) -> None:
    """Anheften oder lösen."""
    feld = _anheftbar(taste)
    if feld is not None and feld.anheftung is not None:
        feld.anheftung.anheften_setzen(an)
        _zeigen(taste, an, True)


class _Anschluss(QObject):
    """Beim Anzeigen: außerhalb einer anheftbaren Seitenleiste verschwindet die Nadel, sonst zeigt sie den Stand."""

    def eventFilter(self, taste, e) -> bool:
        """Fängt Ereignisse der überwachten Objekte ab."""
        if e.type() == QEvent.Show:
            feld = _anheftbar(taste)
            if feld is None:
                taste.hide()
            elif feld.anheftung is not None:                    # ``None``: die Seitenleiste wird gerade erst aufgebaut
                _zeigen(taste, feld.anheftung.angeheftet, not feld.anheftung.schwebt)
        return False
