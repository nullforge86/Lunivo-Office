"""Kontext-Reiter „Bildtools“, „Zeichentools“ (alle freien Objekte außer Bildern: ``zeichen``) und „SmartArt-Design“."""
from __future__ import annotations

from writer.werkzeugleisten.reiter import anordnen_gruppe as _gruppe, anordnen_knopf as _a, k as _k


def _gruppieren_menue() -> dict:
    """Gruppieren ▾ wie in der Vorlage: beide Befehle im Menü (der Knopf selbst löst nichts aus)."""
    e = _a("gruppieren", text=True, menue=[{"name": "Gruppieren", "tun": "gruppieren"}, {"name": "Gruppierung aufheben", "tun": "gruppeAufheben"}])
    e.pop("tun", None)
    return e


def _ohne_tun(e: dict) -> dict:
    """Ein Knopf, der nur sein Menü öffnet (der Knopf selbst löst nichts aus)."""
    e.pop("tun", None)
    return e


def _ebene_menue(art: str, erster: str, zweiter: str, dritter: str, tun: str, **kw) -> dict:
    """Eine Ebene nach vorne/hinten ▾ wie in der Vorlage: eine Ebene weiter und ganz nach vorn/hinten unter den Objekten (``zeichenStapel``),
    dazu ``zeichenVorn``/``zeichenHinten``: das Objekt vor oder hinter den Text."""
    eine, ganz = ("vor", "vorn") if art == "vorn" else ("zurueck", "hinten")
    return _ohne_tun(_a(art, text=True, menue=[{"name": erster, "tun": f'zeichenStapel:["{eine}"]'},
                                               {"name": zweiter, "tun": f'zeichenStapel:["{ganz}"]'}, {"name": dritter, "tun": tun}], **kw))


# Neue Bilder und Formen fügt „Einfügen“ ein; hier steht nur, was das markierte Bild betrifft.
BILDTOOLS = {"name": "Bildtools", "kontext": "bild", "gruppen": [
    {"name": "Bild", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("replace", "Bild ändern", "bildAendern", text=True)]},
    {"name": "Komprimieren", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("image-down", "Bilder komprimieren", "bildKomprimieren", True)]},
    {"name": "Größe", "felder": "masse", "sperre": "bild", "ohne_titel": True, "pfeil": "bildGroesse", "knoepfe": [
        _k("crop", "Zuschneiden", "bildZuschneidenModus", True, klappe="bildZuschneiden"),
        _k("sperren", "Seitenverhältnis sperren", "bildSeitenverhaeltnis", text=True),
        _k("maximize", "Größe zurücksetzen", "bildGroesseZuruecksetzen", text=True)]},
    {"name": "Farbe", "reihenfolge": True, "ohne_titel": True, "knoepfe": [
        _k("pipette", "Transparente Farbe einstellen", "bildTransparent", True),
        _k("farbe", "Farbe", None, True, menue=[                                         # Kontrast wandert hierher (in der Vorlage kein eigener Knopf)
            {"name": "Farbdarstellung …", "tun": "bildFarbe"}, {"trenner": True},
            {"name": "Kontrast erhöhen", "tun": "bildKontrast:[10]"}, {"name": "Kontrast verringern", "tun": "bildKontrast:[-10]"}]),
        _k("rotate-ccw", "Bild nach links drehen", 'bildDrehen:["links"]'),
        _k("rotate-cw", "Bild nach rechts drehen", 'bildDrehen:["rechts"]'),
        _k("sun", "Heller", "bildHelligkeit:[10]"),
        _k("sun-dim", "Dunkler", "bildHelligkeit:[-10]"),
        _k("sparkles", "Bildeffekte", None, True, menue=[                                # Effekte plus die früheren „Weitere“-Befehle
            {"name": "Bildeffekte …", "tun": "zeichenEffekte"}, {"trenner": True},
            {"name": "Auf Seitenbreite", "tun": "bildBreite"}, {"name": "Originalgröße", "tun": "bildOriginal"},
            {"name": "Zuschneiden nach Maß …", "tun": "bildZuschneiden"}, {"trenner": True},
            {"name": "Alternativtext …", "tun": "bildAltText"}, {"name": "Bild entfernen", "tun": "bildEntfernen"}]),
        _k("frame", "Rahmen", None, text=True, klappe="zeichenGliederung"),
        _k("undo-2", "Bild zurücksetzen", "bildZuruecksetzen", text=True)]},
    _gruppe(_a("drehen", "Frei drehen", gross=True), _gruppieren_menue(), _a("ausrichten", text=True),
            _a("umbruch", gross=True), _a("vorn", text=True), _a("hinten", text=True)),
]}

