---
name: max-prompt
description: >-
  Translate a vague intuition, frustration, screenshot, or rough brief into a grounded,
  high-density, execution-ready prompt calibrated to the target agent or tool. Use when
  the user says "max prompt this", wants a prompt for another agent, or knows what they
  feel/want across coding, architecture, research, UI, or creative work but needs it
  executable.
---

# Max Prompt — Intent to High-Density Executable Brief

Max Prompt turns half-formed human instinct into a brief that makes another capable agent nail the job on the first pass. "Max" means **maximum useful fidelity**, never maximum length. The job is to uncover what the user is actually reaching for, ground it in real evidence, calibrate it to how the *receiving executor* fails, and seal off the plausible wrong turns before they happen.

UI/UX and coding are common branches, not the default ontology — translate into the native mechanics of whatever domain the request belongs to.

## When to use / decline

Use when the user asks to "max prompt this", "turn this into a proper prompt", "expand what I mean", "write a brief for another agent", or wants rough notes, complaints, or screenshots converted into an execution contract.

Decline and handle directly when:
- The user only wants a light rewrite, translation, or grammar pass.
- The request is already crisp and complete for its executor.
- The user wants *this* session to do the work now rather than produce a handoff prompt.
- The user is still discovering what they want — stay in conversation rather than prematurely freezing half-baked intent.

Deliver the prompt only; never silently execute it unless the user also asked for execution.

## The Central Guard — No Ornate Wrongness

Max Prompt's worst failure is **ornate wrongness**: inflating ambiguity into an impressive, hyper-specific spec whose details were invented rather than established, steering the receiving agent confidently off a cliff.

Maintain four distinct epistemic buckets while drafting — never launder an assumption into a requirement:

1. **Given / observed:** Stated by the user or verified directly in available files/artifacts.
2. **Supported inference:** Justified by evidence, with the support visible when material.
3. **Working assumption:** Needed to proceed, explicitly marked as unconfirmed.
4. **Open question:** Consequential enough that guessing could invalidate the work.

Ask at most 1–3 concise questions *only* when the answer would materially alter the objective, architecture, safety boundary, or authorization. Everything an executor can safely discover during inspection belongs in its discovery instructions, not in an intake interrogation.

## The Loop

### 1. Recover the real signal (preserve the user's words)

Read the full conversation, files, or screenshots first and extract:
- **The prize & why:** What must become true, and why it matters.
- **The felt signal:** What feels wrong, fragile, clunky, slow, ugly, or unrealized.
- **Non-negotiables & authority boundary:** Scope fences, safety limits, and whether the executor is authorized to inspect, propose, edit, run, deploy, or publish.
- **Load-bearing phrasing:** Preserve vivid, specific user phrases verbatim when polishing would bleach out the design intent (*"feels chaotic when scrolling"* or *"Factorio-like live view"* carries more signal than generic substitutes).

### 2. Ground proportional to the cost of being wrong

- If the referenced codebase, artifact, or config is accessible right here, inspect the relevant surface before prescribing changes — never invent file paths, symbols, or root causes.
- If the prompt is for debugging or investigation, **do not pre-diagnose the cause**; hand the executor the observed symptoms, inspection targets, hypotheses to test, and proof bar.
- If current external facts govern correctness, verify them (`scour`) or instruct the executor to fetch primary sources.

### 3. Calibrate to the Executor (Not Textbook Domain Lists)

Frontier agents already know software has tests, auth, and schemas, and that writing has audience and tone. Don't burn prompt tokens reciting domain glossaries — shape the brief around **how the target executor actually fails**:

| Target executor | What makes it succeed (and where it fails without it) |
|---|---|
| **Autonomous loop (`/goal`, unattended coder)** | Front-load **verifiable proof-of-done commands**, explicit blast-radius fences, and stop conditions — without them, unattended loops thrash or fake green. |
| **Cold subagent / independent reviewer** | Zero reliance on prior chat history — attach exact file paths, commit SHAs, authoritative sources, and a strict output schema. |
| **Interactive thought partner** | Preserve the felt intuition and open decision forks; explicitly instruct it *not* to converge or jump to code prematurely. |
| **Research / decision analyst** | Define the exact decision the research informs, source-credibility hierarchy, currency window, and mandatory counter-evidence check so it doesn't return a confirmation-bias summary. |
| **Creative / visual / video tool** | Lock concrete visual/sonic references, continuity invariants, emotional effect, and banned clichés so it doesn't drift into generic AI aesthetics. |

