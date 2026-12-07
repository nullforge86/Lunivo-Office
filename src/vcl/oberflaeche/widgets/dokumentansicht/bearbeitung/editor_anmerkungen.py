"""Kommentare und Änderungsverfolgung im Editor: Markup, Verfolgen, Bearbeiter, Kommentare anlegen, ändern und löschen, Änderungen annehmen und ablehnen.

``AnmerkungenTeil`` ist ein Teil von ``KernEditor`` (``kern_editor.py``). Die Sprünge zu Bereichen (``_springe``) nutzen auch die Fuß- und Endnoten."""
from __future__ import annotations

from writer import hauptfenster as _dokumente
from writer.funktionen import bearbeiten as _bearbeiten
from writer.werte import Bereich
from vcl.oberflaeche.widgets.menues.dropdown import MenueListe


class AnmerkungenTeil:
    """Kommentare und nachverfolgte Änderungen im Editor."""
    @property
    def kommentare(self) -> dict:
        """Kommentare des Dokuments."""
        return _bearbeiten.dok_kommentare(self.kennung)

    # ---- Bereiche im Text ------------------------------------------------------------------------------------------------------------------
    def _bereiche_offsets(self, bereiche, wert) -> list:
        """Die ``bereiche`` als Liste von {"von", "bis", "wert"} mit Stellen im Rohtext (Absätze durch ein Zeichen getrennt)."""
        k = self.kennung
        return [{"von": _bearbeiten.stelle_im_text(k, b.anker), "bis": _bearbeiten.stelle_im_text(k, b.kopf), "wert": w, "auswahl": b}
                for b in bereiche for w in [wert(self._format_bei(b.anker))]]

    def _format_bei(self, pos) -> dict:
        """Zeichenformat an der Position."""
        return _bearbeiten.lauf_format_bei(self.kennung, pos)

    def _springe(self, bereiche: list, delta: int):
        """Wählt den nächsten (``delta`` 1) oder vorigen (-1) Bereich hinter bzw. vor der Schreibmarke (mit Umlauf); ``None``, wenn es keinen gibt."""
        if not bereiche:
            return None
        pos = self.auswahl_grenzen()[1 if delta > 0 else 0]
        if delta > 0:
            ziel = next((b for b in bereiche if b["von"] >= pos), bereiche[0])
        else:
            ziel = next((b for b in reversed(bereiche) if b["bis"] <= pos or b["von"] < pos), bereiche[-1])
        self.bereich_waehlen(ziel["von"], ziel["bis"])
        return ziel

    # ---- Markup und Verfolgen ------------------------------------------------------------------------------------------------------------
    def _markup_vorgabe(self) -> dict:
        """Der Markup-Filter des Dokuments (Zustand im Framework)."""
        return dict(_dokumente.markup_filter(self.kennung))

    @property
    def markup(self) -> bool:
        """Wahr, wenn Änderungen angezeigt werden."""
        return _dokumente.markup_an(self.kennung)

    def markup_setzen(self, an: bool) -> None:
        """Markup zeigen oder ausblenden: das Framework hält den Zustand, die Ansicht folgt auf dessen Meldung."""
        _dokumente.markup_setzen(self.kennung, bool(an))

    def _im_framework_anzeige(self, kennung: int) -> None:
        """Auf geänderte Anzeige reagieren."""
        if kennung == self.kennung:
            self.ansicht.markup_setzen(_dokumente.markup_an(self.kennung))
            self.zusatzGeaendert.emit()

    @property
    def verfolgen(self) -> bool:
        """Wahr, wenn Änderungen verfolgt werden."""
        return _bearbeiten.nachverfolgen(self.kennung)

    def verfolgen_setzen(self, an: bool) -> None:
        """Nachverfolgung schalten."""
        _bearbeiten.nachverfolgen_setzen(self.kennung, bool(an))
        self.zusatzGeaendert.emit()

    def bearbeiter_melden(self) -> None:
        """Den Namen des Bearbeiters (Einstellungen) ans Framework geben: er steht an Änderungen und Kommentaren, die das Framework ausführt."""
        angaben = self.autor() if callable(getattr(self, "autor", None)) else ("", "")
        _dokumente.bearbeiter_setzen(self.kennung, angaben[0] if angaben else "")

    def vor_aenderung(self) -> None:
        """Vor jeder Änderung: Bearbeiter und Zeit für nachverfolgte Änderungen und Kommentare setzen."""
        angaben = self.autor() if callable(getattr(self, "autor", None)) else ("", "")
        autor = angaben[0] if angaben else ""
        _bearbeiten.bearbeiter_stempeln(self.kennung, autor)
        _dokumente.bearbeiter_setzen(self.kennung, autor)

    # ---- Kommentare ------------------------------------------------------------------------------------------------------------------------
    def kommentar_bereiche(self) -> list:
        """Textbereiche der Kommentare."""
        return self._bereiche_offsets(_bearbeiten.dok_bereiche_mit(self.kennung, "kommentar"), lambda f: f.get("kommentar"))

    def kommentar_neu(self, text: str):
        """Kommentiert die Auswahl (ohne Auswahl das Wort an der Schreibmarke); gibt die Kommentar-Id zurück, ``None`` wenn es nicht geht."""
        angaben = self.autor() if callable(getattr(self, "autor", None)) else ("", "")
        ergebnis = []

        def f() -> bool:
            """Kommentar einfügen und Kennung merken."""
            kid = _bearbeiten.aenderung_kommentar_einfuegen(self.kennung, text, angaben[0] if angaben else "", angaben[1] if len(angaben) > 1 else "")
            if kid is not None:
                ergebnis.append(kid)
            return kid is not None
        if not self.ansicht._befehl(f):
            return None
        self.zusatzGeaendert.emit()
        return ergebnis[0] if ergebnis else None

    def kommentar_text_setzen(self, kid: int, text: str) -> None:
        """Kommentartext ändern."""
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_kommentar_aendern(self.kennung, kid, text=text))
        self.zusatzGeaendert.emit()

    def kommentar_geloest(self, kid: int, geloest: bool) -> None:
        """Kommentar als erledigt markieren."""
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_kommentar_aendern(self.kennung, kid, geloest=geloest))
        self.zusatzGeaendert.emit()

    def kommentar_loeschen(self, kid: int | None = None) -> None:
        """Kommentar löschen."""
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_kommentar_loeschen(self.kennung, kid))
        self.zusatzGeaendert.emit()

    def kommentare_alle_loeschen(self) -> None:
        """Alle Kommentare löschen."""
        self.kommentar_loeschen(None)

    def kommentar_springen(self, delta: int):
        """Zum nächsten Kommentar springen."""
        return self._springe(self.kommentar_bereiche(), delta)

    def kommentar_am_cursor(self):
        """Kommentar an der Schreibmarke."""
        p = self.schreibmarke()
        for b in self.kommentar_bereiche():
            if b["von"] <= p <= b["bis"]:
                return int(b["wert"])
        return None

    # ---- Nachverfolgte Änderungen ----------------------------------------------------------------------------------------------------------
    def aenderungen(self) -> list:
        """Die nachverfolgten Änderungen: {"von", "bis", "wert" ("ins"/"del"), "autor", "datum"}."""
        aus = []
        for b in self._bereiche_offsets(_bearbeiten.dok_aenderungsbereiche(self.kennung), lambda f: (f["aenderung"], f.get("autor", ""), f.get("datum", ""))):
            art, autor, datum = b["wert"]
            aus.append({"von": b["von"], "bis": b["bis"], "wert": art, "autor": autor, "datum": datum})
        return aus

    def aenderung_am_cursor(self):
        """Änderung an der Schreibmarke."""
        p, q = self.auswahl_grenzen()
        return next((b for b in self.aenderungen() if b["von"] <= p < b["bis"] or (q > b["von"] and p < b["bis"])), None)

    def aenderung_springen(self, delta: int):
        """Zur nächsten Änderung springen."""
        return self._springe(self.aenderungen(), delta)

    def aenderung_annehmen(self, b: dict, annehmen: bool = True) -> None:
        """Änderung annehmen oder ablehnen."""
        bereich = Bereich(_bearbeiten.stelle_von(self.kennung, b["von"]), _bearbeiten.stelle_von(self.kennung, b["bis"]))
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_aenderungen_entscheiden(self.kennung, annehmen, bereich))
        self.zusatzGeaendert.emit()

    def alle_aenderungen(self, annehmen: bool) -> int:
        """Alle Änderungen annehmen oder ablehnen."""
        n = len(self.aenderungen())
        self.ansicht._befehl(lambda: _bearbeiten.aenderung_aenderungen_entscheiden(self.kennung, annehmen))
        self.zusatzGeaendert.emit()
        return n

    def aenderung_sichtbar(self, b: dict) -> bool:
        """Ob eine Änderung zum gewählten Markup gehört (Bearbeiter, Tag)."""
        f = self._markup_vorgabe()
        if not f["einfuegungen"]:
            return False
        if f["bearbeiter"] is not None and b["autor"] not in f["bearbeiter"]:
            return False
        return f["zeit"] is None or b["datum"][:10] == f["zeit"]

    def angezeigte_aenderungen(self, annehmen: bool) -> int:
        """Angezeigte Änderungen annehmen oder ablehnen."""
        n = 0
        for b in reversed(self.aenderungen()):
            if self.aenderung_sichtbar(b):
                self.aenderung_annehmen(b, annehmen)
                n += 1
        return n

    # ---- Sprechblasen ------------------------------------------------------------------------------------------------------------------
    def blasen_setzen(self, konfig: dict | None, schrift: str = "mittel") -> None:
        """Einstellungen der Sprechblasen im Seitenrand (``sprechblasen.konfig_lesen``) übernehmen und neu setzen."""
        a = self.ansicht
        a.blasen_konfig, a.blasen_schrift = konfig, schrift
        a.blasen_hook = self._blase_aktion
        a._groesse_setzen()
        a.update()

    def _blase_aktion(self, art: str, kid: int, pos) -> None:
        """Aktion aus einer Sprechblase ausführen."""
        if art == "bearbeiten":
            self.kommentar_bearbeiten(kid)
            return
        k = self.kommentare.get(kid, {})
        geloest = bool(k.get("geloest"))
        m = MenueListe(self.ansicht)
        m.eintrag("Bearbeiten", lambda: self.kommentar_bearbeiten(kid))
        m.eintrag("Wieder öffnen" if geloest else "Als gelöst markieren", lambda: self.kommentar_geloest(kid, not geloest))
        m.trenner()
        m.eintrag("Löschen", lambda: self.kommentar_loeschen(kid))
        m.exec(pos)

    def kommentar_bearbeiten(self, kid: int) -> None:
        """Fragt den neuen Text des Kommentars und setzt ihn."""
        from PySide6.QtWidgets import QInputDialog
        alt = self.kommentare.get(kid, {}).get("text", "")
        text, ok = QInputDialog.getMultiLineText(self.ansicht, "Kommentar bearbeiten", "Kommentar:", alt)
        if ok:
            self.kommentar_text_setzen(kid, text)
            self.zusatzGeaendert.emit()
