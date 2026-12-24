#!/usr/bin/env bash
# Waits until a new message appears in a role inbox, then lists it and exits 0. A role session runs it in the background so that it
# wakes when a message arrives.
#   watch.sh <interpreter|orchestrator> [rescan_seconds] [max_seconds]      max_seconds 0 waits without limit
# The wait is the doorbell: the watch opens harness/.watch-<role>.fifo, scans the inbox once and then blocks on the
# pipe with the read builtin, so that it starts no program and uses no CPU while idle. send.sh rings the pipe after it writes a message;
# the watch rescans on a ring and, as a safety net, after rescan_seconds (default HARNESS_WAKE_RESCAN_SECONDS, else 600) without one.
# Exit codes: 0 new messages listed / 1 usage error / 2 timeout / 3 a watch of the same role already runs / 143 ended by a signal.
# Any code but 0 says nothing about the inbox: the receiver reads the inbox once directly and starts the watch again.
# One watch per role: an exclusive lock held for the life of the watch, and the PID file harness/.watch-<role>.pid.
. "$(dirname "$0")/lib.sh"

[ "$#" -ge 1 ] || die "usage: watch.sh <interpreter|orchestrator> [rescan_seconds] [max_seconds]"
ROLE="$(canon_role "$1")" || exit 1
RESCAN="${2:-${HARNESS_WAKE_RESCAN_SECONDS:-600}}"
MAX="${3:-0}"
[[ "$RESCAN" =~ ^[0-9]+$ ]] && [ "$RESCAN" -gt 0 ] || die "rescan seconds '$RESCAN' is not a whole number above 0"
[[ "$MAX" =~ ^[0-9]+$ ]] || die "max seconds '$MAX' is not a whole number"
DIR="$(inbox_dir "$ROLE")"
mkdir -p "$DIR"

PID_FILE="$STATE_DIR/.watch-$ROLE.pid"
exec 8>"$PID_FILE.lock"
rc=0
platform_tools lock 8 || rc=$?
if [ "$rc" = 75 ]; then
  echo "already watching: PID $(cat "$PID_FILE" 2>/dev/null || echo '?')"
  exit 3
fi
[ "$rc" = 0 ] || die "no lock on $PID_FILE.lock: the watch does not start"
open_doorbell "$STATE_DIR/.watch-$ROLE.fifo"
echo "$$" > "$PID_FILE"
cleanup() { [ "$(cat "$PID_FILE" 2>/dev/null || true)" = "$$" ] && rm -f "$PID_FILE"; return 0; }
trap cleanup EXIT
trap 'exit 143' INT TERM HUP

has_new() {
  local f
  for f in "$DIR"/*.md; do
    [ -e "$f" ] || continue
    hfield "$f" status || continue
    [ "$HFIELD" = "new" ] && return 0
  done
  return 1
}

if has_new; then
  echo "the $ROLE inbox already has new messages:"
  bash "$HARNESS_DIR/scripts/inbox.sh" "$ROLE"
  exit 0
fi
# A test hook: a pause between the first scan and the first block, in which a test rings to show that no wake is lost.
if [ -n "${HARNESS_WAKE_TEST_PAUSE:-}" ]; then sleep "$HARNESS_WAKE_TEST_PAUSE"; fi

start=$SECONDS
while true; do
  t="$RESCAN"
  if [ "$MAX" -gt 0 ]; then
    left=$((MAX - (SECONDS - start)))
    if [ "$left" -le 0 ]; then
      echo "no new message in the $ROLE inbox for ${MAX} seconds: timeout"
      exit 2
    fi
    [ "$left" -ge "$t" ] || t="$left"
  fi
  wait_ring "$t" || true
  if has_new; then
    echo "new messages arrived in the $ROLE inbox:"
    bash "$HARNESS_DIR/scripts/inbox.sh" "$ROLE"
    exit 0
  fi
done
