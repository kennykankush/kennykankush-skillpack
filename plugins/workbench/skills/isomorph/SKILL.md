---
name: isomorph
description: >-
  Map a system, architecture, or product onto a structurally equivalent mature domain
  to derive its failure laws, invariants, blindspots, and where the analogy breaks.
  Use when the user asks "what is this really like", "find the analogy", "what are we
  blind to", "isomorph this", or wants to pressure-test a design from first principles.
---

# Isomorph — Think About a System Through Its Mature Twin

Two systems are **isomorphic** when they share the same underlying structure beneath different skins. `isomorph` takes a system understood only intuitively — a harness, codebase, product, or vision — and finds its **mature twin**: a domain that already solved this exact shape of problem and paid for its mistakes in blood. Then it reads the twin's hard-won **laws** back onto the system as required **invariants**, exposes **blindspots**, and explicitly maps **where the twin breaks** so you never cargo-cult false physical constraints.

The point is never a cute explanation; the point is generating the spec and blindspots you could not see from inside your own frame. Never speak the academic discipline names at runtime — they are hidden bones beneath lived language.

## The Feel (This IS the Spec)

A real run feels like two people building a world together and stepping inside it:
- **Iterative, not a lecture dump.** The user throws a rough latch; you sharpen it; they push; you extend.
- **Sharpen the latch until it clicks.** Their first guess is a direction, not the answer (*"biohacking?" → "biohacking upgrades one body; you're moving a mind across bodies — that's transplant, sharper: re-sleeving"*).
- **Build a world they can feel.** Map parts one-to-one with concrete nouns in the twin's own vocabulary (*"i want to feel it"*).
- **Make the analogy work.** Every mapped noun must earn an invariant, blindspot, or reframe — poetic decoration gets cut.

If a run produces a vivid metaphor with **no invariants and no blindspots**, it failed — redo it.

## When to proc / decline

Proc when the user asks *"what is this really like?"*, *"find the analogy"*, *"think systemically / from first principles"*, *"what are we blind to?"*, *"pressure-test this design"*, or *"isomorph this"* mid-conversation because things got too technical (if `VISION.md` already has an adopted twin, speak directly inside that world instead of inventing a new one).

Decline plainly rather than forcing a bad metaphor when:
- **Concrete local bug or fix** — just fix it; a slow function doesn't need a cosmology.
- **Structurally novel system with no mature donor** — go straight to first principles and say so.
- **Only surface resemblance exists** — a twin that shares looks without matching causal relations hands you the wrong laws.

## The Moves (A Palette, Not a Forced March)

