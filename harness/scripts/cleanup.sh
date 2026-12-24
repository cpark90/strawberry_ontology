#!/usr/bin/env bash
# Deletes what this project created and no longer uses, in four places only:
#   (i)  the session directories of this project under ${CLAUDE_CODE_TMPDIR:-$HOME/.cache/claude-tmp}/claude-<uid>/<project>/,
#        where <project> is the project path with every character but letters and digits turned into -, whose session is not live;
#   (ii) the runtime files harness/.watch-<role>.* and harness/.wake-<role>.* (pid, lock and pipe files) that no running process
#        holds, whose pid no longer runs and whose lock is free. The lock also tells of a watch that this /proc does not show, such as
#        one outside a container. The `.announced` files of the waiter are kept.
#   (iii) the scratch directories claude-<uid>/s/<number>/ under the same temp root, of which no session is live and that no process holds;
#   (iv) the logs java.log.* of ended Bazel servers in the output base of this project, older than HARNESS_CLEANUP_LOG_DAYS days [7].
#        The output base is the one that `bazel-out` of the project leads to, and its file DO_NOT_BUILD_HERE must name the project.
#        Nothing else of Bazel is touched: other projects share its caches and its installation.
# Whose a directory is. Two project paths can give one <project>, and a scratch directory names no project at all, so a directory of (i)
# and (iii) is deleted only on proof: the client writes the working directory and the scratch directory of a session into its
# transcript, ${CLAUDE_CONFIG_DIR:-$HOME/.claude}/projects/<project>/<session>.jsonl. A session is of this project when its transcript
# stands in the folder of this project, records the project path first and no path outside the project. A scratch directory is of this
# project when every session that records it, in any project, is. Without this proof a directory is kept and counted as `not proven`;
# that holds for one whose transcript the client has deleted, too.
#   cleanup.sh [--dry-run] [--list]
#     --dry-run   delete nothing; print each path it would delete, then the counts
#     --list      print each deleted path before the counts
# It prints one line of counts. It never reads or deletes under /tmp/claude-<uid>/: a temp root there is refused.
#
# Live sessions. A session directory is live when one of these names its id:
#   - any process holds a path inside it open (a running session holds its `tasks` directory, and a background shell its output
#     file): the fd links of $HARNESS_CLEANUP_PROC/<pid>/fd;
#   - CLAUDE_CODE_SESSION_ID=<id> in the environment of any process (the children of a session carry it);
#   - `--session-id <id>` on the command line of any process (a session of the client's background service).
# A directory changed within HARNESS_CLEANUP_GRACE_MIN minutes [60] is kept as well, for a session that starts and holds nothing yet. When no
# fd link can be read at all, as on macOS, which has no /proc, the script cannot tell and deletes nothing: no directory, no log and no
# runtime file. Processes of other users are not readable and count
# as absent; their sessions do not write under this user's temp root.
# Environment: HARNESS_CLEANUP_PROC [/proc] and HARNESS_CLEANUP_UID [id -u] are moved by the tests; CLAUDE_CODE_TMPDIR as the start scripts set it;
# CLAUDE_CONFIG_DIR as the client reads it; HARNESS_CLEANUP_LOG_DAYS [7], a whole number.
set -uo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
platform_tools() { python3 -I "$ROOT/harness/scripts/platform_tools.py" "$@"; }
DRY=0; LIST=0
for a in "$@"; do
  case "$a" in
    --dry-run) DRY=1 ;;
    --list) LIST=1 ;;
    *) echo "usage: cleanup.sh [--dry-run] [--list]" >&2; exit 2 ;;
  esac
done
REAL="$(cd "$ROOT" && pwd -P)"  # the path that the links of /proc name
PROC="${HARNESS_CLEANUP_PROC:-/proc}"
UIDN="${HARNESS_CLEANUP_UID:-$(id -u)}"
GRACE="${HARNESS_CLEANUP_GRACE_MIN:-60}"
TMPROOT="${CLAUDE_CODE_TMPDIR:-$HOME/.cache/claude-tmp}"
TMPROOT="${TMPROOT%/}/claude-$UIDN"
LOG_DAYS="${HARNESS_CLEANUP_LOG_DAYS:-7}"
case "$LOG_DAYS" in ''|*[!0-9]*) LOG_DAYS=7 ;; esac
note=""
case "$TMPROOT" in /tmp/claude-*) note="; the temp root $TMPROOT is refused" ;; esac
# The links of /proc are resolved, so the temp root is too.
TMPROOT="$(platform_tools realpath "$TMPROOT")"
[ -n "$TMPROOT" ] || { echo "cleanup: python3 does not run, so nothing is deleted"; exit 0; }
case "$TMPROOT" in /tmp/claude-*) note="; the temp root $TMPROOT is refused" ;; esac
BASE="$TMPROOT/${ROOT//[^A-Za-z0-9]/-}"
NOW="$(date +%s)"

PROCESSES="$(platform_tools processes "$PROC")"
HELD="$(printf '%s\n' "$PROCESSES" | sed -n 's/^H //p')"
blind=""
[ -n "$HELD" ] || blind="; no process can be read under $PROC, so nothing is deleted"
# The live sessions of every project: a scratch directory can have a session of another one.
IDS="$(
  printf '%s\n' "$HELD" | B="$TMPROOT/" awk 'index($0, ENVIRON["B"]) == 1 { split(substr($0, length(ENVIRON["B"]) + 1), p, "/"); print p[2] }'
  printf '%s\n' "$PROCESSES" | sed -n 's/^I //p'
)"

