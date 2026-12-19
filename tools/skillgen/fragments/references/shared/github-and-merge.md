# nestiy reference: GitHub clone and cross-repo merge

Load this when the user passed one or more `https://github.com/...` URLs, or named several local subfolders to merge into one graph.

### Step 0 - Clone GitHub repo(s) (only if a GitHub URL was given)

**Single repo:**
```bash
LOCAL_PATH=$(nestiy clone <github-url> [--branch <branch>])
# Use LOCAL_PATH as the target for all subsequent steps
```

**Multiple repos (cross-repo graph):**
```bash
# Clone each repo, run the full pipeline on each, then merge
nestiy clone <url1>   # → ~/.nestiy/repos/<owner1>/<repo1>
nestiy clone <url2>   # → ~/.nestiy/repos/<owner2>/<repo2>
# Run /nestiy on each local path to produce their graph.json files
# Then merge:
nestiy merge-graphs \
  ~/.nestiy/repos/<owner1>/<repo1>/nestiy-out/graph.json \
  ~/.nestiy/repos/<owner2>/<repo2>/nestiy-out/graph.json \
  --out nestiy-out/cross-repo-graph.json
```

Nestiy clones into `~/.nestiy/repos/<owner>/<repo>` and reuses existing clones on repeat runs. Each node in the merged graph carries a `repo` attribute so you can filter by origin.

**Multiple local subfolders (monorepo or multi-service layout):**

The skill pipeline writes all intermediate and final outputs to `nestiy-out/` in the current working directory. Running the skill on each subfolder separately will clobber the same output dir. Instead, use the CLI directly for each subfolder — it places `nestiy-out/` *inside* the scanned path:

```bash
nestiy extract ./core/     # → ./core/nestiy-out/graph.json
nestiy extract ./service/  # → ./service/nestiy-out/graph.json
nestiy extract ./platform/ # → ./platform/nestiy-out/graph.json
# Add --backend gemini|kimi|openai|deepseek|claude-cli depending on which API key you have set

# Then merge at the project root:
nestiy merge-graphs \
  ./core/nestiy-out/graph.json \
  ./service/nestiy-out/graph.json \
  ./platform/nestiy-out/graph.json \
  --out nestiy-out/graph.json
```

Once `nestiy-out/graph.json` exists, the fast path above takes over: any codebase question runs `nestiy query` directly on the merged graph — no re-extraction, no size gate.
