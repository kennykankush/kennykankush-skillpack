# Devour Collab Mode — Decorrelated Two-Brain Cross-Examination

Read this file **only** when the user explicitly requests `devour collab` (e.g., `/devour collab`, `$devour collab`, or `devour collab src/api`).

Solo devour is one mind. Collab runs two *different* harnesses — chosen from **Codex**, **Claude Code**, and **Antigravity (`agy`)** — over the same scope, because distinct model families have **decorrelated blindspots**. The goal is catching what any single model systematically misses, not raw throughput.

## Roles

- **Conductor (active session):** Does *not* devour. Launches the two brains, mediates written rounds, and merges `MAP.md` as a disinterested judge (a conductor that also devoured defends its own atlas).
- **Two distinct brains (never two of the same harness):**
  - Default from Claude or Codex: **Codex + Claude** (or **Antigravity** if one is unavailable/requested).
  - Default from Antigravity (`agy`): **Antigravity + Codex** (or **Antigravity + Claude**, or 3-way if explicitly requested).
  - Whenever the conductor's own harness acts as a brain, spawn it as a fresh headless process so neither brain is also the judge.

Both brains stay **read-only**. The conductor owns the single repo write (`MAP.md`).

## The Four Written Rounds

Brains never hold a live chat — live back-and-forth causes anchoring and re-correlates blindspots. Each forms a complete independent atlas first, then confronts the peer's citations.

### Round 1 — Independent (Blind)

Write a self-contained `<scratch>/brief.md` outside the repo containing the condensed devour contract, target scope, and required `file:line` citation rule (so each brain works even without this skill loaded). Run both brains in parallel:

```bash
codex exec -s read-only -C <repo> -o <scratch>/atlas-codex.md  "$(cat <scratch>/brief.md)"
claude -p --permission-mode plan "$(cat <scratch>/brief.md)"  > <scratch>/atlas-claude.md
agy -p --mode plan "$(cat <scratch>/brief.md)"                > <scratch>/atlas-agy.md
```

### Round 2 — Critique

Hand each brain the *other's* atlas: *"Re-enter the code and verify. Report (1) what they caught that you missed, (2) claims you believe are wrong with `file:line` proof, and (3) what you now suspect you both missed."*

### Round 3 — Rebuttal

Hand each brain the critique written about its own atlas. Each concedes or defends strictly with `file:line` proof. One critique + rebuttal cycle by default; run another only if genuine standoffs stay open or the user asks.

### Round 4 — Reconcile

Read both atlases and the full exchange, then write the merged `MAP.md` with three explicit layers:
- **Agreed map:** Held by both, or asserted by one and verified by the peer.
- **Resolved:** What the exchange settled, citing the deciding evidence.
- **Contested / Unverified:** Genuine standoffs with both citations side by side (e.g., `Claude: init.ts:40 vs Codex: bootstrap.ts:12 — inspect both`). This is where a human looks first.

Stamp provenance with: `collab devour`, date, `HEAD`, scope, and both harnesses with their model IDs.

## Guardrails

- **Scratch stays outside the repo** (temp/session dir); clean up scratch when done unless asked to keep it.
- **Read-only asymmetry:** Codex read-only sandbox can still execute read-only probes (`grep`, non-mutating tests), while headless `plan` modes in Claude/Antigravity reason without mutating shell probes. If a runtime probe settles a Round-2 standoff, the conductor runs it and feeds the output into Round 3 — note the asymmetry honestly.
- **Cost discipline:** Roughly 2× a solo devour plus exchange; keep opt-in for high-stakes migrations, inherited repos, or pre-audit baselines.
