---
name: frontend
description: >-
  End-to-end agentic frontend design framework: taste memory, product study, domain +
  quality screen references, named directions, DESIGN.md + code tokens, real assets,
  DOM-audited screenshot self-critique, and motion. Use on any UI build, revamp, polish,
  or "make this look premium / not generic" request.
---

# Frontend — Reference-Led Design & Build Framework

A framework, not a house style. Use the pieces the task needs and skip the rest. Four gates are non-negotiable: **understand the product before looking at references**, **see real screens before picking a direction**, **write the token system before coding**, and **run DOM telemetry + screenshot critique before showing anything**.

The user should never have to act as visual QA, remind you to check references, or ask you to load craft skills.

> **External access notice:** Reference research and asset fetching query configured MCP sources (`refero`, `mobbin`, `lazyweb`, `awwwards`, `madegood`, `better-icons`, `context7`) and inspect live public reference sites via `playwright` / `chrome-devtools`. Never send confidential user data or unpublished code to third-party services.

## 0. Check Setup (Once Per Session)

Run `python3 <skill-dir>/scripts/check.py` once per session to check reference MCPs, browser tools, craft skills, offline brand `DESIGN.md` systems, and `~/.agents/taste/TASTE.md`. It prints `OK / AUTH / MISSING / OFF / UPDATE` (exits `1` *only* when blocking `chrome-devtools` or `impeccable` is `MISSING`/`OFF`; exits `0` even when `AUTH`/`UPDATE`/optional `MISSING` appear) and never installs anything.

- Even when `check.py` reports all `OK`, still verify reference MCPs are actually callable in *this* session (disk config ≠ loaded session) and run one cheap probe on configured paid sources (`refero`/`mobbin`) so inactive plans surface upfront — confirm in one line and proceed.
- **Read [setup.md](setup.md) ONLY** if `check.py` shows non-`OK` statuses, a configured MCP is missing from the live session, or a paid source refuses searches.

## Infrastructure & Skill Loading

Load each named skill via the active host's skill mechanism when its step begins — knowing a skill exists is not using it. **Read [research.md](research.md) ONLY during Step 2** (element types, source fan-out, per-step skill loading map) or when the user asks for the Claude Design path (Claude Code only; all other hosts use the Code path).

- **References:** `refero` (paid), `mobbin` (paid), `lazyweb`, `awwwards`, `madegood`, offline `~/.agents/references/awesome-design-md/design-md/<brand>/DESIGN.md` (free, always available), live sites (`chrome-devtools` / `playwright`).
- **Craft & Assets:** `impeccable` (spine), `ui-ux-pro-max`, `better-icons`, `emil-design-eng`. Read sibling craft guides **only at their active step**: [typography.md](typography.md) & [lookdev.md](lookdev.md) in Step 4, [assets.md](assets.md) in Step 4 assets, [libraries.md](libraries.md) when picking packages.
- **Motion (final layer):** `motion-director`, `motion-design` / `motion-design-lottie`, `gsap-*`, `web-motion-auditor`, `fixing-motion-performance`.

If a reference source fails mid-task, note it in one line and continue with the others — never substitute text-only web search for seeing real screens.

## The Loop

### 1. Read Taste & Classify

Read `~/.agents/taste/TASTE.md`, then project `PRODUCT.md`, `DESIGN.md`, and `.design/` if present. Translate style adjectives through `TASTE.md` (or state concrete visual traits where silent) in one line so the user can correct immediately.

Classify as **`new`**, **`revamp`** (replace visual world), **`refine`** (keep world, raise craft), **`blend`** (*"like X meets Y"*), or **`critique`** (review only, no edits). When style words are vague on a new project, run a quick visual intake first: show 6–9 varied domain screens and ask which feel right/wrong, logging picks into `TASTE.md`.

### 1b. Understand the Product (Gate: No References Before This)

Study `PRODUCT.md`, README, routes/components, data models, and live app screenshots (if running). Write or confirm `PRODUCT.md` (via `impeccable init` if absent): category, real user role & setting, core jobs + primary flow, IA, key data objects & states, surface mode (`persuade | operate | read | experience`), and what currently works and must survive. Echo a 3–4 line readback to catch misunderstandings before research starts.

### 2. See Real References (Gate: No Direction Before This)

Label and gather **both** groups across every loaded source in parallel (break surfaces into element types per [research.md](research.md)):
- **Domain references** (same category — teaches data density, vocabulary, workflows, and user expectations).
- **Quality references** (best-crafted products from any category — sets the bar for type, spacing, depth, and polish).

Never present a quality reference as the domain's gold standard. Offline brand `DESIGN.md` files and live `chrome-devtools` / `playwright` captures run every time as a free baseline.

**Coverage floor:** `15–30` screens across `>= 3` sources (`4+` when loaded), `>= 5` domain and `>= 5` quality, plus live computed-token inspection (`fonts, sizes, radii, spacing, shadows, surfaces`) on the top `3–5` references. (`refine`: `8–10` screens for the target element across `>= 2` sources.) Read every saved reference before citing it. Never start building an element on assumptions while its reference search is still running.

Save `.design/REFERENCES.md` (coverage counts + unavailable sources, per-ref link/screenshot in `.design/refs/`/group/lesson, measured live tokens, and shared visual patterns). If the floor cannot be met, disclose that plainly before proposing directions. When new research contradicts earlier tokens, name what superseded what and sync `REFERENCES.md` + `DESIGN.md`.

### 3. Propose Directions + One Signature Move

