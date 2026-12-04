---
name: immortalise
description: >-
  Freeze high-value conversation breakthroughs — scours, X/arXiv/internet research,
  falsifications, totality maps, locked architectural plans, measured baselines, verbatim
  decisions, and cross-agent handovers — into a dense, substantiated, repo-native Markdown
  file under <project-root>/immortalise/. Use when the user says "immortalise this",
  "immortalize this", "lock this down in black and white", "before that immortalise",
  "keep the essence of this research in a note", "save this drawing board before we build",
  or wants a zero-ceremony, lossless record that both humans and cold agents can act on.
---

# Immortalise — Freeze Ephemeral Truth Into Durable Repo Black-and-White

Conversations are mortal. Context compacts, sessions die, tabs close, work crosses from one
model or harness to another, and two weeks later nobody remembers *why* a choice was made,
*which* paper or benchmark settled an argument, *what* got falsified so we never waste a day
re-testing it, or the exact words that locked the direction.

`immortalise` is the commit-point between **thinking** (`scour`, `totality`, `potential`,
`isomorph`, `decide`, `x-search`, live debugging, drawing-board riffs) and **time** (building,
handing the baton to another model, going AFK, or revisiting months later).

It writes **one dense, self-contained, repo-native Markdown artifact** under
`<project-root>/immortalise/` — zero Quarto ceremony, zero gitignored scratch sprawl, zero
generic executive-summary fluff.

> **The Iron Law:** *Compress the chatter to zero; compress the substance to 100%.*
> Verbatim where wording, terminology, numbers, or decisions carry the spec; substantiated
> with exact receipts everywhere a claim stands on evidence.

## Activation

Use this skill when the user asks for any of these:

- "immortalise this" / "immortalize this"
- "before that, immortalise" (checkpoint before `/goal`, build, refactor, or going AFK)
- "immortalise this research / scour / X sweep / arXiv findings"
- "immortalise this plan / drawing board / totality map / baseline snapshot"
- "lock this in black and white so we (or another agent) can revisit it"
- "update and immortalise this as well"
- "immortalise this verbatim" (preserving raw thinking or decisions alongside framing)

## When NOT to fire

Hand off instead of forcing `immortalise`:

- **You want a polished visual publication / shareable browser report** (charts, styled HTML,
  gitignored scratch archive) → `research-report` (official mode).
- **You want colleague-style personal session residue** (working style, taste texture, where we
  left off, stored in private host memory outside the repo) → `memory-scriber`.
- **You want to create or update the repo's single living north star, architecture atlas, or
  defect ledger** → `vision` (`VISION.md`), `devour` (`MAP.md`), or `bedrock` (`AUDIT.md`).
  `immortalise` complements those single-file state ledgers; it holds dated research freezes,
  falsification records, drawing boards, and pre-build specs that should not be collapsed away.
- **Nothing load-bearing was established yet** (an open brainstorm with no verified research,
  decisions, measurements, or specs worth freezing) → keep thinking first, or say what is still
  unresolved before freezing a premature draft.

## The Feel — Why This Exists (And What Makes It Different)

1. **Verbatim + Substantiation, never watered down.**
   - Keep exact **domain vocabulary, mechanism names, framework/protocol identifiers, RFCs,
     numbers, benchmark deltas, commit SHAs, and `file:line` anchors**. Never dumb down
     technical precision into vague prose — even when the user says *"I don't understand all the
     jargon yet"*, those exact technical anchors are what make the document executable for them
     and for future agents.
   - Keep the **user's decisive phrasing verbatim** (quotes, locked rulings, rejections, taste
     constraints, scope fences). Paraphrasing *"treat this as a harness upgrade, separate from
     debloat"* into *"scoped appropriately"* destroys the boundary.
   - Tie every non-trivial claim to its **receipt**: paper ID + authors + date (`arXiv:...`),
     X handle + date/URL, study/benchmark figures, primary doc URL, or repo `file:line` / commit
     SHA / run record.
