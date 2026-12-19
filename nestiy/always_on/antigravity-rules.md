---
trigger: always_on
description: Consult the nestiy knowledge graph at nestiy-out/ for codebase and architecture questions.
---

## nestiy

This project has a nestiy knowledge graph at nestiy-out/.

Rules:
- For codebase or architecture questions, when `nestiy-out/graph.json` exists, use the graph first. For a precise structural lookup, run a terse `file:line` command — `nestiy def NAME`, `nestiy callers NAME` / `nestiy callees NAME` (add `--depth 3` for callers of callers), `nestiy chain FROM TO`, `nestiy importers FILE`, `nestiy tests NAME`, or `nestiy outline FILE`; `callers` already cross-checks with rg, so do not grep again to confirm. For a broad question about how a feature spans files, run `nestiy query "<question>"` (CLI) or `query_graph` (MCP). Use `nestiy path "<A>" "<B>"` / `shortest_path` for relationships and `nestiy explain "<concept>"` / `get_node` for focused concepts. When the answer is under a Markdown heading, `nestiy section "<heading>"` / `get_section` returns that section's text, so the .md need not be opened. These return a scoped subgraph, usually much smaller than `GRAPH_REPORT.md` or raw grep output.
- If nestiy-out/wiki/index.md exists, navigate it instead of reading raw files
- Read nestiy-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context
- After modifying code files in this session, run `nestiy update .` to keep the graph current (AST-only, no API cost)
