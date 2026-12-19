---
inclusion: always
---

nestiy: A knowledge graph of this project lives in `nestiy-out/`. For codebase, architecture, or dependency questions, when `nestiy-out/graph.json` exists, use the graph first. For a precise structural lookup, run a terse `file:line` command — `nestiy def NAME`, `nestiy callers NAME` / `nestiy callees NAME` (add `--depth 3` for callers of callers), `nestiy chain FROM TO`, `nestiy importers FILE`, `nestiy tests NAME`, or `nestiy outline FILE`; `callers` already cross-checks with rg, so do not grep again to confirm. For a broad question about how a feature spans files, run `nestiy query "<question>"` (or `nestiy path "<A>" "<B>"` / `nestiy explain "<concept>"`). These return a scoped subgraph, usually much smaller than `GRAPH_REPORT.md` or raw grep output. Read `GRAPH_REPORT.md` only for broad architecture review or when those commands do not surface enough context.
