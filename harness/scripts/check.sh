#!/usr/bin/env bash
# One command for the check of this project: the gates of the harness. A commit needs its PASS (R-05).
#   harness/scripts/check.sh      exit code 1 when any step fails
# Steps:
#   tests              the tests of the project, `bazel test //...`, and the behavior tests of the harness scripts in temporary
#                      directories (@agent_harness//harness:scripts_test)
#   doc-message        the channel messages and their pairs
#   doc-questionnaire  the questionnaires under questionnaires/
#   doc-register       the rule register docs/rules/README.md and every rule id that a document cites
#   doc-links          the relative links of the markdown documents
#   doc-language       no Hangul outside the `> ko:` lines of a questionnaire and the paths of `other_language_paths`
#   doc-profile        every document maps to exactly one profile and stays within its limits of lines and tokens (R-15)
#   render             the harness of the project equals what the render writes from harness/project-harness.toml and the harness
#                      version that MODULE.bazel takes (R-05)
#   peer-mail          the tests of the peer mail module, @agent_harness//package/agent-mail, and the build of its binary, in a
#                      project that installed the module and in the repository that holds it; elsewhere the step does not exist
#   reference          no file under a read-only root (GUARD_ROOTS of project_values.sh) differs from the commit its repository holds, and
#                      none stands beside the repositories of a root (R-06)
# A project adds steps in harness/scripts/project-steps.sh, which it writes itself: its head names each step in the form of the list
# above, and its function `project_steps` calls `run_step <name> <description> <command...>` for each.
# The five doc gates are commands of the binary @agent_harness//harness:doc_check, built once after the tests and started from bazel-bin
# on the working tree, which lies outside the Bazel inputs. Gate doc-profile is the binary @agent_harness//harness:doc_profile, which
# needs tiktoken and its vocabulary, and step render the binary @agent_harness//package:render, built and started the same way. The
# bound of the Bazel runs is in .bazelrc.
# One check at a time on this host: a second run waits for the lock ~/.cache/agent-harness/check.lock.
# Output: one line per step (`OK <step>` or `FAIL <step>`), under a failed step its `FAIL` and `ERROR` lines (at most 40) or, when it
# printed none, its last 5 lines, then `check passed` or `check failed` and the path of the full output harness/.check.log (ignored
# by git, rewritten by each run).
# The body sits inside main, called on the last line, so an edit of this file during a run cannot change the run.
set -uo pipefail
main() {
  ROOT="$(cd "$(dirname "$0")/../.." && pwd)"; cd "$ROOT"
  . "$ROOT/harness/scripts/project_values.sh" || { echo "FAIL [check] project_values.sh does not load"; echo "check failed"; exit 1; }
  unset HARNESS_CHANNEL_DIR HARNESS_QUESTIONNAIRE_DIR HARNESS_WAKE_MODE_FILE
  fail=0 BUILD_FAILED="" RAN=""
  LOCK="${HARNESS_CHECK_LOCK:-$HOME/.cache/agent-harness/check.lock}"
  mkdir -p "$(dirname "$LOCK")" 2>/dev/null || true
  exec 9>"$LOCK"
  # The Bazel server outlives the run; without the lock descriptor closed it would hold the lock until it idles out.
  bazel() { command bazel "$@" 9>&-; }
  FULL_REL="harness/.check.log"
  FULL="$ROOT/$FULL_REL"
  STEP_OUT="$(mktemp "${TMPDIR:-/tmp}/harness-check-step.XXXXXX")"
  # What the steps of the project wrote on stderr is told even when they end the shell.
  trap '[ ! -s "$STEP_OUT.stderr" ] || cat "$STEP_OUT.stderr" >&2; rm -f "$STEP_OUT" "$STEP_OUT.err" "$STEP_OUT.stderr" "$STEP_OUT.unknown"' EXIT

  local tool gate step
  for tool in python3 bazel git; do
    command -v "$tool" >/dev/null 2>&1 || { echo "FAIL [check] $tool is not on PATH"; echo "check failed"; exit 1; }
  done
  step=0
  python3 -I harness/scripts/platform_tools.py lock 9 || step=$?
  if [ "$step" = 75 ]; then
    echo "check: another check holds the lock $LOCK; waiting for it to end"
    step=0
    python3 -I harness/scripts/platform_tools.py lock 9 wait || step=$?
  fi
  [ "$step" = 0 ] || { echo "FAIL [check] no lock on $LOCK"; echo "check failed"; exit 1; }
  : >"$FULL"
  run_step tests "bazel test //... @agent_harness//harness:scripts_test" \
    bazel test //... @agent_harness//harness:scripts_test --noshow_progress --ui_event_filters=-info
  bazel build @agent_harness//harness:doc_check @agent_harness//harness:doc_profile @agent_harness//package:render --keep_going \
    --noshow_progress --ui_event_filters=-info >"$STEP_OUT" 2>&1 || BUILD_FAILED=1
  cat "$STEP_OUT" >>"$FULL"
  # The gates read the values of this project, wherever their binary was built.
  export HARNESS_VALUES_DIR="$ROOT/harness/scripts"
  for gate in message questionnaire register links language; do
    run_step "doc-$gate" "doc_check $gate" gate_binary "doc-$gate" harness/doc_check "$gate" --root "$ROOT"
  done
  run_step doc-profile "doc_profile" gate_binary doc-profile harness/doc_profile --root "$ROOT"
  run_step render "render --check" gate_binary render package/render --root "$ROOT" --check
  if [ "$PEER_MAIL" = installed ] || [ -f package/templates/core.md.tmpl ]; then
    run_step peer-mail "bazel test @agent_harness//package/agent-mail:all" \
      bazel test @agent_harness//package/agent-mail:all --noshow_progress --ui_event_filters=-info
  fi
  run_step reference "the read-only roots stand unchanged" step_reference
  if [ -f harness/scripts/project-steps.sh ]; then
    if . "$ROOT/harness/scripts/project-steps.sh" && declare -F project_steps >/dev/null; then
      # The shell calls this function for an unknown command, in a subshell: a mistyped run_step is a failure, not a passed step. Bash 3.2
      # calls none, and its own message on stderr tells instead.
      command_not_found_handle() { echo "$1" >>"$STEP_OUT.unknown"; return 127; }
      project_steps 2>"$STEP_OUT.stderr" || { echo "FAIL project-steps"; echo "  project_steps returned a failure"; fail=1; }
      unset -f command_not_found_handle
      sed -n 's/^.*: \([^:]*\): command not found$/\1/p' "$STEP_OUT.stderr" >>"$STEP_OUT.unknown"
      if [ -s "$STEP_OUT.unknown" ]; then
        echo "FAIL project-steps"; echo "  unknown command: $(head -n1 "$STEP_OUT.unknown")"; fail=1
      fi
      for step in $(sed -n '/^[^#]/q; s/^#   \([a-z][a-z0-9-]*\)[[:space:]][[:space:]].*/\1/p' harness/scripts/project-steps.sh); do
        case " $RAN " in *" $step "*) ;; *) echo "FAIL $step"; echo "  the step stands in the head of project-steps.sh and did not run"; fail=1 ;; esac
      done
    else
      echo "FAIL project-steps"; echo "  harness/scripts/project-steps.sh does not load or defines no function project_steps"; fail=1
    fi
  fi

  if [ "$fail" = 0 ]; then echo "check passed" | tee -a "$FULL"; else echo "check failed" | tee -a "$FULL"; fi
  echo "full output: $FULL_REL"
  [ "$fail" = 0 ] || exit 1
}

