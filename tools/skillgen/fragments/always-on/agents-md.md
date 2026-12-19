## nestiy

This project has a knowledge graph at nestiy-out/ with god nodes, community structure, and cross-file relationships.

When the user types `/nestiy`, use the installed nestiy skill or instructions before doing anything else.

Rules:
- When nestiy-out/graph.json exists, use the graph before your first grep, search or source-file read for a codebase question, and put this rule in every subagent prompt that explores code. For a precise structural lookup, run a terse `file:line` command — `nestiy def NAME`, `nestiy callers NAME` / `nestiy callees NAME` (add `--depth 3` for callers of callers), `nestiy chain FROM TO`, `nestiy importers FILE`, `nestiy tests NAME`, or `nestiy outline FILE`; `callers` already cross-checks with rg, so do not grep again to confirm. Use `nestiy query "<question>"` for a broad question about how a feature spans files. Read raw files only for the lines these commands point to. Use `nestiy path "<A>" "<B>"` for relationships and `nestiy explain "<concept>"` for focused concepts. When the answer is under a Markdown heading, `nestiy section "<heading>"` prints that section's text, so the .md need not be opened. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- Dirty nestiy-out/ files are expected after hooks or incremental updates; dirty graph files are not a reason to skip nestiy. Only skip nestiy if the task is about stale or incorrect graph output, or the user explicitly says not to use it.
- If nestiy-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read nestiy-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `nestiy update .` to keep the graph current (AST-only, no API cost).
- A committed nestiy-out/graph.json is rewritten whole on every build, so a large diff to it in a pull request is expected. Do not flag it as churn or suggest skipping the graph rebuild or its hooks.
