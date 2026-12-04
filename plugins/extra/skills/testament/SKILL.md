---
name: testament
description: >-
  Reconstruct the evidence-backed totality of what someone shipped over an era (internship,
  year, project) AND how they worked, outputting a receipt-verified ledger (CONTRIBUTIONS.md)
  and a mentor-voice essay (REVIEW.md) verified by a cold critic. Use on /testament,
  "what did I actually do", or promo/review/portfolio sweeps.
---

# Testament — The Contribution Sweep

Reconstruct everything a person actually did across an era — not the highlight reel, the totality — by harvesting every independent evidence layer available, deriving chapters bottom-up from dated receipts, enforcing strict tiered attribution, and shipping two verified documents a hostile reader could audit end to end. The subject's fear is always *"I think I did a lot, but I can't prove it and I've forgotten half of it."* Testament answers with receipts, never reassurance.

## When to use / decline

Use on `/testament <subject> [window]`, "what did I actually do", "contribution sweep", "totality of my work", end-of-internship/year inventories, promo packets, self-reviews, or portfolio evidence packs.

Decline or downgrade explicitly when:
- **Single-fact lookup** (*"what PRs did I merge last week?"*) — just answer it.
- **Resume writing with no evidence base** — testament derives words *from* receipts, never claims first and justification later.
- **Only one evidence layer exists** — disclose plainly and offer an explicitly labeled single-source thin testament (zero cross-verification) or decline. Never pad thin evidence with prose.
- **Third party who cannot open their evidence layers.**

## Preflight

Establish before harvesting:
1. **Subject + window:** Whose work and exact date range (filters every source).
2. **Identity map:** All personal handles, shared/automation accounts, bot identities operated by the subject, and teammates who must **never** be absorbed. Load-bearing for attribution tiers.
3. **Audience:** Private totality vs. job-hunt vs. promo review (decides whether Layer 4 copy-paste claim lines are included and how tightly Tier-2 claims are hedged).
4. **Output home:** Default `testament/<subject-slug>/` in working directory unless user names a destination.

## Phase 1 — HARVEST (Scavenge Every Independent Layer)

### Census by artifact type, never by name match
Filtering files with a project-name keyword (`grep "acme|widget"`) silently drops every body of work filed under another label — especially non-code work (media, video, design, marketing, research, tooling). Walk directories and vaults by **artifact type** first, inspect what exists, and only then filter to subject + window. If an entire category comes back empty, treat that as a red flag to re-census, not proof of absence.

Probe every available layer (**two independent layers minimum**, strictly read-only toward all sources):
- **Version control:** PRs, issues, commits, discussion comments, inline review threads, per-item file/stat enrichment, merge lineage (`gh` exports, git logs across all repos).
- **Contemporaneous observation (the Character Lane — run as its own dedicated tracer):** AI-pair session memories, work journals, retros, 1:1 notes, chat logs written *while* the work happened.
- **Day-trails / calendars:** Dated vaults, agendas, event ledgers.
- **Repo knowledge & verification artifacts:** `MAP.md`, `AUDIT.md`, `immortalise/`, `docs/reports/`, test/gauntlet records.
- **Media, design & comms:** Video projects, storyboards, brand kits, shipped sites, handoffs, announcements.
- **Spillover:** Reusable tools, skills, or libraries birthed during the era that outlived the job.

**Known local hints (probe, never assume):**
- `memory-scriber` diaries: `~/.gemini/config/memories/projects/<slug>/memory/`, `~/.claude/projects/<slug>/memory/`, `~/.codex/memories/projects/<slug>/memory/`, `~/.agents/memories/projects/<slug>/memory/` (read `MEMORY.md` first, then read diary files *whole* — character observations scatter through reflective prose).
- Raw transcripts if needed: Antigravity (`~/.gemini/{antigravity-cli,antigravity,antigravity-ide}/brain/*/.system_generated/logs/transcript.jsonl`), Codex (`~/.codex/sessions/`), Claude (`~/.claude/projects/`).
- Trail vault: `TRAIL_SCRIBER_OUTPUT_ROOT` or `~/.config/trail-scriber/config.toml`.
- Repo artifacts: `MAP.md`, `immortalise/`, `docs/immortalisation/`, `docs/reports/`.

