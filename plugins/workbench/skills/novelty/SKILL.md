---
name: novelty
description: >-
  Master the real-world gold standard, diagnose where even the category leaders are trapped,
  and find the non-obvious engine move beyond them ("make gold more golden"). Covers product
  and UX flows, software architecture and CI/CD, market-rate benchmarks and metrics, and
  competitive design. Use when the user asks for "the golden standard", "gold standard",
  "how do the best products do this and how do we beat them", "steal what works and add a
  sprinkle of even better", "escape the prison of modern design", "break past the ceiling",
  "what's the market bar vs parity vs leapfrog", or invokes /novelty. Live-sourced via scour;
  conversational by default (hand off to immortalise to freeze).
---

# Novelty — Master the Book, Then Break the Book

In chess, a **Theoretical Novelty (`N`)** is the exact prepared move where a player follows
Grandmaster theory down to the sharpest known line — and then plays a deeper, engine-found
move nobody has ever played before, refuting what the whole world assumed was the ceiling.

Notice what separates a **Novelty (`!N`)** from a **Blunder (`??`)**:
- You **cannot** play a Novelty without first mastering the Grandmasters' Opening Book. Skipping
  the gold standard doesn't make you original — it makes you an amateur blundering on move 4.
- You **cannot** stop at the Opening Book either. Today's "golden standard" is yesterday's
  genius frozen into today's orthodoxy — carrying the incumbents' legacy user tax, pre-AI
  assumptions, org-chart compromises, and normalized pain. Copying it traps you inside the
  **prison of modern golden design**.

`novelty` installs both muscles at once: **study how the Magnuses, frontier labs, and top
shipped products actually play** — and then **turn on the chess engine** to find the lines
that obey the deep physics *better* than the leaders do, while shattering the expired habits
holding them back.

## The Feel — This IS the Spec

- **Never answer from memory.** The Opening Book must come from real, live-fetched leaders
  shipping *right now* (same constitutional rule as `scour`: no fetched source, no claim of
  "industry standard").
- **Respect the physics, disrespect the fossils.** Separate **Load-Bearing Invariants**
  *(break these and you blunder — speed, trust, reading order, proof, zero data loss)* from
  **Surface Conventions** *(modals, tabs, batch runs, chat walls, legacy workflows that only
  exist because nobody revisited them)*.
- **Kill gimmicks cold.** An LLM's default completion is either the statistical average of
  existing products (the prison) OR flashy novelty porn (3D widgets, gratuitous AI chat
  bubbles, weird gestures nobody asked for). Every proposed Novelty faces adversarial
  refutation — a candidate survives **only** if it passes the **Hindsight Test**:
  > *"Once someone uses this for 5 minutes, going back to the old gold standard feels clunky —
  > and you wonder why nobody did it this way before."*
- **Plain terms, concrete mechanics.** Explain *what the user feels or sees* AND the exact
  engineering/product mechanic underneath. Never deliver a detached MBA competitor deck —
  always land directly inside *our* product, screen, codebase, or metric.
- **Ephemeral in-flow, with a clean freeze door.** Stays conversational by default (no files
  written). When a run produces a keepers-grade Book + Novelty blueprint, offer `immortalise`
  to freeze it into `<project-root>/immortalise/`.

## When to Proc / When NOT to Proc

Proc across **all four surfaces** whenever the user asks for the real-world bar AND how to
push past it:
1. **Product & UX flows** — onboarding, smart defaults, information architecture, transitions,
   zero-friction workflows.
2. **Architecture & engineering discipline** — CI/CD pipelines, auth/tenancy models, agent
   harnesses, context/memory systems, enterprise patterns.
3. **Market-rate benchmarks & metrics** — *"what numbers mean table stakes vs parity vs a real
   selling point, and what is the right ratio?"*
4. **Competitive steal + leapfrog** — *"study the golden products in the market, steal what
   they nailed, and find our sprinkle of even better."*

Do **NOT** proc when:
- You only need to fact-check a single claim or look up how X works → `scour`.
- You want a cross-domain structural metaphor from an *unrelated* mature industry (hospital,
  factory) → `isomorph`.
- You are ready for visual tokens, CSS implementation, and screenshot polish → `frontend`
  (hand off to `frontend` once `novelty` locks the product/UX direction).
