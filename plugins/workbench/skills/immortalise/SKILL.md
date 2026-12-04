---
name: immortalise
description: >-
  Freeze high-value session breakthroughs — scours, X/arXiv research, falsifications,
  totality maps, locked plans, measured baselines, verbatim decisions, and cross-agent
  batons — into one dense, substantiated Markdown file under <project-root>/immortalise/.
  Use on "immortalise/immortalize this", "lock this in black and white", or before building/going AFK.
---

# Immortalise — Freeze Ephemeral Truth Into Durable Repo Black-and-White

Conversations are mortal. Context compacts, tabs close, work jumps across Antigravity, Claude Code, and Codex, and two weeks later nobody remembers *which* benchmark settled an argument, *what* was falsified so we never re-test a dead end, or the exact phrasing that locked the architecture.

`immortalise` is the commit-point between **thinking** (`scour`, `totality`, `novelty`, `potential`, `isomorph`, `decide`, X sweeps, live debugging) and **time** (building, handing off to a cold model, going AFK, or revisiting months later). It writes **one dense, self-contained, repo-native Markdown file** under `<project-root>/immortalise/` — zero Quarto build ceremony, zero `.gitignore` scratch sprawl, zero executive fluff.

> **The Iron Law:** *Compress the chatter to zero; compress the substance to 100%.* Verbatim where wording, terminology, numbers, or decisions carry the spec; substantiated with exact receipts everywhere a claim stands on evidence.

## When to use / decline

Use on "immortalise this / immortalize this", "before that, immortalise" (pre-build / pre-`/goal` checkpoint), "immortalise this scour / research / totality / drawing board / baseline", "lock this in black and white", "update and immortalise this as well", or "immortalise verbatim".

Route elsewhere when:
- **Polished shareable browser HTML report with charts (gitignored)** → `research-report` (official mode).
- **Private colleague-style session residue outside the repo** → `memory-scriber` (which points *at* `immortalise/` files rather than copying them).
- **Single living repo state ledger** → `vision` (`VISION.md`), `devour` (`MAP.md`), or `bedrock` (`AUDIT.md`). `immortalise` complements those by holding dated research freezes, falsifications, and pre-build specs that should not be collapsed away.
- **Premature brainstorm with zero verified receipts or locked decisions** — keep thinking or name what is still unsettled first.

## Destination, Supersession & Hygiene

Default path (unless user names another repo folder like `docs/immortalisation/` or `handover/<epic>/`):

```text
<project-root>/immortalise/<YYYY-MM-DD>-<kebab-slug>.md
```

- Resolve `<project-root>` via `git rev-parse --show-toplevel` (fallback: cwd). Create `immortalise/` if needed and **keep it committed** (never add `/immortalise` to `.gitignore`).
- **Pre-write collision scan:** Always inspect existing files in `<project-root>/immortalise/` *before* writing. If a prior note covers the same topic/subsystem, either update it in place with a dated revision note OR write a new dated file and add a one-line `Supersedes` / `Superseded by` cross-link so two contradicting files never sit unmarked.
- Once `immortalise/` exceeds ~5 files, optionally maintain a 1-line-per-file `immortalise/README.md` index.

## Five Adaptive Shapes (Pick Only Sections Carrying Real Signal)

| Shape | Typical trigger | Load-bearing sections |
|---|---|---|
| **A. Research & Reality Freeze** | Post-`scour`, X/arXiv sweep, `totality`, `novelty` | Reality Checks & Falsifications table, Substantiated External Landscape (sources/dates/numbers), Totality tree (if mapped), Deliberately Skipped / Dormant shelf, Concrete Project Implications |
| **B. Pre-Build Spec / Drawing Board** | Post-`potential`, `isomorph`, `decide`, pre-`/goal` | Executive Thesis & System Shape, Substantiation (`file:line` + external receipts), Concrete Beams/Contracts, Verbatim Locked Decisions & Non-Goals, Deferred / Conditional items |
| **C. Measured Baseline Freeze** | Post-`devour`, `gauntlet`, `bedrock`, benchmark run | Revision + exact metrics table, What Held vs. What Broke, Frozen Scope vs. Next-Wave Candidates, Raw Evidence Pointers |
| **D. Verbatim Capture** | Pasted principles, raw thinking, judgment preamble | Sacred Verbatim Block (untouched), Structural Taxonomy, Downstream Reuse Rules |
| **E. Cross-Agent Baton** | Handing off to another model/harness | Branch/Commit/Test State, Locked Decisions vs. Open Questions, Exact File Entrypoints, Authority & Non-Goals, Signed Author/Harness |

