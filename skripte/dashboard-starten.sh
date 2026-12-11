#!/usr/bin/env bash
#
# dashboard-starten.sh — startet Lunivo Nexus, die Übersicht (Dashboard) von Lunivo Office.
#
# Befehle:
#   ./skripte/dashboard-starten.sh
#   ./skripte/dashboard-starten.sh --eintrag   Menüeintrag mit eigenem Symbol anlegen
#   ./skripte/dashboard-starten.sh --weg       Menüeintrag entfernen
#
set -euo pipefail

# Projektordner automatisch ermitteln
HIER="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"

EINTRAG="$HOME/.local/share/applications/lunivo-dashboard.desktop"
ICON="$HIER/ressourcen/symbole/varianten/Abstrakt-Dashboard/lunivo-dashboard-256.png"

if [[ "${1:-}" == "--weg" ]]; then
    rm -f "$EINTRAG"
    echo "Lunivo Nexus wurde aus dem Anwendungsmenü entfernt."
    exit 0
fi

if [[ "${1:-}" == "--eintrag" ]]; then
    mkdir -p "$(dirname "$EINTRAG")"

    cat > "$EINTRAG" <<DESKTOP
[Desktop Entry]
Version=1.0
Type=Application
Name=Lunivo Nexus
Comment=Dokumente von Lunivo Office verwalten
Exec=bash "$HIER/skripte/dashboard-starten.sh"
Icon=$ICON
Terminal=false
StartupNotify=true
StartupWMClass=lunivo-dashboard
Categories=Office;
DESKTOP

    chmod 644 "$EINTRAG"
    echo "Menüeintrag angelegt: $EINTRAG"
    exit 0
fi

# Python-Umgebung und Pakete prüft starten.sh
exec bash "$HIER/skripte/starten.sh" --dashboard "$@"
