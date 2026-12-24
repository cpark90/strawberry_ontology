#!/usr/bin/env bash
# Prints one line per role: whether its session is alive, whether
# its wake waiter and its watch are alive, and the age of the oldest `new` message of its inbox, marked STALE above HARNESS_STALE_SECONDS
# (default 600, ten minutes).
#   status.sh
# A session is alive when a process named claude with its working directory at the project root carries HARNESS_ROLE=<role> in its
# environment; a session with no HARNESS_ROLE is found by its start prompt naming harness/agents/<role>.md. Where neither /proc nor ps and lsof
# tell, the session is `unknown`.
# The age of a message is read from its `created` field, or from the file time when the field does not parse.
. "$(dirname "$0")/lib.sh"

STALE="${HARNESS_STALE_SECONDS:-600}"
now="$(date +%s)"

alive_or_none() { if pid_alive "$1"; then echo "alive (pid $(cat "$1"))"; else echo "none"; fi; }

for ROLE in interpreter orchestrator; do
  DIR="$(inbox_dir "$ROLE")"
  oldest="" age=-1
  for f in "$DIR"/*.md; do
    [ -e "$f" ] || continue
    [ "$(field "$f" status)" = "new" ] || continue
    t="$(platform_tools seconds "$(field "$f" created)" "$f")" || continue  # archived since the glob
    a=$((now - t))
    if [ "$a" -gt "$age" ]; then age="$a"; oldest="$(field "$f" id)"; fi
  done
  if [ -z "$oldest" ]; then
    msg="no new message"
  else
    msg="oldest new $oldest $((age / 60)) min"
    [ "$age" -gt "$STALE" ] && msg="$msg STALE"
  fi
  printf '%-12s session %s; waiter %s; watch %s; %s\n' "$ROLE" "$(platform_tools session "$ROOT_DIR" "$ROLE")" \
    "$(alive_or_none "$STATE_DIR/.wake-$ROLE.pid")" "$(watch_alive "$ROLE" && alive_or_none "$STATE_DIR/.watch-$ROLE.pid" || echo none)" "$msg"
done
exit 0
