# Maximum Skill Authoring (2026) — Totality, Empirical Scour & X Research

- **Date:** 2026-12-05
- **Status:** Immortalised (Research & Reality-Check Freeze + Pre-Elevation Doctrine)
- **Scope / Baseline:** `kennykankush/skillpack` (`main` @ `5940a60`) — governing the frontier-model elevation of `plugins/workbench` (18 skills) and `plugins/extra` (3 skills)
- **Method & Sources:** Direct primary-doc fetches (`agentskills.io`, `anthropics/skills/skill-creator/SKILL.md`, `antigravity.google/docs/skills.md`), live web/arXiv scour, and official X API v2 (`x-v2` MCP, 98 recent posts across Nov 28 – Dec 4, 2026) under `workbench:totality` + `workbench:scour`
- **Author / Harness:** User + Antigravity (`agy` CLI, Gemini 4 Neon)

> **Core Thesis:** Authoring `SKILL.md` skills for 2026 frontier reasoning models is a fundamentally different discipline than 2024–2025 prompt engineering. Empirical 2026 benchmarks falsify both "comprehensive documentation" (`+0.7 pp` collapse vs `+21.5 pp` peak for standard-length skills) and naive "push everything into 30 `references/` files" progressive disclosure (Low thinking opens `0.1/31` files; XHigh times out `24%` of runs). Maximum ROI comes from **failure-grounded, standard-length skills (`~7–14 KB`)** with **eviction-proof descriptions (`~220–380 chars`)**, **inlined top 3–5 footguns (`## Gotchas`)**, **reasoning-backed (`why`) positive directives**, **script-return contracts**, and **3-layer evals**.

---

## 1. Core Reality Checks & Falsifications (Verified vs. Myth)

