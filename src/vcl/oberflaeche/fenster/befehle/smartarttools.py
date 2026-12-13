"""Befehle: Kontext-Reiter „SmartArt-Design“ für das SmartArt als freies Objekt (``vcl/oberflaeche/widgets/objektwerkzeuge/freiobjekte/frei_objekt.py``, Art ``smartart``).

Die Knoten stehen als Baum in den Daten (``core/objekte/smartart/``); die Befehle wirken auf den gewählten Knoten (``daten["auswahl"]``, gesetzt über
``smartartKnotenWaehlen`` oder die Mausbedienung). Zum Ausgrauen gibt es zu jedem Befehl mit Richtung einen eigenen Namen samt ``kann_…``.
Ein Baustein von ``Befehle`` (siehe ``kern/befehlsliste.py``)."""
from __future__ import annotations
from vcl.oberflaeche.widgets.objektwerkzeuge import freiobjekte as SW            # die Tür, die die SmartArt-Bedienung (befehl_form …) anbietet
from writer.objektwerkzeuge.smartart import katalog
from vcl.oberflaeche.widgets.objektwerkzeuge.freiobjekte import kann, aendern, knoten_waehlen, daten_der_auswahl


class SmartArtToolsBefehle:
    """Befehle des Reiters SmartArt-Tools."""
    def _sa(self) -> dict | None:
        """Daten des gewählten SmartArt-Objekts."""
        return daten_der_auswahl(self.ed) if self.ed else None

    def _sa_hinweis(self) -> bool:
        """Hinweis, zuerst ein SmartArt-Objekt zu wählen."""
        self.w.lbl_msg.setText("Bitte zuerst ein SmartArt-Objekt auswählen.")
        return False

    def _sa_tun(self, f, *args) -> bool:
        """SmartArt-Funktion auf das gewählte Objekt anwenden."""
        if self._sa() is None:
            return self._sa_hinweis()
        ok = getattr(SW, f)(self.ed, *args)
        self.w.band.aktualisieren()
        return ok

    # ---- Knoten wählen und beschriften ------------------------------------------------------------------------------------------------
    def smartartKnotenWaehlen(self, k=None, ident=None):
        """Knoten wählen (``smartartKnotenWaehlen:["k2"]``; ohne Id: Auswahl aufheben). Zeichnet nicht neu."""
        return knoten_waehlen(self.ed, ident) if self._sa() is not None else self._sa_hinweis()

    def smartartKnotenText(self, k=None, ident=None, text=""):
        """Den Text eines Knotens setzen (Eintippen im Knoten)."""
        return self._sa_tun("knoten_text_setzen", ident, text)

    # ---- SmartArt-Design -------------------------------------------------------------------------------------------------------------------
    def smartartFormEinfuegen(self, k=None, wie="nach"):
        """„Form einfügen“: ``nach`` | ``vor`` | ``unter`` | ``ueber`` | ``assistent`` relativ zum gewählten Knoten (ohne Auswahl: hinter den letzten);
        der neue Knoten wird gewählt."""
        return self._sa_tun("befehl_form", wie)

    def smartartLevel(self, k=None, richtung="erhoehen"):
        """„Level erhöhen“ (``erhoehen``) / „Level reduzieren“ (``reduzieren``): der gewählte Knoten samt Unterknoten."""
        return self._sa_tun("befehl_level", richtung)

    def smartartLevelErhoehen(self, k=None):
        """Bedienaktion »smartart Level Erhoehen«."""
        return self.smartartLevel(k, "erhoehen")

    def smartartLevelReduzieren(self, k=None):
        """Bedienaktion »smartart Level Reduzieren«."""
        return self.smartartLevel(k, "reduzieren")

    def smartartVerschieben(self, k=None, richtung="vor"):
        """„Vorwärts“ (``vor``) / „Rückwärts“ (``zurueck``): den Knoten unter seinen Geschwistern verschieben."""
        return self._sa_tun("befehl_verschieben", richtung)

    def smartartVorwaerts(self, k=None):
        """Bedienaktion »smartart Vorwaerts«."""
        return self.smartartVerschieben(k, "vor")

    def smartartRueckwaerts(self, k=None):
        """Bedienaktion »smartart Rueckwaerts«."""
        return self.smartartVerschieben(k, "zurueck")

    def smartartAufzaehlung(self, k=None):
        """„Aufzählungszeichen einfügen“: ein Aufzählungspunkt „Text“ unter dem gewählten Knoten."""
        return self._sa_tun("befehl_aufzaehlung")

    def smartartRechtsLinks(self, k=None):
        """„Layout von rechts nach links“ umschalten (``rtl``); Zustand: ``an_smartartRechtsLinks``."""
        d = self._sa()
        if d is None:
            return self._sa_hinweis()
        ok = aendern(self.ed, **({"rtl": None} if d.get("rtl") else {"rtl": True}))
        self.w.band.aktualisieren()
        return ok

    def an_smartartRechtsLinks(self) -> bool:
        """Schaltzustand von »smartart Rechts Links«: Wahr, wenn eingeschaltet."""
        return bool((self._sa() or {}).get("rtl"))

    def smartartHierarchie(self, k=None, art="standard"):
        """Organigramm-Variante: ``standard`` | ``beide`` | ``haengend_links`` | ``haengend_rechts`` (nur bei den Layouts Organigramm/Hierarchie)."""
        if self._sa() is None:
            return self._sa_hinweis()
        if not kann(self.ed, "hierarchie") or art not in dict(katalog().hierarchien):
            return False
        ok = aendern(self.ed, hierarchie=None if art == "standard" else art)
        self.w.band.aktualisieren()
        return ok

    def smartartStil(self, k=None, nr=1, farben=None):
        """Formenstil 0 bis 4 (``SA.STILE``: Flach, Einfach, Hell, Kräftig, 3D); ``farben``: dazu die Farbserie dieses Namens (``katalog().farben``)."""
        if self._sa() is None:
            return self._sa_hinweis()
        serie = {"farben": farben} if farben in katalog().farben else {}
        ok = aendern(self.ed, stil=max(0, min(int(nr), len(katalog().stile) - 1)), **serie)
        self.w.band.aktualisieren()
        return ok

    def smartartLayout(self, k=None, name=None):
        """Layout wechseln (Schlüssel aus ``SA.LAYOUTS``); Knoten und Farben bleiben."""
        if self._sa() is None:
            return self._sa_hinweis()
        if name not in katalog().layouts:
            return False
        ok = aendern(self.ed, layout=name)
        self.w.band.aktualisieren()
        return ok

    # ---- Zustände zum Ausgrauen -------------------------------------------------------------------------------------------------------------
    def _sa_kann(self, was, richtung="") -> bool:
        """Wahr, wenn die Aktion in der Richtung möglich ist."""
        return bool(self.ed) and kann(self.ed, was, richtung)

    def kann_smartartKnotenWaehlen(self) -> bool:
        """Wahr, wenn »smartart Knoten Waehlen« derzeit möglich ist."""
        return self._sa() is not None

    def kann_smartartFormEinfuegen(self) -> bool:
        """Wahr, wenn »smartart Form Einfuegen« derzeit möglich ist."""
        return self._sa() is not None

    def kann_smartartAufzaehlung(self) -> bool:
        """Wahr, wenn »smartart Aufzaehlung« derzeit möglich ist."""
        return self._sa_kann("knoten")

    def kann_smartartLevelErhoehen(self) -> bool:
        """Wahr, wenn »smartart Level Erhoehen« derzeit möglich ist."""
        return self._sa_kann("level", "erhoehen")

    def kann_smartartLevelReduzieren(self) -> bool:
        """Wahr, wenn »smartart Level Reduzieren« derzeit möglich ist."""
        return self._sa_kann("level", "reduzieren")

    def kann_smartartVorwaerts(self) -> bool:
        """Wahr, wenn »smartart Vorwaerts« derzeit möglich ist."""
        return self._sa_kann("verschieben", "vor")

    def kann_smartartRueckwaerts(self) -> bool:
        """Wahr, wenn »smartart Rueckwaerts« derzeit möglich ist."""
        return self._sa_kann("verschieben", "zurueck")

    def kann_smartartHierarchie(self) -> bool:
        """Wahr, wenn »smartart Hierarchie« derzeit möglich ist."""
        return self._sa_kann("hierarchie")

    def kann_smartartRechtsLinks(self) -> bool:
        """Wahr, wenn »smartart Rechts Links« derzeit möglich ist."""
        return self._sa() is not None

    def kann_smartartStil(self) -> bool:
        """Wahr, wenn »smartart Stil« derzeit möglich ist."""
        return self._sa() is not None
