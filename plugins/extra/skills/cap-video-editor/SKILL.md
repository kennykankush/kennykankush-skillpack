---
name: cap-video-editor
description: >-
  Turn existing screen recordings into coherent narrated demos in Cap Studio: frame-by-frame
  study, story-driven script synced around trimmed loading waits, local TTS narration,
  manual fixed-anchor zooms, aligned subtitles, and verified exports. Use for Cap demo
  editing, re-voicing, captions, or export verification.
compatibility: Requires macOS, Cap Studio, ffmpeg, and ffprobe (plus optional local voice runtime such as Qwen for TTS)
---

# Cap Video Editor — Screen Recording to Verified Narrated Demo

Study what the recording actually shows, build an explanation around its visible results, fit narration cleanly to the edited timeline, and finish in Cap Studio with deliberate zooms, readable subtitles, and a deterministically verified export. Enter at whichever stage the user requests and preserve unrelated work already in the project.

> **Editorial Law:** **The screen is the evidence; the narration explains its significance.** Pair what happens on screen with *why* it matters — never recite cursor movements ("click here, click that") and never narrate capabilities the footage never proves.

## When to use / decline

Use when asked to study a screen recording frame by frame, draft/sync narration around trimmed loading waits, synthesize audio with a saved local voice preset (e.g., local Qwen), add manual zooms without mouse tracking, align/burn subtitles, regenerate a single section (e.g., greeting only), or verify a Cap export.

Route elsewhere when:
- **Net-new launch film or generated storyboard** → `videos` plugin skills.
- **Literal transcript only** → plain transcription workflow.
- **Cap Studio app source bugs/packaging** → diagnose and supply the repro here, then hand off to application engineering (do not silently rewrite the app).

If source footage, `.cap` project, or local voice runtime is inaccessible, finish any independent work, name the missing prerequisite, and never claim to have watched unseen footage or upload private recordings externally. A local voice preset never authorizes paid external TTS or cloning another person's voice, and exporting a video never authorizes publishing it.

## Preflight

Resolve from workspace and request before asking anything: authoritative recording(s) & order, existing `.cap` project, audience & takeaway, audio mode (preserve / replace / patch one section), configured local voice preset, waits to trim, target canvas/dimensions/fps/caption format, and existing cuts/music/styling to keep. Ask only for consequential ambiguity (e.g., whether "five frames" means `5 fps` or `1 frame every 5s`). A clear request to add captions or overwrite an export already authorizes that scoped step.

## Workflow (Scannable Phase Contracts)

### 1. Inventory & study every clip
- **Probe:** Run `ffprobe` for duration, dimensions, audio streams, and nominal vs. average frame rate; match ambiguous filenames by measured duration and content. Preserve originals.
- **Sample with `scripts/study_video.py`:**
  ```bash
  python3 scripts/study_video.py --output work/study --interval 5 clip_a.mp4 clip_b.mp4
  ```
  *Script contract:* **Aborts with exit code `2`** if `--output` already exists (prevents clobbering prior studies; exits `1` on runtime failure); prints compact JSON to stdout (`{"manifest", "videos", "samples", "review_status"}`); marks every sampled frame `"review_status": "not-reviewed"` in the manifest and records requested seek times (variable-frame sources may yield a nearby frame). For dense follow-ups at clicks/results/cuts, pass a fresh `--output` directory with repeated `--at <sec>`.
- **Inspect real images:** Review actual frames at full resolution when text is small (never trust filenames or OCR alone). When piping raw frames from `ffmpeg`, pass `-fps_mode passthrough` so variable-rate sources keep true presentation timestamps.
- **Series rule:** Reuse approved voice, cadence, caption style, and zoom restraint across a demo series, but study every recording independently — never copy timings or factual claims across clips.

### 2. Recover the story & lock the cut map
- Summarize opening state, task, loading waits, first visible result, validation check, and final state.
- Finalize the **source-to-output cut map** (source ranges, playback speed, output ranges) *before* fitting audio. Cut idle waiting, never context needed to understand the flow.
- When narration needs slightly more room, slow a static screen rather than speeding speech to an unnatural pace (or tighten the script).
- **Cap caption-edge rule:** Every cut or speed change creates a new clip, and Cap splits captions at clip edges — once narration lands, nudge any cut edge that falls mid-phrase into a pause between phrases.

### 3. Write narration for understanding *(read [references/narration.md](references/narration.md) only when drafting or rewriting narration)*
- Default arc: (1) greeting + measured pause + what viewers will learn, (2) context & task, (3) key actions paired with *why*, (4) visible results & validation, (5) dedicated **10–20s closing** (lengthen ending footage to fit) stating what problem the feature removes — never recap steps or default to "thank you for watching."
- Map every spoken section to an exact output-time slot and visible on-screen anchor. Keep clean spoken `script.txt` strictly separate from production notes, cut marks, and timestamps.

