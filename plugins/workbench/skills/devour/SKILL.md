---
name: devour
description: >-
  Build or refresh a grounded architectural mental model of a codebase — tracing runtime
  flows, implicit invariants, shadow paths, and blast radius — persisted to MAP.md with
  strict revision provenance. Use on "DEVOUR this repo", "map architecture", "devour
  refresh", "devour collab", or before risky refactors and migrations.
---

# Devour — Codebase Mastery Mode

Devour builds real engineering intuition of a codebase — not a tourist summary of directories, but a verified mental model of where things live, how time moves through the system, what unwritten contracts keep it upright, and what breaks when you touch a piece.

## When to use / decline

Use on "DEVOUR this codebase/repo", "deeply understand / onboard to this repo", "map architecture and blast radius", "devour refresh" / "what changed since we last mapped this?", or "devour collab [scope]" (decorrelated two-brain cross-examination).

Decline and route cleanly when:
- **Small local edit with adequate context** — read the few target files directly; don't run a full devour ceremony.
- **Adversarial fragility / bank-logic audit** → `bedrock`.
- **End-to-end stateful journey stress sweep** → `gauntlet`.

## Modes & Boundary

- **Study (default):** Build a grounded atlas from scratch (or scoped to the user's question) and persist to `MAP.md` at repo root.
- **Refresh (`devour refresh`):** Reconcile an existing `MAP.md` against commits and dirty changes since its recorded baseline — never re-stamping unchecked sections as freshly verified.
- **Collab (`devour collab [scope]`):** Runs two *different* harnesses (e.g., Antigravity + Codex, or Codex + Claude) blind over the same scope so decorrelated blindspots cross-examine each other. **Read [references/collab.md](references/collab.md) ONLY when the user explicitly requests `devour collab`.**

**Read-only boundary:** Safe local discovery is fair game (file/symbol search, git history, bounded lint/typecheck/test dry-runs, read-only schema/log/health probes, official library docs). The *only* file devour writes is `MAP.md` at repo root (announced; skip if the user asks for chat-only). Never edit source code, run destructive git/DB commands, mutate auth/remote state, or leave temporary local servers running unattended.

## Study Stance — A Living City

Understand every subsystem across three dimensions:
- **Space:** entrypoints, module boundaries, shared contracts, persistence, integrations, build/CI/deploy surfaces.
- **Time:** boot order, request/UI lifecycles, async jobs, retries, caches, webhooks, migrations, and git churn hotspots.
- **Hidden load:** **Implicit Invariants** (unwritten contracts the code silently relies on without type/test enforcement — ordering rules, dual-write parity, path/regex conventions) and **Shadow / Competing Paths** (half-migrated v1/v2 routes, dead feature flags, duplicate sources of truth that trap future edits).

## Preflight

1. Resolve repo root (`git rev-parse --show-toplevel`), current branch, and dirty working tree (leave unrelated edits untouched).
2. Read existing root context first: `MAP.md` (prior claims to spot-check, not truth), `VISION.md` (stated intent and any adopted system twin), `README`, `AGENTS.md` / `CLAUDE.md` / `GEMINI.md`, and package/build manifests.
3. Ask at most one concise question only if scope or safety boundary is genuinely ambiguous.

## Study Workflow

1. **Surface census & topology:** Map packages, apps, services, tests, scripts, infra, and ignored/generated zones without dumping bulk directory listings. Name real boundaries and explicitly flag leaky ones.
2. **Trace load-bearing runtime routes end to end:** Follow actual code paths (never doc assumptions) using:
   `trigger -> entrypoint -> domain logic -> persistence/external calls -> side effects -> response/UI/log/test`
   Cover the major active paths (boot, primary user/API flows, auth/session, writes, async/schedulers, webhooks/CLI, test execution).
3. **Extract temporal order, implicit invariants & shadow paths:** Map what runs first, what depends on prior state, what is async/cached/retried, which areas churn most in git history, what unwritten assumptions silently hold things together, and where competing v1/v2 or dead codepaths exist.
4. **Map coupling & blast radius:** Build a practical **"if you touch X, inspect Y"** index covering shared types/schemas/validators, auth/permission gates, env vars/flags, public contracts, widely-imported "local" helpers, and exact verification commands.
5. **Run bounded live probes (when high value):** Bounded test/typecheck/route-list/health/read-only-schema/CLI `--help` checks. Capture exact failures rather than hand-waving them — a failed probe is sharp diagnostic evidence.
6. **Synthesize & persist `MAP.md`:** Write the connected atlas to repo-root `MAP.md` (one sitting, weight budget enforced — compress stale detail, never spawn a second map file). Stamp **mode, date, source `HEAD` before writing `MAP.md`, studied scope, dirty paths, and per-area verification dates** (distinguishing code inspection from runtime observation). If `VISION.md` names an adopted system twin, label key layers in both languages (`sessions/ = wards`).

## Refresh Workflow (`devour refresh`)

1. **Recover baseline:** Read `MAP.md`'s recorded revision and scope. Never guess a baseline from file mtime or an arbitrary recent commit; if missing/unreachable, state the limitation and run scoped verification.
2. **Inventory delta:** Diff committed changes from baseline to `HEAD` plus staged, unstaged, and relevant untracked files (record dirty paths separately; never reset/stash/switch branches).
3. **Trace changed consequences & reconcile:** Re-trace affected entrypoints, callers, writes, invariants, and tests — widening scope only when dependencies demand it (explaining why). Separate **newly verified**, **invalidated**, **inherited (not rechecked)**, and **unknown**. Preserve prior provenance on untouched sections; never stamp the whole file as freshly verified.
4. **Probe selectively & report delta:** Run only checks that settle changed claims, update `MAP.md`, and return the concise delta (or hand off via [WORKFLOWS.md](../../WORKFLOWS.md)).

## Atlas Output Shape (`MAP.md` & Chat Synthesis)

```text
Devour Atlas — <repo>

Repo Identity & Provenance:
- stack, real root, major apps/packages
- mode (study|refresh|collab), date, baseline HEAD, dirty scope, per-area verification coverage

Terrain Map:
- subsystems, boundaries (and where they leak), competing/shadow paths

Runtime Routes:
- key flows traced end-to-end with file:line anchors

Temporal Map & Implicit Invariants:
- boot/build/deploy/runtime order, async/caches/retries, git churn hotspots
- unwritten load-bearing contracts that break silently if violated

Blast Radius & Change Playbook:
- "if you touch X, inspect Y" + safe extension points + exact verification commands

Unknowns & Readiness:
- what was not reached or probed, what closes each gap, what changes are now safe vs risky
```

## Gotchas

- **Trusting docs or prior `MAP.md` over code:** READMEs and old maps rot fast. Treat every inherited claim as unverified until spot-checked against real `file:line` paths.
- **Directory-listing theater:** Listing 40 folders proves files were enumerated, not that you know how state moves or what breaks. Cite connected flows with `file:line` references.
- **Missing shadow/v1 paths:** Large repos often contain two auth layers, two routers, or stale helper copies; spotting which one is *actually* wired prevents hours of phantom edits.
- **Silent full-coverage stamps on refresh:** Updating one module and stamping the whole `MAP.md` with today's date manufactures false confidence. Keep per-area dates honest.
- **Reading forever without checkpointing:** On massive repos, send short progress updates and checkpoint a partial `MAP.md` with honest `Unknowns` rather than burning context without synthesizing.

## Quality Gate

Declare the repo (or refresh scope) devoured only when you can answer with `file:line` evidence:
1. Where execution starts and how primary actions move through UI/API, domain logic, state/caches, and side effects.
2. Which implicit invariants and shadow paths could ambush a change.
3. Exact blast radius ("touch X → inspect Y"), safe extension points, and verification commands.
4. Honest provenance, what live probes proved/failed, and what remains unverified (plus baseline/invalidated/inherited separation on refresh).

If any of these rests on guesswork, report the codebase as **partially devoured** and list the exact next probes.
