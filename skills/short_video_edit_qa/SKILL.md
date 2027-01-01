# Short Video Edit QA

Use this before rendering a batch of short vertical clips, a style sample that imitates a reference edit, campaign stock, or narrated scripts, and again on the rendered files before presenting any of them as ready or assigning upload slots. A sparse contact sheet proves the file exists. It does not prove the opening works.

## Turn the reference, brief, and corrections into a checklist

- Write down what the reference actually does before rendering, such as caption size and placement, zoom rhythm, color treatment, watermark placement, and how the music sits under dialogue. Name the tools that can produce each element, and say plainly which element the current stack cannot reproduce instead of claiming the style from the idea alone.

- Carry every detail the user corrected on an earlier version into the next render as a named check with its timestamps. A correction list is the QA list for the next version.

- Extract every mandated branding element from the brief or its example assets before rendering, with its required size, placement, duration, and exact wording. When payment or eligibility depends on a logo or banner, or the brief calls it very large, treat its scale as a hard gate and match the example scale rather than shrinking it for a cleaner frame. If no example or size is available, state the planned share of frame width and get it settled before a batch renders.

- Extract every brief exact field verbatim into the same checklist before rendering, surface by surface, including an exact caption, title, description, hashtags, a mandated comment with any required action on it such as liking or pinning it, mandated on screen text or lyrics with their content and order, the sound to add and where it starts, duration bounds, and the watermark. Check each rendered file and its delivery packet against that list before calling it ready. Exact means no additions, so hashtags, a title, or an emoji appended to an exact caption fails the check however relevant they are, and a clip missing mandated on screen lyrics is not ready however clean the edit looks. A surface you have not checked in the brief is unchecked, not free for improvisation.

- Scope a user override to the rule it names. Proceeding despite one brief rule the user set aside does not waive the rest, so keep complying with every other exact field and flag the set aside rule once. When the user asks for an extra that conflicts with an exact field, such as hashtags on an exact caption, give the brief exact copy ready version first, name the conflict, and label any noncompliant variant as a checker risk. Never let that variant become the default packet for later clips in the batch. A short request naming one surface, such as asking for hashtags or a comment, is a request for that surface's brief exact text first, not licence to invent growth copy for it, so answer with the mandated text and its required action before offering anything extra.

- Verify timed on screen text against the official audio it must sync with. Check spelling, line order, and timing from the stated sound start point, read a frame for each line and for any instrumental gap that should stay empty, and state the required sound start offset in the delivery packet so the upload does not drift out of sync.

- Prove the transcription route before a render batch starts, not after it finishes. Check that the model, library, or connector the route needs is actually installed and runnable on a short sample, and line up an alternate route when it is not. A missing tool discovered at QA time makes every clip in the batch conditional rather than ready, however clearly the caveat is disclosed, until the final files are transcribed or the user explicitly accepts uploading them unchecked.

- Check the paid campaign clock before building or holding stock for it. Read the live budget remaining, rate, per post and per account caps, and deadline, and estimate the budget left at each planned upload time from the recent burn rate. A fast burning campaign can end while finished stock waits for a first video result, so surface that expiry risk once with the accelerated queue and the sample first tradeoff before a batch renders or a hold settles, then follow the user decision without rewriting who made it. When a new brief arrives without its campaign link, get the link and verify those figures live before rendering, and render one sample in the new style before any batch.

- Estimate narrated duration from the measured voice, not the script timing table. Generate or measure the voiceover per scene first, or estimate from the script word count at the chosen voice pace measured on an earlier video, and compare the total with the script target before assigning upload slots. A fast voice can turn a script timed at 60 to 75 seconds into a clip near half that length, so flag a material shortfall on the first affected script and settle upload as is against a slower render once for the batch, rather than rendering every script and holding all their uploads on the same open decision. Never pad or rewrite the user script to hit a duration without their say.

## Inspect the opening densely, not from a sparse contact sheet

- Extract and read frames from the actual rendered file at the opening seconds, such as 0, 0.5, 1, 2, 3, and 5 seconds, plus a contact sheet across the whole clip. Read the frames with `muse.read` and judge the output, not the render settings.

- Confirm the main face, eyes, and expression are readable from second zero and through the first five seconds. Give the tracker headroom or a slight zoom out early when a punch in or a tight source crop cuts the forehead, eyes, or chin.

- Compare a cut or occluded face against the source frame before calling it a source problem. If a wider crop or a shifted center would show the face, it is a render choice to fix. If the source itself covers the face, name the exact seconds and say so.

- Check that captions, hook text, logos, and watermarks never cover the face or each other in the opening frames, and that required logos stay present for the full duration the brief asks. Measure a mandated logo or banner in the rendered frames as a share of frame width, and confirm every word on it reads at phone size. Presence alone does not pass a size requirement, and a banner that reads only when zoomed in has failed it.

## Check text, contrast, and frame fill against the actual picture

