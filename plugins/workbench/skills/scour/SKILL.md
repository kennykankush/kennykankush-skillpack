---
name: scour
description: >-
  Leave the closed conversation room and reality-check claims or patterns against live,
  primary external sources (verify: confirmed / wrong / oversimplified / outdated /
  no-consensus; discover: dominant pattern + gotchas). Fast, conversational, read-only.
  Use on "scour this", "are we on the right page?", or "check reality".
---

# Scour — Open the Window, Check Reality, Come Back

A long conversation builds a closed room. The agent produces a crisp, internally consistent story from training memory — and it *sounds* right, which is precisely the danger. Scour is the hotline button: leave the room, confront the real current world via live primary sources, and return fast with the truth.

It is the evidence twin of `isomorph` (reasoning from structure vs. checking live reality) and the live-fetch engine underneath `novelty` and `totality`.

> **External access notice:** Scour executes live external searches and fetches public web pages, docs, repos, changelogs, papers, and X/forum threads via whatever web tools the active host exposes. Never include private credentials, client names, or confidential source code in search queries.

## Constitutional Rule

**No verdict without a source fetched in *this* run.** Scour exists because confident-from-memory prose is the disease. Every claim verdict must trace to a real source pulled right now. If the host lacks web reach or sources are unreachable, say *"I could not ground this"* and mark claims **unverified** — never dress up training recall as live research.

## When to use / decline

Use on "scour this", "are we on the right page?", "is this actually how people do it?", "make sure we're not confidently wrong", "go check the internet", or right after any confident technical narrative needs live grounding.

Route elsewhere when:
- **Standalone visual browser report (`notes.md` + Quarto HTML)** → `research-report`.
- **Committing verified findings permanently to the repo** → `immortalise` (downstream handoff).
- **Benchmarking leaders AND engineering moves beyond the gold standard** → `novelty`.
- **Testing whether *our code* holds up** → `bedrock`.

## Two Faces

### Verify (headline)
We just concluded something confidently and want it reality-checked:
1. **Extract load-bearing claims:** Pull only the specific checkable assertions the decision actually rests on — never trivia.
2. **Confirm the anchor in one line:** State *"Checking against the live web: (1)… (2)… (3)…"* so the user can steer before reach is spent.
3. **Adversarial Query Pairing (falsify, don't confirm):** For every load-bearing claim, pair a primary docs/spec lookup with at least one **explicit disconfirming query** (`"<X> deprecated OR broken OR limitations OR benchmark critique <current-year>"`). Rubber-stamping is failure; manufacturing fake contradictions is also failure — report honestly if the claim actually holds.
4. **Return one verdict per claim:** **`CONFIRMED`**, **`WRONG`**, **`OVERSIMPLIFIED`**, **`OUTDATED`**, **`NO-CONSENSUS`**, or **`UNVERIFIED`** — each tied to its fetched source and date.

### Discover
We are starting fresh or stuck:
1. Confirm the anchor in one line from the live problem.
2. Fetch the dominant real-world pattern, real competing camps (if any), and the gotcha practitioners keep hitting.
3. Return it **anchored directly to our situation** (*"for our setup, X fits because Y"*) — never a detached generic listicle.

## Source-Authority & Primary-Fetch Rules

1. **Primary fetch beats AI search snippets:** Search tools return synthesized snippets that routinely flatten caveats or hide deprecations. For any load-bearing claim, **open the primary page** (official spec, source code, changelog, release notes, paper, or maintainer issue) rather than trusting a snippet alone — if only a snippet was reachable, label it `[snippet-only]`.
2. **3-Tier Source-Authority Ladder:**
   - **Tier 1:** Official specs, source code, release notes/changelogs, reproduced benchmarks / peer-reviewed papers.
   - **Tier 2:** Maintainer threads, engineering post-mortems, credible practitioner write-ups.
   - **Tier 3:** SEO blogs, vendor marketing, secondary aggregators — directional only; **Tier 3 never overrules Tier 1**.
3. **Currency is half the ROI:** Always check whether a "standard" fact moved after training cutoff (deprecated API, superseded benchmark, revised default) and date the finding (*"true in 2023; superseded in 2025"*).

## Stays In-Flow (Ephemeral With Clean Handoffs)

Scour writes **zero files** and edits **zero code**; its deliverable is momentum. Offer handoffs only when earned:
- Worth keeping permanently in the repo as zero-ceremony committed Markdown → `immortalise`.
- Ready to diagnose where leaders are trapped and play beyond them → `novelty`.
- Worth a full visual Quarto report → `research-report`.
- Exposes outdated/broken code in our repo → point at it for `bedrock`.

## Output Format (Lead With Verdict)

```text
Scoured: <one-line scope>

Verify:
- <claim> → CONFIRMED | WRONG | OUTDATED | OVERSIMPLIFIED | NO-CONSENSUS | UNVERIFIED
  Evidence: <exact nuance/date> · <Tier 1/2/3 primary source>

Bottom line: <are we on the right page? exact thing to change or keep>
Unchecked: <what couldn't be reached or stayed snippet-only>
```

*(For Discover, swap the claim list for: Dominant pattern · Real camps · Practitioner gotcha · Anchored recommendation.)*

## Totality Mode (Omni Pointer)

If the user asks for *"totality"*, *"full surface area"*, *"exhaustively"*, *"MECE"*, or *"everything I'm missing"*, load sibling `totality` and run scour as its live-fetch engine underneath (`ANCHOR` against official taxonomies → `ROTATE` generators → `ORANGE RULE` recursion → `NICHE` shelf → `SHOW` tree + residual + audit). Every fetched anchor obeys scour's constitutional rule.

## Gotchas

- **Confirmation-biased queries:** Searching `"why X is best practice"` returns SEO fluff confirming your bias. Always run an adversarial disconfirming query (`limitations`, `deprecated`, `critique`, `failed`).
- **Snippet mirage:** Treating a search-engine summary as verified proof misses version-specific caveats buried in the primary doc or changelog.
- **Memory laundering:** Filling a gap from training weights when a page 403s or times out destroys the one rule scour exists to protect — mark it `UNVERIFIED`.
- **Report creep:** Drowning an in-flow conversation in 100 lines when the user wanted a 15-line reality check belongs in `research-report`, not `scour`.

## Quality Gate

A scour passes only if:
1. Every verdict traces to a real source fetched in this run (primary fetch for load-bearing claims, or explicitly tagged `snippet-only` / `UNVERIFIED`).
2. Adversarial disconfirming queries and currency checks ran where material, respecting the 3-tier source ladder.
3. The reply stays tight, in-flow, anchored to our decision, and wrote zero files.
