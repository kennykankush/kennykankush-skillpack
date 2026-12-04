---
name: research-report
description: >-
  Run a multi-source deep dive and converge into either a self-contained Quarto HTML
  report (official mode: notes.md + report.html in research/<umbrella>/<title>/) or an
  inline structured brief (scan mode). Use for /research-report, /workbench:research,
  /workbench:scan, "research X", "deep dive on X", or "scan X".
compatibility: Official mode requires bash, curl, and Quarto (auto-bootstrapped on macOS/Linux); scan mode has no local binary dependencies
---

# Research Report — Multi-Source Deep Dive (Official & Scan Modes)

Two-mode deep research engine that fans out across live primary and practitioner sources, stress-tests findings with counter-evidence, and converges cleanly without file sprawl.

> **External access notice:** This skill queries live external sources (web search, page fetches, docs, papers, GitHub, Reddit/X/MCP connectors when installed). Never put private credentials, unpublished client names, or confidential repo code into external search queries.

## When to use / decline

Use on `/research-report [official|scan] <topic>`, `$workbench:research-report`, `/workbench:research`, `/workbench:scan`, or natural requests like "research X", "deep dive on Y", "scan Z", "what's the state of V".

Decline and route cleanly when:
- **Quick in-conversation reality check** (no report ceremony) → `scour`.
- **Committed, agent-readable Markdown freeze inside the repo** → `immortalise`.
- **Single-fact lookup or one-paragraph answer** → answer directly with web/docs tools.

## Two Modes & Convergence Rule

- **Official mode (`research`):** Produces **exactly two top-level deliverables** under `<project-root>/research/<umbrella>/<slug>/` (with `/research` ensured in `.gitignore`):
  - `notes.md` — single consolidated raw evidence dump (links, quotes, data, caveats)
  - `report.html` — self-contained rendered Quarto HTML report
  - `.build/` — hidden build artifacts (`report.qmd`, `_quarto.yml`, `styles.scss`, cache)
- **Scan mode (`scan`):** Writes **zero files**. Replies inline with: `## Key findings` (punchlines with evidence tier), `## Counter-evidence & tradeoffs`, `## Sources` (links + why relevant), `## Gaps / unchecked`, and a **dual promotion offer**: *"Freeze as committed repo Markdown (`immortalise`) or render as a polished browser report (`official`)?"*

**Project root:** Resolve via `git rev-parse --show-toplevel 2>/dev/null` (fallback: current directory, or `~/research-reports/<umbrella>/<slug>/` if invoked from `$HOME`).

**Umbrella domains:** `marketing` · `uiux` · `engineering` · `product` · `design` · `ml` · `ops` · `legal` · `competitive` · `research-meta` (fallback). Pick the closest match; ask only if genuinely ambiguous.

**Re-runs:** If `research/<umbrella>/<slug>/` already exists, ask whether to **update** (append a new dated section to `notes.md`, update `report.qmd`, re-render) or **replace** (move old folder to `.archive-<timestamp>/` first).

## Workflow

### 1. Plan & partition lanes (state in 2–3 lines, then start)

Parse topic, umbrella, and lowercase kebab-case slug (~3–6 words). Partition research into **2–4 non-overlapping source lanes** so coverage is wide without duplicate queries:
- **Lane A — Primary ground truth:** official specs, docs, release notes, papers (arXiv), repos, benchmarks.
- **Lane B — Practitioner reality:** production post-mortems, engineering blogs, GitHub issues, Reddit/X/HN field reports.
- **Lane C — Disconfirming & failure cases (mandatory):** actively search for *rebuttals, failed migrations, regressions, hidden costs, and limitations* so the report never becomes confirmation-bias advocacy.

### 2. Fan out in parallel (where supported)

When the host supports subagents or parallel workflows, dispatch the source lanes concurrently — each returning raw receipts (dates, exact numbers, direct quotes, URLs, and rate-limit/paywall caveats) into one consolidated pass. On single-agent hosts, run lanes sequentially.

Tag findings by **Source Credibility Tier**:
- **Tier 1 (Primary / Measured):** specs, source code, release notes, reproduced benchmarks, primary datasets.
- **Tier 2 (Practitioner Field):** maintainer threads, production migration post-mortems, named engineering write-ups.
- **Tier 3 (Secondary / Social):** Reddit/X anecdotes, SEO blogs, vendor marketing — useful as directional signal, never allowed to overrule Tier 1.