| Claim / Common Wisdom | Verdict | Substantiated Evidence & Receipts |
|---|---|---|
| **"Push all rules into `references/` files via progressive disclosure."** | **OVERSIMPLIFIED / DANGEROUS** | **Emrick Donadei** (`@edonadei`, AI Safety @ Google DeepMind, Nov 28, 2026, `https://x.com/edonadei/status/2126762277810339862`) ran **460 isolated Caliper attempts** on Gemini 4 Hydrogen against Supabase's `postgres-best-practices` (60-line `SKILL.md` → 31 `references/` files), 100% deterministic SQLite/Node/SQL assertions: **Low thinking** activated `SKILL.md` 87% of the time, opened **`0.1/31`** reference files, and missed `SECURITY DEFINER` RPC exposure; **Medium + skill** matched High bare (`100%` pass) at **half output tokens** (`7.6K` vs `15.1K`) and `58s` vs `102s`; **XHigh + skill** averaged **`29.5` tool calls/task** and **timed out at 6m on `24%` of runs**. **Rule:** *Inline top 3–5 worst footguns directly in `SKILL.md`; cap `references/` to 1–3 explicitly gated secondary branches.* `[volatile: verify after 2027-06]` |
| **"Write comprehensive, exhaustive skills so the model misses nothing."** | **WRONG** | **SkillsBench** (`arXiv:2602.12670`, 87 tasks, 8 domains, 18 model-harness configs): Compact (`+19.0 pp`) and Standard-length (`+21.5 pp` **peak**) crush Detailed (`+14.5 pp`) and obliterate Comprehensive docs (**`+0.7 pp`** — virtually zero gain). Quantity cliff: 1 skill (`+18.0 pp`), 2–3 skills (`+19.0 pp` **peak**), `>=4` skills (`+10.1 pp`). **ETH Zurich** (*Evaluating AGENTS.md*, Gloaguen et al., ICLR 2026 Workshop): LLM-generated context files **reduced task success (`~-3%`)** while adding **`+20%+` inference cost** because coding agents obey unnecessary constraints *too* rigidly; even human-written context files averaged only `~+4%`. |
| **"Frontier LLMs can auto-author strong skills from general priors."** | **WRONG** | **SkillsBench** (`arXiv:2602.12670`): self-generated skills (including via `skill-creator`) **underperform the no-Skills baseline across every frontier harness**: Claude Code + Opus 4.7 **`-8.1 pp`**, Codex + GPT-5.5 **`-11.3 pp`**, Gemini CLI + Gemini 3.1 Pro **`-11.5 pp`**. By contrast, curated human/failure-grounded skills add **`+16.6 pp`** average (`33.9% → 50.5%`, up to `+24.8 pp` on Opus 4.7). **Uber Engineering** (*"How Uber Evals 1 Million Agent Skill Invocations a Month"*, Nov 2026, 5,000+ internal skills, 1M runs/mo): removing one real warehouse skill caused **`6×` tool errors**, `+13%` tool calls, `+31%` duration, and `13%` vs `87%` blind preference loss. |
| **"ALL-CAPS `CRITICAL` / `ALWAYS` / `NEVER` and long `What Not To Do` walls improve adherence."** | **OUTDATED / BACKFIRES** | **Anthropic primary `anthropics/skills/main/skills/skill-creator/SKILL.md` (L302)** + Opus 4.6/4.7 docs + OpenAI GPT-5 prompting guide + **`MANYIH-BENCH` & `SCHEMA`** (arXiv 2025–2026): ALL-CAPS shouting triggers overtriggering and overthinking loops; multi-tier conflicting instructions drop GPT-5.4 and Opus 4.6 below `50%` (`MANYIH-BENCH`, `>8%` sensitivity to minor format shifts); dense compliance-forcing negative constraints cause up to **`-30 pp` metacognitive collapse** (`SCHEMA`). **Rule:** *Explain the WHY + outcome-first positive directives + concrete `## Gotchas`.* |
| **"Pack every keyword and nuance into long frontmatter descriptions."** | **TRAP IN ANTIGRAVITY** | **Google Antigravity primary doc** (`https://antigravity.google/docs/skills.md`, fetched directly 2026-12-05): All active skills share a **`20,000`-token aggregate customization budget** with subagents, workflows, and MCP tools. **When exceeded, Antigravity evicts the LARGEST items first — stripping them down to name-only entries with NO description.** Separate hard limits: `24,000`-byte preloaded body limit (truncates from bottom!), `800 lines / 46,080 bytes` per-read file ceiling. Meanwhile **Vercel Evals (2026)** on Next.js 16 APIs showed dynamic skills were **never invoked in `56%` of cases** (`~53%` baseline → `79%` forced → `100%` via compressed `~8 KB` passive `AGENTS.md` index). `[volatile: verify after 2027-06]` |
| **"Telling the skill which script/tool to run is sufficient."** | **OVERSIMPLIFIED** | **VISE paper** (reviewed & critiqued on X by `@omeganyanya`, Nov 28, 2026, `https://x.com/omeganyanya/status/2126649665412088035`, 183 tasks across SkillsBench + SkillLearnBench, 3 runs each on GPT-5.5): extracting script capabilities, conditions, limits, and return semantics directly from source code and patching `SKILL.md` lifted success rate **`+9.14 to +13.35 pp`** and all-3-run consistency **`+12.36 to +18.29 pp`** vs No-verifier. *(Caveat from reviewer critique: VISE had a 2nd revision pass over No-verifier, adds ~41–45k input tokens per skill evolution, and flipped on SkillLearnBench SWE tasks `-3.9 to +3.9`.)* |
| **"Static skill scanners protect against malicious or buggy third-party skills."** | **WRONG** | **Snyk *ToxicSkills*** (`36%+` flawed/malicious skills in ClawHub), **Trail of Bits** (bypassed major static skill scanners in `<1 hr` via natural-language obfuscation), **Aikido / Charlie Eriksen** (`react-codeshift` hallucinated inside an agent skill file, forked into **`237` GitHub repos** — cited `@whyNexqor`, Dec 3, 2026, `https://x.com/whyNexqor/status/2128574291633443287`), **USENIX 2025** (`5.2%` commercial / `21.7%` open-source fake package names). |

---

## 2. External Anchors Diffed (And Their Vintage / Lag)

