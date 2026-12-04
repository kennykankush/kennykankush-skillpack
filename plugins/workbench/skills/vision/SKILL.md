---
name: vision
description: >-
  Create or maintain a repo's single living VISION.md — capturing verbatim spark,
  experience promise, adopted system twins, "even over" tradeoff sliders, and non-goals
  so devour, bedrock, potential, and implementing agents share one north star. Use on
  "write / backfill / refresh the vision" or handing an explored idea into a new repo.
---

# Vision — Keep What the Building Is For On File

`devour` maps the city, `isomorph` finds its twin, `bedrock` tests whether it stands, `potential` sees what it could become — and every single one opens by asking: *what is this building trying to be?* `bedrock` needs it so "light" never means lobotomized; `potential` needs it because vision is the client; any implementing agent needs it so local 3 AM tradeoffs move *toward* the product's soul instead of away from it.

`vision` maintains **one committed file at repo root** (`VISION.md` — or respects an existing vision home like `PRODUCT.md` or a dedicated README section, never creating a competing second file).

## Constitutional Rule

**The vision comes from the visionary.** Code shows what was built, never what it is *for*. Draft from evidence (`MAP.md`, git history, early exploration notes), hold drafts loosely, and let the user confirm, correct, and decide. Never fabricate intent — undecided items stay honestly in `## Open questions`.

**The user's exact wording is the specification.** Rough phrasing carrying real instinct (*"the harmony is broken"*) beats polished startup prose that erases it. If a paragraph could describe any AI product, cut or rewrite it.

## When to use / decline

Use on "write the vision", "vision this project", "this repo has no vision doc / backfill the vision", "the vision is stale / refresh the vision", or handing an explored concept off into a new repo.

Decline and route cleanly for: feature-level handoff briefs (`max-prompt`), private agent session continuity (`memory-scriber`), or dated research/plan freezes (`immortalise`).

## Three Moments

- **Birth (new repo from exploration):** While context from an early exploration thread is warm, distill the verbatim spark, experience promise, non-goals, tradeoffs, and first serious workflow straight into the new repo's `VISION.md`.
- **Backfill (alive repo, no vision doc):**
  1. Read the building first (`MAP.md`, README, docs, exploration trails).
  2. Present a short inferred draft held loosely (*"from the code, this appears to be trying to be..."*).
  3. Run a short **leverage interview** (mirror before expanding; ask only questions that unlock direction; follow the user's energy; quote revealing phrases verbatim). User answers overwrite inference.
  4. Write `VISION.md` with honest `Open questions`.
- **Refresh (artifact drifted from current intent):**
  1. Diff current `VISION.md` against `MAP.md`, recent git history, and the user's current words.
  2. **Surface every drift explicitly** (*"the doc says X; the repo now does Y — did the vision evolve, or did the building wander?"*). Evolved vision updates `VISION.md` (re-dating `Current direction`; keeping `The spark` append-only). Wandered code is a finding for `bedrock` / `potential`, not silently smoothed over.

## The Artifact — `VISION.md`

One sitting, strict weight budget (collapse stale history, date anything that drifts). Include only sections carrying real signal:

```markdown
# VISION.md — what this project is trying to be

## The spark (verbatim, dated)
Raw trigger in the visionary's exact words. Append-only — never rewritten.

## The experience promise
The concrete feeling the product must deliver when it is working right.

## Product shape & first serious workflow
What the thing actually is (zero pitch language), who it serves first, and the one flow proving it is alive.

## System shape (adopted twin or twins)
Written when the user adopts an `isomorph` twin (or composite twins per wing, naming exact boundaries) with bidirectional noun mappings. `bedrock` audits each wing against its twin's laws; `potential` consults it for wishes.

## Tradeoff precedence ("Even Over" sliders)
Explicit rankings that settle ambiguous autonomous engineering calls without guessing:
- e.g., "Deterministic proof even over fast scans"
- e.g., "Zero-ceremony local speed even over enterprise configurability"

## Non-goals & behavioral rejections
- Non-goals: what this product deliberately will not become (keeps "light" meaningful).
- Behavioral rejections: banned UX/architecture anti-patterns that rot the soul (e.g., silent fallbacks, modal wizards, opaque magic).

## Taste, interface & trust boundaries
Judgment calls in the user's own vocabulary; what runs automatically vs. requires confirmation vs. is forbidden.

## Current direction (dated) & Open questions
Where the building is headed right now (re-dated each refresh) + honest undecided blanks.
```

## Who Reads This File

Write knowing the exact downstream consumers: `devour` (preflight orientation), `bedrock` (separating intentional ambition from sediment + translating twin laws into tests), `potential` (client for vision-fit + wish oracle), `isomorph` (writes adopted twins into `System shape`), and any implementing agent (uses `"Even Over"` sliders and behavioral rejections to make aligned local calls).

## Gotchas

- **Pitch-deck Mad Libs:** Inflating raw human intent into generic startup copy makes the file useless to coding agents. Keep concrete nouns and verbatim phrasing.
- **Deriving vision from code alone:** Code only documents history and accidental compromises — never ship a backfill without the visionary's confirmation.
- **Missing `"Even Over"` precedence:** A vision listing five nice adjectives (*"fast, safe, flexible, simple, powerful"*) gives zero tiebreaking guidance when two goals collide at build time.
- **Silent drift resolution:** Quietly editing `VISION.md` to match drifted code hides scope creep instead of surfacing it to the owner.
- **Duplicate vision homes:** Creating `VISION.md` beside an existing `PRODUCT.md` or vision-bearing README splits truth across two files; maintain the one existing home.

## Quality Gate

A run passes only if:
1. The spark is verbatim and dated (or absence noted honestly), and every intent claim traces to the visionary's voice rather than unconfirmed inference.
2. Real non-goals, behavioral rejections, and `"Even Over"` tradeoff sliders exist (not empty platitudes).
3. Any vision-vs-code drift was surfaced explicitly before updating, dated sections carry dates, and exactly one concise vision artifact exists in the repo.
