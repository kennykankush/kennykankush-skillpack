---
name: gauntlet
description: >-
  Drive a realistic end-to-end user journey in an isolated reversible environment and
  adversarially sweep-test the real subsystems behind each step with independent
  oracles and seeded stateful fuzzing. Use on "gauntlet this flow", "sweep-test the
  pipeline", "is X sound front to back?", or "god + user sweep".
---

# Gauntlet — Run the System Through Its Trials

A diner orders, pays, eats, and leaves satisfied. That is the surface — the realistic user journey. Gauntlet's job is what happens *underneath*: the moment the diner pays, you slip behind the counter and sweep-test the entire payment machine — decline, double-tap, refund, partial, wrong currency, retry, race — under volume, all entered from the **exact un-mocked state the order left the system in**.

Gauntlet runs both layers together: a realistic **user journey as the spine** (deciding which subsystems fire, in what order, from what real state) and a **deep sweep of the risky stations** behind it, proven by an **independent oracle**. Its live human-driven twin is `hats:birdwatch` (hand off when how it *feels* requires a real person; take a hot station back when it needs volume and proof).

*Lineage (hidden bones — use for rigor, never lecture at runtime):* deterministic simulation testing (FoundationDB/Antithesis), agent-based playtesting, synthetic journey spines, and metamorphic/property-based test oracles.

## When to use / decline

Use on "gauntlet this flow", "run the gauntlet on `<payments|scoring|onboarding>`", "sweep-test the pipeline end to end", "is `<X>` sound front to back?", or "god + user sweep".

Route elsewhere for: understanding a repo (`devour`), testing one isolated assumption (`probe`), structural code audits (`bedrock`), external reality checks (`scour`), or routine unit/E2E test writing.

**Decline outright** (or build missing scaffolding *only* with explicit consent) when:
- **Cannot isolate or reverse:** No sandbox/sim mode, snapshot, or throwaway DB — never sweep production, real money, or real users.
- **No independent oracle is obtainable:** You may still expose crashes, but label the output plainly *"load test, not a proof"* — never imply verification you didn't perform.

## The Constitution & Kitchen's Laws

1. **Suspicious customer, not compliance auditor:** Assume a road is flawed until walked and proven.
2. **Never trust a subsystem's self-report:** Independently recompute truth via the strongest oracle available. Without an independent check, it is a load test, not a proof.
3. **Safe and reversible, or it does not run:** Snapshot before, restore isolated test state after; never touch prod or discard concurrent user edits.
4. **Rule out your own harness first:** Classify every anomaly as `confirmed bug`, `harness artifact`, or `unconfirmed` (naming the missing check).

**Four laws to actively assert:**
- **Chains break at the hand-offs, not the stations** — hunt dropped state across seams.
- **A busy station is not a working one** — verify outputs and side effects, never HTTP 200s or log lines.
- **A road safe 99 times is still broken** — volume and concurrency expose rare races.
- **The diner's outcome is the metric** — an internally clean kitchen serving a silent blank screen still failed.

## The Loop

*Steerable intensity:* Default is **surface-all + auto-deep top-N risky stations** (never waste cycles deep-sweeping every low-risk station). `"just surface it"` stops at Phase 2; `"deep sweep <station>"` jumps straight to Phase 3 on that station.

### Phase 0 — Frame & isolate
Confirm system and journey(s), read existing intent/maps/findings, flip to sandbox/sim mode or an isolated copy, and **snapshot** before mutating. Record revision, dirty scope, environment, and owned resources to restore.

### Phase 1 — Map the simulation surface
Locate five levers: **Engine of progress** (clock/time-travel, tick/cron/worker, state transition), **Actor seeding** (factories/signup paths), **Computed truths** (billing, scoring, ranking, inventory, derived state), **Reversibility** (snapshot/restore, throwaway DB), and **Isolation** (sim/sandbox env). Map the journey spine and the real subsystem behind each touchpoint.

### Phase 2 — Surface run (breadth + triage)
Walk the entire journey breadth-first through real un-mocked state. Score every touchpoint by **blast radius × smell** to produce a risk-ranked hit-list of which stations earn a deep sweep.

### Phase 3 — Deep sweep (seeded stateful fuzzing + independent oracle)
For each triaged station:
- Rather than only 3–4 hand-picked inputs, build a **seeded, replayable stateful driver** (logging the exact RNG seed) exercising varied + adversarial populations, domain boundary values, rapid retries, and concurrent interleavings from the realistic entry state produced by the journey.
- Verify every output with the **strongest independent oracle** (degrade honestly and name which you used):
  1. **Re-derive from breakdown** — recompute the result from raw inputs/components (strongest).
  2. **Conservation / invariants** — money in = money out, stock conserved, ranks form a valid permutation, zero negative balances.
  3. **Shadow model** — dumb independent reimplementation diffed against production code (catches shared wiring bugs).
  4. **Property assertions** — idempotent on retry, monotonic, deterministic on replay.
