#!/usr/bin/env bash
# Stop hook with asyncRewake of a role session. It runs in the
# background at every turn end and, in the mode rewake of harness/wake.mode, waits for a `new` message of the role inbox whose id it
# has not announced yet. Then it rewrites harness/.wake-<role>.announced to the ids that are still in the inbox plus the new ones,
# prints the inbox list on stderr and exits 2, which wakes the idle session with that text.
#   wait-inbox.sh [role]      the role defaults to HARNESS_ROLE; with no HARNESS_ROLE it does nothing
# The wait is the doorbell: the waiter opens harness/.wake-<role>.fifo, scans the inbox once and then blocks on the pipe with the read
# builtin, so that it starts no program and uses no CPU while idle. send.sh rings the pipe after it writes a message, and wake-mode.sh
# rings it after it changes the mode; the waiter rescans the inbox and the mode on a ring and, as a safety net that also reads a hand
# edit of wake.mode, after HARNESS_WAKE_RESCAN_SECONDS (default 600) without one.
# Exit codes: 2 new messages announced, or a heartbeat after HARNESS_WAKE_MAX_SECONDS (default 86100, below the hook timeout 86400 of
# .claude/settings.json; 0 waits until the timeout ends it) / 0 nothing to do: no role, a mode other than rewake, or a waiter of the
# same role already runs (lock harness/.wake-<role>.lock, PID file harness/.wake-<role>.pid).
. "$(dirname "$0")/lib.sh"

hook_role >/dev/null || exit 0
ROLE="$(canon_role "${1:-$(hook_role)}")" || exit 0
read_wake_mode
[ "$WAKE_MODE" = rewake ] || exit 0
RESCAN="${HARNESS_WAKE_RESCAN_SECONDS:-600}"
MAX="${HARNESS_WAKE_MAX_SECONDS:-86100}"
[[ "$RESCAN" =~ ^[0-9]+$ ]] && [ "$RESCAN" -gt 0 ] || RESCAN=600
[[ "$MAX" =~ ^[0-9]+$ ]] || MAX=86100
DIR="$(inbox_dir "$ROLE")"
mkdir -p "$DIR" "$STATE_DIR"

LOCK="$STATE_DIR/.wake-$ROLE.lock"
SEEN="$STATE_DIR/.wake-$ROLE.announced"
PID_FILE="$STATE_DIR/.wake-$ROLE.pid"
exec 8>"$LOCK"
rc=0
platform_tools lock 8 || rc=$?
[ "$rc" != 75 ] || exit 0
[ "$rc" = 0 ] || die "no lock on $LOCK: the waiter does not start"
open_doorbell "$STATE_DIR/.wake-$ROLE.fifo"
echo "$$" > "$PID_FILE"
trap '[ "$(cat "$PID_FILE" 2>/dev/null || true)" = "$$" ] && rm -f "$PID_FILE"; true' EXIT

SEEN_IDS=" "  # the announced ids, each between two spaces
if [ -f "$SEEN" ]; then
  while IFS= read -r id || [ -n "$id" ]; do
    [ -z "$id" ] || SEEN_IDS="$SEEN_IDS$id "
  done < "$SEEN"
fi

announced() { case "$SEEN_IDS" in *" $1 "*) return 0 ;; esac; return 1; }

# Sets PRESENT to the ids in the inbox and NEW_IDS to the ids of new messages not yet announced, with bash builtins only.
scan() {
  local f id
  PRESENT=()
  NEW_IDS=()
  for f in "$DIR"/*.md; do
    [ -e "$f" ] || continue
    hfield "$f" id || continue
    id="$HFIELD"
    [ -n "$id" ] || continue
    PRESENT+=("$id")
    hfield "$f" status || continue
    if [ "$HFIELD" = new ] && ! announced "$id"; then NEW_IDS+=("$id"); fi
  done
}

# The announced file keeps only the announced ids that are still in the inbox, and the new ones (bounded runtime files).
announce() {
  local id keep=()
  for id in "${PRESENT[@]}"; do
    if announced "$id"; then keep+=("$id"); fi
  done
  printf '%s\n' ${keep[@]+"${keep[@]}"} "${NEW_IDS[@]}" > "$SEEN.tmp"
  mv -f "$SEEN.tmp" "$SEEN"
  {
    echo "Wake hook: new message ${NEW_IDS[*]} in the $ROLE inbox. Handle it by harness/agents/$ROLE.md:"
    bash "$HARNESS_DIR/scripts/inbox.sh" "$ROLE"
  } >&2
}

first=1
start=$SECONDS
while true; do
  scan
  if [ "${#NEW_IDS[@]}" -gt 0 ]; then
    announce
    exit 2
  fi
  read_wake_mode
  [ "$WAKE_MODE" = rewake ] || exit 0
  t="$RESCAN"
  if [ "$MAX" -gt 0 ]; then
    left=$((MAX - (SECONDS - start)))
    if [ "$left" -le 0 ]; then
      echo "Wake hook heartbeat: no new message in the $ROLE inbox for $MAX s. Nothing to do; end the turn, which re-arms the waiter." >&2
      exit 2
    fi
    [ "$left" -ge "$t" ] || t="$left"
  fi
  # A test hook: a pause between the first scan and the first block, in which a test rings to show that no wake is lost.
  if [ "$first" = 1 ] && [ -n "${HARNESS_WAKE_TEST_PAUSE:-}" ]; then sleep "$HARNESS_WAKE_TEST_PAUSE"; fi
  first=0
  wait_ring "$t" || true
done