### 4. Generate or patch audio & fit by section *(read [references/local-qwen.md](references/local-qwen.md) only when synthesizing local TTS)*
- Inspect actual project audio tracks and trims first (an imported opening may supersede an older full voiceover).
- Render sections independently with the configured local voice preset. Render the greeting separately from the next sentence when punctuation causes run-on delivery, inserting explicit measured silence (never send bracketed pause notes to TTS).
- Measure each clip's actual duration, fit minor deltas with pitch-preserving time-stretch, and rewrite/regenerate any section needing unnatural speedup. Never concatenate an unmeasured full script onto cut footage.

### 5. Apply edits & manual zooms in Cap *(read [references/cap.md](references/cap.md) only when editing `.cap` projects or zooms)*
- **Backup & hash first:** Copy the full `.cap` project and hash its config *before* opening, inspecting via mutating APIs, or editing. Work in the copy, verify previews, recheck for concurrent edits, then merge only the requested verified fields back.
- Prefer the working installed CLI over rebuilding Cap for an export.
- **Manual zooms:** Frame what viewers must read (result, citation, table, permission list) after it appears, hold long enough to read, and return cleanly — never chase the cursor. Target fixed anchor, monotonic scale, zero spring overshoot or wobble across both subtle (`1.2×–1.5×`) and deep zooms; inspect transitions across *before, during, and after* frames (a single still at peak zoom hides wobble). If installed Cap lacks fixed anchors, report the schema limit rather than inventing fields.

### 6. Align subtitles against final assembled audio *(read [references/captions.md](references/captions.md) only when generating or fixing subtitles)*
- Transcribe/align strictly against the **final assembled narration** (including imported openings, trims, and speed fits) — never an empty original recording track.
- Proof product/technical names against `script.txt`, group readable phrases (avoid dangling single trailing words), split cue groups at hard cuts, confirm captions **survive reopening** the `.cap` project, and inspect caption legibility at every zoom peak so captions never cover key tables or figures. Deliver `.srt` when helpful and confirm burned captions appear in the export.

### 7. Export & verify deterministically
- Set **both** canvas aspect ratio and export dimensions (otherwise `1920×1080` can export cropped to another height). For authorized overwrites, keep a backup, export to a separate path, verify completely, then replace.
- **Deterministic verification proxies (do not claim perceptual checks you cannot perform):**
  1. `ffprobe` + full decode (`ffmpeg -v error -i export.mp4 -f null -`) confirming exact dimensions, fps, duration, audible streams, and zero corruption.
  2. Audio health via `ffmpeg` `silencedetect` and `volumedetect` proving the greeting pause exists, zero dead-air dropouts occurred, and peaks stay below clipping (`max_volume < -0.5 dB`). When only visuals changed, compare exported audio against the verified baseline.
  3. Automated frame strips extracted at every `cut_time ± 0.3s`, narration-slot anchor, greeting/closing boundary, and zoom midpoint — visually inspected to confirm sync, smooth framing, and unobscured captions.

### 8. Optional enhancement experiment *(read [references/verification-and-enhancement.md](references/verification-and-enhancement.md) only when explicitly asked to enhance footage)*
- Run *only* when requested, strictly separate from the accepted export. Compare text, numerals, and consecutive frames before any full run; if a faster model replaces the sampled model, declare the swap and re-evaluate its own sample rather than implying it matches the accepted preview. Reject sharpening that warps letters/numbers even if edges look crisper, and never call spatial upscaling temporal restoration.

## Resumable Project Layout

Respect existing folders; for new demos, organize cleanly under `demo/` (`source/`, `study/`, `edit-plan.json`, `script.txt`, `narration/`, `subtitles/`, `project.cap/`, `exports/`, `receipt.json`). Record active project, authoritative audio, cut map, completed checks, and unresolved limitations in `receipt.json` so later turns resume at the exact stage.

## Gotchas

- **Variable-fps timestamp drift:** Extracting frames without `-fps_mode passthrough` duplicates frames and silently shifts every measured cue time.
- **Stale `.cap` overwrites:** Editing `.cap` directly without copying/hashing first risks destroying existing user cuts, music, or concurrent studio edits.
- **Mid-phrase caption splits:** Cap splits captions at clip edges; always align cut edges to pauses between spoken phrases after placing audio.
- **Wrong audio track alignment:** Transcribing the original silent/raw recording track instead of the assembled fitted narration produces shifted or empty captions.
- **Fake verification:** A zero exit code from Cap export does not prove dimensions, sync, unclipped audio, or wobble-free zooms — always run Step 7's deterministic proxies and state any perceptual check you could not perform.

## Quality Gate

Each requested stage passes only with its concrete receipt (see [references/worked-instances.md](references/worked-instances.md) for routing calibration):
1. **Study:** Every clip has inspected frames and dated observations (not unreviewed samples or metadata).
2. **Script & Sync:** Every capability claim matches visible footage; cut map and audio slots align; `silencedetect`/`volumedetect` and anchor strips confirm greeting pause, zero clipping, and on-screen results.
3. **Zooms & Captions:** Manual zoom transitions verified across entry/hold/exit; captions aligned to final audio, readable at peak zoom, and visible in export.
4. **Export & Preservation:** Full decode + `ffprobe` match target spec; unrelated edits preserved and backups kept; confidential local assets stayed local.

Any failed check triggers a targeted fix on the broken stage and re-verification before delivery.
