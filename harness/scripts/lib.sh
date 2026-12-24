#!/usr/bin/env bash
# Shared tools of the harness channel. Each channel script sources it: . "$(dirname "$0")/lib.sh"
# The protocol source is harness/README.md. The roles are interpreter | orchestrator.
set -euo pipefail

HARNESS_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ROOT_DIR="$(cd "$HARNESS_DIR/.." && pwd)"
. "$HARNESS_DIR/scripts/project_values.sh"
# The tests point these two variables to temporary directories.
CHANNEL_DIR="${HARNESS_CHANNEL_DIR:-$HARNESS_DIR/channel}"
QUESTIONNAIRE_DIR="${HARNESS_QUESTIONNAIRE_DIR:-$ROOT_DIR/questionnaires}"
SEQ_FILE="$CHANNEL_DIR/.seq"
LOCK_FILE="$CHANNEL_DIR/.seq.lock"

die() { echo "error: $*" >&2; exit 1; }

# What the scripts ask of the operating system: locks, rings, processes and times (platform_tools.py). The scripts themselves keep to bash
# 3.2, the version of macOS: no associative array, no mapfile, no `read -N`, and an array that may be empty is written ${a[@]+"${a[@]}"}.
platform_tools() { python3 -I "$HARNESS_DIR/scripts/platform_tools.py" "$@"; }

# Prints the role of a role name or of an old name in ROLE_ALIASES (project_values.sh), or returns 1.
role_name() {
  local a
  case "$1" in interpreter|orchestrator) echo "$1"; return 0 ;; esac
  for a in ${ROLE_ALIASES[@]+"${ROLE_ALIASES[@]}"}; do
    if [ "${a%%=*}" = "$1" ]; then echo "${a#*=}"; return 0; fi
  done
  return 1
}

# Checks a role name against the vocabulary and prints it.
canon_role() {
  role_name "$1" || die "role '$1' is outside the vocabulary (interpreter | orchestrator)"
}

inbox_dir() {
  local role
  role="$(canon_role "$1")" || exit 1
  echo "$CHANNEL_DIR/to_$role"
}

# Pads a message id to four digits. A non-numeric id stays as it is.
norm_id() {
  if [[ "$1" =~ ^[0-9]+$ ]]; then printf '%04d\n' "$((10#$1))"; else echo "$1"; fi
}

