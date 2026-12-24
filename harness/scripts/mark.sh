#!/usr/bin/env bash
# Transitions the status of a message; the receiver makes the transition. On done the message moves to archive/.
#   mark.sh <id> <in_progress|done|blocked>
# A task reaches done only when a result names it with re, and a question only when an answer does. A task or a question reaches done
# only from in_progress; a result, an answer or a status may close from new; blocked returns to in_progress. An archived message takes
# no transition.
. "$(dirname "$0")/lib.sh"

[ "$#" -ge 2 ] || die "usage: mark.sh <id> <in_progress|done|blocked>"
ID="$(norm_id "$1")"
NEW="$2"
case "$NEW" in in_progress|done|blocked) ;; *) die "status '$NEW' is outside the vocabulary (in_progress|done|blocked)" ;; esac

FILE="$(find_msg "$ID")" || die "message $ID is not in the channel"
case "$FILE" in "$CHANNEL_DIR"/archive/*) die "message $ID is archived (done); it takes no further transition" ;; esac
KIND="$(field "$FILE" type)"

if [ "$NEW" = "done" ]; then
  case "$KIND" in
    task)     find_reply "$ID" result >/dev/null || die "no result names task $ID with re: send the result first" ;;
    question) find_reply "$ID" answer >/dev/null || die "no answer names question $ID with re: receive the answer first" ;;
  esac
fi

CUR="$(awk 'NR==1 && $0!="---"{exit} NR>1 && $0=="---"{exit} NR>1 && /^status:[[:space:]]/{sub(/^status:[[:space:]]*/, ""); sub(/[[:space:]]+#.*$/, ""); print; exit}' "$FILE")"
[ -n "$CUR" ] || die "message $ID has no status line in its head"
case "$CUR>$NEW" in
  new\>in_progress|in_progress\>done|in_progress\>blocked|blocked\>in_progress|in_progress\>in_progress|blocked\>blocked) ;;
  new\>done)
    case "$KIND" in task|question) die "$KIND $ID is new; it reaches done only from in_progress" ;; esac ;;
  *) die "message $ID is $CUR; the transition $CUR -> $NEW is outside the protocol" ;;
esac

DEST="$FILE"
if [ "$NEW" = "done" ]; then
  mkdir -p "$CHANNEL_DIR/archive"
  DEST="$CHANNEL_DIR/archive/$ID.md"
fi
TMP="$(dirname "$DEST")/.$ID.tmp"
awk -v s="$NEW" '
  BEGIN{done=0; head=0}
  NR==1 && $0=="---" {head=1; print; next}
  head && $0=="---" {head=0; print; next}
  head && /^status:[[:space:]]/ && !done {print "status: " s; done=1; next}
  {print}
' "$FILE" > "$TMP"
mv "$TMP" "$DEST"
[ "$DEST" = "$FILE" ] || rm -f "$FILE"
if [ "$NEW" = "done" ]; then echo "$ID transitioned to done -> archive"; else echo "$ID transitioned to $NEW"; fi
