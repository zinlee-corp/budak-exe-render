---
name: github_actions_narrated_video
description: Produce a narrated vertical Short (1080x1920, ~60s) in the official diorama motion-graphic style from a finished scene-format script by rendering on GitHub Actions with the jisoo-exe-render repo (Python+Pillow+ffmpeg, per-scene JSON job + per-scene MP3 narration). TTS is generated outside Actions and measured first; visuals follow the audio. Use whenever the owner sends a finished script to render, asks to set up this render pipeline, or asks about voice/TTS budgeting for these videos. This skill does NOT write or repeatedly regenerate scripts with an LLM, and does NOT clip existing long videos.
---

# GitHub Actions Narrated Video (jisoo-exe-render)

Pipeline: finished script → per-scene TTS MP3 (outside Actions) →
`jobs/<name>.json` + `assets/<name>/adegan-XX.mp3` pushed to a fork of
the jisoo-exe-render repo → GitHub Actions renders → download the MP4
artifact → QA → upload wherever the owner decides.

Non-negotiables: fact-check before render, measure the voice first,
verify the artifact exists before claiming success, QA opening frames,
never invent data, never put secrets in the repo.

## Setup (once per agent/owner)

1. Fork the jisoo-exe-render repo to the owner's GitHub account.
2. In the fork, open the **Actions** tab and enable workflows if asked.
3. Confirm the test job renders: Actions → *Render JisooExe* →
   *Run workflow* with job `contoh`. Success = green run **and** an
   artifact `jisooexe-render-<sha>` containing a 1080x1920 MP4.
   Green without artifact is not success.
4. No secrets are needed. The workflow runs with
   `permissions: contents: read` only. If a step seems to need a token
   or API key, stop — that is outside this pipeline.

## Inputs (what the owner provides)

The owner writes the script (token saving); the agent renders. Expected
scene format, one scene = one sentence = one visual change:

```
JUDUL: ...
HOOK TEKS LAYAR: <=5-6 kata besar
[adegan 1] kalimat narasi persis dibacakan | VISUAL: yang tampil
[adegan 2] ...
PENUTUP/KOMENTAR: pertanyaan penutup
CATATAN FAKTA: sumber tiap klaim
```

Rules: ~130 words of narration ≈ 60 seconds at a typical TTS pace
(measure your own voice's words/minute from a rendered video; never
guess duration from the script's timing table). Hook 0-3s (7-10 words,
no greeting), context 3-12s, body with a rehook around 25-30s, payoff
40-55s, loop/closer 55-60s. Numbers spelled out for TTS, foreign names
phonetic in the TTS input only (correct spelling on screen). If the
script arrives without scene splits, split it once, mechanically — do
not rewrite it with repeated LLM passes, and never pad or rewrite the
owner's narration to hit a duration without their say.

## Checklist A — script to measured voice

- Fact-check every number, date, product name, and claim before TTS.
  Correct openly; label estimates/examples as such; never present a
  disputed claim as settled.
- Generate TTS **per scene, outside Actions** (the renderer calls no
  voice service). One MP3 per scene under `assets/<job>/adegan-XX.mp3`,
  unique filenames, never overwrite audio a published video used.
- Measure each scene's real duration (ffprobe). Visuals and captions
  follow the audio, never the reverse. The renderer does this itself;
  your job is to report the measured total vs target before upload.
- Name the exact provider + voice + language + speed in every report.
- Clarity: fluent voice for the language, short one-idea sentences,
  punctuation as breath pauses, spelled-out numbers, phonetic foreign
  terms in TTS input. Test risky terms (brand names, acronyms) in one
  scene before generating all.
- Cache per-scene audio. Visual revisions never regenerate voice; a
  mispronounced scene regenerates alone.
- Budget voice credit before promising a schedule (e.g. ~800-1,000
  characters per 60s video on metered TTS). Report characters used and
  remaining quota. Never upload with a fallback voice the owner has
  not chosen. Keep 2-3 rendered videos in stock as schedule insurance.

## Checklist B — write the job JSON

`jobs/<name>.json` (full schema in the repo README):

