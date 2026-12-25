#!/usr/bin/env bash
# Reads or sets the wake switch harness/wake.mode. Setting it
# keeps the comment lines of the switch, writes the mode by a temporary file and a rename, and rings the doorbells of both roles, so
# that a blocked wait-inbox.sh reads the new mode at once and exits when the mode is no longer rewake. A hand edit of the switch is
# read at the next rescan (HARNESS_WAKE_RESCAN_SECONDS, default 600).
#   wake-mode.sh                        prints the mode
#   wake-mode.sh <rewake|guard|off>     sets the mode and rings interpreter and orchestrator
. "$(dirname "$0")/lib.sh"

if [ "$#" -eq 0 ]; then
  wake_mode
  exit 0
fi
[ "$#" -eq 1 ] || die "usage: wake-mode.sh [rewake|guard|off]"
case "$1" in rewake|guard|off) ;; *) die "mode '$1' is outside the vocabulary (rewake | guard | off)" ;; esac
OLD="$(wake_mode)"

TMP="$WAKE_MODE_FILE.tmp.$$"
{
  if [ -f "$WAKE_MODE_FILE" ]; then
    while IFS= read -r line || [ -n "$line" ]; do
      case "$line" in [[:lower:]]*) ;; *) printf '%s\n' "$line" ;; esac
    done < "$WAKE_MODE_FILE"
  fi
  printf '%s\n' "$1"
} > "$TMP"
mv -f "$TMP" "$WAKE_MODE_FILE"
ring interpreter
ring orchestrator
echo "wake mode: $1 (was $OLD); rang the doorbells of interpreter and orchestrator"