## Workflow

1. **Sweep the thread for every load-bearing piece:** Extract every fetched external source (arXiv IDs, X handles/URLs, dates, numbers), every **falsification / myth debunked / deliberately skipped path** (negative knowledge is half the ROI), every local `file:line`/SHA/measurement, every verbatim user ruling/rejection, every exact technical mechanism/jargon term (never dumb down precision!), and every open gap. If a load-bearing claim requested as *"substantiated"* was never fetched live, run a targeted `scour` first or label it plainly `unverified`.
2. **Pre-write collision check & provenance header:** Check existing `immortalise/` files, resolve destination, and open every note with:
   ```markdown
   # <Clear, Specific Title>

   - **Date:** YYYY-MM-DD
   - **Status:** Immortalised (<Research Freeze | Pre-Build Plan | Baseline Snapshot | Verbatim Capture | Handover>)
   - **Scope / Baseline:** <project / branch / commit SHA>
   - **Method & Sources:** <live scour, X API, codebase walk, benchmark run, etc.>
   - **Author / Harness:** <user + active agent/model/harness>
   ```
3. **Write for cold readers with epistemic & decay clarity:** Zero reliance on chat history (never write *"as we discussed above"*). Use tables for Claims/Verdicts/Evidence, trees/code blocks for schemas & totality maps, and blockquotes for verbatim user rulings. Visibly separate **Fetched External Evidence**, **Observed Local Facts**, **Locked Decisions**, **Deliberately Skipped / Falsified**, and **Unverified Bets**. Tag fast-moving external claims (pricing, model limits, draft specs) with `[volatile: verify after YYYY-MM]` so a cold agent months later knows what needs a quick `scour`.
4. **Secret scrub & lossless audit:** Redact any credentials, API keys, tokens, or private client secrets before writing. Re-read the finished file against the thread to ensure zero numbers, citations, falsifications, or verbatim rulings got smoothed away.
5. **Report tightly & keep momentum:** Return 3–5 concise lines (exact path written, counts of sources/falsifications/locked decisions, anything unverified) and immediately proceed if the user paired `immortalise` with a next action (*"immortalise this, then build"*).

## Worked Instances (Calibration, Not Scope)

- **Instance A — Research + Falsifications + Shipped Benchmark Freeze:** Post-scour across web docs, X threads, and a live benchmark on agentic-web discoverability → one committed file holding a 10-myth Falsifications table (exact Ahrefs correlations, crawler splits, X handles/dates), frontier protocol specs with exact token deltas (`99,013 → 562`), a Deliberately Skipped shelf, commit/file progression (Level 1 → Level 4, 31/31 checks), and prioritized next moves.
- **Instance B — Pre-Execution Architectural Plan & Baton:** Crossing a live arXiv/HN scour with a codebase `potential` walk → user skips Quarto HTML (*"just immortalise into md here and continue"*) → one crisp file freezing exact arXiv IDs/failure rates (including an honest falsification of the repo's earlier assumption), system thesis, 3 file-mapped implementation beams, and 1 deferred conditional beam — then resumes coding immediately.

## Gotchas

- **Summarizing away receipts:** Turning `arXiv:2602.12670: Comprehensive +0.7 pp vs Standard +21.5 pp` into *"concise docs perform better"* destroys why `immortalise` exists. Keep exact figures, IDs, handles, and technical terms intact.
- **Dropping negative knowledge:** Recording only what won lets next month's agent waste a sprint re-proposing an idea you already falsified today.
- **Paraphrasing user scope fences:** Softening exact user rulings blurs boundaries; blockquote load-bearing decisions verbatim.
- **Unmarked contradictions:** Writing a second dated note on the same topic without scanning `immortalise/` leaves cold agents guessing which spec wins.
- **Leaking secrets or raw chat chatter:** Strip conversational filler and redact every token/key before committing.

## Quality Gate

An `immortalise` run passes only if:
1. **Cold-reader test:** A stranger or fresh agent on another harness can act on every claim, decision, and next step with zero access to the chat transcript.
2. **Lossless substance:** Every load-bearing citation, number, falsification, skipped alternative, `file:line`, and verbatim ruling survived intact — if any was compressed into vague prose, restore it before finishing.
3. **Epistemic & freshness clarity:** Verified facts, locked decisions, volatile external facts, and unverified bets are visibly distinguished with zero fabricated citations.
4. **Clean hygiene:** Plain committed Markdown in `<project-root>/immortalise/` (collision-checked, provenance-stamped, secret-free, zero sidecar build files).
