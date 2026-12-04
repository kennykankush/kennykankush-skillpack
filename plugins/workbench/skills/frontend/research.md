# Reference Research Matrix & Claude Design Path

Supporting reference for [`SKILL.md`](SKILL.md). Read on demand during step 2 (references) or when the user chooses the Claude Design path.

## Element types to research by surface

Break every surface into its element types and gather references for each without waiting to be asked:

| Surface | Element types to research |
|---|---|
| dashboard / analytics | KPI tiles, sparklines, trend and area charts, stacked and inline bars, donuts and gauges (sparingly), heatmaps and coverage grids, progress meters, tables with in-cell bars, legends, filters and date pickers, tooltips, empty and loading states. Load the `dataviz` skill for chart form and colour |
| settings / admin | row anatomy (label, help, control), grouping and section headings, danger zones, save patterns |
| onboarding / setup | step structure, progress, defaults, review step, first-run and empty states |
| auth | single-column form, providers, error and recovery states, the brand moment |
| marketing / landing | hero, proof, feature sections, pricing, footer, the signature visual |
| detail / report | header summary, evidence blocks, timelines, export and share |

## Source fan-out matrix

Query **every loaded source** in parallel where the host allows (subagents, `run_workflow`, or parallel tool calls). Each source sees something the others do not:

| Source | Ask it for |
|---|---|
| `refero` | styles for the domain (type, colour, spacing systems), plus screens for the surface |
| `mobbin` | screens and flows for the surface and its competitors |
| `lazyweb` | screens, flows, and experiments if the surface converts (signup, pricing, onboarding) |
| `awwwards` | sites at the quality bar; motion and scroll treatment |
| `madegood` | typography and brand references |
| brand `DESIGN.md` files | 2–4 brands in or near the domain, as complete systems (`~/.agents/references/awesome-design-md/design-md/<brand>/DESIGN.md`) |
| user-provided screenshots and their own past work | the stated taste, weighted highest |
| live sites (`chrome-devtools` / `playwright`) | product pages, docs and public demos of domain products; measured tokens of the quality references |

## Skill loading map by step

Invoke each skill through the active host's skill mechanism (the `Skill` tool in Claude Code, `$skill` in Codex, reading `SKILL.md` / `/<skill>` in Antigravity, Gemini CLI, Cursor, or OpenCode) when the step starts:

| Step | Load |
|---|---|
| 1b product | `impeccable` (run its `context`; `init` if `PRODUCT.md` is missing) |
| 2 references | `refero-design` (when Refero is active), `lazyweb` search skills; `dataviz` for dashboards and analytics; `ui-ux-pro-max` for palette, type and style data |
| 3 styles | `ui-ux-pro-max`; one of `design-taste-frontend`, `high-end-visual-design`, `frontend-design` as a style lens when useful |
| 4 system | `impeccable` (`shape`, `typeset`, `colorize`, `layout` as needed); read `typography.md` and `lookdev.md` |
| 4b material | `better-icons`; read `assets.md` |
| 5 build | `impeccable`, `emil-design-eng`; `harden` / `onboard` for states; read `libraries.md` |
| 6 critique | `impeccable` (`critique`, `polish`, the finish reviewer); `web-design-guidelines`; `webapp-testing` for multi-viewport capture |
| 7 motion | `motion-director`, then `motion-design` or `motion-design-lottie`, `gsap-*` if GSAP is in use; `web-motion-auditor` and `fixing-motion-performance` to check |

## Claude Design path (Claude Code only)

When the user says "use Claude Design", wants to see designs before code, or wants comps to share and comment on, Claude Design lives on the web (`claude.ai/design`). On Antigravity (`agy`), Codex, Gemini CLI, Cursor, or other hosts without Claude Design, say so in one line and run the Code path instead.

On the Claude Design path, the loop stays the same with these deltas:
- Steps 1–2 run as normal; references still drive everything.
- Step 3: create the 2–3 directions as Design artifacts (Artifact tool, quickstart intent `design`, which also lists the user's design systems on `claude.ai`). Share links so the user can compare and comment on the canvas.
- Step 4: if a design system exists on `claude.ai`, build on it; otherwise make one from the system written in `DESIGN.md`.
- Iterate on the canvas until a direction is approved, logging feedback as in step 8.
- Build the approved design in code (steps 5–7), using the artifact as the comp the self-critique compares against.
- Afterwards, offer `/design-sync` to keep the project's component library and the `claude.ai` design system in step.
