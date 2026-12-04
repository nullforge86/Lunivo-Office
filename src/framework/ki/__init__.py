"""KI-Ebene: Anbieter, Aufgaben, Dienst."""
from __future__ import annotations

from .argos import CODES, code_fuer, erkenne_sprache, installierte_richtungen, richtung_installieren, uebersetze, verfuegbare_richtungen
from .ki_bildgenerierung import anbieter_pruefen, erzeugen
from .ki_claude import FEHLER_HTTP, cent_fuer, claude_anfrage, fehler_http
from .ki_eigen import eigen_anfrage
from .ki_ollama import (FEHLER_ZEIT, KEEP_ALIVE_MAX, KEEP_ALIVE_MIN, NUM_CTX_STUFEN, NUM_PREDICT_CHAT, NUM_PREDICT_MAX, NUM_PREDICT_MIN, STROM_TAKT,
                        ZEICHEN_JE_TOKEN, keep_alive_begrenzen, num_ctx_begrenzen, num_ctx_fuer, num_predict_fuer, num_thread_begrenzen, ollama_anfrage,
                        strom_lesen)
from .mcp import LEBENSDAUER, MAX_ERGEBNIS, MAX_NACHRICHTEN, MAX_ZEILE, McpClient, McpFehler, ZEIT, art_des_werkzeugs, pruefen
from .chat_antwort import FORMAT_ZEILE, MARKE_ANFANG, MARKE_ENDE, kern_von, strom_text, teilen
from .chat_bezug import (ANLIEGEN_AEHNLICH, MELDUNG_ANGEWENDET, MELDUNG_EDITOR, MELDUNG_GEAENDERT, MELDUNG_KEINE_REZENSION, MELDUNG_KEIN_BEZUG,
                         MELDUNG_OHNE_MARKIERUNG, MELDUNG_OHNE_VERFOLGUNG, MELDUNG_REZENSION, bezug_angewendet, bezug_bauen, bezug_pruefen, ersetz_schritte,
                         vorher_der_nachricht, vorschau_der_nachricht, vorschau_einfuegen, vorschau_stuecke)
from .chat_modell import ChatModell, MAX_GESPRAECHE, PHASEN, TITEL_LAENGE, fehler_objekt, gespraechstitel
from .chat_vorschlaege import vorschlaege_fuer_chat
from .ki_chat_kontext import (DOKUMENT_GRENZE, KUERZUNG_HINWEIS, abschliessen, bilder, dokumentensuche as chat_dokumentensuche, sperre, system_text,
                              websuche as chat_websuche)
from .ki_diff import STUECKE, aenderungen, ersetze_ergebnis
from .ki import KI, als_geld, anbieter_modelle, post as dienst_post
from .ki_textaktionen import (FEHLER_FORM, SYNONYM_BAUPLAN, SYNONYM_LAENGE, SYNONYM_MAX, anweisung_synonyme, liste_lesen, synonyme_bereinigen,
                              vorschlaege_bereinigen)
from .ki_werkzeugschleife import ERGEBNIS_GRENZE, MAX_RUNDEN, chat
from .ki_anweisungen import (ANWEISUNG_ANALYSE, ANWEISUNG_ZUSAMMENFASSUNG, NUR_ZEILEN, anweisung_korrektur, anweisung_text_aktion, anweisung_uebersetzung,
                             anweisung_vorschlaege, steckbrief, zettel)
from .ki_konfiguration import (AKTIONS_MODI, AKTION_SATZ, ANBIETER_TAGS, ANBIETER_VORLAGEN, ARGOS_MARKE, ASSISTENT_ARTEN, ASSISTENT_AUSLOESER,
                               ASSISTENT_UMFAENGE, AUFGABEN, AUTO_MARKE, CHAT_VORGABE, CLAUDE_URL, EIGEN_MARKE, EMPFAENGER, FORTLAUFEND_MODI, KIKonfig,
                               KOMMENTAR_NUR, KOMMENTAR_ZUSATZ, LERN_SCHWELLE, MODELLE_FEST, OLLAMA_MARKE, OLLAMA_URL, PREISE, SPRACHEN, TEXT_AKTIONEN,
                               UMFAENGE, VORLAGEN_ASSISTENT, VORLAGE_ANWEISUNG, VORSCHLAG_BAUPLAN, ZETTEL_GRENZE, assistent_normiert, ist_lokale_url)