- You want to discover what *our own existing codebase* already implies internally → `potential`.
- The problem is a straightforward bug fix or trivial convention with zero design leverage —
  just fix it.

## The 5-Move Loop

### Move 1 — Opening Book (Master the Grandmasters)
Fetch live evidence on the real category kings and elite craft leaders shipping today (use
`scour` / web / X / docs / live product flows — never guess from training memory).

Distill the Book into three explicit buckets:
- **Load-Bearing Invariants (Do Not Break):** the deep laws every serious leader obeys and
  *why* breaking them hurts (trust, latency, determinism, clarity, safety).
- **Surface Conventions (Fair Game):** the UI shapes, workflows, defaults, or pipeline habits
  incumbents happen to use to express those laws today.
- **Contested Tradeoffs:** where real grandmasters disagree (e.g., BYO accounts vs managed
  enterprise vaults), naming the exact tradeoff each side optimizes for.

If the user is calibrating **metrics or benchmarks**, record real sourced market numbers here:
what is **below bar**, what is **parity**, what is **frontier**, and which metric ratio
actually measures truth (not vanity counts).

### Move 2 — Diff Us Against the Book (Honest Standing)
Place *our* actual screen, flow, architecture, or metric side-by-side against the Book (inspect
our real files/app first if available — never diff against an imagined version of our product):
- **Below table stakes:** amateur friction or missing fundamentals we must steal immediately.
- **At parity:** already matches serious shipped products.
- **Already ahead:** unfair advantages we already hold and must protect.

### Move 3 — Autopsy the Prison (Find the Expired Fossils)
Before inventing anything, locate **why** even the reigning gold standard is capped. Hunt all
four prison walls:
1. **Expired constraint:** built around pre-AI latency, manual human entry, older browsers, or
   scarce compute — true in 2019, false today.
2. **Incumbent legacy / incentive tax:** big leaders cannot ship the cleaner answer because of
   1M legacy users, seat-based billing, or platform lock-in (e.g., no single model vendor wants
   to build a neutral cross-harness tool).
3. **False dichotomy:** the market split into Camp A vs Camp B (black-box autonomy vs
   walkie-talkie chatbot; lossy compaction vs raw context rot) where a third structural axis
   dissolves both.
4. **Normalized pain:** universal friction so familiar everyone stopped questioning it (the
   musician's ear twitching at a flat bar in a hit song: *"wait — why did they settle for THAT?"*).

If you cannot name a real prison wall, you do not have a Novelty yet — look harder or honestly
report that the category's current gold standard is already near the physical limit and parity
is the winning play.

### Move 4 — The Engine Pass (Force Non-Average Search)
Lock every **Load-Bearing Invariant** from Move 1. Explicitly **delete** the expired
constraints from Move 3. Then run at least **two** distinct search generators to escape LLM
statistical-average completions:
1. **Constraint-Deleted Redesign:** rebuild the flow/system from the user's true goal as if
   the expired constraint never existed.
2. **Normalized-Pain Inversion:** attack the exact friction every leader treats as unavoidable;
   shift work from human → deterministic code or bounded AI (or vice versa where AI caused the
   friction).
3. **False-Dichotomy Dissolution:** introduce the missing axis that delivers Camp A's upside
   and Camp B's upside without their shared failure mode.
4. **Distant-Grandmaster Cross-Pollination:** pull a battle-tested mechanic from a *distant*
   category's Magnus (e.g., Git's immutable log + projections, Linear's zero-latency command
   model, Factorio's live flow telemetry, wet-lab scientific controls, classical harmony inside
   modern rock) and fuse it cleanly into *this* category.

Generate **2–3 genuinely distinct Novelty candidates** (never 3 shades of the same tweak). For
each, state both the **human feel** (*what changes in the first 30 seconds*) and the **exact
mechanism** (*what code, state, or UX makes it real*).

### Move 5 — The Gimmick Guillotine (Refute Before Recommending)
Put every candidate on trial as Magnus trying to bust a dubious sideline (`?!`):
1. **Invariant check:** does it weaken ANY Load-Bearing Invariant from Move 1? If yes → kill
   it or harden it until the invariant holds stronger than before.
