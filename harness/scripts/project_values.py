"""The project values that the checkers and the guard of the harness read; project_values.sh holds the values that the bash scripts
read. The scripts that import this module are the same text in every project.
agent-harness 0.1.8: harness/scripts/project_values.py, rendered from harness/project-harness.toml; edit the parameters."""

PROJECT = "strawberry-ontology"

# The read-only roots (R-06): paths relative to the project root, or absolute, or under `~`; a last name may end with `*`.
GUARD_ROOTS = ()

# The programs inside a root that may run, as path patterns.
GUARD_PROGRAMS = ()

# The git subcommands that read a root as `git -C <root> <subcommand>`.
TARGET_READ_VERBS = ("show", "log", "ls-tree", "grep", "rev-parse")

# The prefix of a question section `## <prefix><n>. <title>`; a decision is cited as `<prefix><n>-<letter>`.
DECISION_PREFIX = "D"

# Old role names that archived messages carry, each with its role.
ALIASES = {}

# The documents whose rule ids belong to another register, as globs (R-07).
FOREIGN_RULE_PATHS = (".claude/skills/**/*.md",)

# The paths where the project stores another language than English, as globs; gate
# doc-language judges a text of the harness under each of them (R-03).
OTHER_LANGUAGE_PATHS = ("reference/**", "ontology/ko/**")

# The entries of the profile map that name documents of this project alone (R-15).
PROFILE_ENTRIES = [
    {"profile": "ResearchDocument", "globs": ["docs/research/**/*.md", "ontology/**/*.md", "reference/**/*.md", "assets/**/*.md", ".claude/skills/**/*.md"]},
    {"profile": "ProseDocument", "globs": ["docs/plan/*.md", "docs/rules/authoring.md", "farmdata/*.md"]},
]