from .assistent_lauf import (BEGRUENDUNG_TRENNER, Drossel, HOECHSTZAHL_STUNDE, MAX_ZEICHEN, MINDESTABSTAND, MIN_ZEICHEN, VERZOEGERUNG_MAX, VERZOEGERUNG_MIN,
                             VERZOEGERUNG_VORGABE, absatz_geaendert, eingabe_kuerzen, ergebnis_wirkt, trenne_begruendung, verzoegerung_begrenzen)
from .dokument_abschnitte import lesen
from .dokumentensuche import (DOKUMENTENSUCHE_VORGABE, ENDUNGEN, Index, MAX_DATEIEN, MAX_DATEI_BYTES, MAX_TERME, STOPP, dateien_in, frage_zu_fts, fundstelle,
                              fundstellen_als_text, fundstellen_zeilen)
from .suchdienst import MAX_ANTWORT, PROTOKOLL, WERKZEUGE, aufrufen, behandle, main, DATEI as suchdienst_datei
from .websuche import ANBIETER, WEBSUCHE_VORGABE, suche, webtreffer_als_text
from .abschnitte import MAX_ABSCHNITT, MIN_ABSCHNITT, abschnitte_bilden
from .ki_transport import (bearer_kopf, bild_block, bilder_lesen, erste_nachricht, json_dict, json_nach_marken, nachricht, nachrichten, ohne_gruebeln, post,
                           post_roh, stopp_liste, stufe)
from .modellfaehigkeit import (BILD_MAX_BYTES, BILD_TYPEN, CLAUDE_FAEHIGKEITEN, DENKSTUFEN, DENK_VORGABE, WERKZEUG_AUTOMATISCH, WERKZEUG_MODI, bild_pruefen,
                               bildtyp_aus_inhalt, claude_faehig, denkstufe, werkzeug_erlaubt)

