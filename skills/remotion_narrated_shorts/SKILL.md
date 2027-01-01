---
name: remotion_narrated_shorts
description: Build and render narrated vertical Shorts with a reusable Remotion template driven by per-scene JSON data — terminal/code/panel visuals for IT topics, word-by-word captions, hook title, watermark — rendered to 1080x1920 30fps H.264, locally for stills/QA or on GitHub Actions for full renders. A local adaptation; this is NOT the official Remotion skill family and does not copy it. Use when creating or changing the channel video template, adding a visual component, or debugging a Remotion render. Pair with github_actions_narrated_video for script/TTS/credit/verification rules.
---

# Remotion Narrated Shorts (local adaptation)

An original adaptation of a peer creator's described pipeline for IT
Shorts (official Remotion docs: https://www.remotion.dev). If the
official Remotion skills are installed later with the owner's approval,
they supersede the generic Remotion guidance here.

## Project shape (template once, data per video)

```
proyek-video/
  .github/workflows/render.yml
  src/index.ts
  src/Shorts.tsx
  src/components/        TerminalPanel, CodePanel, Panel, Grafik,
                         Ikon, PopText, Caption, HookTitle, Watermark
  data/video-001.json    per-video scene data (the only new file)
  public/audio/video-001/  cached per-scene TTS audio
  public/fonts/          bundled fonts (never rely on system fonts)
  public/sfx/  public/musik/
  out/                   render artifact
```

A new video = a new `data/video-XXX.json` + its audio folder. Writing
new components per video is the token-expensive failure mode; add a
component only when a visual type repeats.

## Scene data drives timing

- Each scene carries measured `durasi_detik` (from real TTS audio).
  Convert to frames at 30fps; scenes are `<Sequence from
  durationInFrames>` back to back. Composition duration = sum of
  scenes, never a guessed 60s.
- Animations: `interpolate()` for zoom/pan/typing, `spring()` for
  pop-in text and highlights. Terminal lines type in; code lines
  highlight in narration order; bars grow to their values.
- On-screen text is short and large, different from the narration.
  Hook title shows only in the first ~3 seconds.

## Captions

- Timing source, best first: TTS word timestamps, then Whisper
  transcription of the final audio, then manual per-scene timing as
  emergency fallback.
- 3–5 words per line, active word highlighted, bold font with
  outline/shadow, positioned clear of the bottom ~15% Shorts UI zone
  and never covering the main visual.

## Render

- Still first: `npx remotion still src/index.ts Shorts out/frame.png`
  to check layout cheaply before any full render.
- Full: `npx remotion render src/index.ts Shorts out/video.mp4
  --codec=h264` — 1080x1920, 30fps, H.264 yuv420p, CRF 18–23,
  AAC 48kHz, loudness ~-14 LUFS (normalize audio before/at mux).
- Prefer GitHub Actions for full renders (see
  github_actions_narrated_video checklist D); local render is for
  stills, QA frames, and short tests.
- Dependencies pinned with lockfile; `npm ci` in CI. Node 20.
  Concurrency moderate — timeout/OOM usually means concurrency too
  high, not a code bug.

## Debug order (cheapest first)

1. Read the log from the first error, not the last.
2. Reproduce with one still frame.
3. Usual culprits: asset/font not committed, filename case mismatch
   on Linux, Node/dependency version drift, audio duration ≠
   composition duration, missing audio file for a scene.
4. Fix one thing, re-render, verify the artifact. Never stack five
   fixes and re-render blind.

## QA before calling it ready

- ffprobe: 1080x1920, 30fps, H.264 + AAC, duration matches audio sum.
- Frames at 0–1s (hook readable, not empty), middle (caption sync,
  visual not covered), end (clean loop/closer), plus a contact sheet.
- Longest on-screen text fits; busiest scene readable at phone size.
- Watermark/handle correct; music far under narration (-25 to -30 dB
  or ducked); no clipping.
- Report what was checked and what was not (e.g. visual-only QA means
  pronunciation still needs the owner's ear on named hard words).

## Boundaries

- No unaudited packages or install scripts (checklist E in
  github_actions_narrated_video). New dependency = read its license
  and install behavior first, the owner approves.
- No secrets in code or chat; API keys are GitHub repo secrets.
- Bundled fonts/assets only with recorded source and license.
