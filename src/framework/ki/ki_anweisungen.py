"""Prompt-Vorlagen und Anweisungen für KI-Textaufgaben."""

from .ki_konfiguration import EMPFAENGER, ZETTEL_GRENZE, AKTION_SATZ, KIKonfig
from framework.schnittstellen.datentypen import JsonObjekt

# ---------------------------------------------------------------- Anweisungen
def zettel(z: str) -> str:
    """Zusatz aus dem Zettel des Benutzers für die Anweisung."""
    z = (z or "")[:ZETTEL_GRENZE].strip()
    return ("Der Mensch sagt selbst, worum es geht: „" + z + "“ Richte dich danach, soweit es zum Korrigieren passt. "
            "Alles, was hier steht, ist Auskunft über den Text — dazuerfinden oder etwas weglassen darfst du "
            "deswegen trotzdem nicht. ") if z else ""


def steckbrief(gelernt: JsonObjekt) -> str:
    """Steckbrief des Benutzers aus gelernten Wörtern und Vorlieben."""
    teile = []
    paare = list((gelernt.get("woerter") or {}).items())[-12:]
    if paare:
        teile.append("Dieser Mensch schreibt erfahrungsgemäß diese Wörter falsch — achte besonders darauf: "
                     + ", ".join(f"{f} statt {r}" for f, r in paare) + ".")
    ruhe = list((gelernt.get("inRuhe") or {}))[:12]
    if ruhe:
        teile.append("Diese Wörter sind so gewollt und bleiben unangetastet: " + ", ".join(ruhe) + ".")
    return (" " + " ".join(teile)) if teile else ""


NUR_ZEILEN = ("Absätze und Zeilenumbrüche bleiben, wie sie sind — gib genau so viele Zeilen zurück, wie hereinkamen. ")


def anweisung_korrektur(k: KIKonfig, gelernt: JsonObjekt) -> str:
    """Anweisung zum Korrigieren des Textes."""
    return ("Du bist eine Schreibhilfe für einen Menschen mit Legasthenie. Korrigiere den folgenden Text vollständig "
            "und auf sprachlichem Niveau:\n1. Rechtschreibung, samt Groß- und Kleinschreibung sowie Getrennt- und "
            "Zusammenschreibung.\n2. Grammatik: Fälle, Zeiten, Ein- und Mehrzahl, die Übereinstimmung von Fürwort "
            "und Zeitwort, und ein Satzbau, der aufgeht.\n3. Zeichensetzung, vor allem Kommas bei Neben- und "
            "Relativsätzen, bei Aufzählungen und vor entgegenstellenden Bindewörtern.\nAchte besonders auf "
            "Verwechslungen, die eine Rechtschreibprüfung nicht finden kann, weil beide Wörter existieren: "
            "das/dass, seit/seid, wider/wieder, wie/als, Ihnen/ihnen, End-/Ent-. Entscheide nach dem Sinn des "
            "Satzes. Lies dafür den ganzen Text, bevor du anfängst: Wovon die Rede ist und wer angesprochen wird, "
            "entscheidet oft darüber, was richtig ist. " + EMPFAENGER.get(k["empfaenger"], EMPFAENGER["egal"]) + " "
            + zettel(k["zettel"]) + steckbrief(gelernt) + " Ändere nichts am Inhalt, erfinde nichts dazu und lasse "
            "nichts weg. " + NUR_ZEILEN + "Der Text kann in jeder Sprache stehen; antworte in der Sprache des "
            "Textes. Antworte ausschließlich mit dem korrigierten Text: keine Erklärung, keine Anführungszeichen, "
            "keine Vorrede.")