**Show, don't describe.** Put key reference images beside a current-state screenshot. In terminal hosts without inline images, build `.design/refs/index.html` (and `.design/comps/index.html`) as a captioned contact sheet and open it (`open` / `xdg-open`).

Propose **2–3 named directions** (mood, type, palette, depth, reference lineage) and recommend one. **Signature Move check:** To avoid shipping a generic Linear/Stripe clone, every direction must name **one signature visual or interaction detail native to this product's domain** that couldn't be copy-pasted onto an unrelated SaaS template (hand off to `novelty` first if the product flow itself needs a leapfrog).
- `new` / `revamp`: render quick representative screen comps in parallel (one subagent per direction where supported) so directions stay genuinely distinct.
- `refine`: show before/after of the target element first; only propose a new world if references prove the incumbent style itself is broken.

### 4. Write the Token System & Fetch Real Assets (Gate: No Code Before This)

Record the full system in `DESIGN.md` (`impeccable init/shape`): named fonts + rationale ([typography.md](typography.md)), light/materials/elevation/at most one signature effect ([lookdev.md](lookdev.md)), spacing grid, palette + roles, one unified radius/card/button language, packages ([libraries.md](libraries.md)), asset language ([assets.md](assets.md)), and light/dark + breakpoints.

Write tokens directly as source code (CSS custom properties / Tailwind theme / token JSON) and edit styles at their source — never stack `!important` override blocks over an old system. Fetch real icons (`better-icons`), graded photography, and consistent graphics into `.design/ASSETS.md` with sources/licenses (zero lorem pictures or hand-drawn icon placeholders).

### 5. Build Static First With Real Content & Every State

Build with `impeccable` and `emil-design-eng` loaded. When one component looks off, fix the underlying type scale, spacing token, or card primitive globally rather than patching locally. Use realistic copy, long names/numbers, and dense + sparse datasets; build every state (`empty`, `loading` matching final layout without shift, `error`, `partial`, `first-run`). Keep motion for Step 7.

### 6. Self-Critique: DOM Telemetry + Visual Review (Gate: Nothing Shown Before This)

Passing builds or tests is not visual QA. Before asking the user to look:

1. **Run Programmatic DOM/CSS Telemetry first** (`chrome-devtools` `evaluate_script` or Playwright across desktop + mobile + every theme):
   - Verify chosen web fonts actually loaded (`document.fonts` — catch silent system-font fallback).
   - Detect horizontal overflow (`document.documentElement.scrollWidth > clientWidth`).
   - Catch broken `<img>` tags, zero-dimension SVGs, and console/network errors.
   - Audit token drift (raw non-token hex colors, inconsistent border-radius/padding scatter, missing focus styles, low contrast).
2. **Visual comparison:** Screenshot desktop + mobile + every theme/state, place beside top references on the contact sheet, and inspect every pixel against `TASTE.md`'s Rejected list. For major revamps where subagents are available, spawn a **cold-eye visual critic** inspecting the screenshots against `DESIGN.md` + references without build-turn authorship bias. Fix `impeccable` detector findings globally across the codebase (invoke its hook helper directly via `~/.agents/skills/impeccable/scripts/impeccable hooks ...` rather than `npx`).

Fix everything found in one batch, re-verify once, then show screenshots (offering `impeccable live` or numbered screenshot annotations so feedback is surgical). Never hand off known defects listed as "next."

### 7. Motion (Final Layer)

Only after static layout is approved: load `motion-director` (concept/stack), timing skills (`motion-design` / `gsap-*`), and verify with `web-motion-auditor` + `prefers-reduced-motion` + `fixing-motion-performance`. Motion confirms existing hierarchy — it never rescues a weak layout.

### 8. Remember Immediately

In the **same turn** any user reaction arrives (never batch to commit): append verbatim reaction, options offered/picked/rejected, and one-line lesson to `~/.agents/taste/log.md`. Record project rulings in `DESIGN.md`. Promote patterns repeating across `>= 2` projects (or stated as general rules) into `~/.agents/taste/TASTE.md`. If feedback contradicts a `TASTE.md` rule, name the conflict and ask which holds. Rejecting a direction changes direction — never polish a rejected one.

## Pace & Budget

Stop only at true decision points (picking direction, unrequested scope/identity shifts, user-only logins/purchases). When the user says "go ahead" or "do everything," execute every agreed screen through build and Step 6 critique in one uninterrupted pass before reporting. Search free sources (`awesome-design-md`, live captures) first; ration paid `refero`/`mobbin` calls and reuse `.design/REFERENCES.md` across iterations.

## Gotchas

- **Config ≠ loaded MCP & login ≠ paid plan:** `check.py` reads disk configs; verify MCPs are actually callable in this session and probe paid sources once during setup so refusals surface upfront (`setup.md`).
- **Stopping at one reference source:** Stopping after the first tool that answers produces bland, narrow work — fan out across all loaded sources and enforce both domain + quality groups.
- **Eyeballing without DOM telemetry:** Screenshot eyeballing routinely misses silent fallback fonts, 4px horizontal overflow, and stray raw hex values; always run the DOM audit first.
- **Override-layer CSS rot:** Restyling components from outside with `!important` selector overrides creates permanent token drift; always update source tokens and component primitives.
- **Skipping taste logging until commit:** Sessions crash or compact — log every reaction and choice in the exact turn it arrives.

## Output & Quality Gate

Keep final output tight: one-line taste read, references used, directions offered + chosen, DOM audit + screenshots verified, and what was logged to taste memory. A turn fails its gate if code shipped before `DESIGN.md`/tokens, fewer than two reference groups were studied, screenshots were shown without Step 6 telemetry + visual checks, or user reactions went unlogged.
