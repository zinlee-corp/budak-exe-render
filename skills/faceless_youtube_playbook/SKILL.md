---
name: faceless_youtube_playbook
description: Strategy and evaluation playbook for a faceless narrated Shorts channel (IT in 60 seconds) — picking one specific question per video, hook/rehook structure, honest packaging, retention and CTR evaluation over 5-10 videos, and reused-content guards. An original write-up of general principles, not copied from any public repo. Use when planning topics/titles, judging whether a format works, or deciding what to change after upload data. Pair with github_actions_narrated_video for production.
---

# Faceless YouTube Playbook (IT 60 detik)

Principles collected from peer-creator teaching and audited public sources (license-checked; no text copied from AGPL or unlicensed repos), tuned to IT topics with owner-written scripts.

## One video = one specific question

- Topic is a question, not a subject area: "Password lu sudah bocor
  belum?" beats "tentang keamanan password". "WiFi lemot salah siapa?"
  beats "tips WiFi".
- Fact-check before the script is locked. Emotion is allowed,
  invented facts/dialogue/events are not. Disputed or estimated
  claims are labelled as such on screen and in narration.
- Title and the first-3-seconds hook are decided before production,
  not after rendering.

## Hook and structure (60 seconds, 130–150 words)

- 0–3s hook: 7–10 words, a surprising fact/number plus an unanswered
  question. No greeting, no channel intro. The visual already shows
  the peak (the error, the result, the number).
- 3–12s context in 1–2 sentences. 12–40s body: 3–4 points, one
  sentence and one visual change each, with a rehook around 25–30s
  ("tapi penyebabnya bukan itu…").
- 40–55s payoff: answer the hook's promise; never hold the answer to
  the final second. 55–60s closer that loops into the hook or asks an
  A/B comment question ("ganti password atau aktifkan 2FA dulu?").
- Hook failures: generic opener, broad title without a question,
  overpromise the video does not pay. Judge hooks by first-3-seconds
  retention in Analytics, not by feeling.

## Packaging

- Title: question or curiosity claim + niche keyword, honest about
  the content. Clickbait that is not paid off kills retention and
  trust.
- Description: 2–3 sentences, context, sources for claims.
  3–5 relevant hashtags, not 20 random ones.
- Thumbnail: custom where Shorts allows it (channel/search surfaces),
  clean, no tiny text; the first frame itself must work in the feed.
- Schedule: a fixed time the channel can actually keep beats an
  ambitious one that breaks. Keep 2–3 rendered videos in stock.
  Judge upload times from Analytics audience data once it exists.

## Evaluation (patterns, not single videos)

Read in this order:
1. Viewed vs swiped away — the hook verdict. Under ~50% viewed means
   hook/first frame is weak; fix that before anything else.
2. Average view duration — 40–45s of 60 is healthy; near/over 60
   (loops) is excellent. Sharp retention drops mark the exact second
   viewers leave; that scene is the problem.
3. CTR against the channel's own baseline. CTR down + retention good
   = packaging weak. CTR good + retention bad = promise/content gap.
4. Comments and shares as emotion/discussion signal.

Decide on medians over 5–10 videos, change one variable per
iteration, and never rebuild the format because 3 videos were quiet.
Beginner traps: upload first check later, changing niche weekly,
judging from 1–2 videos, re-uploading the same video.

## Reused-content and copyright guards

- Same template frame is fine; content must be genuinely different:
  own angle, checked facts in own words, visuals following this
  story, original analysis/commentary. Mass template + swapped text
  + generic paraphrase is the reused-content failure mode.
- Copyright risk order: music, internet images/photos, unlicensed
  paid fonts, licensed data, voice cloning without permission.
  Keep a per-video asset list with source + license; unclear asset =
  replace before upload. YouTube's copyright check is the last net,
  not the plan.
- Music from YouTube Audio Library or per-track-checked free
  libraries; a popular song for 10 seconds still gets claimed.
  Disclosure and paid-promotion flags follow the facts.

## Token discipline

- The channel owner writes scripts; do not regenerate or repeatedly revise them
  with an LLM. Production cost lives in debug rendering and
  rewriting animation code — template + JSON data (see
  remotion_narrated_shorts) and cached audio keep it near zero.
- Research/fact-check is the only stage that should spend real
  tokens, and only on claims that will be spoken on screen.