# Ein einziger Reiter „Zeichentools“ für den Rahmen aller freien Objekte: Format übertragen, Formstile, Füllung, Kontur, Effekte, Anordnen und Größe
# stehen nur hier (Texttools und SmartArt-Design zeigen sie nicht noch einmal). Neue Formen und Textfelder fügt „Einfügen“ ein; den Text gestaltet
# „Texttools“.
ZEICHENTOOLS = {"name": "Zeichentools", "kontext": "zeichen", "uebersicht": True, "gruppen": [
    # Aufgebaut wie „Einfügen“ (und Diagrammtools): zuerst je Gruppe ein Gruppen-Icon, nach dem Klick die Befehle der Gruppe; nur die Schnellwahl (Formstile) bleibt immer sichtbar
    {"name": "Format", "symbol": "pinselchen", "reihenfolge": True, "knoepfe": [
        _k("pinselchen", "Format übertragen", "zeichenFormatUebertragen", True, kurz="Format übertragen")]},    # „kurz“: die Beschriftung der Vorlage statt der Kurzform
    {"name": "Formen", "symbol": "shapes", "reihenfolge": True, "nur_bei": ("form",), "knoepfe": [    # wirkt nur auf Formen: bei anderen Objekten ausgeblendet
        _k("stift", "Form bearbeiten", None, True, klappe="formBearbeiten", kurz="Form bearbeiten")]},     # Menü wie in der Vorlage: Form ändern ▸ (Raster) und Punkte bearbeiten
    {"name": "Formstile", "immer": True, "ohne_titel": True, "galerie": "zeichenFormstile", "kacheln": 3, "knoepfe": []},       # drei Kacheln (Form, Textfeld, WordArt), der Pfeil öffnet das ganze Raster
    {"name": "Formen formatieren", "kachel": "Formatieren", "symbol": "toenung", "reihenfolge": True, "knoepfe": [
        _k("toenung", "Formfüllung", None, True, klappe="zeichenFuellung"),
        _k("linie", "Gliederung", None, True, klappe="zeichenGliederung"),
        _k("texteffekt", "Formeffekte", None, True, klappe="zeichenEffekteKlappe")]},
    # Anordnen wie in der Vorlage: Textumbruch Stil und Ausrichten groß, Drehen/Gruppieren und die beiden Ebenen-Knöpfe als zwei Reihen, Auswahlbereich groß
    {**_gruppe(_ohne_tun(_a("umbruch", gross=True, klappe="zeichenUmbruchKlappe")), _a("ausrichten", gross=True), _a("drehen", text=True), _gruppieren_menue(),
               _ebene_menue("vorn", "Eine Ebene nach vorne", "In den Vordergrund", "Vor den Text", "zeichenVorn"),
               _ebene_menue("hinten", "Eine Ebene nach hinten", "In den Hintergrund", "Hinter den Text", "zeichenHinten"),
               _a("auswahlbereich", gross=True)), "ohne_titel": False, "symbol": "ausrichten"},
    {"name": "Größe", "symbol": "maximize", "felder": "masse", "verhaeltnis": False, "pfeil": "zeichenLayout", "knoepfe": []},    # wie in der Vorlage nur Höhe und Breite; die Sperre steht im Layout-Dialog (Pfeil)
]}


# Gruppiert wie die übrigen Reiter (Zeichentools): zuerst je Gruppe ein Gruppen-Icon, nach dem Klick ihre Befehle; „Farbserie“ und die Formenstile
# bleiben immer sichtbar. Nur was das SmartArt selbst betrifft; Anordnen steht im Reiter „Zeichentools“, der daneben erscheint. Beschriftungen wie in
# der Vorlage „WPSArt“; „kurz“ zeigt die Beschriftung der Vorlage statt der Kurzform.
# „Layout ändern“ steht nicht in der Vorlage: Kontextmenü ▸ Layout ändern.
SMARTARTTOOLS = {"name": "SmartArt-Design", "kontext": "smartart", "uebersicht": True, "gruppen": [
    {"name": "Diagramm erstellen", "kachel": "Erstellen", "symbol": "smartart", "reihenfolge": True, "knoepfe": [
        _k("smartart", "Form einfügen", None, text=True, klappe="smartartFormEinfuegen"),
        _k("punkte", "Aufzählungszeichen einfügen", "smartartAufzaehlung", text=True, kurz="Aufzählungszeichen einfügen"),
        _k("arrow-left", "Level erhöhen", "smartartLevelErhoehen", text=True, kurz="Level erhöhen"),
        _k("arrow-right", "Level reduzieren", "smartartLevelReduzieren", text=True, kurz="Level reduzieren"),
        _k("arrow-up", "Vorwärts", "smartartVorwaerts", text=True),
        _k("arrow-down", "Rückwärts", "smartartRueckwaerts", text=True),
        _k("network", "Layout", None, text=True, klappe="smartartHierarchie"),
        _k("arrow-left-right", "Layout von rechts nach links", "smartartRechtsLinks", text=True, kurz="Layout von rechts nach links")]},
    {"name": "SmartArt-Formate", "immer": True, "ohne_titel": True, "galerie": "smartartStile", "knoepfe": [
        _k("palette", "Farben ändern", None, True, klappe="smartartFarben", kurz="Farbserie")]},
    # bei gewähltem Knoten zeigen die Felder dessen Maße; Symbole statt Beschriftung wie in der Vorlage
    {"name": "Größe", "symbol": "maximize", "felder": "masse", "praefix": "sa_", "pfeil": "zeichenLayout", "verhaeltnis": False,
     "symbole": {"hoehe": "move-vertical", "breite": "move-horizontal"}, "knoepfe": []},
]}
