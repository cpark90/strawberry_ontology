#!/usr/bin/env bash
# Lists the unprocessed (not done) messages of a role inbox in id order, or prints one message.
#   inbox.sh <interpreter|orchestrator>
#   inbox.sh --show <id>    prints one message of the two inboxes or archive/ after a line `# <path>`; exits 1 when the id is absent
. "$(dirname "$0")/lib.sh"

[ "$#" -ge 1 ] || die "usage: inbox.sh <interpreter|orchestrator> | inbox.sh --show <id>"

if [ "$1" = "--show" ]; then
  [ "$#" -ge 2 ] || die "usage: inbox.sh --show <id>"
  ID="$(norm_id "$2")"
  FILE="$(find_msg "$ID")" || die "message $ID is not in the channel"
  echo "# $FILE"
  cat "$FILE"
  exit 0
fi

DIR="$(inbox_dir "$1")"
mkdir -p "$DIR"
found=0
for f in "$DIR"/*.md; do
  [ -e "$f" ] || continue
  st="$(field "$f" status)"
  [ "$st" = "done" ] && continue
  found=1
  printf '%-6s %-7s %-9s %-12s %s\n' "$(field "$f" id)" "$(field "$f" from)" "$(field "$f" type)" "$st" "$(field "$f" subject)"
done
[ "$found" = 1 ] || echo "(inbox is empty: $(canon_role "$1"))"
exit 0