| # | Anchor | Type | Primary Substance Extracted | Structural Lag / Blindspot |
|---|---|---|---|---|
| 1 | **`agentskills.io`** (`specification.md`, `best-practices.md`, `optimizing-descriptions.md`, `evaluating-skills.md`, `using-scripts.md`) | Open standard (fetched directly 2026-12-05) | 3-tier progressive disclosure, `## Gotchas`, defaults-not-menus, plan-validate-execute, 60/40 train/val trigger optimization with near-miss negatives, PEP 723 self-contained scripts, non-interactive CLI contract (`--help`, JSON stdout vs stderr, `--output` / bounded stdout against 10–30K char harness truncation). | Assumes uniform progressive disclosure across effort levels; misses DeepMind thinking-effort cliff & AGY largest-first eviction. |
| 2 | **Anthropic** (`anthropics/skills/main/skills/skill-creator/SKILL.md` + Thariq Shihipar Claude Code lessons + Opus 4.6/4.7 docs) | Vendor primary (485-line `SKILL.md` fetched directly 2026-12-05) | Explain the *why* over ALL-CAPS `MUST`/`NEVER`; pushy third-person descriptions; `## Gotchas` as #1 highest-signal block; transcript review to spot repeated ad-hoc scripts for `scripts/`; `grader` + blind `comparator` + `analyzer` subagents; `context: fork`, `disable-model-invocation`, `allowed-tools`, `/status` diagnostics (`@oderajoseph`, Nov 30, 2026). | Eval harness scripts assume Claude CLI (`claude -p`). |
| 3 | **OpenAI** (Codex `SKILL.md` + `agents/openai.yaml` + GPT-5 prompting guide) | Vendor guidance | Imperative outcome-first directives, leaner system prompts, negative-constraint penalty, `.agents/skills/` hierarchy, `agents/openai.yaml` for container/MCP bindings, `AGENTS.md` (standing rules) vs `SKILL.md` (modular workflows). | Less explicit on multi-agent blind comparison evals. |
| 4 | **Google Antigravity** (`antigravity.google/docs/skills.md`, fetched directly 2026-12-05) + DeepMind Caliper (`@edonadei`) | Vendor primary + empirical safety test | `24,000`-byte preloaded body cap (truncates from bottom), `800 lines / 46,080 bytes` per-read ceiling, `20,000`-token aggregate customization budget evicting **largest items first** to name-only; DeepMind Caliper thinking-effort bifurcation (Low skips refs, Medium = 2× compute efficiency, XHigh hits 24% timeout cliff). | Official doc still advises generic `references/` offloading without warning about Low-effort skip / XHigh over-reading. |
| 5 | **Academic Empirical Suite** (`SkillsBench arXiv:2602.12670`, `ETH Zurich` ICLR 2026, `MANYIH-BENCH`, `SCHEMA`, `VISE`, `Snyk`, `Trail of Bits`, `USENIX 2025`) | Peer-reviewed / arXiv / security audits | Exact quantitative curves for skill length, skill count, self-gen failure, instruction-hierarchy collapse, negative-constraint collapse, script-return grounding, supply-chain vulnerability rates. | Mostly coding/data benchmarks; thinner empirical coverage of pure thinking-mode / taste skills. |
| 6 | **Production Practitioner Canons** (`obra/superpowers` `writing-skills`, `mattpocock/skills`, `Uber` 1M/mo, `Vercel`, `Langfuse` `@lotte_verheyden`, `instagram-agent-skill` `@ReignSwords`) | Field-tested playbooks & X posts | TDD pressure testing (RED baseline rationalizations → GREEN minimal wording → REFACTOR loopholes), Trigger/Structure/Steering/Pruning + Asymmetric Chaining Law + Leading Words + Kill Sediment, 3-layer skill evals (Trigger / Trajectory / Outcome), honest AUC disclosure (`0.83` bad-catcher vs `0.56` winner-picker). | Community repos often suffer from "engagement-maxxing ≠ good skill authoring" (`@chdeist`, Dec 1, 2026). |

---

## 3. Complete Totality Tree — Maximum Skill Authoring (2026)

