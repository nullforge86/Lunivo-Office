# Unterstützte Plattformen

Lunivo ist ursprünglich unter Linux entstanden. In `.github/workflows/build-installers.yml` sind Installationspakete für Linux, Windows und macOS eingerichtet. Dass ein Paket gebaut werden kann, heißt aber noch nicht, dass auf dem jeweiligen System auch alles funktioniert. Das muss für jedes System eigens getestet werden.

Alles Systemabhängige liegt unter `src/system/`, die Anbindung an Qt unter `src/vcl/qt/`.

Wie man Lunivo installiert, steht in [Installation und Start](../benutzerhandbuch/installation.md). Im Zweifel gelten die aktuellen Dateien unter `installationspakete/` und der Build-Workflow.