2. **Record what was FALSIFIED and SKIPPED, not only what won.**
   - Half the long-term ROI of immortalising is **negative knowledge**: myths debunked during
     `scour`, tempting ideas deliberately deferred or rejected, and dead ends already proven
     wrong. A future agent reading this file must never waste a sprint re-proposing something
     already falsified today.
3. **Dual-audience: legible to a human, cold-startable by a different agent.**
   - Assume the next reader is either the user two months later OR a completely cold agent on
     another harness/model (Antigravity, Claude Code, Codex, Cursor, OpenCode) asked to review,
     critique, or build from this file. Zero reliance on unspoken chat history ("as we discussed
     above" is banned).
4. **Epistemic honesty on the face of the document.**
   - Keep **fetched external evidence**, **observed codebase/runtime facts**, **locked user
     decisions**, and **inferred / unverified bets** visibly distinct. Never launder a chat
     hunch into a substantiated fact while writing it down.
5. **Zero-ceremony velocity.**
   - One plain Markdown file. No `.build/` directories, no HTML compilation, no 10-question
     intake interview when the conversation already contains the material. If the user paired
     `immortalise` with a next action (*"before that immortalise, then start building"*), write
     the file, verify the gate, report the path concisely, and proceed immediately.

## Destination & Naming

Default home (unless the user names a path or the repo already maintains a dedicated home like
`docs/immortalisation/` or an active `handover/<epic>/` folder for that workstream):

```text
<project-root>/immortalise/<YYYY-MM-DD>-<kebab-slug>.md
```

Rules:

- Resolve `<project-root>` via `git rev-parse --show-toplevel` (fallback: current working
  directory).
- Create `<project-root>/immortalise/` if it does not exist. Do **not** add `/immortalise` to
  `.gitignore` — immortalised notes are durable repo truth meant to survive git history and be
  read by every agent and checkout.
- **Updating an existing immortalisation** (*"update and immortalise this as well"*): edit the
  existing file in place with a dated revision note when it is the same living spec/sweep, OR
  write a new dated file and add a 1-line `Superseded by <new-file>` pointer at the top of the
  old one. Never leave two contradicting immortalised files unmarked.
- When `<project-root>/immortalise/` grows past ~5 files, optionally keep a 1-line-per-file
  `immortalise/README.md` index (never mandatory for a single note).

## Five Shapes (Adapt — Never Force Boilerplate)

Real conversations usually fall into one of these shapes (or a composite, such as Research +
Pre-Build Plan). Include only the sections that carry real signal from *this* thread:

| Shape | Typical trigger | Load-bearing sections |
|---|---|---|
| **A. Research & Reality-Check Freeze** | Post-`scour`, X search, arXiv sweep, `totality` map | Reality Checks & Falsifications table, Substantiated External Landscape (sources/dates/numbers), Totality tree (if mapped), Deliberately Skipped / Dormant shelf, Concrete Implications & Next Moves for *this* project |
| **B. Pre-Build Drawing Board / Spec Lock** | Post-`potential`, `isomorph`, `decide`, `/plan`, pre-`/goal` | Executive Thesis & System Shape, Substantiation (live codebase `file:line` + external papers/products), Concrete Beams/Slices & Contracts, Locked Decisions (user's words verbatim) & Non-Goals, Deferred / Conditional items |
| **C. Measured Baseline / Epoch Freeze** | Post-`devour`, `gauntlet`, `bedrock`, benchmark run, release freeze | Baseline revision & exact measurements table, What Held vs What Broke / Held Score Down, Frozen Scope vs Next-Wave Candidates, Raw Evidence Pointers |
| **D. Verbatim Capture** | Pasted thinking, principles, judgment preamble, legacy notes | Verbatim Block (sacred, untouched), Structural Framing / Taxonomy, Rationale & Downstream Reuse Rules |
| **E. Cross-Agent Baton / Review Dossier** | Handing off to another model/harness (review, audit, execution) | Current State (branch, commit, tests), Decisions Locked vs Open Questions, Exact File/Module Entrypoints, Boundaries & Non-Goals, Signed Author/Harness/Model |

## Workflow

### 1. Sweep the conversation for every load-bearing piece
Before writing a single line, extract from the thread (and verify against live files/git if
needed):
- Every **external source** actually fetched in this session (arXiv IDs, X handles/posts, URLs,
  studies, product names, exact dates and numbers).
- Every **falsification, surprise, or myth debunked** — what was assumed vs what proved true.
- Every **codebase/runtime observation** (`file:line`, commit SHAs, benchmark scores, logs,
  counts).
- Every **decision, scope fence, non-goal, or rejection** the user made — preserving their
  exact load-bearing phrasing.
- Every **technical mechanism, protocol, jargon term, or architectural seam** that makes the
  solution concrete rather than hand-wavy.
- Every **remaining open question, coverage gap, or deferred item** (what we intentionally left
  unbuilt or unverified).

If the user says *"substantiate with evidence/papers/X"* and a load-bearing claim in the chat
was never actually fetched from the world, run a targeted `scour` / web / X lookup *first* (or
label the claim explicitly as unverified). Never fabricate citations to make the document look
substantiated.

### 2. Resolve destination & mode
- Check whether an existing immortalisation file should be updated or a new
  `<project-root>/immortalise/<YYYY-MM-DD>-<slug>.md` should be created.
- If the user explicitly named a folder (e.g. `docs/immortalisation/` or `handover/...`), honor
  it. Otherwise default straight to `<project-root>/immortalise/<YYYY-MM-DD>-<slug>.md` without
  asking.

### 3. Write the artifact (structured for cold readers)
Always open with a compact **Provenance Header**:

```markdown
# <Clear, Specific Title>

- **Date:** YYYY-MM-DD
- **Status:** Immortalised (<Research Freeze | Pre-Build Plan | Baseline Snapshot | Verbatim Capture | Handover>)
- **Scope / Baseline:** <project / branch / commit SHA if in a git repo>
- **Method & Sources:** <e.g., live scour (arXiv + X + docs), totality diff, codebase walk, benchmark run>
- **Author / Harness:** <user + active agent/model/harness>
```

Then lay down the body using the sharpest structures for the material:
- **Tables** for Claims vs Verdicts vs Evidence, Benchmarks, Source → Finding → Design
  Implication, and Option Tradeoffs.
- **Trees / code blocks** for Totality landscapes, directory/module layouts, and concrete
  schemas or contracts.
- **Blockquotes** for verbatim user decisions, steering phrases, or core thesis lines.
- **Explicit separation** between **Verified / Observed**, **Locked Decisions**, **Deliberately
  Skipped / Dormant**, and **Open / Unverified**.

### 4. Secret & privacy check
Never copy raw credentials, API keys, bearer tokens, private keys, or sensitive client secrets
from chat/logs into a committed `immortalise/` file. Redact or describe the mechanism instead.

### 5. Lossless Substance Audit (Quality Gate)
Re-read the finished file against the conversation before reporting done.

### 6. Report & keep momentum
Report in 3–5 concise lines:
- Exact file path written/updated
- What was frozen (counts of verified sources, falsifications, locked beams/decisions)
- Any claims marked unverified / deferred
- If the user paired immortalisation with a follow-on task (*"before that immortalise, then..."*),
  proceed immediately into that task.

## Worked Instances (Calibration, Not Scope)

These calibrate the density, structure, and voice. They are NOT the menu of allowed topics —
derive the shape fresh for every conversation.

### Instance A — External Research + Falsifications + Shipped Benchmark Freeze
After a multi-hour scour across web docs, X threads, and a live benchmark tool on a personal
site's agentic-web discoverability, the user says *"also immortalise this research at
<project-root>/immortalise"*. The agent writes one self-contained file containing:
1. A **Core Reality Checks & Falsifications** table (10 myths debunked with exact Ahrefs study
   correlations, crawler backend splits, X handles, and dates — including the critical gotcha
   that on-site protocols don't change off-site ranking).
2. The **4-machinery landscape** and **frontier protocols** with exact RFC/schema versions and
   token-reduction benchmark numbers (`99,013 → 562 tokens`), plus a **Deliberately Skipped /
   Dormant** list explaining why specific protocols were rejected.
3. Exact commits, files, and before/after benchmark progression (Level 1 → Level 4, 31/31
   automated checks) plus the prioritized off-site next moves.
Zero fluff, zero Quarto HTML, 100% cold-readable.

### Instance B — Pre-Execution Architectural Plan & Cross-Agent Baton
After crossing a live arXiv + Hacker News scour with a codebase `potential` walk, the user
rejects promoting to a Quarto report (*"dont have to promote, just immortalise it into a md
file here and continue development"*). The agent writes one crisp file freezing:
1. Grounded external reality (exact `arXiv` IDs, authors, dates, quantitative failure rates)
   including an **honest falsification of the project's own earlier assumption**.
2. The crystallized system thesis (*"what this project yearns to become"*).
3. Three concrete implementation beams mapped directly to existing source files, data types,
   and CLI flags — plus a 4th beam explicitly marked **Deferred (conditional on evidence)**.
Then immediately resumes implementation with zero ceremony lost.

## Quality Gate (Falsifiable — Redo Trigger)

An `immortalise` run passes ONLY if ALL hold; otherwise patch the file before finishing:

1. **Cold-reader test:** A stranger or a fresh agent on another harness can understand every
   claim, decision, and next step *without* seeing the chat transcript (zero dangling *"as
   above"* or *"that option we liked"* references).
2. **Lossless substance check:** Every load-bearing number, external citation/handle/paper ID,
   falsified assumption, rejected/deferred alternative, `file:line` anchor, and verbatim user
   decision from the conversation survived into the file. If any key finding or source was
   compressed away into vague prose, **redo and restore it**.
3. **Epistemic separation:** Fetched external evidence, observed local facts, locked decisions,
   and unverified/inferred bets are visibly distinguished — no fabricated citations and no
   laundered assumptions.
4. **Right home & clean hygiene:** Written as plain Markdown under `<project-root>/immortalise/`
   (or the user-named project home), provenance-stamped, free of secrets, and free of sidecar
   build artifacts.

## Sibling Wiring

- **Upstream feeders:** `scour`, `totality`, `potential`, `isomorph`, `decide`, `x-search`,
  `devour`, `bedrock`, `gauntlet` — whenever an ephemeral session produces durable truth,
  `immortalise` freezes it into the repo.
- **`research-report`:** Use `research-report` when you want a visual Quarto HTML deliverable
  (`notes.md` + `report.html`, gitignored); use `immortalise` when you want fast, committed,
  agent-readable Markdown truth inside the repo.
- **`memory-scriber`:** Session memories point *at* `immortalise/` files rather than copying
  their specs or research tables.
- **`testament` / `overseer`:** Both read `immortalise/` artifacts as dated primary-source
  receipts of what was researched, decided, and locked.

## Host-Agnostic Contract

Works identically in Antigravity (`agy` via `/immortalise`), Claude Code (`/workbench:immortalise`),
Codex (`$workbench:immortalise`), Gemini CLI, Cursor, OpenCode, and any `.agents/skills/` host.
Use whatever file, git, and search tools the active host exposes; never depend on host-specific
tool names or external build pipelines.

## What Not To Do

- Do not summarize away exact numbers, arXiv IDs, X handles, URLs, commit SHAs, `file:line`
  paths, or technical mechanic names.
- Do not paraphrase away the user's exact decisions, rejections, or scope boundaries.
- Do not omit what was **falsified** or **deliberately skipped** — negative knowledge is half
  the asset.
- Do not fabricate citations or present training-data recall as fetched evidence.
- Do not dump raw unedited chat logs or conversational filler.
- Do not run Quarto / create `.build/` folders / gitignore `/immortalise`.
- Do not overwrite or silently contradict an earlier immortalisation without noting the update
  or marking supersession.
- Do not leak secrets, tokens, or private credentials into committed Markdown.
