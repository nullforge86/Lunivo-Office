![Lunivo Writer](ressourcen/bilder/titelbild.png)

# Lunivo Writer

Lunivo Writer ist eine Textverarbeitung für Linux, Windows und macOS, entwickelt mit Python 3.12 und PySide6 (Qt Widgets).

Qt ist eine freie Programmbibliothek für Benutzeroberflächen. Sie zeichnet Fenster, Menüs und Knöpfe. PySide6 ist ihre Anbindung an Python. Qt kommt in Lunivo nur für die Oberfläche zum Einsatz. Das Dokument selbst, seine Formatierung und das Speichern kommen ohne Qt aus. Deshalb taucht „Qt“ nur im Oberflächen-Ordner `src/vcl/oberflaeche/` und in der Entwicklerdokumentation auf.

Die Schreibhilfe befindet sich direkt neben dem Dokument. Sie weist dich auf mögliche Fehler hin, erklärt sie und bietet passende Korrekturvorschläge an. Du entscheidest selbst, welche Vorschläge du übernimmst. Nur Korrekturbefehle, die du ausdrücklich ausführst, verändern den Text direkt.

Zum Schreiben, Prüfen und Speichern brauchst du weder ein Benutzerkonto noch eine Internetverbindung. Online-KI und externe Schreibhilfen kommen nur zum Einsatz, wenn du sie selbst einrichtest.

## Die Idee hinter Lunivo

Ich möchte ein vollwertiges Office-Programm mit einer ebenso guten Rechtschreibhilfe entwickeln. Beide Ziele sind für mich gleich wichtig.

Die Schreibhilfe soll von Anfang an ein fester Bestandteil von Lunivo sein. Gleichzeitig soll das Programm alles bieten, was man von einer modernen Textverarbeitung erwartet.

Wer Schwierigkeiten mit der Rechtschreibung hat, hat deshalb nicht weniger Ideen oder Fantasie. Die Rechtschreibhilfe soll niemandem einen bestimmten Schreibstil vorgeben. Sie soll dabei helfen, eigene Gedanken so auszudrücken, wie man sie meint.

## Installation und Start

| Weg | Linux | Windows | macOS |
|---|---|---|---|
| Installieren | `sudo apt install ./Lunivo-Office_0.1.0_amd64.deb` | `Lunivo-Office_0.1.0_Setup.exe` ausführen | `.dmg` öffnen, App nach „Programme“ ziehen |
| Ohne Installation ausprobieren | `…_linux-portable.tar.gz` entpacken, `lunivo-office/lunivo-office` starten | `…_windows-portable.zip` entpacken, `lunivo-office\lunivo-office.exe` starten | `…-portable.zip` entpacken, App per Rechtsklick → „Öffnen“ starten |
| Aus dem Quellcode | `./skripte/starten.sh` | `python main.py` | `python3 main.py` |

Die Installationspakete und portablen Archive enthalten Python und alle benötigten Python-Bibliotheken. Für jedes Betriebssystem gibt es eigene Pakete. Während der Installation müssen deshalb keine weiteren Python-Bibliotheken heruntergeladen werden.

Unter Linux können zusätzliche Systembibliotheken erforderlich sein. Lunivo erkennt beim Start das Betriebssystem und verwendet die entsprechenden Verzeichnisse für Einstellungen, Daten und Zusatzpakete.

### Aus dem Quellcode (Linux)

Du benötigst Python 3.12 oder neuer, `python3-venv` und die Systembibliotheken für die Oberfläche (Qt).

Unter Debian, Ubuntu und Linux Mint kannst du die benötigten Systembibliotheken mit folgendem Befehl installieren:

```bash
sudo apt install libxcb-cursor0 libegl1 libxkbcommon-x11-0 libxcb-icccm4 libxcb-keysyms1 libxcb-shape0
```

```bash
git clone --branch umbau/baum-einsortiert https://github.com/nullforge86/Lunivo-Office.git
cd Lunivo-Office
./skripte/starten.sh
```