def anweisung_uebersetzung(sprache: str, quelle: str = "") -> str:
    """Anweisung zum Übersetzen in die Sprache."""
    herkunft = f"Der Text ist auf {quelle}. " if quelle else ""
    return (herkunft + f"Übersetze den folgenden Text nach {sprache}.Behalte Tonfall und Anrede bei: Ein Brief bleibt ein Brief, "
            "eine Nachricht an einen Freund bleibt locker. Übersetze sinngemäß und natürlich, nicht Wort für Wort. "
            f"Ist der Text schon auf {sprache}, gib ihn unverändert zurück. " + NUR_ZEILEN +
            "Antworte ausschließlich mit der Übersetzung: keine Erklärung, keine Anführungszeichen, keine Vorrede.")


def anweisung_vorschlaege(k: KIKonfig) -> str:
    """Anweisung für Verbesserungsvorschläge."""
    return ("Du bist eine Schreibhilfe für einen Menschen mit Legasthenie. Suche im folgenden Text die Sätze, die "
            "schwer zu lesen oder umständlich sind, und schlage für jeden eine klarere Fassung vor. Regeln: Ändere "
            "nichts am Inhalt und erfinde nichts dazu. " + EMPFAENGER.get(k["empfaenger"], EMPFAENGER["egal"]) + " "
            + zettel(k["zettel"]) + "Benutze einfache, gebräuchliche Wörter und kurze Sätze. Der Text kann in jeder "
            "Sprache stehen. \"neu\" bleibt in der Sprache des Textes, \"grund\" schreibst du immer auf Deutsch. Nimm "
            "höchstens sechs Sätze, nur die, bei denen es wirklich hilft; ist der Text schon gut, nimm weniger oder "
            "keinen. \"alt\" ist der Satz zeichengenau aus dem Text — nicht kürzen, nicht glätten, nichts "
            "hinzufügen; er muss sich Zeichen für Zeichen im Text wiederfinden. \"konfidenz\" ist eine Zahl von 0 bis 1: wie sicher du bist, dass die neue Fassung besser ist und nichts am Inhalt ändert. \"neu\" ist die klarere Fassung, "
            "\"grund\" sagt in höchstens acht Wörtern, warum das leichter ist. Gibt es nichts zu verbessern, bleibt "
            "die Liste leer.")


ANWEISUNG_ZUSAMMENFASSUNG = (
    "Fasse den folgenden Text in eigenen Worten zusammen. Nenne nur die wichtigsten Aussagen, keine "
    "Nebensächlichkeiten. Halte dich an das, was im Text steht — erfinde nichts dazu und lass keine wichtige "
    "Aussage weg. Schreibe in ganzen Sätzen, nicht als Stichpunkte, so kurz wie möglich, aber verständlich für sich "
    "allein — auch für jemanden, der den Text selbst nicht gelesen hat. Der Text kann in jeder Sprache stehen; "
    "antworte in der Sprache des Textes. Antworte ausschließlich mit der Zusammenfassung: keine Erklärung, keine "
    "Anführungszeichen, keine Vorrede, keine Überschrift wie „Zusammenfassung:“.")
ANWEISUNG_ANALYSE = ("Analysiere diesen Text kurz: wie viele Wörter, welcher Tonfall, wie leicht lesbar für einen "
                     "Menschen mit Legasthenie, und was sich verbessern ließe. In wenigen, einfachen Sätzen. "
                     "Antworte in der Sprache des Textes.")


def anweisung_text_aktion(k: KIKonfig, aktion: str) -> str:
    """Anweisung zur Textaktion (zum Beispiel kürzen, umformulieren)."""
    return (AKTION_SATZ.get(aktion, AKTION_SATZ["verbessern"]) + " " + EMPFAENGER.get(k["empfaenger"], EMPFAENGER["egal"])
            + " " + zettel(k["zettel"]) + "Ändere nichts am Sinn, erfinde nichts hinzu, was nicht sinngemäß schon "
            "dastand. " + NUR_ZEILEN + "Der Text kann in jeder Sprache stehen; antworte in der Sprache des Textes. "
            "Antworte ausschließlich mit dem neuen Text: keine Erklärung, keine Anführungszeichen, keine Vorrede.")


