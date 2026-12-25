#!/usr/bin/env bash
# Creates the channel message with the next id. The body is stdin.
#   send.sh <from> <to> <type> <subject...>
#   RE=<id>          the message this message answers: required for answer and result
#   SOURCE=<Q-id>    the questionnaire that is the ground (must exist in questionnaires/ or questionnaires/archive/)
# Example:
#   printf '%s\n' "Decided by D3-a." | RE=0013 SOURCE=Q-0002 ./harness/scripts/send.sh interpreter orchestrator answer "The base of the harness"
# The pre-send check is the Bazel binary `doc_check message --message` (format, direction, required re, required sections, language). On FAIL the
# message is not sent and no number is claimed. This script checks what that check cannot see: that re exists with the right type and
# that the source questionnaire exists. The number is claimed only after every check passes; the write is a temporary file and a rename.
. "$(dirname "$0")/lib.sh"

[ "$#" -ge 4 ] || die "usage: send.sh <from> <to> <type> <subject...>  (body on stdin)"
FROM="$( (canon_role "$1") 2>/dev/null || printf '%s\n' "$1")"
TO="$( (canon_role "$2") 2>/dev/null || printf '%s\n' "$2")"
TYPE="$3"; shift 3
SUBJECT="$*"
RE="${RE:-}"
SOURCE="${SOURCE:-}"

if [ -n "$RE" ]; then
  RE="$(norm_id "$RE")"
  RE_FILE="$(find_msg "$RE")" || die "re message $RE is not in the channel"
  RE_TYPE="$(field "$RE_FILE" type)"
  case "$TYPE" in
    answer) [ "$RE_TYPE" = question ] || die "the re of answer must be a question ($RE is $RE_TYPE)" ;;
    result) [ "$RE_TYPE" = task ] || die "the re of result must be a task ($RE is $RE_TYPE)" ;;
  esac
fi

if [ -n "$SOURCE" ]; then
  [ -f "$QUESTIONNAIRE_DIR/$SOURCE.md" ] || [ -f "$QUESTIONNAIRE_DIR/archive/$SOURCE.md" ] \
    || die "source questionnaire $SOURCE does not exist in $QUESTIONNAIRE_DIR or its archive"
fi

BODY="$(cat)"
CREATED="$(date +%Y-%m-%dT%H:%M:%S%z)"  # +0900, which becomes +09:00
CREATED="${CREATED%??}:${CREATED#"${CREATED%??}"}"

render() {
  echo "---"
  echo "id: $1"
  echo "from: $FROM"
  echo "to: $TO"
  echo "type: $TYPE"
  echo "status: new"
  [ -n "$RE" ] && echo "re: $RE"
  [ -n "$SOURCE" ] && echo "source: $SOURCE"
  echo "subject: $SUBJECT"
  echo "created: $CREATED"
  echo "---"
  echo
  printf '%s\n' "$BODY"
}

CHECK_TMP="$(mktemp -d "${TMPDIR:-/tmp}/harness-send.XXXXXX")"
trap 'rm -rf "$CHECK_TMP"' EXIT
render 0000 > "$CHECK_TMP/0000.md"
CHECK_BIN="$(doc_check_bin)" || die "the pre-send check does not build (bazel build @agent_harness//harness:doc_check): the message was not sent"
set +e
HARNESS_VALUES_DIR="$HARNESS_DIR/scripts" "$CHECK_BIN" message --message "$CHECK_TMP/0000.md" --root "$ROOT_DIR" >"$CHECK_TMP/out" 2>&1
rc=$?
set -e
if [ "$rc" -ne 0 ]; then
  sed "s#$CHECK_TMP/0000.md#(message to send)#g" "$CHECK_TMP/out" >&2
  [ "$rc" -eq 1 ] && die "the pre-send check is FAIL (doc-message): the message was not sent (no number was claimed)"
  die "the pre-send check gave no judgement (exit code $rc): the message was not sent"
fi

DIR="$(inbox_dir "$TO")"
mkdir -p "$DIR"
ID="$(claim_seq)"
FILE="$DIR/$ID.md"
TMP="$DIR/.$ID.tmp"
render "$ID" > "$TMP"
[ ! -e "$FILE" ] || { rm -f "$TMP"; die "message $ID exists at $FILE: nothing was overwritten"; }
mv "$TMP" "$FILE"
ring "$TO" || true
echo "sent $ID -> $TO : [$TYPE] $SUBJECT"
echo "$FILE"