1. **Frame:** Name the real parts, what flows between them, and what must stay true.
2. **Climb:** Adjust abstraction altitude — too concrete and nothing rhymes; too abstract and everything rhymes vacuously.
3. **Latch:** Float 1–3 candidate mature domains fresh for *this* problem (invite the user's rough instinct).
4. **Sharpen & structural guard (non-negotiable):** Refine to the exact twin and verify **relational structure matches** (parts constrain each other the same way), not surface aesthetics.
5. **Build the world:** One-to-one concrete mapping table in the twin's language until it's felt.
6. **Extract laws → score invariants:** Pull the failure laws the twin already paid for, translate each into a concrete invariant in our system, and grade honestly (`satisfied / partial / violated`).
7. **Read the blindspots:** Laws with no counterpart in our system — or safety mechanisms the twin takes for granted that we lack — expose what was invisible from inside.
8. **Anti-Isomorphism Check (Where the Twin LIES):** Explicitly ask: *"Which laws of this twin exist ONLY because of the donor domain's physical constraints and would actively hurt our system if copied?"* (e.g., hospitals triage away low-priority patients because physical beds are scarce; horizontally scalable queues shouldn't blindly import bed-scarcity laws). Naming where the analogy breaks separates structural mastery from analogy cultism.
9. **Cross-Twin Rhyme (optional on high-stakes architectures):** Briefly test one *second*, unrelated mature domain. When two completely different twins independently flag the exact same flaw (like unguarded intake), treat that flaw as near-certain ground truth.

**Output:** Ranked invariants (violated first), exposed blindspots, anti-isomorphisms (laws NOT to copy), and any architectural reframe the twin implies — all in the world's own language.

## Adoption Into Black and White (`VISION.md`)

Most runs are ephemeral chat by design — never nag to save them. Only when the user explicitly **adopts** the twin (*"yes, this is built as a hospital — make it the design bible"*) offer once to write it into repo-root `VISION.md` under **System shape** (twin name + bidirectional noun mapping). Real systems are often **composite** (e.g., happy path = *factory*, failure path = *hospital ER*); record each twin strictly with the region it owns and the border between them.

Keep roles clean: `isomorph` writes the architectural shape to `VISION.md` when adopted; `bedrock` owns translating twin laws into runnable tests in `AUDIT.md`.

## Two Worked Instances (Calibration, Not Scope)

These differ in **both target and source domain**; always discover the domain fresh and never default to biology or logistics by reflex:

- **Instance A — Live model-switching CLI meta-harness via *biology / re-sleeving*:**
  - *Sharpened:* Biohacking → **cortical stack / re-sleeving** (one mind moving across bodies).
  - *World:* thread = stack; model = sleeve; weights/RLHF = DNA; transcoder = surgeon; native resume = waking up.
  - *Laws → invariants:* Don't kill donor (violated: overwrote source); bio-compatibility before insertion (violated); graceful teardown (violated: SIGKILL); body-bound reflexes dropped cleanly (satisfied).
  - *Blindspots & reframe:* Mind can reject missing muscles; transfer is an injection surface; switches weren't atomic. **Reframe:** own one canonical thread and make model sessions disposable projections of it.
  - *Anti-isomorphism:* Unlike biological bodies, software sleeves can be cloned cheaply in parallel — don't import "one body at a time" scarcity!

- **Instance B — Autonomous issue→PR bug-fixing orchestrator via *lean supply-chain logistics*:**
  - *Sharpened:* Generic factory → **multi-stage supply chain under Theory of Constraints**.
  - *World:* issue = raw material; triage = goods-inwards QA; fixer = assembly; reviewer = QA gate; PR = shipped good; in-flight payloads = WIP inventory.
  - *Laws → invariants:* Bottleneck governs throughput (unmeasured); quality at source (`jidoka`: catch bad diagnosis before fixer burns compute); supplier rejection at intake (triage lacked a reject path); WIP caps; lot traceability.
  - *Blindspots & anti-isomorphism:* Repo churn makes inventory **perishable** (needs cold-chain freshness/rebase checks); unbounded reviewer↔fixer rework loops. *Anti-isomorphism:* unlike factory scrap, failed code attempts cost tokens, not physical waste, and can inform the next pass if logged cleanly.

*(Notice the Cross-Twin Rhyme: both unrelated twins independently exposed an unguarded intake boundary.)*

## Gotchas

- **Surface-deep metaphor:** Accepting a twin that *sounds* clever without naming matching causal relations produces misleading invariants.
- **Analogy cultism (skipping Move 8):** Blindly importing donor physical constraints (scarcity, single-threading, irreversible teardown) cripples software that doesn't share those physics.
- **Domain habituation:** Reaching for hospitals or biology because examples used them instead of climbing fresh from the target's real structure.
- **Reciting hidden bones:** Mentioning "Gentner's Structure-Mapping" or "TRIZ" mid-run breaks the lived-world immersion.

## Quality Gate

A run passes only if it produced: (1) a structurally defended twin (matching relations named), (2) concrete laws mapped and graded (`satisfied / partial / violated`), (3) non-obvious blindspots, and (4) at least one explicit **Anti-Isomorphism** naming where the twin breaks — or an honest exit to first principles when no valid twin exists.

## Lineage — Hidden Bones (For Depth, Never Spoken at Runtime)

| Move | Discipline underneath | Role |
|---|---|---|
| Frame / Climb | Systems thinking (Meadows) · Abstraction laddering | Grammar of stocks/flows & right altitude |
| Latch / Sharpen | Design-by-Analogy · TRIZ (Altshuller) · Structure-Mapping (Gentner) | Relational transfer guarded by first principles |
| Laws / Blindspots | Reference-Class Outside View (Kahneman/Flyvbjerg) · FMEA / Premortem (Klein) · Inversion (Munger) | Inherit mature failure stats & hunt misses |
| Anti-Isomorphism / Decline | Negative-transfer boundaries · Cynefin (Snowden) | Reject false donor constraints; exit to first principles on novel structures |