- Whenever the driver catches a failure, **shrink** the sequence down to the smallest deterministic repro trace.

### Phase 4 — Telemetry Friction Log (`user.md`)
Write one actor's end-to-end walkthrough to the project's run-evidence dir (default `audit/gauntlet/<run-id>/user.md`), labeled as agent-driven or human-observed. Use a strict **observation-vs-inference table** (`Step` + two separated evidence columns) so first-person narration never hallucinates human emotions:

| Step | Observed System Output / Timing / UI State | Inferred Human Friction Hypothesis |
|---|---|---|
| Pay submit | Spinner stayed 4s after timeout; retry charged twice with zero toast | Buyer likely taps Pay again and gets double-charged silently |

This catches silent dead-ends and UX cliffs that pure number-reconciliation misses.

### Phase 5 — Classify, restore & preserve
- Tie every flaw to `journey step -> subsystem -> oracle`, separating `confirmed bug`, `harness artifact`, and `unconfirmed`. State exact coverage honestly (roads walked, skipped, weakest oracle).
- **Restore** isolated test state and release owned temporary resources (verify cleanup; never broad `git reset` over user work).
- **Preserve:** Record findings in the project's existing ledger (`AUDIT.md` using its IDs, or `findings.md` beside the diary if no ledger exists — never spawn a competing repo-wide ledger). Save compact, self-contained, seeded repros for confirmed bugs in `audit/repros/` (or the run dir), promoting to the normal test suite when appropriate without breaking routine CI on known unresolved bugs. Honor chat-only requests by giving repeatable commands inline. Follow [WORKFLOWS.md](../../WORKFLOWS.md) for authorized follow-on work.

## Output Format

```text
Gauntlet: <system> — <journey> | intensity: <surface | deep:<stations>>
Map: <engine of progress · actors · subsystems · snapshot · isolation>
Surface hit-list: <station — blast-radius · smell → DEEP / skip>
Deep sweeps: <station — population × volume (seed) | oracle (<strength>) → N/N reconciled | findings>
Findings: <ID; step -> subsystem · confirmed bug | harness artifact | unconfirmed · expected vs actual · repro>
Friction log: <path or inline> | Retained: <ledger entries & repro paths>
Coverage: walked <…> | skipped <…> | weakest oracle <…>
Restored: <verified clean | outstanding state>
```

## Worked Instances (Calibration, Not Scope)

Re-run from scratch for any target system; the lesson is the **delta** — different domain, different dominant oracle, identical loop:

- **Instance 1 — Fantasy-sports scoring engine (oracle: re-derive from breakdown):** Spine: draft squad at R32 → transfers → bracket → Final. Deep sweep ran 8 varied managers × 5 round multipliers × bonuses × shoot-outs through real lifecycle primitives (40/40 reconciled) + 1,896 picks across 63 users (0 mismatches). Caught a real missing DB migration at the scoring hand-off; dismissed a bracket "zombie" after proving the harness re-rolled an already-resolved round; friction log caught that scorer failure showed stale scores silently with zero user alert.
- **Instance 2 — E-commerce checkout (oracle: conservation + idempotency):** Spine: browse → cart → checkout → pay → order → receipt (un-mocked cart state). Deep sweep hammered guest/account, coupons, last-unit concurrent race, expired card, network double-tap, partial refund. Asserted `charged == Σ line items`, stock decremented once, idempotent retry charges once, no orphan charges/orders. Caught double-tap double-charge and cart→checkout oversell race.

## Gotchas

- **Impressive-but-hollow sweeps:** Running 1,000 requests and celebrating zero 500s without an independent oracle is a load test, not a proof. Always name the oracle and its strength.
- **Mocking the subsystem under test:** Faking upstream state hides the exact hand-off seam bugs gauntlet exists to catch.
- **Crying wolf on harness bugs:** Always rule out your own seeding, clock-advance, or retry rig before filing a system defect.
- **Invented feelings in `user.md`:** Never present inferred user frustration as observed human research; keep the observation/hypothesis split strict.
- **Wiping repros during restore:** Exclude retained `user.md`, findings, and minimal repros from isolated test-state cleanup.

## Quality Gate

A run passes only if:
1. Isolation + snapshot + verified restore held (or any cleanup remainder is explicitly flagged).
2. The journey ran un-mocked, every deep station names its independent oracle and strength (no oracle → explicitly labeled load test), and failing traces were shrunk + harness-cleared.
3. The friction log strictly separates observed behavior from inferred friction, coverage is stated honestly, and findings/repros landed cleanly without duplicating existing ledgers.
