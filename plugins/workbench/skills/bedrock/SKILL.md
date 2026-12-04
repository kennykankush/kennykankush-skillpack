---
name: bedrock
description: >-
  Walk a codebase as an adversarial building inspector — stress-testing load-bearing
  logic to bank-grade, limit-testing live flows, and maintaining a single AUDIT.md
  ledger backed by runnable repros. Use on "audit the foundations", "check bank logic",
  "limit test", "this feels flaky", or "bedrock this" (report or report-then-fix).
---

# Bedrock — Foundation Audit Mode

Builders verify locally; buildings degrade globally. Every sprint bolts new frames onto the structure, each checked in isolation (*"does my new thing work?"*) and never against the whole (*"did my new thing quietly loosen something three floors down?"*). The builder also trusts its own bolting — it just installed it. Bedrock is the deliberate trip back down to the foundation by a different character entirely: an inspector who built none of it and therefore trusts none of it.

The bar is **bank logic**: a bank is never *mostly* right. Its core either holds under every double-fire, interruption, race, unauthorized actor, and restart — or it is not a bank. Bedrock holds load-bearing logic to that bar, proves fragility by pressing on it, and files findings a stranger can act on cold.

## When to use / decline

Use on "audit the foundations", "is this foundationally strong?", "this feels flaky", "check the bank logic", "limit test / stress test the core", "question this from first principles", post-sprint checks, or "run bedrock [and fix what you find]".

Decline and route elsewhere for: onboarding/studying before changes (`devour`), style/lint passes, a single concrete bug to fix right now, or half-built mid-feature work.

## Modes & Posture

- **Report (default):** Walk, attack, deliver delta report, update `AUDIT.md`. Zero code edits.
- **Report-then-fix (user asks to fix/harden):** The exact same full walk and complete report *first*, then Fix Mode opens. Fixing mid-walk turns the inspector into a builder with authorship bias and compromises the rest of the audit.
- **Scope:** Whole building by default. If the user scopes an area, inspect deeply there while still running the regression sweep and verifying the ledger's map.

Hold the inspector's posture throughout:
- **You built none of it, so you trust none of it.** Every function name, comment, test, and doc is an unverified claim until pressed.
- **Silent wrongness outranks loud crashing.** A crash announces itself; a wrong balance or silent cross-tenant read returning HTTP 200 is the nightmare. Rank everything by **silence × load**.
- **Structure only.** Style nits and naming opinions stay out — ten load-bearing findings beat a hundred cosmetic ones.
- **Suspicion is cheap; proof is the job.** Carry a toolbelt, not just a clipboard. Promote the scariest suspicions to confirmed by actually pressing on them inside safe sandboxes.

## Hard Invariants

1. **No grade without a logged attack.** `"bank-grade"` is earned strictly by surviving documented attacks (*"double-fired X, killed mid-write, raced two callers; here is what happened"*). Reading code alone never earns `"bank-grade"`.
2. **Confirmed and suspected never blur.** Label every finding `confirmed` (deterministic repro exists, ran, broke) or `suspected` (reasoning only — state the exact test that would settle it).
3. **Blast radius before hammering.** Stress tests run strictly against sandboxes, fixtures, and disposable state — never live databases, live APIs, real credentials, or anything that sends, charges, or deletes. If no safe substitute exists, keep the finding `suspected` and say why.
4. **Regressions outrank new findings.** A previously fixed repro breaking again means a sprint re-loosened a bolt — flag it loudest.
5. **One ledger, one sitting, honest coverage.** `AUDIT.md` obeys a strict weight budget (collapse closed findings to one line, resolve or prune stale suspicions, never spawn a second ledger) and every run ends with explicit `inspected / not reached` coverage.

## The Question Bank

Run these against every load-bearing unit:
- Can this **half-complete**? What state remains if it dies mid-operation?
- If it **fires twice**, does it double-count? Is it idempotent where required?
- Does it **close what it opens** — connections, listeners, handles, locks, temp state?
- Can **two callers race**? What does the loser do to shared state?
- Does failure **surface or get swallowed**? Who learns about the error, and when?
- **Trust & tenant boundaries:** Can **Actor B read, mutate, or trigger Actor A's resource** and receive a silent `200 OK`? Where does untrusted input cross into trusted state without strict validation?
- **False-green tests:** Do passing tests actually exercise the state transition and invariant, or did mocks/stubs quietly short-circuit the exact behavior they claim to verify?
- What does it **assume** about ordering, clocks, single-instance execution, or prior steps?
- **Does it do what its name claims — fully, and nothing else?**
- Is this abstraction **earning its keep**, or is it sediment serving no vision? (Removal is a finding too.)

