## nestiy

For any question about this repo's architecture, structure, components, or how to add/modify/find
code, use the graph first. For a precise structural lookup, run a terse `file:line` command — `nestiy def NAME`, `nestiy callers NAME` / `nestiy callees NAME` (add `--depth 3` for callers of callers), `nestiy chain FROM TO`, `nestiy importers FILE`, `nestiy tests NAME`, or `nestiy outline FILE`; `callers` already cross-checks with rg, so do not grep again to confirm. For a broad question about how a feature spans files, run `nestiy query "<question>"` when `nestiy-out/graph.json`
exists. Use `nestiy path "<A>" "<B>"` for relationship questions and `nestiy explain "<concept>"`
for focused-concept questions. These return a scoped subgraph, usually much smaller than the full
report or raw grep output.

Triggers: "how do I…", "where is…", "what does … do", "add/modify a <component>",
"explain the architecture", or anything that depends on how files or classes relate.

If `nestiy-out/wiki/index.md` exists, use it for broad navigation. Read `nestiy-out/GRAPH_REPORT.md`
only for broad architecture review or when query/path/explain do not surface enough context. Only read
source files when (a) modifying/debugging specific code, (b) the graph lacks the needed detail, or
(c) the graph is missing or stale.

Type `/nestiy` in Copilot Chat to build or update the graph.
