# Beyond the Gold Standard: Skill Design & Engine Specification (`workbench:novelty`)

- **Date:** 2026-12-05
- **Status:** Implemented as [`plugins/workbench/skills/novelty/SKILL.md`](../plugins/workbench/skills/novelty/SKILL.md) (`workbench` `v0.16.0`)
- **Scope / Baseline:** `kennykankush/skillpack` (`plugins/workbench/`, post-`52e4752` working tree with cross-runtime `agy`/`.agents` support and `workbench:immortalise` added)
- **Method & Sources:** Cross-harness archaeology of **60+ user invocations** of `"golden standard"` / `"gold standard"` across Claude Code (`~/.claude/history.jsonl`), Codex (`~/.codex/history.jsonl`), and Antigravity (`~/.gemini/antigravity-cli/history.jsonl` + brain transcripts), followed by live founder-led synthesis.
- **Author / Harness:** Hadi + Antigravity (Gemini 4 Neon)

---

## 1. The Spark (Verbatim)

> *"but u see the bottleneck is we are a prison of modern day golden design, but we are not capable of inventing or innovating the golden stanrded to be more goldener if u get what i mean*
>
> *you see i think theres a interivew that tim henson mentioned during his interview with niknocturnal where when he listens to music, he always has a muscle that thinks how he would have done it better and you know i also feel like i have the same muscle, but i subjectly feel that yes there is golden standrdard that are think of it like in chess the magnuses, or the frontier labs or the ronaldos*
>
> *so i would want to match the design pattern of this companies the way they do stuff but also leverage AI's incredible chess engine to kind of innovate in ways that a human cant see but is leaning towards this if a genius were to sit dodwn and think bout it"*

---

## 2. Empirical Evidence From 60+ Historical Invocations (4 Surfaces)

Mining Claude Code, Codex, and Antigravity conversation histories proved this recurring move is **not** limited to visual UI styling and is **not** satisfied by plain web fact-checking (`scour`). It fires across **four distinct surfaces**:

| Surface | Observed Real Triggers (Across Projects) | Underlying Question |
|---|---|---|
| **1. Product & UX Experience** | Form smart defaults (auth URLs repeating across roles), page sequence & transitions (`rsvplah` event-type vs host ordering), zero-friction setup ("as frictionless as typing `claude` or `agy`") | How do top shipped products eliminate this friction — and how do we make it even cleaner? |
| **2. Architecture & Engineering Discipline** | CI/CD lane splitting ("if 96% passes, do production companies rerun all 10k tests or only the 4%?"), BYO accounts vs managed enterprise vaults, lossless context compaction, agentic dashboard tracking | What pattern did elite engineering teams converge on, why, and what expired constraint can we drop? |
| **3. Benchmarks & Market Rates** | Calibrating realistic expectations ("my need to excel is clouding my expectations — what is the market rate, what is parity vs a selling point, what is the right metric ratio?") | What numbers define below-bar vs parity vs category-beating proof? |
| **4. Competitive Steal + Leapfrog** | *"study how golden products in the market does it and do it even better"*, *"steal from other market products on what they did good and what we can do better"*, *"backed up by golden standard practices and design products out there and also a sprinkle of even better architecture"* | What do we take cleanly for parity, and where do we break out of the category's local maximum? |

---

## 3. The Core Diagnosis: The Two Failure Traps

1. **The Prison of Modern Golden Design (Pure Copying):** Today's gold standard is yesterday's genius frozen into today's orthodoxy — carrying the incumbents' legacy user tax, org-chart splits, business-model constraints, and pre-AI latency assumptions. Copying Linear, Stripe, XBOW, or Burp verbatim caps you at *their* ceiling.
2. **LLM Statistical-Average Gravity & Gimmick Blunders (Naive "Innovation"):** An LLM's default completion *is* the statistical average of existing products. Prompting an AI to "be innovative" without discipline either regurgitates existing orthodoxy or invents **Move 4 blunders** (gimmicky 3D carousels, unnecessary chat bubbles, clever-for-clever's-sake UX that violates trust, speed, or clarity).

