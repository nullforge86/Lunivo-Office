# Installation und Start

Lunivo Writer gibt es für Linux, Windows und macOS. Ob wirklich jede Funktion auf jedem System läuft, muss allerdings für jedes System einzeln geprüft werden. Du hast überall drei Möglichkeiten:

| Weg | Linux | Windows | macOS |
|---|---|---|---|
| Installieren | `.deb`-Paket | `Setup.exe` | `.dmg` |
| Ohne Installation ausprobieren | portables `tar.gz` | portables `zip` | portables `zip` mit der App |
| Aus dem Quellcode starten | `./skripte/starten.sh` | `python main.py` | `python3 main.py` |

Installationspakete und portable Archive bringen Python und alle nötigen Python-Bibliotheken mit. Unter Linux brauchst du eventuell noch ein paar Systembibliotheken für die Oberfläche, die stehen weiter unten. Gebaut werden die Pakete in GitHub Actions. Du findest sie als Artefakte des Laufs „Installationspakete bauen“ und bei einem Release als Release-Dateien. Wie der Bau funktioniert, steht in `installationspakete/README.md`.

## Linux (Debian, Ubuntu, Mint)

### Installieren

```bash
sudo apt install ./Lunivo-Office_0.1.0_amd64.deb
```

Danach liegt das Programm unter `/opt/lunivo-office`. Im Anwendungsmenü heißt es „Lunivo Office“, im Terminal startest du es mit `lunivo-office`. So wirst du es wieder los:

```bash
sudo apt remove lunivo-office
```

Deine Benutzerdaten bleiben dabei erhalten.

### Ohne Installation ausprobieren

```bash
tar -xzf Lunivo-Office_0.1.0_linux-portable.tar.gz
./lunivo-office/lunivo-office
```

Den entpackten Ordner kannst du hinlegen, wo du willst. Zum Entfernen löschst du ihn einfach. Die Bibliotheken für die Oberfläche müssen auf dem System vorhanden sein:

```bash
sudo apt install libxcb-cursor0 libegl1 libgl1 libxkbcommon-x11-0 libxcb-icccm4 libxcb-image0 libxcb-keysyms1 libxcb-render-util0 libxcb-shape0
```

### Aus dem Quellcode starten

Dafür brauchst du Python 3.12 oder neuer. Das Startskript legt im Projektordner eine eigene `.venv` an, dein System-Python bleibt unangetastet.

```bash
sudo apt install python3 python3-venv libxcb-cursor0 libegl1 libxkbcommon-x11-0 libxcb-icccm4 libxcb-keysyms1 libxcb-shape0
./skripte/starten.sh
```

Beim ersten Start lädt das Skript die Abhängigkeiten aus `requirements.txt` herunter. Nur dieses eine Mal ist eine Internetverbindung nötig. Du kannst auch gleich eine Datei mitgeben:

```bash
./skripte/starten.sh brief.docx
```

`./skripte/starten.sh --eintrag` trägt Lunivo ins Anwendungsmenü ein. `./skripte/starten.sh --weg` nimmt den Eintrag wieder heraus. Die virtuelle Umgebung und deine Dokumente bleiben dabei, wo sie sind.

## Windows

### Installieren

Starte `Lunivo-Office_0.1.0_Setup.exe`. Der Assistent fragt nach dem Installationsordner und bietet eine Desktop-Verknüpfung an. Danach findest du das Programm im Startmenü. Entfernen kannst du es über „Apps & Features“.

Der Installer ist nicht signiert, deshalb warnt Windows SmartScreen. Klick auf „Weitere Informationen“ und dann auf „Trotzdem ausführen“.

### Ohne Installation ausprobieren

Entpacke `Lunivo-Office_0.1.0_windows-portable.zip` und starte `lunivo-office\lunivo-office.exe`. Zum Entfernen löschst du den Ordner.

### Aus dem Quellcode starten