Beim ersten Start erstellt das Skript eine eigene Python-Umgebung (`.venv`) und installiert die Abhängigkeiten aus `requirements.txt`. Dafür ist einmalig eine Internetverbindung erforderlich. Die Python-Installation deines Systems bleibt unverändert.

Wenn du direkt ein Dokument öffnen möchtest, kannst du den Dateinamen beim Start angeben:

```bash
./skripte/starten.sh brief.docx
```

Mit `./skripte/starten.sh --eintrag` erstellst du einen Eintrag im Anwendungsmenü. Mit `./skripte/starten.sh --weg` entfernst du ihn wieder. Die Python-Umgebung und deine Dokumente bleiben dabei erhalten.

### Aus dem Quellcode (Windows, macOS)

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

macOS:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python main.py
```

Eine ausführliche Anleitung für die einzelnen Betriebssysteme sowie Informationen zu den verwendeten Verzeichnissen und Zusatzpaketen findest du in der [Installationsanleitung](dokumentation/benutzerhandbuch/installation.md).

## Was Lunivo kann und wie weit es ist

Lunivo erhält derzeit einen eigenen Dokumentenkern. Der Umbau ist noch nicht abgeschlossen. Einige der folgenden Funktionen sind deshalb noch nicht vollständig angebunden. Die Übersicht enthält auch Funktionen, die für die weitere Entwicklung vorgesehen sind.

- Acht Reiter: Start, Einfügen, Seitenlayout, Verweise, Überprüfen, Schreibhilfe, Ansicht und Abschnitt. Der Reiter Sendungen lässt sich bei Bedarf einblenden.
- Eine Schreibhilfe für häufige Verwechslungen, Rechtschreibung, Grammatik, Wortvorhersage, Silbentrennung und Vorlesen.
- Tabellen, Bilder, Formen, Diagramme, Formeln, Formatvorlagen, Kopf- und Fußzeilen sowie Seriendruck.
- Eine Oberfläche mit Seitenleiste, einem eigenen Reiter für jedes geöffnete Dokument und der Wahl zwischen Registerband und Symbolleisten.

## Dateiformate

| Aktion | Formate |
|---|---|
| Öffnen und Speichern | DOCX, ODT, RTF, TXT |
| Nur öffnen | DOTX, DOCM, FODT |
| Nur exportieren | PDF, PNG |

PDF-Dateien können nicht geöffnet werden. Auch XLSX, XLS, PPTX, PPT sowie die älteren Formate DOC und DOT werden nicht unterstützt.

Welche Einschränkungen bei den einzelnen Formaten bestehen, ist unter [Dateiformate](dokumentation/benutzerhandbuch/formate.md) und [Speichern](dokumentation/benutzerhandbuch/speichern.md) beschrieben.

## Offline und online

Zum Schreiben, Bearbeiten und Speichern benötigst du weder ein Benutzerkonto noch eine Internetverbindung. Auch die Rechtschreib- und Grammatikprüfung, Wortvorhersage, Silbentrennung, der Seriendruck und der PDF-Export arbeiten offline.

Bei Bedarf kannst du weitere Funktionen einrichten:

| Funktion | Voraussetzung | Internet |
|---|---|---|
| Offline-Übersetzung | Argos Translate mit installiertem Sprachpaket | nur zum Herunterladen |
| Lokale KI | Ollama mit heruntergeladenem Modell | nur zum Herunterladen des Modells |
| Erweiterte Grammatikprüfung | LanguageTool und Java | nur zum Herunterladen |
| Aufgenommene Stimmen und Leseschriften | `./skripte/stimme-holen.sh`, `./skripte/schrift-holen.sh` (Linux) | nur zum Herunterladen |
| Online-KI und Websuche | eigener API-Schlüssel des Anbieters | ja, der ausgewählte Text wird an den Anbieter übertragen |

## Datenschutz

Deine Dokumente bleiben dort, wo du sie speicherst. Einstellungen und Anwendungsdaten werden in den üblichen Benutzerverzeichnissen des jeweiligen Betriebssystems abgelegt (Linux: XDG-Verzeichnisse, Windows: `%APPDATA%`, macOS: `~/Library`).

Online-Dienste werden nur verwendet, wenn du sie selbst eingerichtet hast. Die lokalen Funktionen stehen dir auch ohne diese Dienste zur Verfügung.

## Hilfe und Dokumentation

Das Handbuch findest du auch direkt im Programm unter **☰ Menü → Hilfe → Handbuch**.

**Hintergrund**

- [Entstehung](dokumentation/entwicklung/entstehung.md)
- [Wohin Lunivo gehen soll](dokumentation/konzepte/richtung.md)
- [Konzept: Optionen](dokumentation/konzepte/konzept-optionen.md)
- [Konzept: Symbolsystem](dokumentation/konzepte/symbolsystem/konzept.md)

**Benutzerhandbuch**

- [Lies mich](dokumentation/benutzerhandbuch/liesmich.md)
- [Installation](dokumentation/benutzerhandbuch/installation.md)
- [Oberfläche](dokumentation/benutzerhandbuch/oberflaeche.md)
- [Lesen und Schreiben](dokumentation/benutzerhandbuch/lesen-und-schreiben.md)
- [Schreiben und Dokumente](dokumentation/benutzerhandbuch/schreiben-und-dokumente.md)
- [Tabellen und Steuerung](dokumentation/benutzerhandbuch/tabellen-und-steuerung.md)
- [Prüfung, Vorhersage und KI](dokumentation/benutzerhandbuch/pruefung-und-ki.md)
- [Einstellungen](dokumentation/benutzerhandbuch/einstellungen.md)
- [Speichern und Datensicherheit](dokumentation/benutzerhandbuch/speichern.md)
- [Dateiformate](dokumentation/benutzerhandbuch/formate.md)

**Aufbau des Programms**

- [Projektaufbau](dokumentation/README.md)
- [Aufbau: Registerband](dokumentation/architektur/aufbau-band.md)
- [Aufbau: Optionen](dokumentation/architektur/aufbau-optionen.md)
- [Aufbau: Dropdown-Menüs](dokumentation/architektur/dropdown-architektur.md)
- [Qt-Entkopplung](dokumentation/architektur/qt-entkopplung.md)
- [Layout-Schicht](dokumentation/architektur/layout-schicht.md)
- [UI-Technologie](dokumentation/architektur/ui-technologie.md)
- [Baukasten](dokumentation/entwicklung/baukasten.md)
- [Plattformen](dokumentation/entwicklung/plattformen.md)
- [Erweiterungen](dokumentation/entwicklung/erweiterungen.md)
- [Interne Funktionen (Inventar)](dokumentation/entwicklung/interne-funktionen.md)
- [Installationspakete](installationspakete/README.md)

## Mitmachen

Ich entwickle Lunivo derzeit allein. Eine vollwertige Textverarbeitung und eine gute Rechtschreibhilfe gleichzeitig zu entwickeln, ist eine umfangreiche Aufgabe. Rückmeldungen helfen mir dabei, besser zu verstehen, was bereits gut funktioniert und wo noch etwas fehlt.

Besonders interessieren mich die Erfahrungen von Menschen mit Legasthenie. Mich interessiert, was euch beim Schreiben hilft, wo Schwierigkeiten entstehen und was ihr euch von einer Textverarbeitung wünscht.

Du musst dafür weder programmieren können noch auf deine Rechtschreibung achten. Entscheidend ist, was du zu erzählen hast.

In den [GitHub Discussions](https://github.com/nullforge86/Lunivo-Office/discussions) kannst du deine Erfahrungen teilen, Fragen stellen oder Ideen einbringen. Fehler und konkrete Funktionswünsche kannst du als [Issue](https://github.com/nullforge86/Lunivo-Office/issues/new) melden.

## Lizenz

Lunivo steht unter der [MIT-Lizenz](LICENSE). Die mitgelieferten Lucide-Symbole stehen unter der ISC-Lizenz. Den zugehörigen Lizenztext findest du in [dokumentation/LIZENZ-LUCIDE.txt](dokumentation/LIZENZ-LUCIDE.txt).