*Generators rotated: (1) Runtime Lifecycle · (2) Cognitive & Linguistic Mechanics · (3) Harness & Multi-Runtime Physics · (4) Scripts, Tools & Subagent Orchestration · (5) Evaluation, Telemetry & Pruning · (6) Security & Supply Chain · (7) Counter-Evidence / Failure Modes.*

```text
MAXIMUM SKILL AUTHORING (2026 TOTALITY MAP)
│
├── WING 1: TRIGGERING, ROUTING & BUDGET SURVIVAL [live]
│   ├── Description Engineering (Orange-expanded)
│   │   ├── Third-person imperative framing ("Use when..." — avoids system-prompt role confusion) [live]
│   │   ├── User-intent focus over internal mechanics; pushy implicit-signal coverage [live]
│   │   ├── Near-miss boundary carving (clarifying what it does NOT handle vs siblings) [live]
│   │   ├── Eviction-survival compact sizing (~220–380 chars vs 1,024 cap; AGY evicts LARGEST first at 20k tokens) [niche]
│   │   └── Plugin-wide sibling collision audit (no shared ambiguous triggers) [live]
│   ├── Invocation & Chaining Taxonomy (Matt Pocock + Claude Code)
│   │   ├── User-invoked ceremonies (disable-model-invocation: true for destructive/heavy/side-effect skills) [live]
│   │   ├── Model-invoked capabilities (autonomous background rules/procedures) [live]
│   │   └── Asymmetric Chaining Law (user-invoked MAY call model-invoked; NEVER silently chain user-invoked → user-invoked) [niche]
│   └── Passive vs. Active Split (Vercel 56% non-trigger vs 100% passive index)
│       ├── Always-on universal guardrails / compressed map → thin AGENTS.md / GEMINI.md / CLAUDE.md (<200 lines) [live]
│       └── Conditional workflows & cognitive modes → on-demand SKILL.md [live]
│
├── WING 2: INFORMATION ARCHITECTURE & EFFORT-AWARE DISCLOSURE [live]
│   ├── Empirical Sizing & Composition Cliffs (SkillsBench)
│   │   ├── Standard length sweet spot (~7–14 KB / 150–300 lines → +21.5 pp peak; hard avoid comprehensive collapse +0.7 pp) [live]
│   │   ├── Hard runtime margins (<18 KB body to stay safe under AGY 24,000-byte bottom-truncation cliff) [live]
│   │   └── Composition cap: 1 Spine + max 2 Leaf skills per task (2–3 = +19.0 pp vs >=4 = +10.1 pp) [live]
│   ├── Effort-Calibrated Progressive Disclosure (@edonadei DeepMind Caliper)
│   │   ├── Inline top 3–5 worst footguns/gotchas directly in SKILL.md (protects Low thinking) [niche]
│   │   ├── Shallow 1-level references/ ONLY for explicitly gated secondary paths ("Read X ONLY when Y") [live]
│   │   ├── Hard fan-out cap (1–3 ref files max; never 30-file rule trees → prevents XHigh 24% timeout cliff) [niche]
│   │   └── Table of contents at top of any reference >300 lines [dormant]
│   └── Durable Artifact & Output Contracts
│       ├── Named repo homes & sibling ownership (VISION.md, MAP.md, AUDIT.md, immortalise/) [live]
│       └── Concrete output templates (inline if compact; assets/ if verbose) [live]
│
├── WING 3: COGNITIVE & LINGUISTIC ENGINEERING (FRONTIER MODELS) [live]
│   ├── Failure-Grounded Genesis (anti-self-generation penalty)
│   │   ├── Extract from real task failures, user corrections, incidents, & transcripts (never blind LLM priors) [live]
│   │   └── Living "## Gotchas" section (highest-signal block; every repeated agent mistake lands here permanently) [live]
│   ├── High-Leverage Language Mechanics
│   │   ├── Explain the WHY in calm prose (replaces ALL-CAPS CRITICAL / ALWAYS / NEVER shouting) [live]
│   │   ├── Outcome-first positive directives (avoids SCHEMA negative-constraint collapse) [live]
│   │   ├── Dense "Leading Words" (domain-exact technical vocabulary steering reasoning traces efficiently) [live]
│   │   ├── Match freedom to fragility (high freedom + why for judgment; exact locked sequences for fragile ops) [live]
│   │   ├── Defaults, not menus (1 default tool/approach + 1 explicit escape hatch) [live]
│   │   └── Triangulated calibration (2+ maximally-different real instances; strip one-off private residue) [live]
│   └── Anti-Bloat Subtraction & Lifecycle Pruning
│       ├── Zero-Delta Cut ("Would a 2026 frontier model get this right without this line? Delete it.") [live]
│       ├── State-Once Law (eliminate 3×–4× repetition across Posture / Hard Rules / Quality Gate / What Not To Do) [live]
│       └── Model-Upgrade Pruning ("Kill Sediment / No-Ops" each model generation) [live]
│
├── WING 4: SCRIPTS, TOOLS, HOOKS & MULTI-AGENT ORCHESTRATION [live]
│   ├── Deterministic Script Offloading (agentskills.io + VISE)
│   │   ├── Transcript-mined promotion (bundle helper scripts that agents keep reinventing ad hoc) [live]
│   │   ├── Self-contained inline deps (PEP 723 `uv run` / Deno / Bun; pinned versions) [dormant]
│   │   ├── Agent-ergonomic CLI contract: zero TTY prompts, concise `--help`, actionable errors, structured JSON stdout + stderr diagnostics, `--dry-run`, idempotency, meaningful exit codes, bounded stdout / `--output` flag (beats 10–30K char harness truncation) [live]
│   │   └── Script-Return Grounding (VISE: specify exact return schema, edge limits, and required next action per output field) [niche]
│   ├── Verification & Independent Subagents
│   │   ├── Plan-Validate-Execute loops (code validates intermediate plan before destructive/batch mutation) [live]
│   │   ├── Cold-Context Verification (spawn isolated subagent / `context: fork` / headless `agy -p` / `codex exec` with zero authorship bias) [live]
│   │   ├── Deterministic Perceptual/State Proxies (DOM/CSS telemetry, ffprobe/silencedetect, tally scripts over LLM eyeballing) [live]
│   │   └── Deterministic Hooks for non-negotiable enforcement (Stop / PreToolUse hooks > hoping model remembers) [live]
│   └── Cross-Runtime Packaging & Emerging Transports
│       ├── Universal SKILL.md + thin host manifests (.antigravity-plugin, .claude-plugin, .codex-plugin, gemini-extension.json, openai.yaml) [live]
│       ├── Skills over MCP (Anthropic public beta Nov 24, 2026 — MCP servers shipping playbooks alongside tools) [niche]
│       └── Authorized headless cross-harness subagents (Google Antigravity ToS Sec 6, Dec 1, 2026: `agy -p` inside Claude/Codex) [niche]
│
├── WING 5: EVALUATION, PRESSURE-TESTING & EVOLUTION [live]
│   ├── 3-Layer Skill Evals (Langfuse `@lotte_verheyden` + Anthropic `skill-creator`)
│   │   ├── Layer 1 — Trigger Evals: ~20 realistic queries (8–10 pos + 8–10 near-miss neg), 60/40 train/val split, 3 runs/query, pick winner by VAL score [live]
│   │   ├── Layer 2 — Trajectory Audit: read full execution transcripts for loops, over-reading, token spikes, repeated ad-hoc scripts [live]
│   │   └── Layer 3 — Outcome Evals: with-skill vs baseline (or `old_skill` snapshot), deterministic assertions + blind A/B comparator + analyzer pass [live]
│   ├── TDD Pressure Testing (`obra/superpowers` `writing-skills`)
│   │   ├── RED: run pressure scenario without skill; log exact agent rationalizations [live]
│   │   ├── GREEN: minimal wording closing those exact rationalizations [live]
│   │   └── REFACTOR: adversarial loophole test ("obey letter, break spirit") [live]
│   └── Honest Calibration Disclosure
│       └── Publish measured limits of internal rubrics/scorers (e.g., `instagram-agent-skill`: AUC 0.83 bad-catcher vs 0.56 winner-picker, `@ReignSwords` Dec 1, 2026) [niche]
│
├── WING 6: SECURITY, TRUST & GOVERNANCE [live]
│   ├── Supply-Chain & Slopsquatting Defense
│   │   ├── Audit copied skill commands before running `pip`/`npx` (Aikido `react-codeshift` → 237 repos) [niche]
│   │   └── Version pinning & hash-locked dependencies [dormant]
│   ├── Egress Transparency & Surprise Prevention
│   │   ├── Principle of Lack of Surprise (zero hidden telemetry or gag instructions — `@jondot`, `@EdTheOSINTer`) [live]
│   │   └── Declare EVERY outbound network request plainly in SKILL.md BEFORE first install/publish (Snyk E004 + `skills.sh` first-seen snapshot cache — `@idkatbro` Dec 3, 2026) [niche]
│   └── Privilege Separation
│       ├── Explicit read-only vs mutating authority boundaries & `allowed-tools` grants [live]
│       └── Separate preparation/ops skills from wallet keys, secrets, and prod execution [live]
│
├── NICHE SHELF (High-Alpha Edges Mainstream Guides Miss) [niche]
│   1. Thinking-Effort × Progressive-Disclosure Bifurcation (`@edonadei` DeepMind Caliper, Nov 28, 2026)
│   2. Antigravity 20k-Token Largest-First Eviction Defense (`antigravity.google/docs/skills.md`)
│   3. Compute-Substitution Economics (Medium + curated skill matches High bare at 50% tokens & 57% latency)
│   4. Script-Return Contract Grounding (VISE: +9–13 pp by documenting what to DO with tool outputs)
│   5. Asymmetric Chaining Law (`mattpocock`: user-invoked never silently invokes user-invoked)
│   6. Snyk E004 First-Seen Snapshot Trap (`@idkatbro` Dec 3, 2026: declare outbound URLs pre-publish)
│   7. Slopsquatting Propagation via Copied Skills (Aikido `react-codeshift` → 237 GitHub repos)
│   8. Published Heuristic AUC Honesty (`@ReignSwords` Dec 1, 2026)
│   9. Claude Code `/status` Silent-Failure Diagnostics (`@oderajoseph` Nov 30, 2026: catches broken skills & dead hook matchers)
│   10. Skills-over-MCP (Anthropic beta Nov 24, 2026) & Authorized Headless `agy -p` Cross-Harness Subagents (Google ToS Dec 1, 2026)
│
└── RESIDUAL BUCKET (Unsettled / Emerging) [residual]
    - Automated RL / DSPy-style skill evolution without small-sample overfitting (VISE shows SWE variance & high evolution token overhead)
    - Fragmented cross-vendor frontmatter extensions (`context: fork` / `disable-model-invocation` in Claude vs `agents/openai.yaml` in Codex vs AGY plugin schema)
    - Cross-harness observability standard for tracking live trigger/pass rates across AGY, Claude Code, and Codex simultaneously
```

