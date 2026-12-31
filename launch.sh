#!/usr/bin/env bash
set -euo pipefail
app="$(cd "$(dirname "$0")" && pwd)/sysmon"
if [[ ! -x "$app" ]]; then
    printf 'Missing executable: %s\n' "$app" >&2
    exit 1
fi
case "${1:-}" in
    --here) shift; exec "$app" "$@" ;;
    --help|-h) printf 'launch.sh [--here] [sysmon options]\n'; exec "$app" --help ;;
esac

# Configure only the new tab. Never kill another session or change a saved profile.
exec /usr/bin/osascript - "$app" "$@" <<'APPLESCRIPT'
on run argv
    set commandText to "TERM=xterm-256color"
    repeat with arg in argv
        set commandText to commandText & " " & quoted form of (contents of arg)
    end repeat
    tell application "Terminal"
        set t to do script commandText
        set newTTY to tty of t
        try
            set current settings of t to settings set "Homebrew"
            set font size of t to 13
        end try
        set custom title of t to "m5-node — zsh"
    end tell
    try
        tell application "Finder" to set area to bounds of window of desktop
        tell application "Terminal"
            repeat with w in windows
                if (tty of selected tab of w) is newTTY and (count of tabs of w) is 1 then
                    set bounds of w to {0, 38, item 3 of area, item 4 of area}
                    exit repeat
                end if
            end repeat
        end tell
    end try
end run
APPLESCRIPT