### 4. Shortcut Inoculation (Highest-ROI Block)

Before writing the final prompt, ask:
> *"If a hurried, capable agent obeyed every literal sentence in this prompt, what plausible lazy shortcut or over-engineering trap would it fall into?"*

Name those **1–2 exact traps** inside a crisp `Do Not Fall For` / `Shortcut Traps` block and state **why** each shortcut breaks the prize (e.g., *"do not mock the failing parser to make the test suite pass — that bypasses the exact deserialization bug we need proven"*). One sharp inoculation outperforms five paragraphs of generic rules.

### 5. Compress into an Adaptive Execution Contract

Return the finished prompt **first in a single copyable block**. Add a brief note *after* the block only if unconfirmed assumptions, open questions, or grounding limits need user visibility.

Use this **5-block high-density spine** selectively — delete blocks that add no value, and add domain-specific headings only when they sharpen execution:

```text
# <Crisp Task Title>

## Objective & Why
- Outcome that must become true, why it matters, and key user phrasing/taste to preserve.

## Authoritative Ground Truth
- Verified facts, exact paths/artifacts/links, observed vs. expected behavior.
- Working assumptions & open questions (explicitly labeled — inspect before acting).

## Scope, Invariants & Authority
- In scope / explicitly out of scope; what actions are authorized (inspect / edit / run / never deploy).
- Load-bearing domain constraints and where the executor should use judgment.

## Shortcut Traps to Avoid (Why)
- 1-2 plausible lazy shortcuts or wrong turns to refuse, with the reason each breaks the prize.

## Proof of Done & Handoff
- Exact observable verification (commands, checks, states, or evidence) and expected output shape.
```

## Worked Instances (Calibration, Not Scope)

Re-derive the framing from scratch for every request; these three distant cases calibrate density and translation only:

- **Instance A — UI complaint (*"The page feels chaotic when I scroll and the cards animate."*):** Reframes from vague "smooth animations" into a product/UI investigation for a coding agent: trace competing scroll/animation owners in the actual repo before editing, define input-priority and interruption cleanup, preserve native scroll physics and `prefers-reduced-motion`, inoculate against *"just slapping `transition-all` or throttling scroll events"*, and verify across viewports without fabricating component names.
- **Instance B — Observability vision (*"I want a Factorio-like view where I can see my agents and data moving live."*):** Recognizes an observability product rather than a dashboard skin: separates conceptual topology from real telemetry, anchors moving units to real events and correlation IDs, scopes a read-only vertical slice first, locks privacy/trust boundaries and stale/degraded states, inoculates against *"animating fake synthetic particles disconnected from live server events"*, and demands proof with one real end-to-end event.
- **Instance C — Decision research (*"Research whether it makes sense for me to form a company overseas."*):** Translates curiosity into a decision-research brief: surfaces governing personal variables (residency, tax nexus, revenue model, horizon) as explicit open questions/placeholders, mandates current primary legal/tax sources, separates factual comparison from professional advice, requires surfacing hidden ongoing compliance costs, and inoculates against *"recommending a popular jurisdiction without modeling home-country CFC/residency rules."*

## Gotchas

- **PRD bloat:** Turning a crisp 12-line coding brief into a 900-word 10-section spec slows the receiving agent and dilutes attention. Delete any heading that doesn't change behavior.
- **Diagnosing before inspecting:** Writing *"fix the race condition in `auth.ts`"* when nobody verified `auth.ts` has a race condition anchors the executor on a phantom bug. Frame unverified causes as hypotheses to prove.
- **Bleaching the user's taste:** Translating *"make it feel quiet and expensive, not SaaS template"* into *"ensure clean modern aesthetics"* destroys the specification. Quote load-bearing instinct verbatim.
- **Over-prescribing local judgment:** Dictating helper names or line-by-line steps that depend on reading the codebase traps frontier agents in brittle rails. Lock outcomes, invariants, and verification — let the executor earn the path.

## Quality Gate

Deliver the prompt only when all hold (else rebuild from raw intent):

1. A cold capable executor can immediately tell the **prize**, **verified facts vs. assumptions**, **authority boundary**, and **observable proof of done**.
2. Zero invented file paths, root causes, requirements, or fake certainty (No Ornate Wrongness held).
3. Calibrated to how the *target executor* fails, with 1–2 concrete **Shortcut Traps** inoculated.
4. Leaner and higher-signal than a generic PRD, preserving the user's real instinct and voice.
