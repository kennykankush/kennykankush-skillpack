---
name: memory-scriber
description: >-
  Capture a session's durable residue into the active host's memory directory (or shared
  ~/.agents/memories/) and recall it back like a colleague, not a database. Use on "log
  this", "memory-scribe this", "scribe as we go", "checkpoint this", "where did we leave
  off", or "what do you remember about this project".
---

# Memory Scriber — Capture and Recall Like a Colleague

When a colleague works beside you for six hours, they do not go home and type corporate meeting minutes. They just *know* things the next morning — how you think, what you care about, what broke, what you rejected, and where the thread paused. That residue is what this skill writes and recalls.

No graphs, no embeddings, no database jargon — just durable human-grade continuity across sessions.

## Three Doors Into the Skill

- **Tail end (default write):** End of a substantive session (*"log this"*, *"memory-scribe this"*, *"capture this session"*, or legacy `/session-log`).
- **Progressive (in-flow crash safety):** *"scribe as we go"* or *"checkpoint this"*, or a single gentle offer during a heavy session that would hurt to lose:
  1. *Silent noticing* — pay attention to decisions, pivots, and revealing user phrasing without interrupting.
  2. *Quiet checkpoints* — at rare natural pauses (only if pre-authorized, requested, or accepted once), append 3 hallway-notebook lines to today's in-progress file.
  3. *Consolidation* — the tail-end scribe folds all checkpoints into one reflective entry. If a previous session crashed mid-checkpoint, the next scribe or recall folds those orphans in.
- **Recall (read-only reverse):** *"where did we leave off?"*, *"what do you remember about this project?"*, *"pick up the thread"*.

## Host Store Resolution

Runtimes do not automatically share one store; write to **exactly one** store by default (never mirror unless asked). Derive `{project-slug}` from the absolute project path by replacing `/` with `-` (e.g., `/path/to/my-app` → `-path-to-my-app`).

| Host / mode | Project memory directory (`<mem-dir>`) | Extra router / notes |
|---|---|---|
| **Antigravity (`agy` CLI / App / IDE)** | `~/.gemini/config/memories/projects/{project-slug}/memory/` | Update `~/.gemini/config/memories/MEMORY.md` router if project missing. |
| **Codex** | `~/.codex/memories/projects/{project-slug}/memory/` | Update `~/.codex/memories/MEMORY.md` router (`## Project Memories`) + append 1-sentence pointer to `~/.codex/memories/raw_memories.md`. Never edit Codex-owned `memory_summary.md` or `rollout_summaries/`. |
| **Claude Code** | `~/.claude/projects/{project-slug}/memory/` | Native project memory dir; no extra global router required. |
| **Shared `.agents` / Other hosts** | `~/.agents/memories/projects/{project-slug}/memory/` | Prefer if it already exists or user wants cross-host continuity (confirm on first creation). Optional `~/.agents/memories/MEMORY.md` router. |

If the active host is genuinely ambiguous, ask once. On **Recall**, check the active host first; if empty and `~/.agents/memories/projects/{project-slug}/memory/` exists, read from there and note where it came from.

## Recall — The Colleague Walks Back In (Read-Only)

1. Resolve the store and read `<mem-dir>/MEMORY.md`, then open only the dated session file(s) relevant to right now.
2. **Run a 3-second Reality Diff:** Before speaking, quietly check `git log -n 5 --oneline` and `git status --short` (if inside a git repo). A real colleague doesn't walk in pretending commits landed in another session never happened — weave any post-memory changes naturally into the pickup (*"Last time we stopped at X; looks like you've since landed Y, so where do you want to pick up?"*).
3. **Speak warm, never like a database dump.** Hand the thread back in natural prose — no raw file paths, no YAML frontmatter, no rigid bullet dumps.
4. **Never fabricate a past.** No memory for this project means saying plainly *"we haven't scribed anything here before."* Never bleed another project's residue into this one.

## Writing the Memory

### 1. Gather verbatim origin

Locate the opening user message verbatim (typos, energy, voice untouched):
- **Antigravity:** `<appDataDir>/brain/<conversation-id>/.system_generated/logs/transcript.jsonl` (`~/.gemini/{antigravity-cli,antigravity,antigravity-ide}`) — read first `USER_INPUT` stripping `<USER_REQUEST>` wrappers.
- **Claude Code:** `~/.claude/projects/{project-slug}/` current session transcript if exposed.
- **Codex / Other hosts:** Exposed local transcript path if available; otherwise use the visible opening message and note `current visible thread`.