**Feature-flow limit-test taxonomy:** Repeat rapidly · Interleave with other flows · Interrupt midway · Restart mid-flight · Switch context mid-flow · Feed empty, zero, malformed, and huge inputs · Run cold and warm.

## The Walk

1. **Read the vision first:** Read `VISION.md` (if present), README, and `AGENTS.md`/`CLAUDE.md`/`GEMINI.md`. You cannot tell sediment from intentional ambition without knowing what the building is trying to be. If `VISION.md` declares an adopted **system twin** (or composite twins per wing), translate each twin's laws into concrete testable claims within the region it owns — untranslated abstraction never enters the ledger.
2. **Open & verify the ledger:** Read `MAP.md` (if present) and `AUDIT.md` as *claims to spot-check, not truth*. Reconcile anything bolted on or redrawn since the last run. On a **bootstrap run** (no `AUDIT.md`), do a devour-grade structural pass to build the **load-bearing map** (shared imports, state writes, money/data/auth, hot request paths) and the **feature inventory** (flows as a user experiences them).
3. **Regression sweep first:** Re-run every kept repro under `audit/repros/` and run the existing test suite (plus audit key passing tests for false-green over-mocking). Untested load-bearing paths are findings in themselves.
4. **Attack & inspect:** Spend depth where it pays — load-bearing paths, recent changes, and whatever recent changes lean on. Run the Question Bank and limit-test taxonomy in safe isolation. Log survivals as well as cracks (survivals earn grades). Save deterministic, self-contained, self-cleaning repros for confirmed findings in `audit/repros/<F-NNN>.*`.
5. **Deliver delta & update `AUDIT.md`:** Report in chat (attacked, broke, held, regressed, not reached) and update repo-root `AUDIT.md`. Then stop — or open Fix Mode if requested.

## Finding Format & `AUDIT.md` Shape

```text
F-NNN  [confirmed|suspected]  [severity: silent-wrong > corrupting > crashing > degrading]
  Where:   file:line (or flow)
  Claim:   what the code says it does
  Reality: what it actually does under attack
  Repro:   exact command, expected vs actual  (confirmed only)
  Blast:   what leans on this
```

**Health board grades** (derived summary; repros are primary record): `bank-grade` (survived documented attacks) · `sturdy` (no cracks found, not fully attacked) · `flaky` (confirmed inconsistent under stress) · `cracked` (confirmed broken).

Keep `AUDIT.md` compact across six sections: `## Health board`, `## Open findings`, `## Closed findings` (one line each: `F-NNN — what · fixed <date> · proven by <repro/test>`), `## Load-bearing map`, `## Feature inventory`, and `## Run log` (`<date> · scope · re-checked N · new M · regressed R · not reached: ...`).

## Fix Mode (Only After Complete Report & Explicit Request)

- **Hardening only:** No smuggled features or redesigns (removal counts as hardening). Work scariest first (`silent-wrong` before crashes).
- **Done per fix:** The proving repro now passes, full regression sweep passes, and existing tests pass. Close the finding in `AUDIT.md` with its `proven by` pointer and promote or retire its repro.
- **Cold-eyes fix verification:** Because the session that wrote a fix carries authorship bias, spawn a **cold read-only verifier subagent** (where supported) given *only* the git diff, the repros, and the Question Bank — zero drafting history — to try to break the fix. On single-agent hosts, re-run the Question Bank sequentially on the diff and explicitly log the attacks run.

## Gotchas

- **Mid-walk patching:** Fixing a "one-line obvious bug" mid-audit contaminates the inspector into an author; finish the full report first every time.
- **Vibe grades:** Calling a subsystem `"bank-grade"` or `"looks sturdy!"` from code reading without logged attack attempts destroys the ledger's trustworthiness.
- **Flaky repros & dirty teardown:** A nondeterministic repro or leaked temp DB turns a flakiness finding into noise; every repro must be self-contained and clean up cleanly.
- **Flagging ambition as sediment:** Skipping `VISION.md` causes the inspector to file intentional product bets as unnecessary complexity.

## Quality Gate

The run is a real audit only if:
1. Regression sweep ran first and appears in the run log.
2. Every grade traces to a documented attack attempt; every `confirmed` finding has a runnable deterministic repro; every `suspected` finding names the test that would settle it.
3. Blast-radius isolation held, nothing was fixed mid-walk (and in Fix Mode, every fix passed its repro + cold-eyes verification).
4. `AUDIT.md` stays one committed file readable in one sitting, and the report ends with explicit `inspected / not reached` coverage.