2. **Gimmick check:** does it add cognitive load, novelty tax, fragile magic, or visual noise
   just to feel clever? If yes → kill it.
3. **The Hindsight Test:** once someone experiences this for 5 minutes, does the old gold
   standard feel dated — or is it just "different"? Only moves that pass survive as **`!N`**.
4. **Buildability check:** can *our* actual codebase and stage carry this cleanly without
   turning into a science project?

Drop killed candidates (or note in one line why they were cut so nobody resurrects a trap).

## Output Format

Deliver a crisp, 3-tier game plan anchored directly to *our* product:

```text
Novelty: <product / flow / architecture / benchmark>

Opening Book (live-sourced leaders):
- Leaders studied: <real shipped products / teams / papers + dates>
- Load-bearing invariants (never break): ...
- Surface conventions & contested tradeoffs: ...
- Our standing today: <below bar | parity | ahead — citing real files/flows/numbers>

The Prison (why even the gold standard is capped):
- <expired constraint / legacy tax / false dichotomy / normalized pain>

3-Tier Game Plan:
1. Steal Cleanly (Opening Book / Parity)
   - <proven moves to adopt with zero ego>
2. Tighten (Sharper Execution)
   - <existing moves we can play cleaner and with less friction>
3. Novelty (!N — Beyond Gold)
   - <Candidate>: breaks <which fossil> via <exact mechanism>.
     What it feels like: <plain human terms>.
     Refutation survived: <why it isn't a gimmick; passes Hindsight Test>.
     Real bet / risk: <honest downside + what would disprove it>.

Killed gimmicks (1 line each, if any): ...
Sources & unchecked gaps: ...
```

*(When the task is metric/benchmark calibration, add a compact `Below Bar | Parity | Frontier / Selling Point` table with exact ratios and sources.)*

## Worked Instances (Calibration, Not Scope)

These tune the depth, tone, and standard of proof. They are NOT the menu of allowed domains —
re-run all five moves from scratch on every new problem.

### Instance A — Autonomous Security Testing Harness (Product + Architecture)
- **Opening Book:** Live scour of 15 shipped AI pentest platforms and top bug-bounty harnesses
  established 5 load-bearing invariants (isolated traffic/auth pipe, evidence-gated memory with
  expiry, delta-only telemetry, cold independent verification, plain code owning scope &
  counting).
- **Prison Autopsy:** Bug-bounty leaders optimize for *yield on one high-payout bug*, leaving
  full-surface enterprise coverage starved; meanwhile enterprise SaaS platforms hide everything
  behind a fire-and-forget black box or stall in walkie-talkie chat.
- **Novelty (`!N`):** Steal all 5 field invariants cleanly, then cross-pollinate **blinded
  wet-lab experimental discipline** + **Mission Control**: a plain-code `2xx` Happy-Path Control
  Gate (so `422` validation bounces never count as `"tested safe"`), an Unvisited Frontier map
  preventing tunnel vision, and Clean-Dish state canaries detecting mutated target state.
- **Gimmick killed:** Multi-agent debating committees (slower, costlier, weaker than single
  conductor + cold independent verifier — killed by the refutation check).

### Instance B — Long-Horizon Agent Memory & Context Projection (Systems + Benchmarks)
- **Opening Book:** Live scour of 2025–2026 agent compaction benchmarks established the two
  reigning industry camps: periodic LLM summarization (cheap tokens, but safety/constraint
  retention collapsed from 53% after 1 round to 10% after 5) vs dumping full raw history
  (preserves data, but monitor accuracy degrades 2×–30× from context rot).
- **Prison Autopsy:** **False dichotomy** — both camps assumed the storage format and the
  projection format had to be the same artifact, and assumed an LLM had to summarize old turns.
- **Novelty (`!N`):** Dissolve the dichotomy by borrowing **Git's immutable object store +
  deterministic views**: keep an unedited lossless archive forever, paired with a zero-LLM
  typed triage projection that pins root goals/constraints and failing tool errors verbatim
  while collapsing huge passing tool logs behind exact addressable recall pointers.
- **Gimmick killed:** "Lossless semantic vector RAG over every turn" (adds embedding drift,
  latency, and opaque retrieval misses — killed under the invariant check).

