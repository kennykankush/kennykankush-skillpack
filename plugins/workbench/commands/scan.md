---
description: Quick research scan — replies with structured findings inline. No files written.
argument-hint: <topic description>
---

Invoke the `research-report` skill in **scan mode** for the topic: $ARGUMENTS

Lightweight pipeline:

1. Partition into Primary, Practitioner, and Counter-Evidence lanes (same rigor and source-credibility tiers as official mode; parallelize via subagents where available)
2. Reply directly in chat with this structure:

```markdown
## Key findings
- Bullet 1 (punchline + evidence tier)
- Bullet 2

## Counter-evidence & tradeoffs
- What failed, is contested, or limits the headline claim

## Sources
- [Link — tier & why relevant]

## Gaps / unchecked
- One-liner about what could not be verified

---
*Freeze as committed repo Markdown (`immortalise`) or render as a polished browser report (`official`)?*
```

**Do NOT write any files** unless the user chooses promotion:
- If they pick `immortalise`, hand off to `workbench:immortalise` (`<project-root>/immortalise/`).
- If they pick `official`, run `scripts/bootstrap.sh`, `scripts/new.sh <umbrella> <slug>`, write `notes.md` + `.build/report.qmd`, and run `scripts/render.sh <umbrella> <slug>`.

Apply the same prose rules as official mode: no emojis, direct evidence-calibrated prose, sources cited inline.