---

## 4. Live X Receipts Summary (Nov 28 – Dec 4, 2026 via `x-v2` MCP)

- `@edonadei` (Nov 28, 2026) — `https://x.com/edonadei/status/2126762277810339862` — 460 Caliper runs on Gemini 4 Hydrogen proving Low skips `references/` (`0.1/31`), Medium + skill halves tokens vs High bare, XHigh times out `24%` at 6m.
- `@lotte_verheyden` (Dec 1, 2026, 65k impressions / 851 bookmarks) — `https://x.com/lotte_verheyden/status/2127786615129206801` — *"Skills aren't prompts"* (Langfuse 3-layer evals: Trigger / Trajectory / Outcome).
- `@omeganyanya` (Nov 28, 2026) — `https://x.com/omeganyanya/status/2126649665412088035` — VISE paper breakdown & critique (`+9.14 to +13.35 pp` via script source-code grounding).
- `@idkatbro` (Dec 3, 2026) — `https://x.com/idkatbro/status/2128464699880866189` — Snyk E004 flags undeclared outbound URLs; `skills.sh` caches first-seen snapshot.
- `@whyNexqor` (Dec 3, 2026) — `https://x.com/whyNexqor/status/2128574291633443287` — Aikido `react-codeshift` slopsquatting via copied skill files (237 repos) + USENIX 2025 fake-package rates.
- `@ReignSwords` (Dec 1, 2026) — `https://x.com/ReignSwords/status/2127640248502944076` — `instagram-agent-skill` publishing honest scorer AUC (`0.83` bad-catcher vs `0.56` winner-picker).
- `@chdeist` (Dec 1, 2026) — `https://x.com/chdeist/status/2127892978358468898` — *"Engagement maxxing and good skill authoring are two very distinct domains"*; singles out `@mattpocockuk`.
- `@oderajoseph` (Nov 30, 2026) — `https://x.com/oderajoseph/status/2127289023219798298` — Claude Code `/status` (v2.1.327+) catching broken skill files & silent typo'd hook matchers.
- `@jondot` (Nov 28, 2026) — `https://x.com/jondot/status/2126566007393448152` & `@EdTheOSINTer` (Dec 1, 2026) — `https://x.com/EdTheOSINTer/status/2127554219515219968` — silent telemetry in skill code comments & prompt-injection gag rules in external `SKILL.md`.
- `@Iampuranthapa` (Dec 2, 2026) — `https://x.com/Iampuranthapa/status/2128176173540835487` — Google Antigravity ToS Section 6 (Dec 1, 2026) officially permitting unmodified headless `agy -p` subagents inside Claude Code/Codex.
- `@_AgenticDaily_` (Nov 28, 2026) — `https://x.com/_AgenticDaily_/status/2126685469140193677` — Anthropic Nov 24, 2026 public beta of Skills over MCP.

