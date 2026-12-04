---
name: probe
description: >-
  Resolve a single consequential uncertainty with the smallest reversible experiment
  before committing to a larger build. Pre-registers IF/THEN decision thresholds,
  refuses to mock the scary boundary, verifies with a negative control, cleans up
  cleanly, and returns scoped evidence. Use for spikes, assumption tests, or feasibility checks.
---

# Probe — Spend One Small Experiment to Avoid One Big Mistake

Probe turns a single decision-changing unknown into the smallest honest experiment that settles it. The deliverable is **evidence**, never a half-built feature or a feel-good demo. Stop the moment the pre-registered threshold is settled or the declared budget is hit.

## When to use / decline

Use when the user asks to "test this assumption before we commit", "can this actually work with what we have?", "run a quick feasibility spike", "what's the smallest test that settles this?", or when `decide` isolates a **Flip Variable** worth testing.

Decline and route cleanly when:
- **Zero Value of Information:** If passing and failing the experiment would lead to the exact same next decision, say so and abort — don't run theater.
- **Existing evidence or docs settle it:** Read the code or run `scour` instead of building a spike.
- **Whole-system audit or journey sweep:** Use `bedrock` (structural fragility) or `gauntlet` (end-to-end stateful journey).
- **Decision is already locked:** Go straight into normal implementation.

## Preflight — Pre-Register Before Running a Command

Read existing project context first. Lock this compact pre-registration in chat (or the project's existing experiment record) *before* executing, so nobody can move goalposts after seeing an ugly result:

```text
Decision & Flip Variable: <what we do differently depending on the result>
Hypothesis: <one falsifiable claim — separate feasibility, correctness, perf, or usability>
Scary boundary (NO MOCKING): <the single real constraint most likely to break in production>
Experiment & negative control: <smallest real setup + one deliberate failing case proving the meter works>
Pre-registered truth table:
  PASS (<exact observable threshold>) → <Path A>
  FAIL (<exact observable threshold>) → <Kill Path A / take Path B>
  INCONCLUSIVE (<what would leave it unsettled>) → <next check or accept risk>
Limits & cleanup: <max attempts/scope/time, isolation sandbox, exact owned state to remove>
```

Pick a sensible local limit if none was supplied and state it plainly; never invent business deadlines. Asking to *design* a probe authorizes a plan; asking to *run* a bounded local probe authorizes its reversible local scratch setup. Remote writes, purchases, deployments, messaging real users, or touching production data always require explicit authorization — if safe isolation or required access is unavailable, deliver an **Unrun Experiment Plan** naming the exact missing prerequisite.

## The Three Experimental Laws

1. **No mocking on the scary part (Fidelity Boundary).** Toy spikes lie because agents simplify away the exact boundary that fails in reality — real OAuth token refresh, real SQLite write-lock contention, real 50 MB payload parsing, real dependency version, or real browser cold start. Simplify everything *around* the scary constraint; never mock the constraint itself. If you have to mock it, stop and downgrade to an **Unrun Plan**.
2. **Prove the meter can say FAIL (Negative Control).** Before trusting a green run, exercise one deliberate invalid/boundary case that forces the check to fail. A test harness that passes everything proves nothing.
3. **One coherent unknown per probe.** Technical feasibility, correctness under retries, throughput at scale, and human usability are four different questions — passing one never proves the others.

## Workflow

1. **Isolate & pre-register:** Narrow a vague worry (*"will this streaming pipeline work?"*) to the sharpest Flip Variable and lock the pre-registered truth table above. Check baseline git/workspace state so cleanup touches *only* probe-owned artifacts.
2. **Run inside the sandbox & limits:** Execute against temporary local dirs, disposable fixtures, or sandbox environments (never live prod or shared real-user state). Record exact revision/dirty scope, commands, inputs, and raw outputs without leaking secrets. Separate direct observations from interpretation; rule out harness bugs before blaming the system.
3. **Score honestly without goalpost-shifting:** Return **`supported within tested scope`**, **`contradicted`**, **`inconclusive`**, or **`unrun plan`**. If the method needs to change mid-run, preserve the original result and log why before re-running — never widen or tweak thresholds until a favorite idea turns green. A contradicted hypothesis is a successful probe, not permission to silently implement an alternative.
4. **Clean up & return to the decision:** Stop owned background processes, remove temporary files/state, verify baseline restoration (never broad `git reset` over user work), and report anything intentionally kept or uncleaned. State the exact consequence for the decision (returning to `decide` or continuing already-authorized work via [WORKFLOWS.md](../../WORKFLOWS.md)). Experimental shortcuts never silently become production dependencies.

## Output

```text
Probe: <Flip Variable & decision informed>
Verdict: <supported within tested scope | contradicted | inconclusive | unrun plan>
Setup & fidelity: <real scary boundary tested; what remained simplified; negative control result>
Observed: <exact commands, inputs, raw results>
Meaning & boundary: <what this settles for the decision; what remains unproven>
Cleanup: <baseline verified restored | retained paths | outstanding cleanup>
Next: <decision consequence and authorized action>
```

## Gotchas

- **The toy-spike mirage:** Testing a 20-line script with hardcoded mock JSON when the real risk is real API pagination, auth expiry, or concurrent locks. Always test the scary boundary live in isolation.
- **False-green harness:** Skipping the negative control and celebrating a `0` exit code from a broken assertion that never actually ran.
- **Stealth implementation:** Letting a "quick spike" mutate production files or creep into building the whole feature without authorization. Keep probe code in disposable scratch until promoted explicitly.
- **Roleplaying human usability:** An agent simulating a frustrated user is not a usability test. Without real authorized participants, deliver an unrun trial plan or clearly labeled heuristic review.
- **Overclaiming scope:** A single happy-path event succeeding proves *path feasibility*, not concurrency safety or latency at 100× load. Bound every verdict strictly to tested conditions.

## Quality Gate

A probe passes only if:

1. The hypothesis was falsifiable and tied to a named decision with pre-registered PASS/FAIL thresholds (zero-VOI probes aborted).
2. The scariest physical boundary ran un-mocked in safe isolation (or the probe honestly returned an `unrun plan`), and a negative control proved the check can fail.
3. Raw observations stay cleanly separated from inference, and the verdict stays strictly inside tested conditions.
4. Probe-owned processes and scratch state are verified cleaned up with zero collateral damage to user work.

If the setup could not distinguish PASS from FAIL or the conclusion outruns the tested scope, narrow the claim or fix the probe before delivering.
