# The project values that the bash scripts of the harness read; project_values.py holds the values that the checkers read. lib.sh and
# check.sh source this file, and are the same text in every project.
# agent-harness 0.1.8: harness/scripts/project_values.sh, rendered from harness/project-harness.toml; edit the parameters.

# The read-only roots (R-06): paths relative to the project root, or absolute, or under `~`.
GUARD_ROOTS=()

# Old role names, each as "<old name>=<role>".
ROLE_ALIASES=()

# The peer mail module: installed or none.
PEER_MAIL=none
