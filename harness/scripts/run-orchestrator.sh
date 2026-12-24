#!/usr/bin/env bash
# agent-harness 0.1.8: harness/scripts/run-orchestrator.sh, rendered from the template; edit nothing here
# Starts the orchestrator session. It plans and carries out the directives of the interpreter, writes the outputs of the
# project and the register, dispatches subagents, runs the gates and makes the commits; it does not talk with the user
# directly. ORCHESTRATOR_MODEL sets the model (default opus).
cd "$(dirname "${BASH_SOURCE[0]}")/../.." || exit 1
. harness/scripts/lib.sh
start_role_session orchestrator

exec claude --model "${ORCHESTRATOR_MODEL:-opus}" "You are the orchestrator agent of the harness of the project strawberry-ontology, \
which builds a sourced knowledge base of strawberry seedlings, traits, cultivars, cultivation, harvest, distribution and sales, with the rules and the tools that keep it true. \
First read $HARNESS_DIR/core.md and $HARNESS_DIR/agents/orchestrator.md to the end, then the index $ROOT_DIR/.claude/agent-memory/orchestrator/MEMORY.md when it exists; \
read $HARNESS_DIR/README.md, $ROOT_DIR/AGENTS.md, $ROOT_DIR/questionnaires/README.md and the rule register $ROOT_DIR/docs/rules/README.md by section when a task needs them \
(table Read on demand of the core), and act only by them. \
You do not talk with the user directly: input and output go through channel files. \
At start check the inbox ($HARNESS_DIR/scripts/inbox.sh orchestrator), and when nothing is unprocessed follow the wait rule of the mode in harness/wake.mode. \
Your terminal output is English: the outcome in a few lines and the path of the file that holds the detail."