# Claims the next channel-wide message id atomically. The next id lies above the counter and above every id in the channel, so a lost
# or lowered counter never makes a send overwrite a message.
claim_seq() {
  mkdir -p "$CHANNEL_DIR"
  (
    exec 9>"$LOCK_FILE"
    platform_tools lock 9 wait || die "no lock on $LOCK_FILE, so no message id was claimed"
    local n=0 top f
    [ -f "$SEQ_FILE" ] && n=$(cat "$SEQ_FILE")
    [[ "$n" =~ ^[0-9]+$ ]] || n=0
    for f in "$CHANNEL_DIR"/to_*/[0-9]*.md "$CHANNEL_DIR"/archive/[0-9]*.md; do
      [ -e "$f" ] || continue
      top="$(basename "$f" .md)"
      [[ "$top" =~ ^[0-9]+$ ]] && [ "$((10#$top))" -gt "$((10#$n))" ] && n="$top"
    done
    n=$((10#$n + 1))
    echo "$n" > "$SEQ_FILE"
    printf '%04d\n' "$n"
  )
}

# Prints the path of a message id from the two inboxes and the archive, or returns 1.
find_msg() {
  local id="$1" f
  for f in "$CHANNEL_DIR"/to_orchestrator/"$id".md "$CHANNEL_DIR"/to_interpreter/"$id".md "$CHANNEL_DIR"/archive/"$id".md; do
    [ -f "$f" ] && { echo "$f"; return 0; }
  done
  return 1
}

# Reads one head field of a file (first occurrence, a trailing `# comment` removed).
field() {
  local file="$1" key="$2"
  sed -n "s/^${key}:[[:space:]]*//p" "$file" | head -n1 | sed 's/[[:space:]]\{1,\}#.*$//; s/[[:space:]]*$//'
}

# Prints the path of a <type> message whose re names <id>, or returns 1.
find_reply() {
  local id="$1" type="$2" f
  while IFS= read -r f; do
    [ -n "$f" ] || continue
    if [ "$(field "$f" re)" = "$id" ] && [ "$(field "$f" type)" = "$type" ]; then
      echo "$f"; return 0
    fi
  done < <(grep -s -l -E "^re:[[:space:]]*${id}([[:space:]]|#|$)" \
             "$CHANNEL_DIR"/to_orchestrator/*.md "$CHANNEL_DIR"/to_interpreter/*.md "$CHANNEL_DIR"/archive/*.md)
  return 1
}

# Wake hooks and their doorbells. The runtime files of the
# waiter and the watch sit beside the channel directory (harness/.wake-*, harness/.watch-*, not committed). The switch
# harness/wake.mode holds rewake, guard or off; a missing file and an unknown value read as guard.
STATE_DIR="$(dirname "$CHANNEL_DIR")"
WAKE_MODE_FILE="${HARNESS_WAKE_MODE_FILE:-$HARNESS_DIR/wake.mode}"

# Sets WAKE_MODE from the first line of the switch that starts with a lower-case letter, with bash builtins only (no program start).
read_wake_mode() {
  local line m=""
  if [ -f "$WAKE_MODE_FILE" ]; then
    while IFS= read -r line || [ -n "$line" ]; do
      case "$line" in [[:lower:]]*) m="${line%%[[:space:]]*}"; break ;; esac
    done 2>/dev/null < "$WAKE_MODE_FILE" || true
  fi
  case "$m" in rewake|guard|off) WAKE_MODE="$m" ;; *) WAKE_MODE=guard ;; esac
}

wake_mode() {
  read_wake_mode
  echo "$WAKE_MODE"
}

# Sets HFIELD to one head field of a message (first occurrence inside the head, a trailing `# comment` removed), with bash builtins
# only, so that an inbox scan starts no program. Returns 1 when the file cannot be read (archived between the glob and the read).
hfield() {
  local line n=0 v
  HFIELD=""
  while IFS= read -r line || [ -n "$line" ]; do
    n=$((n + 1))
    if [ "$n" -eq 1 ]; then
      [ "$line" = "---" ] || return 0
      continue
    fi
    [ "$line" != "---" ] || return 0
    case "$line" in
      "$2:"*)
        v="${line#"$2:"}"
        v="${v#"${v%%[![:space:]]*}"}"
        v="${v%%[[:space:]]#*}"
        v="${v%"${v##*[![:space:]]}"}"
        HFIELD="$v"
        return 0 ;;
    esac
  done 2>/dev/null < "$1" || return 1
  return 0
}

# The doorbell of a waiting script: a named pipe that the reader opens read-write on fd 9, so that the open never blocks and the
# pipe never reports an end of file. The reader opens it before its first inbox scan, so a ring between the scan and the block stays in
# the pipe and is read at once (no lost wake). Each waiting script has its own pipe, because one byte reaches one reader only:
# harness/.watch-<role>.fifo for watch.sh and harness/.wake-<role>.fifo for wait-inbox.sh.
open_doorbell() {
  if [ ! -p "$1" ]; then
    rm -f "$1"
    mkfifo -m 600 "$1"
  fi
  exec 9<>"$1"
}

# Blocks on the doorbell for at most <seconds> with the read builtin: no program start and no CPU while it waits. Returns 0 on a ring,
# after it has drained every byte that waits in the pipe, and 1 when the seconds end. Under bash 3.2 `read -t 0` reports no waiting byte, so
# nothing is drained and each further byte costs one more scan of the inbox.
wait_ring() {
  local b
  if read -r -n 1 -t "$1" -u 9 b; then
    while read -r -t 0 -u 9; do
      read -r -n 1 -u 9 b || break
    done
    return 0
  fi
  return 1
}

# Rings every doorbell of a role: one byte into each pipe that exists. A pipe that is missing or not a pipe is skipped. The write
# never blocks; with no reader the byte is dropped when the pipe closes. A ring never fails its caller.
ring() {
  local role
  case "${1:-}" in interpreter) role=interpreter ;; orchestrator) role=orchestrator ;; *) return 0 ;; esac
  platform_tools ring "$STATE_DIR/.watch-$role.fifo" "$STATE_DIR/.wake-$role.fifo" || true
}

# True when the PID file names a live process.
pid_alive() {
  local p
  p="$(cat "$1" 2>/dev/null)" || return 1
  [[ "$p" =~ ^[0-9]+$ ]] && kill -0 "$p" 2>/dev/null
}

# True when the PID file of the watch of <role> names a live process that runs `watch.sh <role>`, so that a reused PID counts for nothing.
watch_alive() {
  local p role
  p="$(cat "$STATE_DIR/.watch-$1.pid" 2>/dev/null)" || return 1
  [[ "$p" =~ ^[0-9]+$ ]] || return 1
  role="$(platform_tools argument-after "$p" watch.sh)" || return 1
  [ "$(role_name "$role")" = "$1" ]
}

# Prints the path of the built binary //harness:doc_check of the harness module, which stands in this project or outside it, and builds
# it when it is missing. HARNESS_DOC_CHECK names another program for the tests. Returns 1 when there is none.
doc_check_bin() {
  local b="$ROOT_DIR/bazel-bin/harness/doc_check" try
  if [ -n "${HARNESS_DOC_CHECK:-}" ]; then echo "$HARNESS_DOC_CHECK"; return 0; fi
  for try in found built; do
    # The repository that holds the templates is the module itself; elsewhere a binary of the same name belongs to the project.
    [ -f "$ROOT_DIR/package/templates/core.md.tmpl" ] || b="$(compgen -G "$ROOT_DIR/bazel-bin/external/agent_harness*/harness/doc_check" | head -n1)" || b=""
    if [ -n "$b" ] && [ -x "$b" ]; then echo "$b"; return 0; fi
    [ "$try" = found ] || return 1
    (cd "$ROOT_DIR" && bazel build @agent_harness//harness:doc_check --noshow_progress --ui_event_filters=-info) >&2 || return 1
  done
  return 1
}

# Prepares the environment of a role session for run-<role>.sh, which then runs `exec claude`.
start_role_session() {
  local tool
  for tool in claude git python3; do command -v "$tool" >/dev/null 2>&1 || die "$tool is not on PATH"; done
  # The hooks and the scripts start python3 of the system; on macOS it comes with the developer tools (xcode-select --install).
  python3 -I -c 'import sys; sys.exit(sys.version_info < (3, 8))' || die "python3 does not run or is older than 3.8"
  # Gate doc-commit judges each commit message once this directory is the root of a git repository.
  if [ "$(git rev-parse --show-toplevel 2>/dev/null)" -ef "$ROOT_DIR" ]; then git config core.hooksPath harness/hooks; fi
  # The temp tree of the client (scratchpad, task output) goes under /home, off the root partition that holds /tmp. The client appends
  # /claude-<uid>/ to CLAUDE_CODE_TMPDIR (https://code.claude.com/docs/en/env-vars).
  export CLAUDE_CODE_TMPDIR="${CLAUDE_CODE_TMPDIR:-$HOME/.cache/claude-tmp}"
  mkdir -p "$CLAUDE_CODE_TMPDIR"
  # Deletes the temp directories of the ended sessions of this project and the stale runtime files of the harness (one line).
  bash "$HARNESS_DIR/scripts/cleanup.sh" || true
  # Keeps the client from reaping the background inbox watch of an idle session.
  export CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP="${CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP:-1}"
  # The role of the wake hooks and the guard of .claude/settings.json: with no HARNESS_ROLE the wake hooks do nothing.
  export HARNESS_ROLE="$1"
}

# The role of a hook: the canonical HARNESS_ROLE that run-interpreter.sh or run-orchestrator.sh exported, or nothing (every wake hook then does nothing).
hook_role() {
  [ -n "${HARNESS_ROLE:-}" ] || return 1
  role_name "$HARNESS_ROLE"
}
