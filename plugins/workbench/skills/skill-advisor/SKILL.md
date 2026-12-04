---
name: skill-advisor
description: >-
  Recommend the smallest high-ROI set of ALREADY-INSTALLED skills (1 Spine + up to 2
  Leaves, max 3 total) from the user's live toolkit for a task, flagging overlaps,
  runtime availability, and gaps. Read-only; never installs. Use on "what skill should
  I use", "which of my skills fits", or "what's in my toolkit for X".
---

# Skill Advisor — Pick the Sharpest Stack From Your Installed Toolkit

Recommend the smallest, non-conflicting skill combination from what is **already installed** locally. Never install skills, never search the web, and never recommend from memory — the toolkit shifts constantly.

> **Why fewer beats more:** Empirical skill evaluations show 2–3 focused, complementary skills outperform stacking 4+ overlapping skills, which add context overhead and conflicting rules. Always compose **1 Primary Spine** (owns the loop) + up to **2 Targeted Leaves** (max 3 skills total), and explicitly name overlapping skills to **skip**.

## When to use / decline

Use when the user asks "what skill do I have for X?", "which of my skills fits this?", "recommend from my toolkit", or before starting a multi-stage task where choosing the right skill saves time.

Decline installing/discovering new external skills — flag the thin category clearly and hand off to `skill-manager`.

## Workflow

1. **Read the live index first:** Open `~/.agents/CATEGORIES.md` (the canonical categorized inventory). If missing or clearly stale, inspect the live local registries for installed skills:
   - `~/.agents/skills/` and `~/.agents/.skill-lock.json` (`.agents` universal)
   - `~/.gemini/config/plugins/*/skills/`, `plugins.json`, and `skills.json` (Antigravity `agy`)
   - `~/.gemini/skills/` (Gemini CLI)
   - `~/.codex/plugins/cache/` and `~/.codex/skills/` (Codex)
   - `~/.claude/plugins/installed_plugins.json` + `~/.claude/skills/` (Claude Code)
2. **Verify active-runtime availability & project scope:** Check whether each candidate is actually reachable in the *current* harness (Antigravity, Claude Code, Codex, etc.) vs. installed only in another host. Never recommend a project-scoped skill when working outside its repo.
3. **Compose 1 Spine + <= 2 Leaves (max 3 total):**
   - **Primary Spine:** The single orchestrator or core workflow skill that owns the loop.
   - **Targeted Leaves (0–2):** Specialist skills that plug cleanly into a specific phase (icons, motion, DB, accessibility, verification).
   - **Skip / Overlap:** Name installed look-alike skills the user should *not* stack alongside the Spine so they don't fight each other.
4. **Format invocation syntax for the active host:** Use `/<skill>` in Antigravity / `.agents`, `plugin:skill` in Claude Code, or `$plugin:skill` in Codex.
5. **Flag genuine gaps:** If the installed toolkit is thin for the request, state that plainly and suggest asking `skill-manager` to discover/install options.

## Output Format

Keep it tight — zero preamble, zero emojis:

```text
Toolkit pick for <task>:

Primary spine:
- `<invocation>` [live here | <other-host>-only] — <one-line fit>

Targeted leaves (load only at their phase):
- `<invocation>` — <phase>: <one-line fit>
- `<invocation>` — <phase>: <one-line fit>

Skip / avoid stacking:
- `<skill>` — overlaps with `<spine>` (stacking causes conflicting rules)

Sequence:
1. <Spine> -> 2. <Leaf at phase> -> 3. <Verification leaf>

Toolkit gap: <none | thin on X — ask `skill-manager` to discover options>
```

### Calibration Example

**User:** "Which of my skills should I use for a new SaaS landing page?"

```text
Toolkit pick for a new SaaS landing page:

Primary spine:
- `/frontend` (`workbench:frontend`) [live here] — owns the full taste -> references -> DESIGN.md (via `impeccable`) -> build -> DOM + screenshot critique loop

Targeted leaves (load only at their phase):
- `/better-icons` — asset phase: fetches real SVG icons instead of hand-drawn placeholders
- `/motion-director` — final layer: picks motion concept and stack once static layout is approved

Skip / avoid stacking:
- Standalone `impeccable`, `high-end-visual-design`, or `redesign-existing-projects` upfront — `workbench:frontend` already orchestrates `impeccable` internally so stacking them causes conflicting directions

Sequence:
1. `/frontend` (study product + real references + DESIGN.md) -> 2. `/better-icons` during build -> 3. `/motion-director` after static approval

Toolkit gap: none — frontend, craft, icons, and motion are well-covered.
```

## Gotchas

- **Recommending from memory:** Skills get added, migrated, and removed constantly. Never cite a skill you did not verify in `CATEGORIES.md` or a live registry file during this turn.
- **Stacking two spines:** Recommending both `workbench:frontend` and three standalone UI frameworks at once creates conflicting rules and burns context. Pick one Spine and explain what to skip.
- **Cross-host ghost recommendations:** Suggesting a Claude-only plugin skill inside Antigravity without flagging `[Claude-only]` wastes the user's next turn.
- **Ignoring project scope:** Repo-local `.agents/skills/` only exist inside their own workspace.

## Quality Gate

A recommendation passes only if every named skill was verified live in the user's local index/registries, runtime availability is accurate, recommendations stay to **1 Spine + <= 2 Leaves** (max 3 total) with overlaps noted, and zero installs or web lookups occurred.