__all__ = ["CODES", "FEHLER_HTTP", "FEHLER_ZEIT", "KEEP_ALIVE_MAX", "KEEP_ALIVE_MIN", "LEBENSDAUER", "MAX_ERGEBNIS", "MAX_NACHRICHTEN", "MAX_ZEILE",
           "McpClient", "McpFehler", "NUM_CTX_STUFEN", "NUM_PREDICT_CHAT", "NUM_PREDICT_MAX", "NUM_PREDICT_MIN", "STROM_TAKT", "ZEICHEN_JE_TOKEN", "ZEIT",
           "anbieter_pruefen", "art_des_werkzeugs", "cent_fuer", "claude_anfrage", "code_fuer", "eigen_anfrage", "erkenne_sprache", "erzeugen", "fehler_http",
           "installierte_richtungen", "keep_alive_begrenzen", "num_ctx_begrenzen", "num_ctx_fuer", "num_predict_fuer", "num_thread_begrenzen",
           "ollama_anfrage", "pruefen", "richtung_installieren", "strom_lesen", "uebersetze", "verfuegbare_richtungen", "ANLIEGEN_AEHNLICH", "ChatModell",
           "DOKUMENT_GRENZE", "FORMAT_ZEILE", "KUERZUNG_HINWEIS", "MARKE_ANFANG", "MARKE_ENDE", "MAX_GESPRAECHE", "MELDUNG_ANGEWENDET", "MELDUNG_EDITOR",
           "MELDUNG_GEAENDERT", "MELDUNG_KEINE_REZENSION", "MELDUNG_KEIN_BEZUG", "MELDUNG_OHNE_MARKIERUNG", "MELDUNG_OHNE_VERFOLGUNG", "MELDUNG_REZENSION",
           "PHASEN", "TITEL_LAENGE", "abschliessen", "bezug_angewendet", "bezug_bauen", "bezug_pruefen", "bilder", "chat_dokumentensuche", "ersetz_schritte",
           "fehler_objekt", "gespraechstitel", "kern_von", "sperre", "strom_text", "system_text", "teilen", "vorher_der_nachricht", "vorschau_der_nachricht",
           "vorschau_einfuegen", "vorschau_stuecke", "vorschlaege_fuer_chat", "chat_websuche", "STUECKE", "aenderungen", "ersetze_ergebnis", "ERGEBNIS_GRENZE",
           "FEHLER_FORM", "KI", "MAX_RUNDEN", "SYNONYM_BAUPLAN", "SYNONYM_LAENGE", "SYNONYM_MAX", "als_geld", "anbieter_modelle", "anweisung_synonyme", "chat",
           "liste_lesen", "dienst_post", "synonyme_bereinigen", "vorschlaege_bereinigen", "AKTIONS_MODI", "AKTION_SATZ", "ANBIETER_TAGS", "ANBIETER_VORLAGEN",
           "ANWEISUNG_ANALYSE", "ANWEISUNG_ZUSAMMENFASSUNG", "ARGOS_MARKE", "ASSISTENT_ARTEN", "ASSISTENT_AUSLOESER", "ASSISTENT_UMFAENGE", "AUFGABEN",
           "AUTO_MARKE", "CHAT_VORGABE", "CLAUDE_URL", "EIGEN_MARKE", "EMPFAENGER", "FORTLAUFEND_MODI", "KIKonfig", "KOMMENTAR_NUR", "KOMMENTAR_ZUSATZ",
           "LERN_SCHWELLE", "MODELLE_FEST", "NUR_ZEILEN", "OLLAMA_MARKE", "OLLAMA_URL", "PREISE", "SPRACHEN", "TEXT_AKTIONEN", "UMFAENGE",
           "VORLAGEN_ASSISTENT", "VORLAGE_ANWEISUNG", "VORSCHLAG_BAUPLAN", "ZETTEL_GRENZE", "anweisung_korrektur", "anweisung_text_aktion",
           "anweisung_uebersetzung", "anweisung_vorschlaege", "assistent_normiert", "ist_lokale_url", "steckbrief", "zettel", "BEGRUENDUNG_TRENNER", "Drossel",
           "HOECHSTZAHL_STUNDE", "MAX_ZEICHEN", "MINDESTABSTAND", "MIN_ZEICHEN", "VERZOEGERUNG_MAX", "VERZOEGERUNG_MIN", "VERZOEGERUNG_VORGABE",
           "absatz_geaendert", "eingabe_kuerzen", "ergebnis_wirkt", "trenne_begruendung", "verzoegerung_begrenzen", "ANBIETER", "DOKUMENTENSUCHE_VORGABE",
           "ENDUNGEN", "Index", "MAX_ABSCHNITT", "MAX_ANTWORT", "MAX_DATEIEN", "MAX_DATEI_BYTES", "MAX_TERME", "MIN_ABSCHNITT", "PROTOKOLL", "STOPP",
           "WEBSUCHE_VORGABE", "WERKZEUGE", "abschnitte_bilden", "aufrufen", "behandle", "dateien_in", "frage_zu_fts", "fundstelle", "fundstellen_als_text",
           "fundstellen_zeilen", "lesen", "main", "suchdienst_datei", "suche", "webtreffer_als_text", "BILD_MAX_BYTES", "BILD_TYPEN", "CLAUDE_FAEHIGKEITEN",
           "DENKSTUFEN", "DENK_VORGABE", "WERKZEUG_AUTOMATISCH", "WERKZEUG_MODI", "bearer_kopf", "bild_block", "bild_pruefen", "bilder_lesen",
           "bildtyp_aus_inhalt", "claude_faehig", "denkstufe", "erste_nachricht", "json_dict", "json_nach_marken", "nachricht", "nachrichten", "ohne_gruebeln",
           "post", "post_roh", "stopp_liste", "stufe", "werkzeug_erlaubt"]
