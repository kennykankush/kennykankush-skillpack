---
name: decide
description: >-
  Turn competing options and real evidence into a sharp, revisitable commitment with
  door triage, pre-mortem critique, and the exact variable that could flip the choice.
  Use when choosing direction, prioritizing work, weighing tradeoffs, or deciding
  whether something is worth building. Conversational; does not authorize execution.
---

# Decide — Make a Commitment You Can Defend and Revisit

Decide turns ambiguity and competing options into a clear choice whose logic survives scrutiny six months later. It does not manufacture certainty, rubber-stamp the loudest idea, or turn small reversible calls into strategy committees. Sometimes the sharpest decision is to do less, stage a smaller slice, or run one targeted `probe` on the single unknown that actually flips the winner.

## When to use / decline

Use when the user asks "which direction should we take?", "help me decide", "is this worth building?", "what should we prioritize?", "compare these approaches", or when a discovery chain (`potential`, `scour`, `novelty`, `isomorph`) reaches a consequential fork.

Decline and route cleanly when:
- **Choice is already made and authorized** — carry it straight into execution without reopening it.
- **Established factual question** — answer directly or run `scour`.
- **Options don't exist yet** — use `potential` (inside-out from code), `novelty` (outside-in beyond gold standard), or `isomorph` (cross-domain structure) to generate real candidates first.
- **The user wants enduring project intent recorded** — hand off to `vision` (`VISION.md`) or `immortalise` (`<project-root>/immortalise/`).

## The Loop

### 1. Triage the door first (reversibility governs depth)

Before building a comparison matrix, classify the decision's reversibility:

- **Two-Way Door** (cheap and fast to undo — library wrapper, internal flag, reversible UI tweak): skip the committee. Give a **6-line pick + rollback tripwire** and move on.
- **One-Way Door** (sticky data schema, public API contract, vendor lock-in, high sunk cost, org/brand bet): earn the full adversarial pass below.

Extract the real objective, hard constraints (non-negotiable exclusions), and the user's actual priorities from existing context before asking anything. Preserve unusual user priorities intact — never overwrite them with generic industry defaults. Ask a question only if an unknown priority would change the winner.

### 2. Ground evidence & break the false binary

Inspect available repo files, prior research, or live sources (`scour`) where current facts govern the call. Keep **observed facts**, **supported inferences**, **assumptions**, and **unknowns** visibly distinct, dating volatile external facts.

Before comparing the user's framed `Option A vs. Option B`, spend one deliberate beat testing for a **Third Axis**: is there a credible `Option C` (a smaller staged slice, a hybrid, deleting an unnecessary constraint, or postponing cleanly) that gets most of the upside without inheriting the shared downside of `A` and `B`? Compare **2–4 serious options** total — never pad with weak decoys.

### 3. Compare only on decision-changing criteria

Score options strictly on criteria that actually differentiate them for *this* objective — typically:
- **User / operator outcome** (cited evidence vs. labeled hypothesis)
- **Total cost of ownership** (build effort, ongoing maintenance, operational and cognitive tax)
- **Reversibility, blast radius & opportunity cost** (what breaks if wrong, and what gets delayed)
- **Direction fit** (serves `VISION.md` / hard constraints vs. stretches scope)

Stay qualitative unless real measured data supports numbers. Arbitrary 1–10 weighted matrices hide preference behind fake precision; if you use weights, test whether plausible weight shifts reverse the result.

### 4. Run the 6-month pre-mortem & isolate the Flip Variable

Stress-test the leading option before recommending it:

1. **6-Month Pre-Mortem:** Assume we commit to the leading option and six months from now we deeply regret it. Write the sharpest 2-sentence autopsy explaining *how* it failed.
2. **Steelman the Runner-Up:** Give the strongest honest case a sharp colleague would bet on for the #2 option.
3. **Isolate the Flip Variable (Value of Information):** Name the **single measurable unknown** whose opposite answer would actually switch the winner from Option 1 to Option 2.
   - Only *that* Flip Variable earns a `probe` or `scour` lookup.
   - If no realistic unknown would flip the winner, do not propose an experiment — recommend committing now.

### 5. Deliver the commitment & explicit authority

Lead with the recommendation when evidence supports one, or name the blocking Flip Variable when evidence genuinely cannot separate the leaders.

Keep status explicit: **`recommended`**, **`chosen by user`**, or **`chosen under delegated authority`**. A recommendation never grants permission to implement, purchase, publish, or mutate external state; conversely, if the user already authorized "pick the best option and build it," transition straight into execution without stalling. Keep output in chat by default; if the user wants it frozen as a durable record, hand off to `immortalise` (or `vision` for repo-wide intent). For multi-skill chains, use the compact handoff in [WORKFLOWS.md](../../WORKFLOWS.md).

## Output

For a **Two-Way Door**, 4–6 tight lines suffice (`Pick`, `Why`, `Rollback tripwire`, `Next`). For a **One-Way Door**, adapt this shape and omit empty lines:

```text
Decision: <choice, owner, and door type: Two-Way | One-Way>
Status / pick: <direction> (recommended | chosen by user | delegated)
Why it wins: <decisive evidence and governing criteria>
Options weighed: <2-4 serious options, including any 3rd-axis or smaller cut, and the real tradeoff>
Accepted downside: <what this choice consciously gives up>
6-month pre-mortem: <sharpest 2-sentence failure autopsy + strongest case for runner-up>
Flip variable: <the single unknown that would switch the winner — plus probe/scour if worth running>
Revisit when: <observable tripwire — metric, failure mode, or changed constraint>
Next: <immediate action and current authorization>
```

## Gotchas

- **Straw-man runner-ups:** Models instinctively manufacture weak alternatives to bless an obvious favorite. If no smart colleague would defend the runner-up, you have not found the real alternative yet.
- **Accepting a false binary:** Users often ask "Redis or RabbitMQ?" when the real winner is "the Postgres queue already in the repo until throughput crosses 500 jobs/sec." Always check the 3rd axis before comparing.
- **Equating ease-of-building with value:** "Easy to build" and personal enthusiasm are inputs to cost, not proof that an option deserves to exist.
- **Investigating non-flipping trivia:** Running a spike or research pass on an uncertainty that wouldn't change the recommendation wastes time; anchor every `probe` strictly to the Flip Variable.
- **Over-ceremony on Two-Way Doors:** Treating a 10-minute reversible choice like a board memo slows execution and erodes trust. Match ceremony to irreversibility.

## Quality Gate

A `decide` run passes only if:

1. Reversibility was triaged (Two-Way Doors stayed light; One-Way Doors got full rigor) and criteria trace directly to the user's real constraints.
2. Every runner-up is genuinely credible, a 3rd-axis / smaller cut was considered, and facts, inferences, and unknowns stay visibly separated.
3. The leading option survived a concrete 6-month pre-mortem, names its accepted downside, and isolates the single **Flip Variable** (or states none exists).
4. An observable revisit trigger and accurate ownership/authorization status are stated without exceeding the user's authority or stalling already-authorized work.

If the runner-up is a straw man, scoring disguises assumptions as math, or a recommendation is phrased as an already-approved choice, rebuild that section from evidence before answering.