# run_step <name> <description> <command...>: the output of the step goes to the full output; the terminal gets one line, and the
# failure lines of a failed step.
run_step() {
  local name="$1" desc="$2" rc=0 n
  shift 2
  RAN="$RAN $name"
  printf '\n=== %s — %s\n' "$name" "$desc" >>"$FULL"
  "$@" >"$STEP_OUT" 2>&1 || rc=$?
  cat "$STEP_OUT" >>"$FULL"
  if [ "$rc" = 0 ]; then echo "OK $name"; return 0; fi
  fail=1
  echo "FAIL $name"
  n="$(grep -c -E '^(FAIL|ERROR)' "$STEP_OUT")"
  if [ "$n" -gt 0 ]; then
    grep -E '^(FAIL|ERROR)' "$STEP_OUT" | head -n 40 | sed 's/^/  /'
    [ "$n" -le 40 ] || echo "  ... $((n - 40)) more failure lines in $FULL_REL"
  else
    tail -n 5 "$STEP_OUT" | sed 's/^/  /'
  fi
}

# gate_binary <gate> <binary> <argument...>: starts a binary of the harness module, which stands in this project or outside it. When a
# build failed, the binary in bazel-bin may be an old one, so no gate runs and each fails.
gate_binary() {
  local gate="$1" name="$2" b
  shift 2
  if [ -z "${BUILD_FAILED:-}" ]; then
    # The repository that holds the templates is the module itself; elsewhere a binary of the same name belongs to the project.
    if [ -f package/templates/core.md.tmpl ]; then b="$ROOT/bazel-bin/$name"; else
      b="$(compgen -G "$ROOT/bazel-bin/external/agent_harness*/$name" | head -n1)"
    fi
    if [ -n "$b" ] && [ -x "$b" ]; then "$b" "$@"; return; fi
  fi
  echo "FAIL [$gate] the binary $name of the harness module did not build; the gate did not run"
  return 1
}