If a Reddit MCP is used, pace sequential calls (~7s apart, <= 10 req/min) with targeted questions.

### 3. Bootstrap, scaffold & consolidate (official mode only)

Run the bundled scripts relative to this skill directory (each exits `0` on success, prints output paths to stdout, and prints diagnostics to stderr):
1. `bash scripts/bootstrap.sh` — verifies Quarto in `PATH` or `~/.local/share/quarto/bin/quarto` (auto-installs pinned macOS/Linux release if missing).
2. `bash scripts/new.sh <umbrella> <slug> [project-root]` — creates `research/<umbrella>/<slug>/.build/`, copies templates (`_quarto.yml`, `styles.scss`, `report.qmd`), stubs `notes.md`, appends `/research` to `.gitignore` if absent, and prints the created folder path to stdout.
3. Populate `notes.md` with one generous raw-data section per source lane (dates, links, quotes, exact figures, and unchecked gaps).

### 4. Synthesize `.build/report.qmd` (official mode only)

Populate the template sections relevant to the topic: metadata strip, 3–5 sentence executive summary + `.callout-tip` bottom line, 3–4 `.stat-grid` headline cards, brief methodology, themed findings (tables, `.bar-chart`, Mermaid `flowchart`/`graph`/`gantt`, `.callout-warning` for risks/counter-evidence, `<span class="badge badge-...">`), concrete recommendations, and `.methodology` query log.

**Prose calibration:** Zero emojis. Write direct, **evidence-calibrated prose** — assertive where Tier 1 receipts are solid, explicitly bounded where data is thin, noisy, or contested. Never dress weak anecdotes up in fake executive certainty.

### 5. Render & verify portability (official mode only)

Run `bash scripts/render.sh <umbrella> <slug> [project-root]`, which renders `.build/report.qmd`, moves output to `research/<umbrella>/<slug>/report.html`, prints that path to stdout, and opens it on desktop OSes. Surface exact Quarto error lines if render fails.

> **Portability invariant:** Keep `embed-resources: true` in `templates/_quarto.yml` and `templates/report.qmd` so CSS/JS/images inline into one shareable `report.html` (no broken sibling `report_files/`). Note: `render.sh` prints a `Portability warning` to stderr (while exiting `0`) whenever `report.html` contains any `href="https://..."` link — the default templates include one external `inter.css` font stylesheet link (`rsms.me/inter/inter.css`), so ignore that known font link and verify only that no local `report_files/` directory or unbundled scripts/charts leaked out.

## Totality Mode (Omni Pointer)

When the ask is totality-shaped (*"the totality of X"*, *"map the full surface area"*, *"what am I blindspotted on"*, *"exhaustively"*), load sibling `totality` and let its doctrine own the spine: anchored external taxonomy diffs, rotated generators, Orange-Rule recursion, mandatory Niche Shelf, visible tree with statuses + residual bucket, and selective-action guidance. Official mode renders the tree as `report.html`; scan mode returns it inline.

## Gotchas

- **Confirmation-bias decks:** A report with 12 praising links and zero searched failure cases is marketing, not research. Lane C (disconfirming search) is mandatory before synthesis.
- **Tier flattening:** Quoting a vendor blog or single Reddit comment alongside a benchmark paper without separating credibility tiers misleads the decision-maker.
- **Confident tone laundering:** "Declarative tone" easily turns unverified hype into authoritative-sounding sentences — tie claim strength strictly to evidence tier.
- **Broken single-file HTML:** Dropping `embed-resources: true` silently creates `report_files/` and breaks shared HTML on recipient machines.
- **File sprawl:** Never leave stray scratch files outside `research/<umbrella>/<slug>/` or commit `/research` into git (use `immortalise` for committed Markdown).

## Quality Gate

A run passes only if:
1. Findings trace to live-fetched sources with explicit credibility tiers and at least one searched counter-evidence / failure-mode check (unchecked gaps named plainly).
2. Scan mode wrote zero files and offered both `immortalise` and `official` promotion; official mode converged strictly to `notes.md` + self-contained `report.html` (+ hidden `.build/`), verified rendered without errors.
3. Claims are calibrated to evidence strength — zero fabricated citations, zero emojis, zero leaked confidential inputs.

If counter-evidence was skipped or render failed, patch and re-verify before delivering.
