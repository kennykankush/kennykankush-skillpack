---
name: trail-scriber
description: >-
  Reconstruct day-by-day work trails from Antigravity (agy), Codex, Claude Code, and
  local agent transcripts into an Obsidian-style agenda/domain graph. Use on /trail,
  /procrastinate, /extra:trail, /extra:procrastinate, catch-up backfill from last scan,
  or inferring agendas from user messages.
---

# Trail Scriber — Day-by-Day Conversation Trail Reconstruction

Reconstruct scattered multi-harness agent sessions into a readable, durable Obsidian-style work trail (`days/`, `agendas/`, `domains/`, `conversations/`, `months/`, `event-ledger.md`).

> **Core Posture:** Read like a colleague reconstructing a workday from traces, never like a keyword classifier. Tools locate candidate sessions and timestamps; *judgment* assigns agendas from real user intent, repo context, and follow-up corrections.

*(Pairs cleanly with `memory-scriber`: `memory-scriber` captures one session's reflective residue; `trail-scriber` reconstructs a multi-day graph across many sessions and harnesses.)*

## When to use / decline

Use on requests like "go through my conversations and tell me what I did", "do May 14 day by day", "update my work trail", "catch-up / procrastinate from last trail scan", or "figure out what agenda this belonged to even if the folder was wrong."

Decline and route elsewhere when:
- **Freezing a technical scour, plan, or research note inside a project repo** → `workbench:immortalise`.
- **Single-session reflective memory** → `workbench:memory-scriber`.
- **Multi-month contribution book + career review essay** → `extra:testament`.

## Modes & Output Root Resolution

### Normal vs. Catch-Up (`procrastinate`)
- **Normal mode:** User specifies an explicit date or date range (e.g., `/trail-scriber May 14 day by day`, `/extra:trail May 14`, or `$extra:trail-scriber May 14`). Do not infer an unrequested backlog from state.
- **Catch-up mode (`catch-up` / `procrastinate` / `/extra:procrastinate` / `backfill from last scan`):** `procrastinate` is an alias for catch-up, not a separate workflow.
  1. Resolve output root and read `<output-root>/.trail-scriber/state.json` (`schema: 1`, `last_scanned_through_date`, `last_successful_run_at`, `last_mode`).
  2. Scan from the day *after* `last_scanned_through_date` through today in the user's local timezone.
  3. Update `state.json` **only after** validation passes. If no `state.json` exists, never guess an unbounded backlog — ask for a start date or use the explicit range provided.

### Output Root Resolution (strict priority — never write outside it)
1. Explicit path given in the current conversation.
2. `TRAIL_SCRIBER_OUTPUT_ROOT` environment variable.
3. `~/.config/trail-scriber/config.toml` (`output_root = "$HOME/path/to/your/trail"`).
4. Current repo/directory *only* if it already has trail directories (`days/`, `agendas/`, `domains/`, `conversations/`, `months/`).
5. Otherwise ask the user.

## Local Evidence Sources

Probe all local hosts present and normalize timestamps to the **user's local timezone** (not UTC folder segments):
- **Antigravity (`agy` CLI / App / IDE):** Probe all three surfaces — `~/.gemini/{antigravity-cli,antigravity,antigravity-ide}/brain/<conversation-id>/.system_generated/logs/transcript.jsonl`. Read `USER_INPUT` entries (stripping `<USER_REQUEST>` / `<ADDITIONAL_METADATA>` tags); inspect `PLANNER_RESPONSE` only when assistant context or tool receipts are needed. When `truncated_fields` appears on a needed line, read that line in sibling `transcript_full.jsonl`. Surface `history.jsonl` and `conversation_summaries.db` speed up candidate discovery.
- **Codex:** `~/.codex/sessions/` session JSONL files + `~/.codex/history.jsonl` (preserve session paths/IDs as provenance).
- **Claude Code:** `~/.claude/projects/` transcripts + `~/.claude/history.jsonl` / todo breadcrumbs. Claude may prune heavy transcripts; building notes from breadcrumbs is valid when labeled **medium/low confidence** (never pretend a full transcript existed).

## Workflow (Map-Reduce Extraction)

### 1. Build a chronological evidence queue (Map)
Run a lightweight local script to index candidate conversations for the target date range (`local_date`, `host`, `session_id`, `cwd`, `first_user_prompt`, `title`, `transcript_path`). Treat this queue strictly as a reading map — never generate final notes directly from raw script dumps.

### 2. Read user intent day by day (Parallelize multi-day catch-ups)
For multi-day catch-ups (`>= 4` days), partition the queue by day or small date batches and dispatch parallel read-only subagents (where supported) so a 2-week backfill never blows one context window. On single-day runs or single-agent hosts, read sequentially.

Prefer **user messages**; check assistant outputs or tool results only when intent is ambiguous or when verifying whether work actually shipped. Split multi-day conversations across dates where real user activity occurred — dates are calendar slices, not agenda identity (one 3-day thread can carry multiple agendas).

### 3. Discern agendas & merge cross-harness continuations
Weigh what the user actually wanted, active repo/folder (explicitly catching wrong/incidental folders), whether work was user-directed vs. agent-led, topic pivots, and later taxonomy corrections.

**Cross-harness continuation rule:** When Antigravity, Codex, and Claude touch the same repo/agenda in adjacent time windows (including carried/handed-off threads), merge them into **one agenda entry** carrying multi-host provenance (e.g., `[AGY -> Codex]`) rather than double-counting them as separate tasks. State weak confidence plainly rather than forcing certainty.

### 4. Write clean, sparse-graph notes (Reduce)
Respect existing vault conventions under `<output-root>/` (`days/YYYY-MM-DD.md`, `agendas/<slug>.md`, `domains/<DOMAIN>.md`, `conversations/<id>-<slug>.md`, `months/YYYY-MM.md`, `event-ledger.md`, `README.md`):
- **Days:** Plain chronology — what happened, which agendas moved, what stayed research/planning vs. verified implemented/committed/pushed, user-directed vs. agent-led, and evidence links.
- **Agendas & Domains:** Agendas synthesize multi-day progress without link-dumping; domains stay high-level.
- **Conversations:** Preserve source host, ID, and context without leaking secrets.
- **Sparse graph discipline:** Link strictly for navigation (`day -> agenda`, `agenda -> domain`, `conversation -> day & agenda`, `month -> covered days or quiet no-evidence marker`). Dense all-to-all linking ruins Obsidian readability.
- **Silent periods:** Never invent activity for empty dates/months; add a quiet coverage marker (*"No local agent logs found for this period — coverage limit, not proof of zero work"*).

Write plain, chronological prose — never corporate jargon:
- Good: *"The working folder pointed at infra-ops, but the actual agenda was Billing Ledger hardening."* / *"Confidence is medium: only Claude history breadcrumbs survived."*
- Bad: *"Matched DOMAIN_RULES item 38 via keyword filter."*

### 5. Secret hygiene & validation
Redact all raw secrets from transcript quotes (API keys, bearer tokens, DB URLs, private keys, seed phrases, PATs, webhook secrets → write `"API key setup"` / `"database credentials"`). Before finishing (and before updating `state.json`):
- Verify every date in scope has a day note or explicit no-evidence marker.
- Check wiki/Markdown links, run `git diff --check`, and run a focused secret-pattern scan over new/edited files.
- Check `git status --short` (leave unrelated dirty files untouched); commit only when requested or established by the vault's checkpoint convention.

## Gotchas

- **Hallucinated shipping:** Never claim work was "implemented, committed, or shipped" from a user prompt alone (*"build feature X"*). Verify via tool/git evidence in the transcript or repo, or explicitly label it `"requested / discussed (ship status unconfirmed)"`.
- **Folder-name autopilot:** Users regularly launch sessions from `$HOME` or a stale tab. Always classify agenda from the actual user messages, not `cwd` alone.
- **Double-counting cross-harness sessions:** Moving a task from Antigravity to Codex mid-afternoon is one agenda with two hosts, not two separate deliverables.
- **UTC day-boundary drift:** Grouping transcripts by UTC timestamps misattributes late-night local work to the wrong calendar date — always convert to local timezone.
- **Updating `state.json` on partial/failed runs:** Only advance `last_scanned_through_date` after links, coverage, and secret hygiene pass.

## Quality Gate

A run passes only if:
1. All active local hosts (AGY 3 surfaces, Codex, Claude) were probed in the user's local timezone and cross-harness continuations were merged cleanly.
2. Every agenda reflects actual user intent (catching wrong-folder traps), shipping claims are verified or explicitly hedged, and low-fidelity breadcrumbs carry honest confidence labels.
3. Zero raw secrets leaked, links and `git diff --check` pass, and `state.json` advances only on clean completion.
