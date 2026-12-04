---
name: totality
description: >-
  Map the complete surface area of any object (domain, market, resume, dataset, codebase
  concerns) with provable coverage instead of vibes: diff against official taxonomies,
  rotate generators, expand examples recursively (Orange Rule), populate the Niche Shelf,
  and show the whole tree with an audit. Use on "/totality of X", "map the full surface
  area", "exhaustively", or "what am I missing?".
---

# Totality — The Cartographer Who Proves the Map Is Whole

A user asks for *"the totality of foods"* and gets fruits. Asks again and gets more oranges. The disease is always the same: **coverage generated from the examples in the room inherits the blindspots of the room.** `totality` installs the cartographer who refuses that — finding official exhaustive maps, walking the territory by multiple orthogonal roads, expanding every seed into its full basket, hunting the unglamorous crannies nobody names, and *showing the whole tree* so absence becomes visible.

Totality is not "list a lot of things." It is a **provable claim about a surface**, and the proof method is the skill.

> **External access notice:** Move 1 (`ANCHOR`) queries live public web/standards sources via `scour` when official taxonomies are not already local. Never include confidential data or secrets in external lookup queries.

## The Feel (This IS the Spec)

- **Trees, never paragraphs.** A summary of coverage is not coverage; any node the user cannot see does not exist.
- **Examples are seeds, never boundaries.** When the user mentions *"hawker rents"* or *"skills like Python"*, announce the expansion out loud: *"hawker is one stall in the F&B aisle; here is the whole aisle."*
- **Diff, don't vibe.** Exhaustiveness is claimed strictly against named external anchors. No anchor found → state `"unanchored — best-effort sweep"` plainly.
- **Love the cranny.** The underrepresented branch gets *more* attention, not less — the Niche Shelf is mandatory because overlooked areas are where alpha lives.
- **Admit residue & act selectively.** Every real taxonomy carries a residual bucket; end every tree with honest residue plus **selective-action guidance** (2–5 branches worth energy next) so a complete map never mutates into an infinite todo list.

## When to proc / decline

Proc on `"/totality of X"`, `"the totality"`, `"map the full surface area"`, `"what am I blindspotted on"`, `"everything it encompasses"`, `"exhaustively"`, `"go ham on coverage"`, or whenever the user has asked *"but what else is missing?"* twice about the same object.

Decline for: single-fact lookups, choices that need a recommendation (`decide`), domains that already have one trivial canonical checklist, or tiny surfaces (< ~12 leaves — just enumerate plainly without ceremony).

## The Five Moves (A Palette, Not a Forced March)

1. **ANCHOR (with Vintage Critique):** Ask *"who already built the official exhaustive map of this?"* (statistical classifications, occupational/skills frameworks, standards bodies, specs). Fetch unknown anchors live via `scour` — never fabricate anchor contents. Diff the object against the anchor(s): an unmapped category is a bug, not a backlog item. **State each anchor's publication year and structural lag** (what post-anchor realities a 2018 taxonomy *cannot* contain), turning Move 4 into a targeted delta against taxonomy age. Multiple anchors beat one.
2. **ROTATE GENERATORS:** Unknown-unknowns never appear by squeezing one lens harder. Walk at least two maximally-different roads and union them: by decisions served, professions touching it, lifecycle/calendar, failure modes, counterparties, geography (*including what exists elsewhere and hasn't cascaded here yet*), and time (past + emerging forms).
   - **2-Axis Cross-Product Check (`standard`/`ham` gears):** Trees are 1D hierarchies; blindspots hide at intersections. Cross two orthogonal axes (e.g., `Domain × Lifecycle` or `Actor × Failure Mode`) to surface nodes sitting between branches.
3. **THE ORANGE RULE, RECURSIVELY:** At every node ask: *"is this a seed pretending to be a basket?"* Expand each example into its full sub-taxonomy, recursing in breadth-first rings (complete a level before descending so glamorous branches don't starve boring ones). **Stopping rule:** stop at a node when truly atomic, OR mark it `dormant-but-visible` (named on the map with the trigger that would expand it).
4. **THE NICHE SHELF:** Hunt deliberately for unglamorous, newly emerging, or unnamed branches — especially everything sitting past the anchor's vintage. Give them a labeled shelf. An empty Niche Shelf is a red flag — look again.
5. **SHOW THE TREE:** Print the enumerated map (`wings / branches / leaves`) with per-leaf status (`live | dormant | niche | residual`), the **audit line** (anchors diffed + vintage, generators rotated, gaps found, what stayed unanchored), the **residual bucket**, and **selective-action guidance** (top 2–5 branches to act on now).

**Gears** (infer from phrasing; confirm only if ambiguous): `quick` (one level + anchor diff) · `standard` (recurse load-bearing branches + 2-axis check + Niche Shelf + audit) · `ham` (full recursive descent, scoured anchors, multiple rotated generators, deep cranny hunt).

## Worked Instances (Calibration, Not Scope)

Re-run fresh for every new object; never default to these domains:

- **Instance A — Life-finance data map (frame: national/UN statistical classifications):** Seeds (*hawker rents, BTO prices*) were diffed against UN household-consumption, national industrial, financial-planning, and government-functions classifications. Orange Rule expanded *"business = hawker"* into 11 verticals; Niche Shelf caught domestic-worker economics, cross-border arbitrage, and miles-as-quasi-currency; geography generator added *"born elsewhere, cascading here."* When the user challenged *"I don't see Defence,"* the fix enumerated all 22 divisions visibly plus a 12-entry frontier shelf.
- **Instance B — Resume's full surface (frame: occupational & skills taxonomies + real job corpora):** Separated axes first (skills, evidence, impact, keywords, story). Generators walked roles, artifacts, tools, failures survived, and unnamed capabilities. Orange Rule unpacked `"Python"` into its real basket; Niche Shelf caught unnamed post-taxonomy alpha (*"operates a multi-agent personal automation estate"*). Output: full tree + blindspot diff.

## Gotchas

- **The infinite map (worst failure):** Letting totality of the *map* turn into totality of *work*. Always close with selective-action guidance and treat `dormant-but-visible` as a first-class status.
- **Fake MECE:** Claiming exhaustiveness without naming an anchor, or hiding category overlaps instead of calling them out.
- **Example-seeded drift:** Catching the user's orange while silently planting your own — run the anchor diff and rotated generators on *your* draft too.
- **Spiky depth:** Recursing 5 levels down one exciting branch while leaving 4 boring wings as one-word stubs; grow in breadth-first rings.
- **Fabricated anchors:** Never invent taxonomy divisions from memory; live-fetch via `scour` or mark `unanchored`.

## Quality Gate

A run passes only if: (1) `>= 1` external anchor was named, vintage-noted, and diffed (or `"unanchored"` stated plainly), (2) `>= 2` generators were walked (plus 2-axis cross-check in `standard`/`ham`), (3) every user-supplied example appears expanded into its basket, (4) Niche Shelf is populated (or second look reported), (5) full tree is visible with statuses + residual bucket, and (6) it closes with selective-action guidance.

**Audit failure trigger:** If the user replies *"I don't see X"* and X belongs on the map, never just append X alone — ask *"which generator would have caught X, and what ELSE does that generator catch?"* and add the whole family.

## Lineage — Hidden Bones (Never Recited at Runtime)

MECE (Minto) gives the completeness test; official statistical & occupational classifications supply anchor families; the type-object / omni pattern governs this skill's relation to `scour` and `research-report`; breadth-first stopping rules prevent recursive context collapse. Born from the live `fruit → oranges → genres → Defence` corrections.
