"""Reiter „Verweise“ (in register.json „Referenzen“) gruppiert wie die WPS-Reiterleiste: TOC einfügen, Inhaltsverzeichnis
aktualisieren und die Klappe „Inhaltsverzeichnis“ (Ebene 1–9, Textkörper) als drei Knöpfe; Fußnote einfügen mit Vorherige/Nächste
Fußnote, Endnote einfügen mit Vorherige/Nächste Endnote, die Trennlinie (dahinter Lunivos Notenbereich); Beschriftung mit
Abbildungsverzeichnis und Querverweis; Eintrag festlegen mit Index einfügen und Index aktualisieren; Seriendruck. Lunivos Zitate
und Literatur zeigt WPS nicht: sie stehen nur im Menü Verweise."""
from __future__ import annotations

from writer.werkzeugleisten.reiter import alle, k as _k, uebrige


def bauen(register: dict) -> dict:
    """Reiter Verweise aus dem Register aufbauen."""
    tab = dict(next(t for t in register["register"] if t["name"] == "Referenzen"), name="Verweise")
    kn = alle(tab)
    benutzt: set = set()

    def nimm(_name, **kw):
        """Knopf übernehmen, als benutzt merken und Angaben ändern."""
        benutzt.add(_name)
        return {s: w for s, w in dict(kn[_name], **kw).items() if w is not None}         # None nimmt einen Schlüssel weg

    zitate = next(g for g in tab["gruppen"] if g["name"] == "Zitate und Literatur")
    for e in zitate["knoepfe"]:         # nicht im Band, auch nicht unter „Weitere“
        benutzt.add(e["name"])
    gruppen = [
        {"name": "Inhaltsverzeichnis", "reihenfolge": True, "knoepfe": [
            nimm("Inhaltsverzeichnis", name="TOC einfügen", gross=True),
            nimm("Verzeichnisse aktualisieren", name="Inhaltsverzeichnis aktualisieren", symbol="aktualisieren", gross=True,
                 tun="inhaltsverzeichnisAktualisieren"),
            _k("gliederung", "Inhaltsverzeichnis", gross=True, klappe="inhaltsverzeichnisKlappe", kurz="Inhaltsverzeichnis")]},  # Ebene 1–9, Textkörper
        {"name": "Fußnoten", "reihenfolge": True, "knoepfe": [
            nimm("Fußnote", name="Fußnote einfügen", gross=True),
            _k("voriges", "Vorherige Fußnote", "fussnoteZurueck", text=True),
            _k("naechstes", "Nächste Fußnote", "fussnoteWeiter", text=True),
            nimm("Endnote", name="Endnote einfügen", gross=True),
            _k("voriges", "Vorherige Endnote", "endnoteZurueck", text=True),
            _k("naechstes", "Nächste Endnote", "endnoteWeiter", text=True),
            _k("notentrenner", "Fußnote/Endnotentrennlinie", "notenTrennlinie", True),     # gibt es nur im Notenbereich: grau
            nimm("Notenbereich", text=False)]},
        {"name": "Beschriftungen", "reihenfolge": True, "knoepfe": [
            nimm("Beschriftung", gross=True), nimm("Abbildungsverzeichnis", name="Abbildungsverzeichnis", text=True),
            nimm("Querverweis", text=True)]},
        {"name": "Index", "reihenfolge": True, "knoepfe": [
            nimm("Indexeintrag", name="Eintrag festlegen", gross=True),
            nimm("Stichwortverzeichnis", name="Index einfügen", symbol="indexbuch", text=True),
            _k("aktualisieren", "Index aktualisieren", "indexAktualisieren", text=True)]},
        {"name": "Seriendruck", "reihenfolge": True, "knoepfe": [
            _k("serie", "Seriendruck", "serienReiter", True)]},
    ]
    benutzt.update(("Nächste Note", "Vorige Note"))         # ersetzt durch Vorherige/Nächste Fußnote und Endnote
    rest = [dict(e, gross=False, text=True) for e in uebrige(tab, benutzt)]
    if rest:
        gruppen.append({"name": "Weitere", "reihenfolge": True, "knoepfe": rest})
    return dict(tab, gruppen=gruppen)