**The Synthesis (Grandmaster Book + Chess Engine):**
- **Mastery precedes subversion:** You earn the right to break a surface convention only after mastering the Grandmasters' opening book and locking every **load-bearing invariant** (break an invariant = amateur blunder).
- **Real innovation obeys the deep physics better than the incumbent**, while breaking a **surface convention whose original constraint expired**.

---

## 4. The Locked 5-Move Architecture

### Move 1 — Opening Book (Master the Grandmasters)
- Fetch live reality (using `scour`'s no-memory-answers rule) on the actual category leaders and elite craft teams shipping *right now*.
- Classify what they do into three buckets:
  1. **Load-Bearing Invariants** — non-negotiable physics of the problem (trust, reading order, speed, zero data loss, verifiable proof). Never violate these.
  2. **Surface Conventions** — how incumbents happen to express those invariants today (modals, tabs, batch runs, chat walls). Fair game to break.
  3. **Contested Tradeoffs** — where leaders genuinely disagree (e.g., BYO credentials vs managed enterprise vaults), naming the real tradeoff behind each camp.

### Move 2 — Autopsy the Prison (Find the Expired Fossils)
Interrogate *why* the reigning gold standard looks the way it does and locate the ceiling traps:
1. **Expired Constraint** — designed around pre-AI latency, manual human typing, or older runtimes; no longer true today.
2. **Incumbent Legacy / Incentive Tax** — leaders cannot ship the cleaner answer because of 1M legacy users, enterprise billing seats, or platform lock-in (e.g., no single AI lab has an economic incentive to build a harness-neutral debugger).
3. **False Dichotomy** — the market split into Camp A vs Camp B (black-box autonomy vs walkie-talkie chatbot; lossy compaction vs raw context rot) where a third axis dissolves both.
4. **Normalized Pain** — universal friction everyone stopped noticing (the Tim Henson twitch: *"why did they settle for THAT?"*).

### Move 3 — The Engine Pass (Force Non-Average Search)
With all Load-Bearing Invariants locked and the expired constraints explicitly **deleted**, run structural escape hatches that break LLM average-completion gravity:
1. **Constraint-Deleted First-Principles Design** — redesign from the user's true goal as if the expired constraint never existed.
2. **Normalized-Pain Inversion** — attack the exact friction every incumbent accepted as "just how this category works."
3. **False-Dichotomy Dissolution** — introduce the missing structural axis that delivers both halves at once.
4. **Distant-Grandmaster Cross-Pollination (Tim Henson's Secret)** — pull the cleanest mechanic from a *distant* category's grandmaster (just as Tim Henson fuses trap pockets, classical harp voicings, and R&B harmony into rock guitar; in software: fusing Git, Linear, Factorio, aviation, or wet-lab science into enterprise/dev tools).

Generate **2–3 genuinely distinct Move 37 candidates**, each expressed in plain human intuition (*what the user sees/feels*) paired with exact technical mechanics.

### Move 4 — The Gimmick Guillotine (Adversarial Grandmaster Refutation)
Put every candidate on trial as Magnus trying to refute a speculative sideline:
- Violates any Load-Bearing Invariant? → **Kill or harden.**
- Adds cognitive load, novelty tax, or fragility purely to look futuristic? → **Gimmick — kill.**
- **The Hindsight Test (Mandatory Gate):** *"Once someone uses this for 5 minutes, does going back to the old gold standard feel clunky — and do you wonder why nobody did it this way before?"*
- Reality check against *our* actual codebase, stage, and constraints.

### Move 5 — The 3-Tier Game Plan (Anchored Directly to Us)
Deliver a crisp, concrete blueprint (never a detached competitor essay):
1. **Opening Book (Steal Cleanly / Parity)** — solved patterns to adopt with zero ego; where we are currently below bar.
2. **The Ear (Tighten)** — existing moves played cleaner, sharper, and with less friction.
3. **Beyond Gold (1–3 True Leapfrogs)** — the surviving engine moves, each stating: (a) the exact expired constraint or normalized pain it breaks, (b) the concrete mechanic inside *our* product, and (c) the real bet/risk being taken.

*(Optional metric mode when benchmarking numbers: produce a concrete Below-Bar / Parity / Selling-Point scorecard with exact metric ratios and sources.)*

---

## 5. Proven Real-World Precedents Already Run in Your Work

Two real precedents from your own repos prove this exact loop works across completely different domains (ready to serve as generalized triangulated worked instances when authoring the `SKILL.md`):
- **Autonomous Security Harness (`LoupeFactory` → Wet-Lab Leapfrog):** Stole all 5 proven field laws of a $409k-bounty bug-hunting harness (Opening Book), spotted its expired assumption (bug bounty optimizes for yield on 1 finding, not enterprise coverage — Prison Autopsy), and engineered 6 wet-lab leapfrogs (`2xx` Happy-Path Control Gate, Unvisited Frontier, Clean-Dish Canary, Primitive Graph Composition before Cold Triager, etc.).
- **Agent Context Architecture (Compaction Cliff vs Context Rot → Dry Master + Deterministic Triage):** Identified the industry's false dichotomy between lossy LLM compaction (safety-rule retention collapsing 53% → 10%) and raw history dumping (2×–30× monitor degradation), and dissolved both via an immutable lossless archive paired with zero-LLM typed triage projection.

---

## 6. Placement & Sibling Boundaries (`plugins/workbench/`)

| Skill | Core Question | Boundary vs This Skill |
|---|---|---|
| `scour` | Is claim X true/current, or how do people generally do X? | Supplies the live-fetch engine underneath; does not diff our product or generate leapfrog moves |
| `isomorph` | What *other* mature domain's structural laws map onto our whole system? | Cross-domain structural metaphor; does not benchmark current market competitors or parity bars |
| `frontend` | How do we visually design, tokenise, build, and screenshot-critique UI? | Owns pixel craft & taste memory; this skill owns product/UX/architecture/benchmark bar + leapfrog and hands UI execution to `frontend` |
| `potential` | What does our *existing codebase* already want to become? | Inside-out reading of current beams; this skill is outside-in (market grandmasters → prison autopsy → beyond gold) |
| `immortalise` | Freeze this breakthrough into durable repo black-and-white? | Downstream persistence handoff — this skill stays **conversational / ephemeral** by default |

---

## 7. Locked Decision: Skill Name (`novelty`)

- **Adopted Name (2026-12-05):** **`novelty`** — verbatim user confirmation: *"i like novelty ok lets do it this thanks"*. Drawn from real chess notation (`!N`, Theoretical Novelty: following Grandmaster Opening Book theory down to the critical move, then deviating with a deeper engine-verified line that survives refutation).
- **Implemented at:** `plugins/workbench/skills/novelty/SKILL.md` (`workbench` `v0.16.0`).

**Rejected candidates (explicitly vetoed by Hadi, 2026-12-05):**
- `outplay`
- `move37` (and `move-38`)
- `leapfrog`
- `transcend`
- `apex`
- *(Earlier parity-only candidates deemed too narrow/trapped inside the prison: `goldstandard`, `par`, `caliper`)*

**Naming criteria established:**
- Must match the Workbench family aesthetic (`devour`, `bedrock`, `gauntlet`, `isomorph`, `scour`, `totality`, `immortalise`, `testament`) — weighty, real, non-gimmicky, non-corporate, non-gamer-slang.
- Must feel right for BOTH mastering the grandmaster bar AND breaking out of the prison to make gold *more goldener*.
- Regardless of chosen slug, trigger description will include natural phrases (`"golden standard"`, `"gold standard"`, `"more goldener"`, `"how do the best do this and how do we beat them"`, `"break out of modern design"`).