# Each read-only root inside the project that is a git repository, and each git repository directly under a root, has a clean working
# tree: the measure that no session wrote to it (R-06). In a root that holds repositories, every other entry fails the step, a hidden one
# too, and a bare repository (D74-a), but a file `.DS_Store` (D78-a); another root inside it is judged on its own. A root that holds none is
# named and not judged; neither is a root outside the project, whose own sessions change it.
step_reference() {
  local g d e r out rc=0 n=0 dirs=() beside=() held
  for g in ${GUARD_ROOTS[@]+"${GUARD_ROOTS[@]}"}; do
    g="${g%/}"
    case "$g" in
      /*|"~"*|..|../*) echo "reference: $g lies outside the project; not judged" ;;
      *)
        if [ -e "$g/.git" ]; then dirs+=("$g"); continue; fi
        if [ -d "$g" ] && ! { [ -r "$g" ] && [ -x "$g" ]; }; then
          echo "FAIL [reference] $g: the directory does not read, so the root is not judged"; rc=1; continue
        fi
        held="" beside=()
        for e in "$g"/* "$g"/.[!.]* "$g"/..?*; do
          if [ -d "$e" ] && [ -e "$e/.git" ]; then
            dirs+=("$e"); held=1
          elif [ "${e##*/}" = .DS_Store ] && [ -f "$e" ] && [ ! -L "$e" ]; then
            continue  # the Finder of macOS writes it into each directory that a user opens (D78-a)
          elif [ -e "$e" ] || [ -L "$e" ]; then  # a pattern without an entry stays as written, and a broken link is an entry
            for r in "${GUARD_ROOTS[@]}"; do  # another root, or a directory that leads to one, is judged by its own turn
              r="${r#./}"
              case "${r%/}/" in "${e#./}"/*) continue 2 ;; esac
            done
            beside+=("$e")
          fi
        done
        if [ -z "$held" ]; then [ ! -d "$g" ] || echo "reference: $g holds no git repository; not judged"; continue; fi
        for e in ${beside[@]+"${beside[@]}"}; do
          echo "FAIL [reference] $e: no repository of the read-only root $g; a session wrote it, or it does not belong there. The user removes it"
          rc=1
        done ;;
    esac
  done
  for d in ${dirs[@]+"${dirs[@]}"}; do
    n=$((n + 1))
    if ! out="$(git -C "$d" --no-optional-locks status --porcelain 2>"$STEP_OUT.err")"; then
      echo "FAIL [reference] $d: git status fails, so the working tree is not judged: $(head -n1 "$STEP_OUT.err")"; rc=1
    elif [ -n "$out" ]; then
      echo "FAIL [reference] $d: the working tree has changes; a session wrote to a read-only reference"; rc=1
    else
      echo "OK reference $d at $(git -C "$d" rev-parse --short HEAD 2>/dev/null)"
    fi
  done
  [ "$n" -gt 0 ] || echo "reference: no repository stands under a read-only root inside the project"
  return "$rc"
}

main "$@"; exit $?
