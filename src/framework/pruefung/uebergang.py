"""Übergangsliste: Module, die noch gegen die Richtungstabelle (``architektur.py``) verstoßen und noch nicht umgestellt sind.

Diese Liste darf nur kleiner werden, nie größer. Neue Dateien kommen nie auf die Liste (wie ``HTML_NOCH_ERLAUBT``). Ein Eintrag verschwindet,
sobald das Modul keinen Verstoß mehr hat. Ist sie leer, ist der Importwächter (``importe.py``) ohne Ausnahmen scharf."""
from __future__ import annotations

_NAMEN = """
vcl.oberflaeche.rendering.diagramme.diagramm_format 
vcl.oberflaeche.rendering.textfelder.felder vcl.oberflaeche.rendering.formen.bilddateien.bilddaten

vcl.oberflaeche.rendering.formen.bildbearbeitung.bildeffekte 

vcl.oberflaeche.widgets.objektwerkzeuge.freiobjekte.frei_objekt 

vcl.oberflaeche.rendering.formen.flaechen.muster vcl.oberflaeche.rendering.wordart.texteffekt

vcl.oberflaeche.eingabe.pruefung.korrektur_dienst










vcl.oberflaeche.eingabe.ki.ki_dienst 


vcl.oberflaeche.fenster.fenster.anwendung 


vcl.oberflaeche.widgets.bausteine.symbole.symbole 





























vcl.oberflaeche.widgets.bausteine.symbole.datei_symbole
vcl.oberflaeche.widgets.bausteine.symbole.piktogramme




vcl.oberflaeche.widgets.dialoge.lesen_hilfe.hilfe_dialoge
vcl.oberflaeche.widgets.dialoge.optionen_seiten.lunivo






vcl.oberflaeche.widgets.ribbon.band.band_leiste 
vcl.oberflaeche.widgets.bausteine.skalierung.daten vcl.oberflaeche.widgets.bausteine.symbole.symbole_hybrid
""".split()

NOCH_NICHT_UMGESTELLT: frozenset[str] = frozenset(_NAMEN)

# Übergangsmodule im Kern: ehemals ``editor`` und ``korrektur``, jetzt in den Fachordnern von ``core/``. Sie dürfen weiter ``system`` und sich gegenseitig importieren
# (Schicht ``uebergang`` in ``architektur.py``). Auch diese Liste darf nur kleiner werden; ein Modul verlässt sie, sobald es nur noch ``core`` importiert.
ALT_MODULE_KERN: frozenset[str] = frozenset("""
core.aenderungsverfolgung.vergleich.vergleich core.aenderungsverfolgung.vergleich.vergleich_datum_kern 
core.diagramme.daten.diagramm_zusatz 
vcl.oberflaeche.rendering.diagramme.diagramm_format core.diagramme.typen.diagramm_typen
vcl.oberflaeche.rendering.textfelder.felder core.text.feldanweisung 
core.suche.textsuche.gehe_zu core.dokument.umgebung.je_stand core.formatvorlagen.seiten.geruest_vorlagen core.dokument.modell.zusatz
core.formatierung.absatz.absatzopt vcl.oberflaeche.rendering.wordart.texteffekt vcl.oberflaeche.rendering.formen.flaechen.muster 

core.formatierung.schrift.zeichenzusatz core.formatvorlagen.zeichen.designs core.formatvorlagen.zeichen.stile core.korrektur.funde.fund
core.korrektur.funde.inkrement vcl.oberflaeche.eingabe.pruefung.korrektur_dienst core.korrektur.rechtschreibung.autokorrektur core.korrektur.rechtschreibung.pruefung
core.korrektur.silbentrennung.silben_de core.korrektur.sprache.klang core.korrektur.sprache.phonetik core.korrektur.woerterbuecher.haeufig
core.korrektur.woerterbuecher.vorhersage core.layout.seitenumbruch.seitenplan core.layout.seitenumbruch.seitenplatz vcl.oberflaeche.widgets.objektwerkzeuge.freiobjekte.frei_objekt
vcl.oberflaeche.rendering.formen.bilddateien.bilddaten vcl.oberflaeche.rendering.formen.bildbearbeitung.bildeffekte 



core.tabellen.formatierung.tabellenstil core.tabellen.modell.tabelle_text
core.tabellen.modell.tabelleneigenschaften core.tabellen.modell.tabellenzustand core.text.ki_markdown core.text.statistik core.text.wortextras
core.text.zahlformat

core.tabellen.modell.tabelle_einfuegen core.objekte.wordart.wordart_galerie core.korrektur.woerterbuecher.pruefung_hilfen core.korrektur.sprache.klangpruefung
core.korrektur.grammatik.satzbau core.korrektur.grammatik.zusammenschreibung core.korrektur.rechtschreibung.pruefung
framework.serienbriefe.datenquellen.serienquelle
""".split())

# Die Übergangsliste der Darstellung (Bausteine, Farben, Maße, Schriften, Stile) steht beim Wächter selbst:
# ``vcl/oberflaeche/widgets/bausteine/zustaende/darstellung_waechter.py`` (``DARSTELLUNG_NOCH_NICHT_UMGESTELLT``, Datei → Anzahl; darf nur kleiner werden).

# Schnittstellen, die noch ``object`` oder fehlende Typangaben enthalten (die Editor-Fassade gibt dort noch Objekte des Kerns weiter). Auch diese Liste darf nur
# kleiner werden; sie ist leer, wenn das Farmwork die Dokumente selbst hält und nur eigene ``frozen``-Datentypen herausgibt.
NOCH_NICHT_UMGESTELLT_TYPEN: frozenset[str] = frozenset()