# What the transcripts prove: `S <session>` for a session of this project, `D <number> <session>` for each session of a scratch directory
# that only sessions of this project record. Nothing is proven when a transcript cannot be read.
PROVEN=""
if [ -z "$note$blind" ]; then
  PROVEN="$(platform_tools transcripts "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/projects" "$ROOT" "$BASE" 2>/dev/null)" || PROVEN=""
fi

del=0; kept_live=0; kept_recent=0; kept_unknown=0; kept_other=0; fdel=0; fkept=0
sdel=0; slive=0; srecent=0; sunknown=0; sother=0; ldel=0; lkept=0
remove() {  # false when the path could not be deleted
  if [ "$DRY" = 1 ]; then echo "would delete: $1"; return 0; fi
  rm -rf -- "$1" 2>/dev/null || { echo "not deleted: $1"; return 1; }
  [ "$LIST" = 0 ] || echo "deleted: $1"
}
recent() {  # true when one of the paths changed within the grace time
  local mt; mt="$(platform_tools mtime "$@")"
  [ $((NOW - ${mt:-$NOW})) -lt $((GRACE * 60)) ]
}

# (i) session directories
if [ -z "$note" ]; then
  for d in "$BASE"/*/; do
    d="${d%/}"; id="${d##*/}"
    [ -d "$d" ] && [ ! -L "$d" ] && [ ! -L "$BASE" ] || continue
    if [ -z "$HELD" ]; then kept_unknown=$((kept_unknown + 1)); continue; fi
    if printf '%s\n' "$IDS" | grep -qxF -- "$id"; then kept_live=$((kept_live + 1)); continue; fi
    if recent "$d"; then kept_recent=$((kept_recent + 1)); continue; fi
    if ! printf '%s\n' "$PROVEN" | grep -qxF -- "S $id"; then kept_other=$((kept_other + 1)); continue; fi
    remove "$d" && del=$((del + 1))
  done

  # (iii) scratch directories
  for d in "$TMPROOT"/s/*/; do
    d="${d%/}"
    [ -d "$d" ] && [ ! -L "$d" ] || continue
    if [ -z "$HELD" ]; then sunknown=$((sunknown + 1)); continue; fi
    owners="$(printf '%s\n' "$PROVEN" | N="${d##*/}" awk '$1 == "D" && $2 "" == ENVIRON["N"] "" { print $3 }')"
    if [ -z "$owners" ]; then sother=$((sother + 1)); continue; fi
    if printf '%s\n' "$IDS" | grep -qxF -- "$owners" ||
       printf '%s\n' "$HELD" | D="$d/" awk 'index($0, ENVIRON["D"]) == 1 { f = 1 } END { exit !f }'; then slive=$((slive + 1)); continue; fi
    if recent "$d" "$d/scratchpad"; then srecent=$((srecent + 1)); continue; fi
    remove "$d" && sdel=$((sdel + 1))
  done
fi

# (iv) logs of ended Bazel servers
OUT="$(readlink -- "$ROOT/bazel-out" 2>/dev/null)"
OUT="${OUT%%/execroot/*}"
if [ -n "$OUT" ] && [ -f "$OUT/DO_NOT_BUILD_HERE" ] && [ "$(cat -- "$OUT/DO_NOT_BUILD_HERE")" -ef "$ROOT" ]; then
  OUT="$(cd "$OUT" && pwd -P)"
  now_log="$(readlink -- "$OUT/java.log" 2>/dev/null)"
  for f in "$OUT"/java.log.*; do
    [ -f "$f" ] && [ ! -L "$f" ] || continue
    mt="$(platform_tools mtime "$f" || echo "$NOW")"
    if [ -z "$HELD" ] || [ "${f##*/}" = "${now_log##*/}" ] || printf '%s\n' "$HELD" | grep -qxF -- "$f" ||
       [ $((NOW - mt)) -lt $((LOG_DAYS * 86400)) ]; then lkept=$((lkept + 1)); continue; fi
    remove "$f" && ldel=$((ldel + 1))
  done
fi

# (ii) runtime files of the harness
in_use() {  # true when the watch or the waiter that a runtime file belongs to holds its lock, or when the lock cannot be tried
  local stem="${1##*/}" lock
  stem="${stem#.}"; stem="${stem%%.*}"
  case "$stem" in watch-*) lock="$REAL/harness/.$stem.pid.lock" ;; *) lock="$REAL/harness/.$stem.lock" ;; esac
  [ -e "$lock" ] || return 1
  ! (exec 8<"$lock" && platform_tools lock 8)
}
for f in "$REAL"/harness/.watch-* "$REAL"/harness/.wake-*; do
  [ -e "$f" ] || [ -p "$f" ] || continue
  case "$f" in *.announced) continue ;; esac
  if [ -z "$HELD" ] || printf '%s\n' "$HELD" | grep -qxF -- "$f"; then fkept=$((fkept + 1)); continue; fi
  case "$f" in
    *.pid)
      pid="$(head -c 32 -- "$f" 2>/dev/null | tr -cd '0-9')"
      if [ -n "$pid" ] && [ -d "$PROC/$pid" ]; then fkept=$((fkept + 1)); continue; fi
      ;;
  esac
  if in_use "$f"; then fkept=$((fkept + 1)); continue; fi
  remove "$f" && fdel=$((fdel + 1))
done

verb="deleted"; [ "$DRY" = 1 ] && verb="would delete"
echo "cleanup: session dirs $verb $del, kept $((kept_live + kept_recent + kept_unknown + kept_other)) (live $kept_live, recent $kept_recent, unknown $kept_unknown, not proven $kept_other); runtime files $verb $fdel, kept $fkept; scratch dirs $verb $sdel, kept $((slive + srecent + sunknown + sother)) (live $slive, recent $srecent, unknown $sunknown, not proven $sother); build logs $verb $ldel, kept $lkept$note$blind"
