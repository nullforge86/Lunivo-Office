# Unterstützte Plattformen

Linux ist die ursprüngliche Entwicklungsplattform. Für Linux, Windows und macOS sind Installationsbuilds in `.github/workflows/build-installers.yml` vorgesehen. Ein Build allein belegt keine vollständige Funktionskompatibilität.

Systemabhängige Dienste liegen unter `src/system/`; Qt-Anbindung unter `src/vcl/qt/`.

Installationswege: [Installation und Start](../benutzerhandbuch/installation.md). Maßgeblich sind die aktuellen Dateien unter `installationspakete/` und der Build-Workflow.

## Historische Paketierung

Die folgenden Angaben beschreiben einen früheren Paketierungsstand, keine aktuelle Bauanleitung.

## Paket (.deb)

`werkzeuge/erstellung/deb-bauen.sh` baut genau eine `.deb` (Anwendung unter `/opt/stevie-empire/lunivo-office/`, Starter `stevie-lunivo-office.desktop`,
Symlink `/usr/bin/lunivo-office`). `torch` kommt nur als CPU-Version hinein (sonst mehrere GB durch CUDA). Die Argos-Sprachpakete
Deutsch<->Englisch lädt `werkzeuge/erstellung/argos-holen.sh` zur Bauzeit nach `/opt/stevie-empire/lunivo-office/argos/`; weitere Sprachen lädt das Programm
nur auf Wunsch (`ki/argos.py`). Nicht in der CI ausgeführt.