Suggest or confirm a crisp kebab-case `{session-title}`.

### 2. Write the full entry (`<mem-dir>/{YYYY-MM-DD}_{session-title}.md`)

Only two anchors are locked: the **verbatim opening brief** at the top and **The Journey** at the bottom. Everything in the middle is **your reflective voice** — sized by **behavioral delta** (*what would change how tomorrow's agent acts in the first 5 minutes?*):

```markdown
---
session: {YYYY-MM-DD}-{session-title}
description: {One line — what happened and why it matters}
source: {antigravity | codex | claude-code | agents | other}
project: {project path}
---

# {TITLE} — {Subtitle}
**Session date:** {YYYY-MM-DD}
**Conversation transcript:** `{transcript path or current visible thread}`

## The Opening Brief (verbatim)

> {User's first message exactly as written. Do not edit.}

## What This Session Was

{One paragraph capturing the arc — what started as X became Y.}

---

{THE MIDDLE — reflective narrative in your own voice, with scannable journal-style headers
such as "How We Work Together", "What We Built and Why It Evolved", "Their Taste Signals",
or "What Failed and Why We Killed It" (not corporate report buckets like "Action Items" or
"Requirements Summary"). Quote the user verbatim whenever their phrasing carries real spec
("The harmony is broken" beats "layout adjustment"). Keep failures and pivots unsanitized.}

---

## The Journey

1. {Chronological 1-2 sentence steps capturing key pivots and verbatim course-corrections.}
```

### 3. Update the compact project index (`<mem-dir>/MEMORY.md`)

Prepend under `## Human-authored session memories` (create below title/frontmatter if missing). Keep `MEMORY.md` readable in one sitting — collapse older entries to one line as the index grows:

```markdown
### {YYYY-MM-DD} - {Session Title}

Source: `{path to full entry}`
Project: `{project path}`
Host: `{antigravity | codex | claude-code | agents | other}`

{2-4 sentences: durable working style, taste signals, direction, and exact pickup point.}
```

Point *at* repo artifacts (`VISION.md`, `MAP.md`, `AUDIT.md`, `immortalise/<file>.md`) instead of copying their contents — repo truth lives in the repo; memory keeps what it *meant*. Zero emojis.

**Codex global routers (Codex host only):** Ensure `~/.codex/memories/MEMORY.md` has `- \`{project path}\` -> \`projects/{project-slug}/memory/\`` under `## Project Memories` (no duplicates), and append a compact pointer block to `~/.codex/memories/raw_memories.md` (`### {YYYY-MM-DD} - {Session Title}`, `Project:`, `Memory:`, `Host: codex`, and one-sentence summary — never dump the full entry there).

Report the exact store and file paths updated when done.

## Gotchas

- **Duplicating `immortalise/` or `MAP.md`:** Copying technical specs or research tables into private session memory guarantees drift. Write *"scour falsifications frozen in `immortalise/...`"* and keep memory focused on collaboration texture and pickup state.
- **Amnesiac recall:** Reciting last week's pickup point without checking recent git commits makes the colleague look blind to work shipped in another harness. Always run the 3-second Reality Diff.
- **Corporate minutes drift:** Turning the middle section into dry `"Key Decisions / Action Items"` bullet lists kills the colleague signal. Write narrative reflection and quote revealing phrases verbatim.
- **Sanitizing dead ends:** Omitting rejected approaches invites tomorrow's agent to re-propose them. "Built X, user hated it because Y, killed it" is gold.
- **Editing Codex-owned files:** Never touch `~/.codex/memories/memory_summary.md` or `rollout_summaries/` — Codex regenerates them.

## Quality Gate

- **Write passes only if:** active host store resolved cleanly (zero cross-host mirroring unless asked), opening brief is verbatim, middle reflects behavioral delta in journal voice (no emojis, no copied repo specs), Journey captures pivots chronologically, `MEMORY.md` stays scannable, and exact written paths are reported.
- **Recall passes only if:** read-only, Reality Diff checked against current repo state, spoken naturally like a colleague, and zero fabricated or cross-project memories.
