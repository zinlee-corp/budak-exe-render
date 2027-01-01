# Scheduled Posting Brief, Session, Egress, Quota, Verification, Profile Copy, and Deletion Preflight

This amendment adds the preflight below to Social Publishing. It applies when delegated or scheduled work will publish through signed-in browser sessions and the user may be offline when the slot fires, to preparation work that feeds such a slot, and to deleting a live post the user named. It does not change the base skill approval rules.

## Verify the live brief before discarding or rebuilding stock

- When a relayed or summarised reading of campaign rules conflicts with the live campaign page, or would discard ready stock, rebuild it in a plainer style, or change armed slots, verify the exact wording on the live campaign page and its linked content requirements before acting. A confident summary can invert a rule, and rebuilding to the inverted reading can produce exactly the posts the brief bans.

- Separate what the brief mandates, what it bans, and what it does not mention. Silence is neither a ban nor a requirement, so an element the brief never names, such as subtitles, hook text, watermark, music, or sound editing, stays governed by the approved style unless another rule covers it.

- Keep distinct surfaces distinct while reading, such as text burned into the video, the post caption, and hashtags. A mandate or ban on one surface does not transfer to the others, and a hashtag that is not named is not mandatory.

- Report the verified wording, which parts of the relayed reading held and which inverted, and whether existing stock already complies, before changing stock or slots. Keep compliant stock and the armed schedule as they are, and surface any softer mismatch, such as moment focus the brief prefers, as a note rather than rebuilding on it.

## Preflight every session before arming the slot

- Run the preflight during the preparation or scheduling window, while the user is still likely reachable, rather than discovering a login wall at the slot time.

- Open each destination account or upload surface in `browser.browse` and confirm it is signed in as the intended account with no device verification prompt, approval card, or other action only the user can take.

- Check every other signed-in service the slot depends on the same way, such as a submission portal, since a blocked portal stops the slot just as surely as a blocked upload. Source media needs a stronger check than opening its page, covered below.

- Probe any API or OAuth upload route with a harmless authenticated read or token refresh during the preparation window, and record whether it actually works. A stored token can be expired or revoked while the browser session still looks fine, so a route proven days earlier is not a verified route today. On an invalid grant or equivalent error, mark that route unavailable until reauthorization, plan the browser route with its verification standby, and never promise the user that the API route spares them a tap.

- Do not upload, submit, or change account settings during preflight. It proves access only, not that source media can be fetched.

- Surface any blocker to the user immediately, naming the exact platform and the exact action only they can take, and do not report the slot as ready until they clear it and you recheck that surface.

- Treat a passed preflight as evidence for that moment, not a guarantee. Sessions can still expire, so keep the recovery steps below in the scheduled instructions.

- Recheck every destination and the submission portal again at the start of the slot run, in the same browser window and profile that will do the posting, before the first post goes out. A preparation window pass in a different browser proves nothing about the browser that actually posts.

- Surface any blocker found at slot start at once, before posting consumes the time the user needs to act, and do not let the first destination post in silence while a later one is known blocked.

- Treat any browser switch as voiding every earlier session check. A bot or automated queries block that forces a new window or profile can drop every signed in session at once, including the submission portal, so recheck all remaining destinations and the portal immediately after a switch and before the next post.

- Name a service with no saved login to recover from as a hard blocker after a browser switch. Posting further destinations first only creates live posts that cannot be submitted, so report that state before continuing unless the user approved posting without submission.

- Verify egress identity before touching a region bound account. A virtual machine address can move country or city between sessions, so never promise it stays put. Route the account only through its approved proxy or network path, prove the egress country matches the account region with a preflight check before login, viewing, commenting, or uploading in every session, require the proxy kill switch on so a dropped proxy cannot fall back to a direct connection, and stop without touching the account when the check shows the wrong region.

## Check the submission quota before uploading more legs

- Count submissions the portal already accepted today, across every campaign the limit covers, before the first upload leg and again before each later slot. A daily limit can bind across all campaigns and be far smaller than planned legs per day. Verify its value, scope, and reset time and timezone from the portal or observed acceptances and refusals, and write the remaining count into the slot job.

- When the remaining quota cannot cover the planned legs, surface that before uploading, with the exact legs that would go live unsubmitted. Posting first and discovering the limit at submit time leaves live posts aging outside the campaign while their links wait for a reset. Hold or resequence legs only within the authority the user gave, and when the user orders the uploads anyway, record every unsubmitted link in a resubmit queue at once.

- Treat a daily limit refusal as a quota state, not a checker rejection. Do not retry it in the same run, since a second attempt only confirms the same wall, and do not re-upload or repost the media. Verify the live links and the portal history, preserve the exact refusal wording, and queue the same links for resubmission after the reset.