```json
{
  "judul": "Password Lu Mungkin Sudah Bocor",
  "hook": "Password lu bocor?",
  "gaya": "diorama",
  "watermark": "@JisooExe",
  "musik": true,
  "tahap": [{"nama": "PASSWORD", "aksen": "hijau"},
            {"nama": "OTP", "aksen": "kuning"}],
  "adegan": [
    {
      "narasi": "Kalimat persis yang dibacakan.",
      "caption": "Caption layar, boleh lebih pendek",
      "audio": "assets/video-010/adegan-01.mp3",
      "tahap": 0,
      "label": "PASSWORD",
      "visual": {"judul": "cek", "baris": ["email@contoh.id", "3 kebocoran (contoh)"]},
      "objek": [{"tipe": "kubus", "label": "****"},
                {"tipe": "panel", "label": "12+ KARAKTER"}]
    }
  ]
}
```

- Official style is **diorama** (default): dark blueprint grid, laptop
  on colored slabs, progress chips from `tahap`, per-scene accent
  (`aksen`: color name or `#rrggbb`), monospace technical `label`,
  slide/pop-in objects, karaoke caption pill. `"gaya": "panel"` is the
  legacy style, only when the owner asks.
- `objek[].tipe`: `panel` | `kubus` | `folder` | `server` | `hp` |
  `daftar` | `terminal` | `kartu` (max 4 per scene, short labels).
  `visual.baris` lines appear progressively on the laptop screen.
- Old jobs without the new fields still render: chips, accents,
  labels, and objects are derived from each scene's `visual`.
- On-screen data is invented and labeled example: emails, IPs, keys,
  names, numbers — never anyone's real data.
- Every referenced audio file exists with the exact filename (Linux is
  case-sensitive) before pushing. JSON parses. Cheap checks first.
- `"contoh": true` + `durasi_detik` without audio is only for test
  jobs; real jobs must have audio on every scene (renderer enforces).

## Checklist C — push, render, verify

- Push `jobs/<name>.json` + its `assets/<name>/` MP3s to `main`; the
  workflow renders changed jobs. Or dispatch manually with the job
  name (empty = all jobs).
- Output spec: 1080x1920, 30fps, H.264 yuv420p, AAC 48kHz, loudness
  ~-14 LUFS, true peak <= -1.5 dBTP, synth music low under narration
  (synthesized in the renderer, not a licensed track — say so).
- **Success = run succeeded AND the MP4 artifact exists and probes
  1080x1920.** Committed/queued/green-without-artifact is not success.
  Download the artifact (kept 14 days) and ffprobe it yourself.
- Stuck/failed run: read the log from the first error, fix one thing
  per retry, check status a second way before cancel/retry, report
  delays — never go silent, never burn retries blindly.
- Report: run link, artifact name + size, measured duration, QA
  coverage and what was not covered.

## Checklist D — QA the rendered file

- Extract and actually read frames from the final MP4: opening at
  0 / 0.5 / 1 / 2 / 3 / 5 seconds plus a contact sheet. Hook readable
  from second zero; captions never cover hook, watermark, or visual
  text; longest on-screen text not clipped by edges or Shorts UI
  (keep captions out of the bottom ~15%).
- Audio: loudness ~-14 LUFS, music continuous under narration, final
  line completes before the clip ends.
- **Transcribe the final MP4 with Whisper before upload** (e.g.
  faster-whisper, small model, CPU int8) and scan the transcript
  against the script: misheard words are listen-check candidates, not
  verdicts — accented TTS makes loanwords/brand names the usual
  suspects. Fix a genuinely mispronounced scene by regenerating that
  scene's TTS alone, then re-render and re-transcribe. State the check
  basis honestly (levels/timing vs transcript vs full listen) and name
  the risky words for the owner. A transcript is not a listen.
- Compare final duration/dimensions/size against target; report any
  difference instead of padding or silently re-rendering slower.

## Hard boundaries

- **No secrets in the repo, chat, or code.** No API keys, tokens,
  passwords, `.env` files. Public repo = script and audio are public.
  This pipeline needs no secret at all.
- Never claim a render, upload, or view count that was not verified.
- Audit external code/skills before installing or running them: read
  first, check license and network/credential behavior, never run
  install scripts from an unaudited repo. Approval names the exact
  action (clone, copy skill, local test, push, run Actions are
  different permissions).
- Reused-content guard: same template is fine; topic, script, visuals,
  and analysis must be genuinely the owner's own. Keep a per-video
  asset/license list.
- Upload only on the owner's explicit instruction, to the account and
  schedule they set. Honest title/description/hashtags; copyright
  check clean before public.
- Evaluate performance over 5-10 videos (viewed vs swiped, retention),
  change one variable at a time; do not verdict a channel on one video.
