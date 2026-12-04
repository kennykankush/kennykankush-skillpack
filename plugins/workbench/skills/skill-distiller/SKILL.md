---
name: skill-distiller
description: >-
  Distill a proven workflow, repeated agent behavior, or thinking mode into a lean,
  cross-runtime Agent Skill (SKILL.md) without overfitting one project. Use when the
  user wants to "skillify" a process, capture a reasoning mode that worked, or upgrade
  a skillpack skill for Antigravity, Claude Code, Codex, and .agents hosts.
---

# Skill Distiller — Workflow & Thinking Mode to Reusable Skill

Turn a battle-tested interaction pattern into a portable, high-ROI Agent Skill (`SKILL.md`). The job is not to archive a chat transcript into markdown; it is to extract the non-obvious lens, failure guards, and execution contracts that reliably raise agent performance across future tasks and runtimes.

## When to use / decline

Use when the user asks to "skillify this", "make this into a skill", "distill what worked", "capture this way of thinking", or update/elevate an existing skill in a plugin or `.agents/skills/`.

Decline (and just execute the task normally) when the user only needs a one-time answer, or when the workflow has not yet succeeded on a real task — discuss foundations first rather than freezing untested speculation.

## Empirical Principles (Why This Shape Wins)

1. **Failure-grounded genesis.** Start from observed failures, user corrections, real transcripts, and domain gotchas — never from generic LLM priors. Skills generated blind from general model knowledge consistently underperform having no skill at all, because they encode obvious defaults while missing real traps.
2. **Explain the *why*, skip the shouting.** Frontier reasoning models respond better to calm, outcome-first directives backed by reasoning (*"do X because Y causes Z"*) than to ALL-CAPS `CRITICAL`/`ALWAYS`/`NEVER` walls or long negative checklists, which induce overtriggering, compliance loops, and overthinking.
3. **Standard-length sweet spot (`~6–14 KB`, hard ceiling `< 18 KB`).** Concise, focused procedural and cognitive skills outperform exhaustive documentation bundles by wide margins — and stay safely clear of Antigravity's `24,000`-byte bottom-truncation cliff.
4. **Effort-safe progressive disclosure.** Inline the top **3–5 worst footguns directly inside `SKILL.md` (`## Gotchas`)** so low-effort models catch them without extra reads. Offload *only* **1–3 explicitly gated secondary paths** to shallow 1-level `references/` files (*"Read `references/X.md` only when Y"*), preventing high-effort models from burning tool loops reading dozens of pointer files.
5. **Eviction-safe descriptions (`~220–380 chars`).** Frontmatter `description` is loaded on every turn across every runtime, and harnesses with aggregate customization budgets (e.g., Antigravity's 20k-token cap) evict the *largest* entries first to name-only. Keep descriptions third-person, imperative (*"Use when..."*), pushy on user intent, and free of body-only implementation trivia.
6. **Asymmetric chaining.** Distinguish **user-invoked ceremonies** (heavy or side-effect workflows; consider `disable-model-invocation: true` where supported) from **model-invoked capabilities**. A user-invoked skill may call a model-invoked skill, but never silently chain one user-invoked ceremony into another.

## Preflight

Before writing files, settle only what is genuinely unclear:

- **Archetype:** **Procedure / Workflow** (executes a task) or **Thinking-Mode / Voice** (installs a reasoning lens and conversational texture — here the *feel* is the spec).
- **Destination:** Narrowest natural home — `workbench` (meta-agent workflows, research, memory, prompt/skill craft, reasoning modes), `videos` (preproduction/storyboards), `hats` (operating roles), `extra` (personal utilities), or repo-local `.agents/skills/`.
- **Boundaries & worst failure:** What the skill owns, what it explicitly hands off, its single worst failure mode, and the concrete defense built into the skill itself.
- **Host coupling:** Pure-reasoning skills are host-agnostic by default; add host-specific paths or manifests only when the skill physically touches runtime directories or tools.

## Two Lean Archetypes (State Each Rule Once)

Eliminate 3×–4× repetition across `Posture`, `Hard Rules`, `Guardrails`, `Quality Gate`, and `What Not To Do`. Put prohibitions inside `## Gotchas` with the *why*, and put falsifiable pass criteria inside `## Quality Gate`.

### Procedure / Workflow Skill

```text
---
name: <kebab-case-matching-folder>
description: <~220-380 chars; third-person imperative; user intent + triggers>
compatibility: <optional; only if external binaries/OS are required>
---

# <Title>
<1 short paragraph: job definition & core invariant.>

## When to use / decline         # escape hatch + sibling handoffs
## Workflow                      # match specificity to fragility; clear defaults
## Output & artifacts            # concrete template + shared repo homes touched
## Gotchas                       # top 3-5 real footguns + WHY they bite
## Quality Gate                  # falsifiable pass test + redo trigger
```

### Thinking-Mode / Voice Skill

```text
---
name: <kebab-case-matching-folder>
description: <~220-380 chars; third-person imperative; user intent + triggers>
---

# <Title>
<1-2 short paragraphs: the cognitive lens and what it produces.>

## The Feel (This IS the Spec)   # voice, cadence, character, behavioral texture
## When to proc / decline        # runtime escape hatch + sibling boundaries
## The Moves                     # palette of moves, not a forced march
## Worked Instances              # 2+ maximally-different cases (calibration, not scope)
## Gotchas                       # skill's own worst failure modes + defenses
## Quality Gate                  # falsifiable: produced X, else redo
## Lineage (Hidden Bones)        # depth for the agent; never recited at runtime
```

## Avoiding Overfit & Grounding Scripts

- **Triangulate with 2+ distant instances:** One worked example teaches memorization; two cases that differ in *both subject and frame* force generalization from the delta. Strip one-off repo names, personal paths, and private metrics unless the skill is explicitly project-scoped.
- **Ground bundled scripts (`scripts/`):** When transcripts show agents repeatedly writing the same helper logic, bundle a tested, non-interactive script (zero TTY prompts, concise `--help`, JSON stdout vs. stderr diagnostics, bounded output or `--output` flag, meaningful exit codes, idempotency). Document its **exact return schema, edge limits, and required next action** in `SKILL.md` so the agent knows what to do with what the script returns.
- **Declare network egress plainly:** If a skill instructs the agent to fetch URLs, call external APIs, or query live web/X/MCP sources, state that outbound access explicitly in `SKILL.md` before first publish so security audits and users face zero surprises.

## The Four Distillation Gates (Before Committing)

1. **The Subtraction Gate (Zero-Delta Cut):** Read every paragraph and ask: *"Would a 2026 frontier model already get this right without being told?"* Delete textbook glossaries, generic engineering advice, and duplicated rules. Every remaining line must measurably steer behavior.
2. **Sibling Trigger-Collision Diff:** Check the new `description` against sibling skills in the same plugin. Resolve overlapping trigger phrases and verify near-miss boundaries (queries that share keywords but belong to a sibling).
3. **Adversarial Loophole Dry-Run (TDD Pressure Check):** Test the draft mentally — or via a cold subagent when available — against a realistic pressure prompt: *"How could a hurried agent obey every literal word of this skill and still ship mediocre work?"* Patch the loophole before finalizing. For high-stakes skills, track trigger precision/recall on realistic positive + near-miss negative prompts and compare outputs against a baseline or previous snapshot.
4. **Repo & Spec Validation:** Update affected plugin READMEs, `WORKFLOWS.md`, and manifests when wiring into a pack. Run `git diff --check`, repo validators (e.g., `scripts/check-versions.py`), and `agy plugin validate` when installed. Leave unrelated dirty files untouched.

## Updating & Pruning Existing Skills

When elevating an existing skill:

- **Preserve the overarching mission and voice** — never sterilize a skill's living character while trimming bloat.
- **Prune sediment ("kill no-ops")** — actively delete legacy scaffolding that older models needed and modern models handle natively.
- **Capture real failure traces** — fold recurring user corrections into `## Gotchas` rather than appending one-off patches to the workflow.

## Gotchas

- **Synthetic skill inflation:** Drafting a skill without observing real failures produces polished platitudes that add token overhead and hurt pass rates. Always mine real transcripts, corrections, or failure modes first.
- **Reference explosion:** Splitting rules across 10–30 tiny `references/` files causes low-effort runs to skip them and high-effort runs to time out crawling them. Keep core footguns inline and cap gated references to 1–3 files.
- **Template rigidity:** Forcing a numbered workflow template onto a thinking-mode skill destroys the exact conversational chemistry it exists to create.
- **Stale personal residue:** Private paths, company names, or personal stats accidentally copied from the origin chat poison public skills and anchor future runs wrongly.

## Quality Gate

A distilled skill passes only if:

1. Its `description` is `~220–380` chars (strictly `<= 1,024`), third-person imperative, and collision-free against sibling skills.
2. Every section survived the Subtraction Gate (no textbook filler, no 3× repeated rules, body comfortably under `18 KB` / `24,000`-byte hard limit).
3. Top failure traps are inlined in `## Gotchas`, any `references/` files are shallow and explicitly gated, and any outbound network calls or script return contracts are explicitly stated.
4. Its own Quality Gate is falsifiable with a redo trigger, and validation commands (`check-versions.py`, `agy plugin validate`, `git diff --check`) pass cleanly.

If a cold reader cannot spot what this skill changes over zero-shot prompting within 15 seconds, prune and sharpen before shipping.
