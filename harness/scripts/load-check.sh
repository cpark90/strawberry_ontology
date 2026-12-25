#!/usr/bin/env bash
# A check before heavy work: reads the load, the available memory and the memory pressure of this PC from /proc,
# or on macOS from the system calls and `vm_stat` (platform_tools.py), and
# prints one line, `ok: …` (exit 0) or `busy: <reasons>; …` (exit 1). A session runs it before a build, a test run of many processes
# or a fan-out of subagents; on `busy` it waits, shrinks the work (fewer jobs, fewer subagents) or asks the user. It reads only: it
# never kills, renices or limits a process, and it starts no program but `python3` and `awk`.
#   load-check.sh
# Thresholds (environment variables, defaults in brackets):
#   HARNESS_LOAD_CHECK_MAX_LOAD        the 1-minute load above which the PC is busy [two thirds of the cores; 8 on 12 cores]
#   HARNESS_LOAD_CHECK_MIN_AVAIL_GIB   the MemAvailable below which the PC is busy, in GiB [4]
#   HARNESS_LOAD_CHECK_MAX_MEM_SOME    the memory pressure "some" avg10 above which the PC is busy, in percent [10]
#   HARNESS_LOAD_CHECK_PROC            the directory read as /proc [/proc]; the tests point it at fake files
# A value that cannot be read is printed as `unknown` and judged by no threshold; macOS has no memory pressure of this form.
set -uo pipefail
PROC="${HARNESS_LOAD_CHECK_PROC:-/proc}"
FACTS="$(python3 -I "$(dirname "$0")/platform_tools.py" load "$PROC")"
[ -n "$FACTS" ] || { echo "busy: nothing readable, neither under $PROC nor from the system"; exit 1; }

printf '%s\n' "$FACTS" | awk -v maxload="${HARNESS_LOAD_CHECK_MAX_LOAD:-}" -v minavail="${HARNESS_LOAD_CHECK_MIN_AVAIL_GIB:-4}" \
  -v maxsome="${HARNESS_LOAD_CHECK_MAX_MEM_SOME:-10}" '
  $1 == "cores" { cores = $2 }
  $1 == "load" { load = $2; hasload = 1 }
  $1 == "available" { avail = $2 / 1048576; hasavail = 1 }
  $1 == "pressure" { some = $2 + 0; hassome = 1 }
  END {
    if (maxload == "") { if (cores > 0) maxload = cores * 2 / 3; else maxload = "" }
    reasons = ""
    if (hasload && maxload != "" && load + 0 > maxload + 0) reasons = reasons sprintf("%sload %.2f above %.1f", sep(), load, maxload)
    if (hasavail && avail < minavail + 0) reasons = reasons sprintf("%smemory available %.1f GiB below %s", sep(), avail, minavail)
    if (hassome && some > maxsome + 0) reasons = reasons sprintf("%smemory pressure some %.2f %% above %s", sep(), some, maxsome)
    l = hasload ? sprintf("load %.2f of %s", load, maxload == "" ? "unknown" : sprintf("%.1f", maxload)) : "load unknown"
    if (cores > 0) l = l sprintf(" (%d cores)", cores)
    m = hasavail ? sprintf("memory available %.1f GiB (min %s)", avail, minavail) : "memory available unknown"
    p = hassome ? sprintf("memory pressure some %.2f %% (max %s)", some, maxsome) : "memory pressure unknown"
    if (reasons == "") { printf "ok: %s, %s, %s\n", l, m, p; exit 0 }
    printf "busy: %s; %s, %s, %s\n", reasons, l, m, p; exit 1
  }
  function sep() { return reasons == "" ? "" : ", " }
'