### Parallel tracers & granularity audit
Fan out **one harvest tracer per source in parallel** (subagents / `run_workflow` where supported; sequential fallback otherwise). If a tracer hits limits or dies mid-harvest, resume from its saved outputs rather than restarting. Each tracer filters strictly to subject + window, attaches dates + source refs to every finding, obeys the identity map, and writes a field report into `contributions-evidence/`.

**Granularity audit:** Export **raw machine-readable receipts** (`receipts/` JSON/CSV) — bodies, comments, review threads, and file stats, not just PR titles — so every count stays recomputable forever. If an API truncates or 502s, chunk by date window with retries and tolerant merge; silent partial coverage is the failure.

### The Character Lane (mandatory whenever contemporaneous sources exist)
Brief a dedicated tracer to read whole contemporaneous diaries/logs and extract with refs:
- **Recurring traits** (prioritize `3+` observations across different months; single moments are noise).
- **Taste as specification** (consistent rejections, quality vocabulary, quoted verbatim).
- **Working method from the inside** (briefing, correcting, verifying, handling wrong outputs).
- **Verbatim quotes** (~20–25 max, **requiring frustrated/unflattering moments alongside delighted ones** — all-flattery quotes signal a failed sweep).
- **Evolution** (start-of-era vs. end-of-era delta) + **Honest notes** (thrash, blindspots, mistakes).

*(Privacy fence: contemporaneous diaries were written for the subject; output stays local only.)*

## Phase 2 — ANALYSIS (Make It Mathematically & Historically True)

1. **Master timeline & bottom-up chapters:** Merge all dated events first. Cut chapters strictly where the *data* shows density and theme shifts — treat any remembered narrative arc as a hypothesis to falsify, presenting parallel tracks as parallel and naming low-density gaps honestly.
2. **Tiered attribution everywhere:**
   - **TIER-1 (certain):** Subject's personal handle/hands.
   - **TIER-2 (likely):** Shared accounts attributed via explicit surface/branch heuristics (state the heuristic, never present as certain).
   - **SYSTEM OUTPUT:** Produced by automation the subject built (*"a system I built shipped X"*, never *"I shipped X"*).
   - Teammates' work is excluded or marked context; unattributable release aggregates are counted separately.
3. **Deterministic Tally Script (zero LLM arithmetic):** Compute **every** Layer 0 and Layer 3 headline count, line delta, cadence, and cross-check (e.g., promote PRs vs. main merges) via a small local script (`receipts/compute_tallies.py` or `jq`) over raw `receipts/` files — never mental LLM addition over hundreds of records.
4. **Small-things catalog & discretionary pass:** Sweep deliberately for easily forgotten high-impact wins (one-line fixes, root-cause diagnoses, internal tools, docs, workflow inventions). Separately isolate **discretionary effort** (work nobody assigned, easy paths refused, craft above bar), name the **pattern** in it, and pair it with an honest **"this was actually assigned"** counter-list.
5. **Character synthesis:** Distill the Character Lane into 4–6 named traits, each tied directly to shipped evidence — cut any trait that cannot connect to the record.

## Phase 3 — PRESENTATION (Two Artifacts, Three Non-Bleeding Registers)

Ship both documents unless asked otherwise — name files for what they are, never for this skill:

```text
CONTRIBUTIONS.md         the LEDGER   — counted, sourced, verifiable case
REVIEW.md                the ESSAY    — who did it, how they think, what it meant
contributions-evidence/  the SWEEPS   — one raw field report per source (+ character/discretionary)
receipts/                raw exports + deterministic tally script (recomputable forever)
README.md                downstream-use rules (tier discipline for anyone quoting this)
```

