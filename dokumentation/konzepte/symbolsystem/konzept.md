# Symbolsystem Lunivo Office

Lunivo setzt auf farbige Symbole. Die Grundlage ist **Lunivo Hybrid**, eine eigene Symbolfamilie. Wo es für eine Funktion noch kein Hybrid-Symbol gibt, springt ein Strichsymbol ein.

## So wird ein Symbol gezeichnet

Alle Symbole laufen über `icon()` in `src/vcl/qt/widgets/bausteine/symbole/bauteile/symbole.py`.

1. **Lunivo Hybrid zuerst.** Gibt es zu einem Namen ein Hybrid-Symbol, wird es genommen. Die Familie umfasst 243 Zeichnungen, jeweils in einer Fassung für hellen und für dunklen Grund (`ressourcen/icons/lunivo-hybrid/hell/` und `dunkel/`). Welcher Oberflächenname auf welches Hybrid-Symbol zeigt, legen `ZUORDNUNG` in `symbole_hybrid.py` und `ressourcen/icons/lunivo-hybrid/zuordnung.json` fest. Erzeugt werden die Dateien mit `werkzeuge/symbole/lunivo_hybrid_erzeugen.py` und `lunivo_hybrid_weitere.py`.
2. **Sonst ein Strichsymbol.** Ohne Hybrid-Entsprechung, bei einem vom Nutzer getauschten Symbol und bei fest vorgegebener Farbe zeichnet Lunivo ein Strichsymbol. Die Pfade kommen aus `ressourcen/icons/symbole.json` (357 Namen, eigene Zeichnungen und Lucide-Pfade) oder aus dem Lucide-Katalog `ressourcen/icons/symbolkatalog.json` (1801 Symbole, ISC-Lizenz). Gezeichnet wird im Konturton der Hybrid-Familie (`SYMBOL_STRICH_DUNKEL` und `SYMBOL_STRICH_HELL` in `farben.py`), im Thema Mint in der Farbe der Palette.
3. **Deaktivierte Knöpfe** zeigen ihr Symbol in beiden Fällen abgeblendet.

Von den 357 Namen in `symbole.json` haben 318 schon ein Hybrid-Symbol.

## Lunivo Hybrid

| Eigenschaft | Festlegung |
|---|---|
| Raster | 32 × 32 |
| Aufbau | ruhige Kontur in einem dunklen Grundton plus eine farbige Akzentfläche mit leichtem Verlauf; Seiten mit gefalteter Ecke |
| Akzentfarben | Blau, Violett, Grün, Gelb, Rot, je eigens abgestimmt für hell und dunkel |
| Enden und Ecken | rund |
| Hell und Dunkel | je eine eigene Datei; die Wahl richtet sich nach Lunivos eigenem Aussehen, nicht nach dem Desktop |

## Strichsymbole

| Eigenschaft | Festlegung |
|---|---|
| Raster | 24 × 24, Zeichenfläche 3 bis 21, Ränder 2 bis 3 |
| Strich | `STRICH = 1.4` in `symbole.py` |
| Enden und Ecken | rund, Ecken von Behältern mit Radius 1,5 |
| Technik | genau ein `<path>` je Symbol, gezeichnet über `_svg()` |

## Gestaltungsregeln für beide

| Regel | Warum |
|---|---|
| Bekannte Bilder nicht neu erfinden: Diskette, Drucker, Lupe, Schere, Zahnrad, Ausrichtung als Zeilen, Pfeile für Rückgängig | Was seit Jahrzehnten gleich aussieht, erkennt man sofort |
| Ein Grundobjekt und höchstens ein Zusatz (Plus, Kreuz, Pfeil), der Zusatz in einer Ecke oder dort, wo er wirkt | Funktionen unterscheiden sich durch den Zusatz und nicht durch Kleinkram. Die Lage trägt Bedeutung: Plus *über* der Tabelle ist etwas anderes als Plus *darunter* |
| Farbe ist nie das einzige Merkmal. Farbstriche wie bei Schriftfarbe oder Marker gibt es zusätzlich als Form (Balken) | Wer Farben schlecht unterscheidet, soll trotzdem alles erkennen |
| Buchstaben nur, wo sie die Funktion *sind* (B, I, U, A), also kein „PDF“ im Symbol | Buchstaben verwechselt man leicht |
| Höchstens zwei Ziffernzeilen (1, 2) | Eine dritte ist bei 16 px nicht mehr lesbar |
| Wenige, kräftige Linien, mindestens 2 Einheiten Abstand, keine Details kleiner als der Strich | Das Symbol muss auch klein lesbar bleiben |
| Keine Schatten, keine Comic-Formen | ruhiges, einheitliches Bild |

Ob die Symbole von Menschen verstanden werden, auch von Menschen mit Legasthenie, ist noch nicht getestet. Ein einfacher Test: 20 Symbole ohne Beschriftung zeigen und die Funktion benennen lassen, danach die Paare aus der Liste unten gegeneinander. Ziel sind mindestens 90 % richtige Antworten bei den Standardsymbolen.

## Symbole mit Verwechslungsgefahr

| Symbol | Risiko | Gegenmaßnahme |
|---|---|---|
| Neu / PDF | beides Seite mit Zusatz | Tooltip und Text im Menü; Zusatz bleibt Plus gegen Pfeil mit Grundlinie |
| Text-Ausrichtung (4) | nur die Zeilenlänge unterscheidet | überall dieselbe Reihenfolge; Tooltip |
| Einzug mehr / weniger | nur die Pfeilrichtung | Gruppe bleibt zusammen, Pfeilspitze deutlich |
| Zeile oben / unten einfügen | nur die Lage des Plus unterscheidet | Plus bewusst außerhalb der Tabelle |
| Zeile löschen | Kreuz neben der Tabelle statt Mülleimer | im Test prüfen, sonst Mülleimer als Zusatz |
| Verbinden / Teilen | Pfeile zueinander oder voneinander | die Mittellinie gibt es nur bei Teilen |
| Nachverfolgen | Stift mit Zeilen, ähnlich wie „Bearbeiten“ | im Test prüfen, eventuell eigener Zusatz |
| Ersetzen | Wechselpfeile heißen sonst „Umschalten“ | Tooltip „Ersetzen“ |
| Vorlage | Seite mit Kopfblock, könnte auch „Dokument“ heißen | im Test prüfen |
| Rechtschreibung | Zeilen mit Haken, ähnlich wie „Annehmen“ | die Zeilen bleiben das tragende Merkmal |

Manche Symbolnamen sagen nicht eindeutig, welche Funktion gemeint ist, etwa `zurueck`, `vor` und `ersetzen`. Bevor ein Symbol neu gezeichnet wird, muss deshalb an der Aufrufstelle geklärt sein, wofür es steht.

---

[Zurück zur README](../../../README.md)
