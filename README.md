# Nestiy

**Shared codebase context for agents and humans.** Turn your codebase into a queryable knowledge graph. Trace dependencies, understand how components connect, and give your coding agent reusable context across sessions.

> Nestiy is a fork of [Graphify](https://github.com/Graphify-Labs/graphify) (Apache 2.0) and is not affiliated with Graphify Labs. See [NOTICE](NOTICE).

Type `/nestiy` in your AI coding assistant and it maps your entire project (code, docs, PDFs, images, videos) into a **knowledge graph** you can **query instead of grepping** through files.

- **Code maps for free, fully local.** Code is parsed with tree-sitter AST: deterministic, no LLM, nothing leaves your machine. (Docs, PDFs, images and video use your assistant's model, or a configured API key, for a semantic pass.)
- **Every edge is explained.** Each connection is tagged `EXTRACTED` (explicit in the source) or `INFERRED` (resolved by nestiy), so you can tell what was read directly from what was inferred.
- **Not a vector index.** No embeddings, no vector store: a real graph you traverse. Ask a question, trace the path between two things, or explain one concept.

**Get started** (30 seconds). Needs Python 3.11.5–3.14 and uv (or pipx):

```bash
uv tool install git+https://github.com/erastokimambo/nestiy   # install the CLI
nestiy install               # sets up Claude Code (the default)
```

Using a different assistant? Name it explicitly:

```bash
nestiy cursor install              # Cursor
nestiy install --platform codex    # Codex (invoke with $nestiy, not /nestiy)
```

See [pick your platform](#install) for all 20+ assistants.

Then, in your AI assistant:

```
/nestiy .
```

That's it. You get **three files**:

```
nestiy-out/
├── graph.html       open in any browser: click nodes, filter, search
├── GRAPH_REPORT.md  the highlights: key concepts, surprising connections, suggested questions
└── graph.json       the full graph: query it anytime without re-reading your files
```

The persisted graph includes `graph.schema_version` so integrations can detect
incompatible format changes, plus `graph.nestiy_version` identifying the
Nestiy release that produced it.

**One install, any assistant, any OS.** Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot, and 20+ more, on macOS, Linux, and Windows: [pick your platform](#install).

---

## See it in action

<p align="center">
  <img src="https://raw.githubusercontent.com/erastokimambo/nestiy/main/docs/demo-path.svg" alt="nestiy path query: a terminal asks for the shortest path between FastAPI and ModelField, and the answer lights up hop by hop across the knowledge graph" width="900">
</p>

Once the graph is built you query it instead of reading files. Real output, nestiy run on the FastAPI codebase shown above:

```text
$ nestiy explain "APIRouter"
Node: APIRouter
  Source:    routing.py L2210
  Community: 2
  Degree:    47

Connections (47):
  --> RequestValidationError [uses] [INFERRED]
  --> Dependant [uses] [INFERRED]
  --> .get() [method] [EXTRACTED]
  <-- __init__.py [imports] [EXTRACTED]
  ...

$ nestiy path "FastAPI" "ModelField"
Shortest path (3 hops):
  FastAPI --uses--> DefaultPlaceholder <--references-- get_request_handler() --references--> ModelField
```

Every edge carries a **confidence tag** (`EXTRACTED` = explicit in the source, `INFERRED` = derived by resolution), so you can tell what was read directly from what was inferred. `nestiy query "<question>"` returns a scoped subgraph for a plain-language question, and `nestiy path A B` traces how any two things connect, ending with the path's overall confidence: that of its weakest hop.

---

## What it does

What you get out of the box:

| Capability | What you get |
|---|---|
| **Most-connected components** | The concepts everything flows through, the hubs of the graph (also called *god nodes*) |
| **Subsystems** | The graph split into cohesive groups (Leiden *communities*), each with an LLM-free label |
| **Cross-file links** | `calls` / `imports` / `inherits` / `mixes_in` resolved across ~40 languages via tree-sitter AST |
| **Query, path, explain** | Ask a question, trace the path between two things, or explain one concept, all against `graph.json` |
| **Rationale + doc refs** | `# NOTE:` / `# WHY:` comments and ADR/RFC citations become first-class nodes linked to the code |
| **Beyond code** | Docs, PDFs, images, and video/audio all map into the same graph |
| **Local-first** | Code is parsed locally with tree-sitter (no LLM, nothing leaves your machine); only the semantic pass over docs/media calls a backend, and only if you configure one |

---

## When to reach for Nestiy

Reach for the graph when you need to understand a codebase, not just read through it:

| Situation | What to ask Nestiy |
|---|---|
| Joining an unfamiliar project | "Explain how the main components connect." |
| Changing a shared component | "Trace its callers and dependencies." |
| Investigating a bug | "Show the path between this endpoint and storage." |
| Revisiting previous work | "Find the relevant design decisions and notes." |

---

## Benchmarks (inherited from upstream)

These numbers were measured on upstream Graphify at the version Nestiy was forked from. They have not been re-run on Nestiy.

| Benchmark | Metric | nestiy | Field |
|---|---|---|---|
| LOCOMO (n=300) | recall@10 | **0.497** | mem0 0.048, supermemory 0.149 |
| LOCOMO (n=300) | QA accuracy | 45.3% | supermemory 49.7%, mem0 27.3% |
| LongMemEval-S (n=50) | QA accuracy | **76%** | tied with dense RAG |
| ERPNext cross-tool (n=6) | key-fact coverage | **82.0%** | grep/read baseline 70.8% |
| Graph build | LLM credits | **0** | per-token for most systems |

Every system ran on the same harness with the same model and budgets, scored by a judge blind-validated against a second judge (90.6% agreement, Cohen's kappa 0.81). Full per-system tables, the code-intelligence result, and reproduction commands: **[BENCHMARKS.md](./BENCHMARKS.md)**.

---

## Prerequisites

| Requirement | Minimum | Check | Install |
|---|---|---|---|
| Python | 3.11.5–3.14 | `python --version` | [python.org](https://www.python.org/downloads/) |
| uv *(recommended)* | any | `uv --version` | `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| pipx *(alternative)* | any | `pipx --version` | `pip install pipx` |

**macOS quick install (Homebrew):**
```bash
brew install python@3.12 uv
```

**Windows quick install:**
```powershell
winget install astral-sh.uv
```

**Ubuntu/Debian:**
```bash
# uv manages its own Python, so this is the only step you need:
curl -LsSf https://astral.sh/uv/install.sh | sh
# or use the system Python with pipx:
sudo apt install python3 python3-pip pipx
```

---

## Install

> [!IMPORTANT]
> **Not on PyPI yet.** Until Nestiy is published, install it from GitHub: `uv tool install git+https://github.com/erastokimambo/nestiy`. The commands below that say `nestiy` from PyPI will work once it is published.

The official source repository is [erastokimambo/nestiy](https://github.com/erastokimambo/nestiy).

The two-command quickstart is at the top of this README. This section covers the install methods, project-scoped installs, and every supported platform.

**Install methods** (pick one):

```bash
uv tool install nestiy   # recommended, isolated env (if 'nestiy' isn't found after, run: uv tool update-shell)
pipx install nestiy      # alternative
pip install nestiy       # may need PATH setup, see Troubleshooting below
```

Then run `nestiy install` once. It detects which assistant you run and registers the skill, so there is no per-assistant setup. Open your AI assistant and type `/nestiy .`

To install the assistant skill into the current repository instead of your user
profile, add `--project`:

```bash
nestiy install --project
nestiy install --project --platform codex
```

Project-scoped installs write under the current directory, for example
`.claude/skills/nestiy/SKILL.md` or `.agents/skills/nestiy/SKILL.md` (plus a
`references/` sidecar the skill loads on demand), and
print a `git add` hint for files that can be committed.
Per-platform commands that support project-scoped installs accept the same flag,
for example `nestiy claude install --project` or `nestiy codex install --project`.

> [!TIP]
> Hitting `command not found`, a `pip`-on-Mac/Windows issue, PowerShell quoting, `uvx` usage, git-hook PATH quirks, or strict mode? See **Installation** and **Troubleshooting**.

<details>
<summary><b>Pick your platform</b> (20+ assistants, click to expand)</summary>

| Platform | Install command |
|----------|----------------|
| Claude Code (Linux/Mac) | `nestiy install` |
| Claude Code (Windows) | `nestiy install` (auto-detected) or `nestiy install --platform windows` |
| CodeBuddy | `nestiy install --platform codebuddy` |
| Codex | `nestiy install --platform codex` (invoke with `$nestiy`) |
| OpenCode | `nestiy install --platform opencode` |
| Kilo Code | `nestiy install --platform kilo` |
| GitHub Copilot CLI | `nestiy install --platform copilot` |
| VS Code Copilot Chat | `nestiy vscode install` |
| Aider | `nestiy install --platform aider` |
| OpenClaw | `nestiy install --platform claw` |
| Factory Droid | `nestiy install --platform droid` |
| Trae | `nestiy install --platform trae` |
| Trae CN | `nestiy install --platform trae-cn` |
| Gemini CLI | `nestiy install --platform gemini` |
| Hermes | `nestiy install --platform hermes` |
| Kimi Code | `nestiy install --platform kimi` |
| MiniMax Code | `nestiy install --platform minimax` |
| Amp | `nestiy amp install` |
| Agent Skills (cross-framework) | `nestiy install --platform agents` (alias `--platform skills`) |
| Kiro IDE/CLI | `nestiy kiro install` |
| Pi coding agent | `nestiy install --platform pi`, plus `nestiy pi guard install` for the native guard |
| Cursor | `nestiy cursor install` |
| Devin CLI | `nestiy devin install` |
| Google Antigravity | `nestiy antigravity install` |
| Google Antigravity (Windows) | `nestiy antigravity install` (auto-detected on Windows) |

Codex users also need `multi_agent = true` under `[features]` in `~/.codex/config.toml` for parallel extraction. CodeBuddy uses the same Agent tool and PreToolUse hook mechanism as Claude Code. Factory Droid uses the `Task` tool for parallel subagent dispatch. OpenClaw and Aider use sequential extraction (parallel agent support is still early on those platforms). Trae uses the Agent tool for parallel subagent dispatch and does **not** support `PreToolUse` hooks, so AGENTS.md is the always-on mechanism.

`--platform agents` (alias `--platform skills`) targets the generic cross-framework [Agent-Skills](https://github.com/anthropics/skills) locations: the spec's user-global `~/.agents/skills/` (read by `npx skills` and spec-compliant frameworks) for a global install, and `./.agents/skills/` for a project (`--project`) install. The bare `nestiy install` stays single-platform (Claude Code) by design: use the named `agents` platform when you want the skill discoverable by any framework that reads `.agents/skills`.

Claude Code's `nestiy install --project --strict` makes Read and dedicated Grep share one denial per session unless a recent graph query has oriented the agent (default 30 minutes). A Grep over a directory needs no indexed-file match; a Grep pinned to a single file is denied only when the graph indexes that file, as with Read. External and graph-output Grep targets produce neither a deny nor a nudge, in soft mode as well as strict mode, matching Read's scope. A graph marked `needs_update` never triggers a Grep denial. Bash searches and Glob stay advisory. `NESTIY_HOOK_STRICT=1` enables the policy without reinstalling; `NESTIY_HOOK_STRICT=0` disables it even when installed with `--strict`. Existing strict installs need a reinstall to add the search hook's `--strict` flag, or the environment override. Soft nudges are capped per session (`NESTIY_HOOK_NUDGE_CAP`, default 5). After a context compaction, a `SessionStart` hook (matcher `compact`) resets that budget, the subagents' budgets and the strict denial, since the compacted context no longer holds the earlier nudges.

Pi has no `PreToolUse` hook, so `nestiy pi guard install` registers a native Pi extension (via Pi's own `pi install <package directory>`) that runs the installed `nestiy hook-guard` before Pi's `read`, `grep`, `find` and search-style `bash` calls. Fresh/stale graph decisions and the `NESTIY_HOOK_STRICT=1` once-per-session denial shared by indexed Read and dedicated Grep come from that same policy, so Pi matches Claude Code's hook behavior; Bash and file listing remain advisory. Guidance arrives as a `<system-reminder source="nestiy">` steering message. It needs Pi 0.58.4 or newer: earlier versions let a steering message skip the rest of a parallel tool-call batch. The package ships inside the Nestiy installation, so install Nestiy persistently (`uv tool install nestiy` or `pipx install nestiy`, not `uvx`), restart Pi after installing or upgrading, and remove it with `nestiy pi guard uninstall`. Only local file targets are inspected; the hook needs `nestiy` on an absolute `PATH` entry outside the project, is bounded to a two-second, 256 KiB-in/64 KiB-out call, and fails open. The same package also loads in [Oh My Pi](https://github.com/can1357/oh-my-pi): `omp plugin install "$(nestiy pi guard path)"`. The registered path contains the Python version and venv, so re-run `nestiy pi guard install` after changing either, and remove the old entry with `pi remove <old path>`.

> Codex uses `$nestiy` instead of `/nestiy`.

</details>

<details>
<summary><b>Optional extras</b> (install only what you need)</summary>

| Extra | What it adds | Install |
|---|---|---|
| `pdf` | PDF extraction | `uv tool install "nestiy[pdf]"` |
| `office` | `.docx` and `.xlsx` support | `uv tool install "nestiy[office]"` |
| `google` | Google Sheets rendering | `uv tool install "nestiy[google]"` |
| `video` | Video/audio transcription (faster-whisper + yt-dlp) | `uv tool install "nestiy[video]"` |
| `mcp` | MCP stdio server | `uv tool install "nestiy[mcp]"` |
| `watch` | Auto-rebuild on file changes (`nestiy watch`) | `uv tool install "nestiy[watch]"` |
| `neo4j` | Neo4j push support | `uv tool install "nestiy[neo4j]"` |
| `falkordb` | FalkorDB push support | `uv tool install "nestiy[falkordb]"` |
| `svg` | SVG graph export | `uv tool install "nestiy[svg]"` |
| `leiden` | Leiden community detection (graspologic on Python < 3.13; native backend on 3.13+) | `uv tool install "nestiy[leiden]"` |
| `ollama` | Ollama local inference | `uv tool install "nestiy[ollama]"` |
| `openai` | OpenAI / OpenAI-compatible APIs | `uv tool install "nestiy[openai]"` |
| `gemini` | Google Gemini API | `uv tool install "nestiy[gemini]"` |
| `anthropic` | Anthropic Claude API (`--backend claude`, uses `ANTHROPIC_API_KEY`) | `uv tool install "nestiy[anthropic]"` |
| `bedrock` | AWS Bedrock (uses IAM, no API key) | `uv tool install "nestiy[bedrock]"` |
| `azure` | Azure OpenAI Service (`--backend azure`, uses `AZURE_OPENAI_API_KEY` + `AZURE_OPENAI_ENDPOINT`) | `uv tool install "nestiy[openai]"` |
| `sql` | SQL schema extraction | `uv tool install "nestiy[sql]"` |
| `postgres` | Live PostgreSQL introspection (`--postgres DSN`) | `uv tool install "nestiy[postgres]"` |
| `dm` | BYOND DreamMaker `.dm`/`.dme` AST extraction (may need a C compiler + `python3-dev` if no wheel matches your platform) | `uv tool install "nestiy[dm]"` |
| `terraform` | Terraform / HCL `.tf`/`.tfvars`/`.hcl` AST extraction | `uv tool install "nestiy[terraform]"` |
| `pascal` | Pascal / Delphi `.pas`/`.dpr`/`.dpk`/`.inc` AST extraction (more accurate `calls`/`inherits` edges; falls back to a regex extractor when absent) | `uv tool install "nestiy[pascal]"` |
| `ocaml` | OCaml `.ml`/`.mli` AST extraction | `uv tool install "nestiy[ocaml]"` |
| `commonlisp` | Common Lisp `.lisp`/`.cl`/`.lsp`/`.asd` AST extraction | `uv tool install "nestiy[commonlisp]"` |
| `robot` | Robot Framework `.robot`/`.resource` extraction (suites, test cases, keywords, keyword-call and resource/library import edges) | `uv tool install "nestiy[robot]"` |
| `chinese` | Chinese query segmentation (jieba) | `uv tool install "nestiy[chinese]"` |
| `all` | Everything above | `uv tool install "nestiy[all]"` |

</details>

---

## Make your assistant always use the graph

### On by default in every project (Claude Code)

Run this once on your machine:

```bash
nestiy claude install --global
```

After that, every Claude Code session you open inside a git repository builds or refreshes `nestiy-out/` in the background (code only, no LLM, nothing leaves your machine), and Claude checks the graph before grepping or reading files. You never run `/nestiy` by hand for code. It does four things:

- installs the `/nestiy` skill for your user,
- writes the always-on rules to `~/.claude/CLAUDE.md`,
- adds the graph guard hooks and a `SessionStart` auto-build hook to `~/.claude/settings.json`,
- adds `nestiy-out/` to git's global ignore file so the graph never shows up as an untracked folder.

Folders that are not git repositories, and your home folder, are skipped. Set `NESTIY_AUTOBUILD=0` to skip one session, and run `nestiy claude uninstall --global` to turn it all off.

### Per project

Run this once in your project after building a graph:

Run `nestiy <platform> install` once in your project, for example `nestiy claude install` or `nestiy codex install` (or `nestiy install --platform <name>`).

This writes a small config file that tells your assistant to consult the knowledge graph for codebase questions, preferring scoped queries like `nestiy query "<question>"` over reading the full report or grepping raw files.

- **Hook platforms** (Claude Code, Gemini CLI): a hook fires automatically before search-style tool calls (and, on Claude Code, before reading source files one by one via the Read/Glob tools, or via `cat`, `head`, `tail`, `sed -n` and similar readers in Bash) and nudges your assistant toward the graph path.
- **Instruction-file platforms** (Codex, OpenCode, Cursor, etc.): persistent instruction files (`AGENTS.md`, `.cursor/rules/`, etc.) provide the same query-first guidance.

`GRAPH_REPORT.md` is still available for broad architecture review.

Exactly which files each platform writes (CodeBuddy's `CODEBUDDY.md` + `PreToolUse` hooks, Codex's `AGENTS.md`, Kilo's native `.kilo` plugin, Cursor's `alwaysApply` rule, and so on) is covered in **Always-on setup**.

To remove nestiy from all platforms at once: `nestiy uninstall` (add `--purge` to also delete `nestiy-out/`). Or use the per-platform command (e.g. `nestiy claude uninstall`).

### CLI skills or MCP instructions?

The instructions installed by `nestiy install` and those supplied with a Nestiy MCP connection describe different ways to query a graph:

| Setup | Guidance to use | Query access |
|---|---|---|
| Local CLI and installed assistant skill | The platform instructions written by `nestiy install` | Run `nestiy query`, `nestiy path`, and `nestiy explain` against the local graph (`nestiy-out/` by default). |
| Connected Nestiy MCP server | The connection's instructions and the tools listed by that server | Call the listed MCP tools against the graph served by that connection. Tool names and descriptions come from the server. |

Both encourage scoped graph queries before broad source searches. Choose the instructions that match the tools your assistant can actually access; neither block establishes a universal precedence rule for your assistant's instruction files. If you use both integrations, identify which graph each queries and choose a primary query path instead of copying two unconditional instruction blocks into `AGENTS.md`.

`nestiy install` installs the local assistant integration; it does not establish an MCP connection. An MCP client does not need to run local CLI queries to use its connected server. A locally hosted server still needs its own Nestiy installation and graph, while a hosted connection may serve a graph that is not present in the client's working directory. If the expected tools are missing, check the relevant CLI installation or MCP connection rather than treating the other setup's instructions as interchangeable.

---

## Connect your agent over MCP

Point any MCP-capable agent at a Nestiy graph and it queries the graph directly instead of grepping files. Install the stdio server with `uv tool install "nestiy[mcp] @ git+https://github.com/erastokimambo/nestiy"` and run `nestiy-mcp` against your own `graph.json`. No account is needed and nothing leaves your machine.

```bash
# Claude Code
claude mcp add nestiy -- nestiy-mcp nestiy-out/graph.json
```

Once connected, your agent gets these tools:

| Tool | What it does |
|---|---|
| `query_graph` | Ask a question in natural language, get back the relevant subgraph; pass `seeds` to start from known nodes |
| `affected` | Reverse traversal: what breaks if you change a node, symbol, or file |
| `shortest_path` | Trace how two nodes connect |
| `get_node` / `get_neighbors` | Look up a node and what it touches |
| `get_community` / `god_nodes` | Detected clusters and the most-connected hubs |
| `get_section` | Read a labeled region of the graph |
| `graph_stats` | Size, languages, and edge breakdown of the graph |

The server also exposes PR tooling (`list_prs`, `get_pr_impact`, `triage_prs`) so your agent can review pull requests with graph context.

---

## What's in the report

`GRAPH_REPORT.md` summarizes the most-connected components, subsystems, and key paths for broad architecture review. How the graph is built and what it contains: **How nestiy works**.

---

## What files it handles: ~40 languages

nestiy parses ~40 programming languages locally with tree-sitter AST, and maps docs, PDFs, images, and audio/video through an optional semantic pass. Full list: **Supported inputs**.

---

## Common commands

```bash
/nestiy .                        # build graph for current folder
/nestiy ./docs --update          # re-extract only changed files
/nestiy . --cluster-only         # rerun clustering without re-extracting
/nestiy . --cluster-only --resolution 1.5      # more granular subsystems
/nestiy . --cluster-only --exclude-hubs 99     # suppress utility super-hubs from most-connected-component rankings
/nestiy . --no-viz               # skip the HTML, just the report + JSON
/nestiy . --wiki                 # build a markdown wiki from the graph
nestiy export callflow-html      # Mermaid architecture/call-flow HTML (auto-regenerates on every git commit if hook is installed)

/nestiy query "what connects auth to the database?"
/nestiy path "UserService" "DatabasePool"
/nestiy explain "RateLimiter"

/nestiy add https://arxiv.org/abs/1706.03762   # fetch a paper and add it
/nestiy add <youtube-url>                       # transcribe and add a video

nestiy hook install              # auto-rebuild on commit + branch checkout (run `nestiy update .` after `git pull`: see "Recommended workflow" below)
nestiy merge-graphs a.json b.json              # combine two graphs

nestiy prs                       # PR dashboard: CI state, review status, worktree mapping
nestiy prs 42                    # deep dive on PR #42 with graph impact
nestiy prs --triage              # AI ranks your review queue (uses whatever backend is configured)
nestiy prs --conflicts           # PRs sharing graph subsystems: merge-order risk
```

See the [full command reference](#full-command-reference) below.

---

## Labeling and rendering limits

- **`--batch-size`**: 100 communities per labeling call by default, sized for a ~16k-token context (~150 tokens/community). Use `--batch-size 40` for an 8k window. Context overflow is not split-retried; failed batches keep hub-derived names.
- **`--missing-only`**: `label --missing-only` keeps existing labels and names only unnamed / `Community N` entries. Use `label` (full relabel) to refresh names after the community set changes.
- **`.nestiy_labels.json.sig`**: records the community membership signature; labels survive a re-cluster only while it matches.
- **`export html`**: 5,000-node default; above it nestiy renders an aggregated community view. Use `--node-limit N`. `NESTIY_VIZ_NODE_LIMIT` / `.nestiyrc` `viz_node_limit=N` apply to `cluster-only`, `update`, `watch`, and hooks, not `export html`.
- **Leiden fallback**: without the `leiden` extra, clustering silently uses networkx Louvain. Switching later reshuffles every community, so plan a full relabel.

---

## Ignoring files

nestiy honors `.gitignore` and supports `--exclude` patterns and a project `.nestiyignore`. Details: **Configuration**.

`nestiy extract` reports paths skipped by ignore rules, with up to three sorted examples relative to
the scan root. Each pruned directory counts once; its contents are not enumerated. Default noise
directories such as `node_modules` are excluded from this summary. If source is missing, review the
ignore rules. `--no-gitignore` bypasses VCS ignore rules only; `.nestiyignore` and `--exclude`
remain effective.

In an npm monorepo, each scanned `package.json` can contribute dependency nodes
to the graph, including in code-only mode. To leave those manifests out of the
graph while keeping workspace source files, run
`nestiy extract . --code-only --exclude 'package.json'`. For a shared project
rule, add `package.json` on its own line in the root `.nestiyignore`.
The basename matches both the root manifest and manifests in nested packages.
Nestiy already skips `package-lock.json`, `pnpm-lock.yaml`, and `yarn.lock` as graph inputs.


## Project configuration

Create a `.nestiyrc` in the scan root for settings that belong to the project rather than to one run. One `key=value` per line; lines beginning with `#` are comments.

Smarty templates (`.tpl`) enter the document pipeline by default. If your project
uses that suffix for source code, set its language as shown below.

**Ambiguous extensions.** Some extensions mean different languages in different projects: `.inc` is PHP on pfSense, Pascal in a Delphi tree, SQL or assembly elsewhere; `.h` is C or C++; `.m` is Objective-C or MATLAB. nestiy has to pick one global default, and when it picks wrong the file does not fail: it parses as the wrong language and yields a handful of incidental nodes, so the graph looks populated while the real symbols are missing. Declare what the extension means in your repo:

```
# .nestiyrc
# A language name:
language.inc=php
# Or an extension nestiy already knows:
language.tpl=.ts
# Baked into the git hooks (see Team setup):
viz_node_limit=0
```

The declaration flows through classification, extractor selection, grammar and resolution, imports, `nestiy watch`, and the AST cache (a file re-parsed under a different language never reuses the old entry), and the same `.nestiyrc` is read by `extract`, `update`, the hooks, the MCP server, and the `/nestiy` skill. A typo is reported once on stderr and the scan continues with the defaults. How declarations interact with caching, incremental rebuilds, and import resolution: **Configuration**.


**Query defaults.** Set `query_budget` to a positive integer and `query_depth` to an integer from 1 to 6:

```ini
query_budget=4000
query_depth=3
```

For `nestiy query`, explicit `--budget N` / `--budget=N` and `--depth N` / `--depth=N` override these settings independently. Without a project setting or explicit option, the defaults remain budget 2000 and depth 2. These keys do not change the MCP server's defaults.

Set `demote_docs=false` (alias `query_demote_docs`; accepts `true`/`false`, `1`/`0`, `yes`/`no`, `on`/`off`) to turn off document demotion in `nestiy query` by default. `--demote-docs` / `--no-doc-demotion` on the command line override it.

To exclude test files and generated sources from a traversal, run
`nestiy query "transport" --no-tests --exclude '^src/generated/'`.
`--no-tests` uses Nestiy's test-path conventions. Each `--exclude` is a
regular expression matched against the source path with forward slashes.
Excluded nodes cannot serve as seeds or connect other results.

Settings come from the project owning the selected `--graph`, even when the command runs from another directory. An existing absolute directory in the graph's sibling `.nestiy_root` marker identifies that project. Otherwise a matching relative `NESTIY_OUT` suffix identifies it; absolute, empty, traversal-containing or nonmatching output paths fall back to the graph file's directory. Relative markers are ignored.

The query command always reads that project's `.nestiyrc`. An invalid recognized setting or an unreadable file produces one stderr warning and discards all project settings for that query; explicit options still apply. The settings parser stays strict for its other callers. Existing explicit budget values retain their behavior; persisted `query_budget` values must be positive.

---

## Team setup

Commit or share the graph so your whole team queries the same context, and review pull requests with graph context. See **Share context with your team** and **Review pull requests**.

---

## Using the graph directly

Beyond your AI assistant, query `graph.json` straight from the CLI with `nestiy query`, `nestiy path`, and `nestiy explain`. A name that matches several nodes is refused with the candidates listed rather than guessed. Scripts can read the outcome from the exit code: `0` an answer, `3` an ambiguous name, `4` no matching node. See **Ask better graph questions** and the **query reference**.

For precise `file:line` structural lookups (tens of tokens instead of a full subgraph), use the terse lookup subcommands (`--graph path` supported on all of them; same `0`/`3`/`4` exit codes):

- `nestiy def NAME` — where a symbol is defined
- `nestiy callers NAME [--depth N]` — call sites of `NAME`, cross-checked against `rg`
- `nestiy callees NAME` — symbols called by `NAME`
- `nestiy chain FROM TO` — shortest directed call path between two symbols
- `nestiy importers FILE_OR_MODULE` — files importing a module or file
- `nestiy tests NAME` — test functions exercising `NAME`
- `nestiy outline FILE` — symbols defined in `FILE` in line order

Repeated Python calls retain their unique file/line evidence in `also_seen`
when dependency edges are merged, including raw/incremental graph output.
`callers` reads those additional locations and still uses `rg` to report
source matches whose call sites are genuinely absent from the graph.

---

## Environment variables

Backends, API keys, hook behavior, and tuning are controlled by environment variables. Full table: **Configuration**.

- **Claude API prompt caching**: `NESTIY_CLAUDE_PROMPT_CACHE` controls system-prompt caching for `--backend claude`. Unset or blank keeps caching enabled; `1`, `true`, `yes`, or `on` explicitly enables it, and `0`, `false`, `no`, or `off` disables it (case-insensitive, surrounding whitespace ignored). Invalid values raise an error before sending a request. For example, run `NESTIY_CLAUDE_PROMPT_CACHE=0 nestiy extract . --backend claude` when an Anthropic-compatible endpoint rejects `cache_control`. Disabling sends the original plain-text system prompt. The setting applies equally to official Anthropic and custom `ANTHROPIC_BASE_URL` / `ANTHROPIC_MODEL` endpoints, including deep mode; it does not affect Bedrock, Claude CLI, or Nestiy's local extraction cache. Enabling requests caching but cannot guarantee cache hits: the endpoint/model must support it and the prompt must meet its minimum length. Unsupported caching errors are not silently retried without caching.
- **Claude CLI model**: `NESTIY_CLAUDE_CLI_MODEL` overrides the model for the `claude-cli` backend (default: Opus). `haiku` or `sonnet` are usually enough for community naming; the semantic extraction pass benefits from a larger model.
- **Claude CLI arguments** — Set `NESTIY_CLAUDE_CLI_ARGS` to pass additional flags during extraction and labeling. Use shell-style quoting inside the value to keep an argument together. For example, the value `--strict-mcp-config --mcp-config '{"mcpServers":{}}'` runs with an empty MCP server list.

---

## Privacy

- **Code files**: processed locally via tree-sitter. Nothing leaves your machine. A code-only corpus requires no API key: `nestiy extract` runs fully offline. On a mixed repo, add `--code-only` to index just the code and skip the docs/PDFs/images that would otherwise need an LLM.
- **Video / audio**: transcribed locally with faster-whisper. Nothing leaves your machine.
- **Docs, PDFs, images**: sent to your AI assistant for semantic extraction (via the `/nestiy` skill, using whatever model your IDE session runs). Headless `nestiy extract` requires `GEMINI_API_KEY` / `GOOGLE_API_KEY` (Gemini), `MOONSHOT_API_KEY` (Kimi), `ANTHROPIC_API_KEY` (Claude), `OPENAI_API_KEY` (OpenAI), `DEEPSEEK_API_KEY` (DeepSeek), a running Ollama instance (`OLLAMA_BASE_URL`), AWS credentials via the standard provider chain (Bedrock - no API key needed, uses IAM), or the `claude` CLI binary (Claude Code - no API key needed, uses your Claude subscription). The `--dedup-llm` flag uses the same key.
- **Data residency**: `nestiy extract` auto-detects which provider to use based on which API key is set (priority: Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama). When it auto-detects, it prints the exact environment variable that chose the provider, so a run is never a surprise. To choose explicitly, pass `--backend`, or set `NESTIY_BACKEND=<name>`; set `NESTIY_BACKEND=none` to disable all LLM backends (semantic extraction and the `claude -p` labeling fallback) and keep a code-only graph. For code with data-residency requirements, use `NESTIY_BACKEND=ollama` / `--backend ollama` (fully local). Kimi (`MOONSHOT_API_KEY`) routes to Moonshot AI servers in China.
- **No telemetry**, no usage tracking, no analytics.
- **Query logging**: every `nestiy query`, `nestiy path`, `nestiy explain`, and MCP `query_graph` call is logged to `~/.cache/nestiy-queries.log` in JSON Lines format (timestamp, question, corpus, nodes returned, duration). Full subgraph responses are **not** stored by default. Set `NESTIY_QUERY_LOG_DISABLE=1` to opt out, or `NESTIY_QUERY_LOG=/dev/null` to silence without disabling the code path.

---

## Troubleshooting

Common install and extraction issues and their fixes: **Troubleshooting**.

---

## Full command reference

Every command and flag, with examples: **CLI reference**.

---

## Learn more

- [How it works](docs/how-it-works.md): the extraction pipeline, community detection, confidence scoring, benchmarks
- [ARCHITECTURE.md](ARCHITECTURE.md): module breakdown, how to add a language
- [Optional integrations](docs/docker-mcp-sqlite.md): Docker MCP Toolkit + SQLite

---

## Contributing

Contributions are welcome. See **[CONTRIBUTING.md](CONTRIBUTING.md)** for the development setup, the test and CI-parity commands, the git workflow, and what makes a strong contribution (worked examples and extraction bug reports are the most useful). Architecture and how to add a language: [ARCHITECTURE.md](ARCHITECTURE.md).