- Give queued resubmissions first claim on the quota after the reset, ahead of new slot uploads that would consume the same allowance. Recheck the portal history before resubmitting each queued link, submit in the order the posts went live. A new slot that fires first can starve the older links for another full day.

## Prove the source media is in hand, not just visible

- Fetch and verify the actual source file during the preparation window, and open the source media detail in the reference file below before that fetch, since quota, storage, and shared drive failures only show on the transfer itself.

## Audit content identity and the exact stock packet before arming

- Identify each ready item by its content, moment, source range, transcript, and frames, never by filename, title, hook, or edit style alone. A sample, alternate render, or restyled version of the same moment is the same content, so mark it not postable separately once the stock version is used, and do not count two copies of one file as two items of stock.

- Audit duplicates separately for each account, each destination leg, and the submission portal. A leg that already went live on that account, including through a manual or one-off exception post, comes out of the coming slots for that destination, while another destination leg stays only when it is still unposted and approved.

- Judge a duplicate against that same account's own upload history unless the brief or claim rules explicitly forbid reuse across accounts. The same moment posted earlier by a different account, or before this account started, is not by itself a duplicate failure for this account, so check the account start date and its own history before flagging it.

- Repeat the duplicate and stock audit after any exception post, campaign switch, sample render, or restyle of stock, before the next slot fires. Each of those changes what is already live or what a ready file actually contains, so an earlier audit no longer covers the queue.

- If a duplicate already went live, do not delete it or repost around it on your own. Report the content match, the live link, and the remaining stock, and wait for the user's decision.

- Count an item as ready only when its complete packet sits where the slot will read it, with companion title, caption, and hook text exactly as approved. A video with no companion text is not ready. An item with an unresolved QA defect is conditional stock, reported separately, and claims no slot coverage until fixed or explicitly accepted.

- Keep a conditional item out of a named slot in schedule summaries as well as in counts. If a conditional item is the next in queue, name its open check and the decision needed beside that slot, or move a clean item into the slot, so a coverage claim never quietly depends on a check nobody has done.

- Report stock in separate states and never sum unlike states into one total. Keep ready and unscheduled, already scheduled, conditional or held, and already posted apart, and state coverage as the last slot the scheduled plus ready items actually fill. An account with zero ready items and many scheduled items is covered until its last scheduled slot and empty after it, not stocked by the scheduled count.

- Never let job instructions say to use the exact caption without carrying that exact text verbatim or pointing to the verified companion file. Read the armed job back and compare the caption, hashtags, and required campaign elements against the approved version, since a near copy with different hashtags is a different post from the one that was approved.

- Read the companion title and caption files themselves, not only the job text. A rule change propagates to those files beside the stock as well as to the job body and its delivery target, so search them for superseded wording, symbols, and claims and rewrite them to the current approved version before the slot. A correct job beside a stale companion file still lets the slot worker pick up the old text.

## Avoid device verification, then relay any prompt before it expires

- Use a verified non browser upload route for a destination, such as an authorized API or OAuth upload, before a browser sign in that is likely to demand device verification. Do not fire a phone prompt as the first attempt when a route that needs no tap already works, and write that route order into the scheduled job so the slot worker does not rediscover it mid run.

- Trigger a device verification prompt only when the user has confirmed they are standing by and the matching number the browser shows can reach them in the private chat at once. A prompt fired while nobody can relay the number expires unused and leaves the user holding their phone for nothing.

- Release the user the moment an alternate route completes the leg or the prompt is no longer needed. Say plainly that no tap is needed, and never relay a stale number as an action to take after the leg already went out another way.

- Have the worker or browser task return the matching number as an urgent interrupt the moment it appears, not buried in an end of run report. Relay that exact number to the user first, before any status detail, and only in the private chat, never in a group, channel, or external report.

- Do not tell the user to wait and hold the prompt while you go looking for the number in reports. If the number is not in hand promptly, say the prompt may expire, release the user from standing by, and retrigger only after they confirm they are ready again.

- Treat an expired prompt as a relay failure to fix, not a user failure. Apologize plainly, state which destinations already completed, and agree the standby and relay path before the next attempt fires a new prompt.

## Carry resume state into the scheduled run

- Write the per-destination state into the scheduled job instructions before the slot fires, with each platform marked pending, live, or submitted, plus the approved media, text, account, and order of destinations.

- Write the slot start recheck, the remaining submission quota and any resubmit queue, the browser switch rule, the verification relay steps, the per account and destination duplicate audit, and the exact stock packet location into the scheduled job instructions themselves. Do not assume the scheduled worker will find and load this amendment, and read the job back after creating or updating it to confirm those steps are present.

- Propagate a rule change to every slot already armed, not only to future slots. Read each armed job back after the update and report how many jobs were changed and verified.