- Read the hook as a new viewer would. Keep the curiosity hook separate from any campaign or brand label the brief requires on screen, and replace a label that only names the campaign or topic with a short hook drawn from what the clip shows, without spoiling the payoff. A decorative label can usually sit smaller elsewhere, but that never applies to a logo or banner whose size the brief fixes or whose prominence gates payment or eligibility.

- Check every caption color against the costume, skin, and background behind it at that timestamp. Lock caption colors to a small high contrast set with a thick dark stroke or shadow when any color blends into a bright or same colored background, and confirm each word reads in one glance at phone size.

- Measure the dead area. Plain black bars that take a large share of the frame need a reason, such as covering a source overlay, and even then crop close to the overlay boundary or fill the remainder with a blurred version of the same video so the frame feels full.

- Look at every frame edge for remnants of the source, such as burned in captions peeking out, donor or winner names, other logos, and platform overlays. A second caption line under yours is a failed crop, not a style.

## Check audio and spoken words on the final file

- Listen to the opening and the payoff when the tools allow it. Keep music under dialogue from the first second, with ducking where speech starts, and confirm the final line completes before the clip ends.

- Check music continuity across the whole clip, not only its total level. Measure the music stem or the residual after dialogue per second, and treat a mid clip stretch where the bed drops out and later returns as a defect even when overall loudness passes. A looped bed needs a crossfade at every join, and dynamic loudness or ducking must not bury it under dialogue for seconds at a time.

- When a dropout is reported, check the source track per second before blaming it. If the source has no silent stretch, rebuild the mix with a constant low music level and a planned fade out, then prove continuity with the per second levels in the report.

- Say whether the music is a licensed track, a platform sound, or synthesized, and never present a synthesized bed as the reference track.

- Verify names, game or topic terms, and amounts against any burned in source captions or a reliable transcript before burning them into your captions. Omit a word the speech recognition cannot settle rather than inventing it. A garbled phrase already burned into the captions is a defect to fix by correcting the caption text and rerendering, not a footnote on a ready clip.

- Treat an unresolved spoken phrase the same way when it could carry profanity, a brand, a name, or another brief violation. Resolve it from the source audio or captions, cut around it, or hold the clip for an explicit user decision. Do not count it as ready stock while the question is open.

- Transcribe the final rendered file itself across its whole duration before calling it ready, and scan that transcript for every occurrence of profanity or another brief prohibited word. The source transcript and the caption script are not substitutes, because both can omit or garble a word the final audio still carries, including in the first seconds before the hook settles. Visual frames plus audio levels never clear spoken words.

- Repeat that final file transcription after any audio change, such as removing a music bed, remixing, or censoring. When one violation is found, search the whole clip for repeats of it rather than fixing the first occurrence only, apply the same fix to every version that shares the audio, such as a sample and the stock file it restyles, and confirm the burned in captions do not spell the word out. Prove a censor with a fresh transcription of each fixed file.

- State the limits of the check in the report. Word timestamps are not proof the captions sound right, and a transcript check is not a listen. Name the basis for any clean spoken claim, and report a borderline phrase, such as a mild insult in banter, in its exact words rather than folding it into that claim.

## Present the result with its caveats intact

- Carry every caveat from the render or QA report into the message to the user. A cut face, tall bars, static crop, missing face tracking, or synthesized music that the worker noted does not disappear in the summary. In a batch report, attach each caveat to its own clip and never let an aggregate pass claim cover a clip whose check was partial or whose caption or audio question stayed open.

- Fix and rerender when a named check fails and the fix is in reach. Present a clip with a remaining defect only as an attempt, naming the defect and its seconds, never as ready. Count stock coverage from clean clips only, and report conditional clips separately with the decision or fix each one still needs.

- Propagate a correction to a mandated element through every render and packet it touches. When the user corrects a logo size, watermark, lyric, caption, comment, or other brief element, invalidate the old versions in ready stock and in any render already under way, rerender or recheck each queued clip against the corrected spec, and report the ready count only from versions that carry it. Search prepared queues and proactive packets as well as delivered ones, since a queue assembled before the correction still carries the stale text. When the correction is to delivered text, send the corrected exact text and name which earlier packets to discard, since a corrected render beside a stale caption packet still fails at upload.

- Report which checks passed, which failed or stay unverified, the duration and dimensions, and whether anything was posted. Let the user's verdict close a style sample, and record their corrections as the checklist for the next version.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](<skill-library>), or build a custom connector.

## Alternatives for better results

- Render an opening only test of the first five seconds when framing or hook placement is the open question, so the user judges the decisive part before a full batch renders in that style.

- Render two opening crops or hook variants when the source framing is tight, inspect both against the checklist, and present the one that keeps the face readable.

- Keep a small set of licensed music tracks ready before a style session when the reference depends on a music bed, so samples are judged on the edit rather than on a synthesized substitute.