Du brauchst Python 3.12 oder neuer von python.org. Öffne die Eingabeaufforderung im Projektordner:

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python main.py
```

Die ersten beiden Zeilen brauchst du nur beim ersten Mal.

## macOS

### Installieren

Öffne `Lunivo-Office_0.1.0_macOS.dmg` (Apple Silicon) oder `Lunivo-Office_0.1.0_macOS_Intel.dmg` und zieh „Lunivo Office“ in den Ordner „Programme“. Zum Entfernen löschst du die App dort wieder.

Ob die App signiert und notarisiert ist, hängt davon ab, ob beim Bau die passenden Zugangsdaten hinterlegt waren. Ist sie nicht notarisiert, zeigt macOS beim ersten Start unter Umständen eine Sicherheitswarnung. Schau vor dem Öffnen, ob die Datei aus einer Quelle stammt, der du vertraust.

### Ohne Installation ausprobieren

Entpacke das portable `zip` und starte „Lunivo Office.app“ mit Rechtsklick und „Öffnen“. Die App kann an jedem beliebigen Ort liegen.

### Aus dem Quellcode starten

Du brauchst Python 3.12 oder neuer. Im Terminal im Projektordner:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python main.py
```

Auch hier brauchst du die ersten beiden Zeilen nur beim ersten Mal.

## Was sich je nach System unterscheidet

Jedes Paket wird auf dem System gebaut, für das es gedacht ist. Die Python-Paketverwaltung holt dabei für jede Bibliothek (Oberfläche, Schriftsatz, Übersetzung) genau die passende Fassung, und der Bau packt sie fest ins Paket. Beim Installieren wird also nichts mehr erkannt oder nachgeladen. Im Windows-Paket stecken die Windows-Bibliotheken schon drin.

Wo es gerade läuft, erkennt das Programm erst beim Start selbst (Modul `system.pfade`) und wählt danach seine Ordner:

| | Linux | Windows | macOS |
|---|---|---|---|
| Einstellungen (`einstellungen.json`) | `~/.config/lunivo/` | `%APPDATA%\lunivo\` | `~/Library/Application Support/lunivo/` |
| Anwendungsdaten | `~/.local/share/Lunivo/Lunivo Writer/` | `%APPDATA%\Lunivo\Lunivo Writer\` | `~/Library/Application Support/Lunivo/Lunivo Writer/` |
| Zwischenspeicher, Protokolle | `~/.cache/Lunivo/Lunivo Writer/` | `%LOCALAPPDATA%\Lunivo\Lunivo Writer\` | `~/Library/Caches/Lunivo/Lunivo Writer/` |
| Schriften des Systems | `/usr/share/fonts`, `~/.local/share/fonts` … | `C:\Windows\Fonts` … | `/Library/Fonts`, `~/Library/Fonts` … |

Zu den Anwendungsdaten gehören gelernte Schreibweisen, die KI-Konfiguration und Wiederherstellungsdateien. Deine Dokumente liegen dort, wo du sie gespeichert hast.

## Zusatzpakete

Zusatzpakete sucht Lunivo selbst, und zwar in dieser Reihenfolge:

1. im Benutzerordner unter `lunivo-office/<paket>` im Datenordner des Systems (Linux `~/.local/share`, Windows `%APPDATA%`, macOS `~/Library/Application Support`),
2. beim Programm in einem Ordner `<paket>` direkt daneben (dort liegt, was die Installationspakete mitbringen),
3. in jedem Ordner aus der Umgebungsvariablen `LUNIVO_ZUSATZPAKETE`, jeweils im Unterordner `<paket>`.

| Zusatzpaket | Ordnername | In den Paketen enthalten | Nachladen |
|---|---|---|---|
| Offline-Übersetzung (Argos) | `argos` | Deutsch ↔ Englisch | weitere Sprachen im Programm |
| Aufgenommene Stimmen (Piper) | `piper` | nein | Linux: `./skripte/stimme-holen.sh` |
| Leseschriften | Schriftordner `fonts/lunivo-office` | nein | Linux: `./skripte/schrift-holen.sh` |

Die beiden Lade-Skripte sind Shell-Skripte für Linux. Für Windows und macOS gibt es sie noch nicht. Startest du aus dem Quellcode, ist die Offline-Übersetzung nur dabei, wenn du `argostranslate` zusätzlich installierst.

Außerdem kannst du optional einbinden:

| Funktion | Voraussetzung | Speicherort |
|---|---|---|
| Gründlichere Grammatikprüfung | LanguageTool und Java | Ordner `languagetool` in den Anwendungsdaten |
| Lokale KI | Ollama und ein heruntergeladenes Modell | Ollama verwaltet das Modell |
| Online-KI | ein unterstützter Anbieter und dein eigener API-Schlüssel | Schlüssel in Lunivos Benutzerbereich |

Lunivo startet auch ohne all das. Dir fehlen dann nur die jeweiligen Funktionen.