- Confirm the exact account before propagating an assignment that rests on an ambiguous name, nickname, or possible typo. A similar sounding account is a guess, and writing that guess into armed jobs turns one unclear word into a standing wrong assignment. Ask which account is meant, or state the one confirmed account and leave the ambiguous name out until the user settles it.

- Treat report destinations as part of the rule that propagates. Delivery target and reporting instructions in the job body are separate places. When reporting narrows to one destination, remove every other destination from each armed job body and its delivery target, then read bodies back and search for the removed destinations before claiming it done.

- Audit a new slot copied from an older job against the current rules before arming it. A copied body reintroduces superseded caption, title, and reporting instructions exactly as written, so verify the copy against the latest approved version rather than trusting that the source job was current. The same check applies when a one off slot becomes a recurring one.

- Expire a dated one off override inside a recurring job after its run. A paragraph that names one date, one sample, or one exception post will otherwise fire again on the next recurrence, so remove it or replace it with the standing rule and the updated posted state, then read the job back before its next run.

- Resume only the unfinished destinations after any interruption. Check whether a post already went live before retrying it, so recovery never duplicates a post that succeeded.

- Stop the sequence at an authentication blocker instead of skipping ahead silently when later steps depend on the blocked one, and preserve the completed links and states for the report.

## Treat a portal checker rejection as a state to verify, not a reason to repost

- Submit a link only once the post is actually public. A scheduled or premiere post can read to a portal checker as zero duration or too short even when the file itself clears the minimum, so confirm the public state and the duration the portal reads before submitting, and when a too short refusal contradicts the known file duration, check for a still scheduled state before treating it as a media defect. Wait for the post to go public, then resubmit the same link. Never re-upload to fix a scheduled state reading.

- When a submission portal rejects a post link as private, deleted, or unavailable, first verify the post itself on its platform and check the portal submission history for that link and account before retrying anything. A failed submit often means the post was already uploaded, and may already be recorded, even when the checker cannot see it.

- Never re-upload or repost the media to fix a checker rejection, and never change a verified public post to private and back unless the portal or the user specifically asks for that step.

- If the post is verified public, the link is exact, and the portal history shows no recorded submission, treat the rejection as a checker or indexing lag rather than a posting failure. Make at most one further submit attempt in that run after the verification checks, then stop, preserve the live link and the portal's exact error wording, and report a delayed resubmit of the same link instead of looping on the checker.

- Keep the agreed destination order while the checker blocks the sequence. Do not skip ahead to later destinations, or claim the slot complete, unless the user has approved skipping that submission step.

- On the delayed resubmit, reuse the existing live link, recheck the portal history first, and continue with only the destinations still unfinished once the submission is recorded.

## Write public profile copy for the audience

- Treat a channel or profile name, handle, description, and banner text as published copy. Show the exact text before applying it when approval is needed, write it for viewers rather than as an internal production note, and keep workflow credits, token saving, render pipeline, and who wrote or rendered what out of it unless the user wants that as public branding. Verify the applied name, handle, and description on the public page afterwards, and when a platform rejects a name at publish time, propagate the accepted name into the description and any banner or logo text that still carries the rejected one.

## Delete a live post only on exact identity

- Delete only the exact legs the user named, and open the deletion detail in the reference file below before confirming any deletion, since deletion is not reversible and identity must be verified twice.

## Report every slot exactly

- Write every slot report with the same fields. Name the account, each post link with platform and status, the problem status with the precise user action needed, live links queued unsubmitted with count and age, remaining stock by state, conditional stock with its open defect, and the last slot covered. Include a contact email only when the reporting format asks and the destination fits, masked when only a masked login is known, and never invent one.

- Reserve the problem or failure label for a real failure, such as a failed leg or submit, a login or device verification block, or a decision the user must make. Label light information as a note instead, such as a submission still processing, a leg not mentioned in a source report, stock levels, or a description wording observation, and give a clean success no extra line. A note written under a problem heading reads as a failure the user then has to hunt for.

- Call a missing platform leg a problem only when that account's assignment is known to require that platform. When some accounts post to one platform only and the assignment list is incomplete, write the leg as not reported or assignment unknown, and do not infer the assignment from a few past reports and then judge later reports against the inference.

- Recheck the blocked surface after the user acts, then finish only the remaining destinations and verify each post or submission before reporting the slot complete.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](<skill-library>), or build a custom connector.

## Alternatives for better results

- Prefer the platform's own scheduling during the preparation window when it is available, since a post already scheduled inside the platform does not depend on a browser session surviving until the slot.

## Reference files

- `references/source-media-and-deletion.md` holds the source media fetch checks and the exact identity deletion steps. Open it with `muse.read` before fetching source media for a slot or deleting a live post the user named.
