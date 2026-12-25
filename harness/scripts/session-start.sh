#!/usr/bin/env bash
# SessionStart hook of a role session (startup, resume, compact). It prints the role, the inbox state and the wait rule of the mode in harness/wake.mode, which enter the context. With no
# HARNESS_ROLE it prints nothing.
. "$(dirname "$0")/lib.sh"

ROLE="$(hook_role)" || exit 0
MODE="$(wake_mode)"
echo "Harness role of this session: $ROLE (HARNESS_ROLE; guide harness/agents/$ROLE.md). Wake mode: $MODE (harness/wake.mode)."
echo "Inbox of $ROLE:"
bash "$HARNESS_DIR/scripts/inbox.sh" "$ROLE"
case "$MODE" in
  rewake) echo "Wait rule: a Stop hook waits on the $ROLE inbox after every turn and wakes this session when a new message arrives. Do not start watch.sh; end the turn to wait." ;;
  guard)  echo "Wait rule: keep ./harness/scripts/watch.sh $ROLE running with run_in_background. A Stop hook blocks the end of a turn while it is not alive." ;;
  *)      echo "Wait rule: no wake hook acts. Run ./harness/scripts/watch.sh $ROLE with run_in_background and start it again after each batch (harness/README.md, Receive watch)." ;;
esac
exit 0
