# Frontend Setup, MCP Diagnostics & Tooling Plumbing

Read this file **once per session during Step 0** (only if `scripts/check.py` reports non-`OK` statuses) or when a reference MCP or `impeccable` launcher fails mid-task.

## Running `scripts/check.py`

```bash
python3 <skill-dir>/scripts/check.py [--host agy|claude|codex|gemini|all] [--no-network]
```

**Return contract:**
- Checks reference & browser/icon MCPs (`refero`, `mobbin`, `lazyweb`, `awwwards`, `madegood`, `chrome-devtools`, `playwright`, `better-icons`), craft/motion skills, offline brand-systems library, and taste memory across Antigravity (`agy`), Claude Code, Codex, and Gemini CLI.
- Statuses: `OK` (ready), `AUTH` (user login required), `MISSING` (not installed), `OFF` (disabled), `UPDATE` (outdated), accompanied by exact fix commands. Never auto-installs anything.
- **Exit-code trap:** Exits `1` **only** when a required blocking dependency (`chrome-devtools` or `impeccable`) is `MISSING`/`OFF`. Exits `0` even when `AUTH`, `UPDATE`, or optional `MISSING`/`OFF` lines are printed — always inspect stdout lines, never trust exit code `0` alone.

**What to do with non-`OK` statuses:**
- Show the short fix list and offer to run install commands; logins (`AUTH`) belong to the user (point to `/mcp` in Claude Code, MCP settings in Antigravity, or `/mcp auth` in Gemini CLI).
- Paid sources (`refero`, `mobbin`) are optional: mention once that they exist, never push.
- If the user declines fixes, continue with available sources. Only a missing browser tool (`chrome-devtools` / `playwright`) or missing `impeccable` degrades the core loop — disclose what is degraded and proceed.

## Session-Loaded vs. On-Disk Checks

- **Config is not loaded:** `check.py` inspects config files on disk, while a live session only exposes MCP servers present at startup. Confirm reference tools are callable through the active host's MCP interface (`call_mcp_tool` / deferred tools in Antigravity, `mcp__<server>__*` in Claude Code). If a configured server is missing in-session, inform the user it requires a fresh session or `/mcp` reconnect and list which sources are active now.
- **Logged in is not paid:** `refero` and `mobbin` accept login but refuse queries without an active plan. Run one cheap probe query on each configured paid source during setup; report `"Refero: plan inactive"` upfront instead of discovering it mid-research.
- **Taste memory bootstrap:** If `~/.agents/taste/TASTE.md` is missing, offer to copy `<skill-dir>/TASTE.template.md` there so learning begins immediately.

## `impeccable` Hook Launcher

When calling `impeccable` hook utilities (for example ignoring an intentional value flagged by the detector hook), call the local launcher directly instead of `npx`:

```bash
~/.agents/skills/impeccable/scripts/impeccable hooks ignore-value ...
```

When the detector hook flags a real design anti-pattern (such as a side-stripe accent or raw hex leak), fix that pattern everywhere it occurs across the project rather than patching only the flagged line.
