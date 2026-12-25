#!/usr/bin/env bash
# The gates of strawberry-ontology, which check.sh runs after the gates of the harness. The checkers read the working tree with the
# python3 of the host (standard library only), and the Rust tool is tested with cargo.
# Steps:
#   kb-graph     the knowledge base ontology/: heads, ids, relations, facets, sources, ground ids, links, headings, table cells and
#                no Hangul (R-51, R-52, R-56)
#   kb-ground    every ground record reference/ground/*.tsv is cited by a unit, and a record of a source with a stored text is found
#                in that text near its page (R-51, R-56)
#   kb-index     the generated tables of the index documents equal the heads of the documents (R-57)
#   graded       the form of every term, condition row and prior row, and the worked examples of the graded computation (R-53)
#   classifier   the crisp decision tree gives the diagnosis of the benchmark for every example farm (R-57)
#   assets       every image link resolves and every source image is linked (R-51)
#   farmdata     the tests of the Rust tool farmdata/ (cargo test)

project_steps() {
  run_step kb-graph "kb validate" python3 "$ROOT/tools/kb.py" validate
  run_step kb-ground "kb ground" python3 "$ROOT/tools/kb.py" ground
  run_step kb-index "kb index --check" python3 "$ROOT/tools/kb.py" index --check
  run_step graded "graded selftest and check" bash -c 'python3 "$0/tools/graded.py" selftest && python3 "$0/tools/graded.py" check' "$ROOT"
  run_step classifier "classifier check" python3 "$ROOT/tools/classifier_check.py"
  run_step assets "assets check" python3 "$ROOT/tools/assets_check.py"
  run_step farmdata "cargo test" cargo test --quiet --manifest-path "$ROOT/farmdata/Cargo.toml"
}