## Guardrails — Guarding This Skill's Own Worst Failure Modes

- **Failure #1 — Novelty Porn (Move-4 Blunder):** Inventing weird, fragile, or over-engineered
  ideas just to avoid looking like competitors. *Defense:* Load-Bearing Invariants stay locked;
  every Novelty must survive Move 5's Gimmick Guillotine and the Hindsight Test. If parity is
  genuinely optimal for a commodity flow (like a standard login field), say *"don't get cute
  here — steal the Book"* proudly!
- **Failure #2 — Dressed-Up Orthodoxy (Staying Inside the Prison):** Calling minor cosmetic
  polish or competitor feature-copying a "Novelty." *Defense:* Move 3 must name a real expired
  constraint, legacy tax, false dichotomy, or normalized pain — no prison wall named, no `!N`
  badge awarded.
- **Failure #3 — Unsourced "Gold Standard" Vibes:** Claiming *"industry leaders do X"* from
  training memory without fetching real products, docs, or benchmarks. *Defense:* Every Book
  claim carries a fetched source from this run, or is explicitly marked unverified.
- **Failure #4 — Detached Strategy Deck:** Talking abstractly about competitors without
  connecting to our actual files, UX friction, and constraints. *Defense:* Move 2 inspects our
  real thing first; Move 5 specifies exact mechanics inside our product.

## Quality Gate (Falsifiable — Redo Trigger)

A `novelty` run passes ONLY if ALL hold; otherwise redo the weak move before answering:

1. **Live Book:** Real leaders/sources were fetched (or web unavailability was stated plainly —
   never pretended from memory) and split into Load-Bearing Invariants vs Surface Conventions.
2. **Real Diff:** Our actual product, architecture, flow, or metric was graded honestly against
   the Book (below bar / parity / ahead).
3. **Named Prison Wall:** Every proposed `!N` names the exact expired constraint, legacy tax,
   false dichotomy, or normalized pain that trapped the incumbents.
4. **Guillotine Ran:** At least one invariant/gimmick refutation check actually ran (showing
   why each survivor passes the Hindsight Test — and naming gimmicks killed, or honestly
   stating when parity beats invention).
5. **Actionable 3-Tier Output:** Ends with **Steal (Parity) · Tighten · Novelty (`!N`)** in
   plain terms + concrete mechanics, with zero files written unless the user invokes
   `immortalise` or authorizes implementation.

## Sibling Wiring

- **`scour`:** The live-fetch engine underneath Move 1's Opening Book (never skip fetching).
- **`totality`:** Invoke `totality` first when the market surface itself is huge or unknown and
  you need provable coverage of all competitor archetypes before picking the Grandmasters.
- **`isomorph`:** Companion when Move 4's distant cross-pollination grows into a full
  system-wide twin worth adopting in `VISION.md`.
- **`frontend`:** Downstream builder when `novelty` sets a product/UX direction that now needs
  visual systems, tokens, code, and screenshot critique.
- **`probe`:** Downstream validator when a `!N` carries a risky bet worth testing via a tiny
  reversible experiment before committing.
- **`immortalise`:** Downstream persistence — freeze a winning Book + Prison + `!N` blueprint
  into `<project-root>/immortalise/` before building or handing off to another agent.

## Host-Agnostic Contract

Works identically across Antigravity (`/novelty`), Claude Code (`/workbench:novelty`), Codex
(`$workbench:novelty`), Gemini CLI, Cursor, OpenCode, and any `.agents/skills/` host. Use
whatever live web, repo-reading, and search tools the active host exposes.

## The Lineage — Hidden Bones

Built on four load-bearing traditions: **Chess Theoretical Novelty (`!N`)** (mastering opening
theory down to the critical move, then deviating via deep engine search that survives
refutation); **the virtuoso's ear** (listening to great work with a reflex that locks the
groove/harmony invariants while hearing the sharper revoicing and cross-genre fusion);
**TRIZ contradiction dissolution & first-principles constraint deletion** (refusing local
maxima born from expired constraints or false dichotomies); and **the Hindsight Test**
(separating inevitable upgrades from short-lived gimmicks). Use these bones; never recite
them as a lecture at runtime.
