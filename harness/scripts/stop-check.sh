#!/usr/bin/env bash
# Blocking Stop hook of a role session, the safety net. In the
# mode guard of harness/wake.mode it blocks the end of a turn while the watch of the role (harness/.watch-<role>.pid) is not alive, with
# the reason to start it. It passes when the input has stop_hook_active true, in the modes rewake and off, and with no HARNESS_ROLE. It
# reads the hook input as JSON on stdin and prints a block decision as JSON; it passes by printing nothing.
. "$(dirname "$0")/lib.sh"

ROLE="$(hook_role)" || exit 0
INPUT="$(cat 2>/dev/null || true)"
if printf '%s' "$INPUT" | grep -Eq '"stop_hook_active"[[:space:]]*:[[:space:]]*true'; then
  exit 0
fi
[ "$(wake_mode)" = guard ] || exit 0
if watch_alive "$ROLE"; then
  exit 0
fi
printf '{"decision": "block", "reason": "The %s inbox watch is not running (harness/wake.mode is guard). Run ./harness/scripts/watch.sh %s with run_in_background, then end the turn."}\n' "$ROLE" "$ROLE"
exit 0