### Keep the three voices strictly separate
- **Evidentiary register (`CONTRIBUTIONS.md`):** Lawyer / auditor laying out a case. Deliberately unemotional: no unsourced adjectives survive (*"impressive"* dies; *"+42,810 lines across 312 files, per `receipts/prs.json`"* survives). Disclose gaps, heuristics, and assigned counter-lists on the face of the document. **This ledger is a permanent deliverable in its own right, not scaffolding for the essay.**
- **Plain-English mentor register (`REVIEW.md`):** Prose, not tables — a thoughtful mentor reading the finished ledger and contemporaneous testimony to explain the person behind the work. Hard voice invariants (inlined so low-effort passes never miss them): **second person for the subject (third for a file), zero scores or grades, never praise without a concrete instance attached, include testimony-labeled contemporaneous observation + honest criticism with concrete fixes, and place at least one blindspot finding the subject cannot see about themselves last.** Read [references/essay-and-instances.md](references/essay-and-instances.md) before drafting for the full section palette and two calibration instances.
- **Harvest register (`contributions-evidence/`):** Raw field reports — dated tables, verbatim texture, ugly numbers, explicit `"could not find"` gaps, and visible correction notes. No editorializing.

**Write & critique order is law:** **Ledger (`CONTRIBUTIONS.md`) → Cold Critic pass (ledger vs. harvests/receipts) → Essay (`REVIEW.md`) → Cold Critic pass (essay vs. ledger + fan-letter check).** Writing the essay first turns the sweep into flattery fishing for supportive numbers, and skipping critique after the essay lets fan-letter drift slip past. Never bleed feeling into the ledger or cite any figure in the essay absent from the ledger.

### `CONTRIBUTIONS.md` — Five Layers
- **Layer 0 — The Verdict:** One page of script-computed headline numbers with receipt pointers + plain evidence-backed judgment.
- **Layer 1 — The Chapters:** Data-derived chronology (dates, role, shipped work, evidence density, receipts — each a case-study seed).
- **Layer 2 — The Total Ledger:** Every contribution as a row grouped by domain, including the small-things catalog.
- **Layer 3 — The Tally:** Quantified source-of-record (counts, cadence, tier breakdown) pointing to raw receipt lists.
- **Layer 4 — Skills, Roles, Words:** Credibly supported roles + receipt-backed, tier-safe claim lines (drop when not job-hunting).

## Gotchas

- **Flattery & fan-letter drift:** A tool built to surface someone's work is structurally tempted to inflate it — and inflated claims detonate in interviews. Require tier hedging, assigned counter-lists, explicit leveling gaps, and concrete criticism with fixes in `REVIEW.md` (an essay with no honest criticism automatically fails).
- **Author grading their own draft:** Re-reading your own book misses both overclaims and omissions. Always run a **cold-context critic subagent** (passing *only* `CONTRIBUTIONS.md`, `REVIEW.md`, `contributions-evidence/`, and `receipts/` with zero drafting history; isolated fresh pass if single-agent) attacking in **both directions** (missed wins AND overclaims/tier-slips/absorbed teammates).
- **Invisible non-code tracks:** VCS-only sweeps look exhaustive while silently erasing video, design, research, ops, and QA labor. Always state which sources cannot see which kinds of work.
- **LLM mental math:** Counting PRs or lines in prose hallucination-drifts fast; every headline number must come out of the deterministic tally script over `receipts/`.
- **Name-match blindness:** Keyword-grepping repos/vaults misses every project filed under an alternate slug — always census by artifact type first.

## Quality Gate

A testament is done **only** when all hold (else patch and re-verify):
1. `>= 2` independent evidence layers harvested read-only by artifact type, with raw receipts and deterministic tally script saved under `receipts/`.
2. **Cold both-directions critic pass** ran over drafts vs. harvests/receipts, with every omission and overclaim patched or waived with an explicit reason.
3. Attribution tiers, coverage gaps, and invisible tracks are disclosed plainly on the face of `CONTRIBUTIONS.md`.
4. If contemporaneous sources existed, the Character Lane ran, and `REVIEW.md` includes testimony-labeled observations plus specific honest criticism with fixes.
5. Registers held cleanly: spot-check 3 figures from `REVIEW.md` against `CONTRIBUTIONS.md` and 3 claims from `CONTRIBUTIONS.md` against `receipts/` — any mismatch or unsourced feeling in the ledger triggers a redo.