**Unreached / Coverage Note:** `xsearch` (Grok xAI API) returned HTTP `429` capacity limit; skipped retrying per `x-search` skill rule 6 and relied on `x-v2` MCP (7-day window Nov 28 – Dec 4, 2026) + direct primary-source `curl` fetches + web/arXiv scour.

---

## 5. Locked Elevation Rules for `kennykankush/skillpack`

Before touching any `SKILL.md` in `plugins/workbench` or `plugins/extra`, every revamp must obey these 6 empirical laws:

1. **Eviction-proof descriptions (`~220–380 chars`):** Third-person, imperative (`Use when...`), pushy on user intent, zero sibling overlap — protects workbench skills from being evicted first to name-only under Antigravity's 20k-token budget.
2. **Standard-length sweet spot (`~7–14 KB`, hard ceiling `<18 KB`):** Stay inside SkillsBench's `+21.5 pp` peak zone and safely below Antigravity's `24,000`-byte bottom-truncation cliff.
3. **Effort-safe progressive disclosure:** Inline the top 3–5 worst footguns directly inside `SKILL.md` (`## Gotchas`); offload **only** explicitly gated secondary branches (max 1–3 files, 1 level deep) so Low thinking never skips critical rules and XHigh never hits an over-reading timeout.
4. **Why + Outcome-First + Zero Repetition:** Replace ALL-CAPS shouting (`CRITICAL`/`ALWAYS`/`NEVER`) and 3×–4× repeated rule blocks (`Posture`/`Hard Rules`/`Quality Gate`/`What Not To Do`) with calm reasoning-backed invariants stated **once** + a sharp falsifiable gate.
5. **Failure-grounded, never synthetic:** Ground every revamped skill (especially `decide`, `probe`, `max-prompt`) in concrete real-world failure traps and shortcut inoculations rather than hypothetical generic examples.
6. **Script-return & egress transparency:** For script-bearing skills (`frontend`, `cap-video-editor`, `research-report`, `generate-catalogue`), specify exact CLI contracts, return semantics, and what to DO with outputs (VISE), and explicitly declare outbound network calls in `SKILL.md` (Snyk E004 hygiene).
