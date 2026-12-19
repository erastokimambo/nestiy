# Nestiy (local code graph)

This extension exposes your local Nestiy knowledge graph to Gemini CLI over MCP. Nestiy turns a codebase, with its docs, configs, and SQL schemas, into a queryable graph of callers, dependencies, change impact, and tests, built with deterministic tree-sitter AST parsing. Every edge is explained, there is no vector store, and nothing leaves your machine.

## Setup (one time)

1. Install the CLI with the MCP extra: `uv tool install "nestiy[mcp]"` (or `pipx install "nestiy[mcp]"`). The `[mcp]` extra is required, or `nestiy-mcp` will not start.
2. Build the graph in your project: `nestiy extract .` (writes `nestiy-out/graph.json`).

The extension runs `nestiy-mcp`, which serves `nestiy-out/graph.json` from the current project. Re-run `nestiy extract .` (or `nestiy update .`) after code changes to keep the graph current.

## How to use it

- Prefer querying the graph over grepping files: ask what calls a symbol, trace the path between two things, or explain one area of the codebase.
- Treat the graph as the map of the codebase. Fall back to reading raw files only when the graph does not cover something.
- Every edge is tagged `EXTRACTED` (explicit in the source) or `INFERRED` (resolved by nestiy), so you can tell what was read directly from what was inferred.
