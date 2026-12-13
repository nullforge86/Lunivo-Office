"""Reiter „Seitenlayout“ in der Anordnung der WPS-Vorlage: Jeder Abschnitt zwischen zwei Trennstrichen der Vorlage ist eine Gruppe
(im schmalen Band ein Sammel-Symbol): Ränder mit den vier Maßfeldern, Orientierung, Größe, Spalten, Textrichtung | Designs,
Seitenränder, Seitenfarbe, Wasserzeichen, Genko-Einstellung, Zeilennummern | Umbrüche, Abschnittsnavigationsbereich, Abschnitt löschen.
Wie in Word stehen Leere Seite, Deckblätter, Kopf- und Fußzeile und Seitenzahl nur unter Einfügen ▸ Seiten.
Der Knopf Designs öffnet wie in der Vorlage ein Menü mit den Galerien Designs, Farben, Schriftarten und Effekte. Anordnen und Absatz zeigt die Vorlage hier nicht: Einzug und Abstand stehen unter
Start ▸ Absatz, Anordnen in den Kontext-Reitern der Bild- und Zeichentools. Die Silbentrennung steht unter Schreibhilfe."""
from __future__ import annotations

from writer.werkzeugleisten.reiter.baustein import k as _k


def layout_reiter_bauen(register: dict) -> dict:
    """Reiter Seitenlayout aus dem Register aufbauen."""
    tab = next(t for t in register["register"] if t["name"] == "Seitenlayout")
    alt = {g["name"]: g for g in tab["gruppen"]}
    knopf = {k["name"]: k for g in tab["gruppen"] for k in g.get("knoepfe", [])}

    def mit(_name, _quelle=None, **kw):
        """Knopf nach Namen (aus Seitenlayout oder ``_quelle``) mit geänderten Angaben; ``None`` entfernt eine Angabe."""
        return {s: w for s, w in dict((_quelle or knopf)[_name], **kw).items() if w is not None}         # None nimmt einen Schlüssel weg

    einrichten = {"name": "Seite einrichten", "felder": "raender", "pfeil": alt["Seite einrichten"].get("pfeil"), "reihenfolge": True, "knoepfe": [
        mit("Ränder", gross=True, menue=None, klappe="raenderKlappe"),                     # die vier Maßfelder folgen auf den Rand-Knopf
        mit("Ausrichtung", name="Orientierung", gross=False, text=True, menue=None, klappe="ausrichtungKlappe"),
        mit("Größe", gross=False, text=True, menue=None, klappe="groesseKlappe"),
        mit("Spalten", gross=False, text=True, menue=None, klappe="spaltenKlappe"),
        mit("Textrichtung", gross=False, text=True, tun=None, klappe="textrichtungKlappe")]}
    gestaltung = {"name": "Seitengestaltung", "reihenfolge": True, "knoepfe": [
        mit("Designs", gross=False, text=True, tun=None, menue=[                                   # wie in der Vorlage: die vier Galerien hinter einem Knopf
            {"name": "Designs", "symbol": knopf["Designs"]["symbol"], "klappe": "designsKlappe"},
            {"name": "Farben", "symbol": knopf["Farben"]["symbol"], "klappe": "farbenKlappe"},
            {"name": "Schriftarten", "symbol": "Stil", "klappe": "schriftartenKlappe"},
            {"name": "Effekte", "symbol": knopf["Effekte"]["symbol"], "klappe": "effekteKlappe"}]),
        mit("Seitenränder", gross=False, text=True, tun="seitenrahmen"),
        mit("Seitenfarbe", gross=False, text=True, tun=None, klappe="seitenfarbeKlappe"),
        mit("Wasserzeichen", gross=False, text=True, tun=None, klappe="wasserzeichenKlappe"),
        _k("netz", "Genko-Einstellung", "genkoEinstellung", True),         # Genko: Kästchenraster der Seite (Fenster „Genko-Einstellung“)
        mit("Zeilennummern", gross=False, text=True, tun=None, klappe="zeilennummernKlappe")]}
    abschnitte = {"name": "Abschnitte", "kachel": "Seiten & Abschnitte", "reihenfolge": True, "knoepfe": [
        mit("Umbrüche", gross=False, text=True, menue=None, klappe="umbruecheLayoutKlappe"),
        _k("navigation", "Abschnittsnavigationsbereich", "abschnittNavigation", True),
        _k("kanteKeine", "Abschnitt löschen", "abschnittLoeschen", True)]}
    return dict(tab, gruppen=[einrichten, gestaltung, abschnitte])
