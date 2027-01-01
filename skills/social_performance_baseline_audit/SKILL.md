# Social Performance Baseline and Small Sample Audit

This amendment adds a contaminated baseline check, a pre distribution technical variable check, small sample decision rules, and an audience geography check to Social Content Performance. It applies when an account has very low reach, when the owner or team may be generating much of the viewing, or when a schedule or format decision rests on rates from a handful of impressions. It does not change the base skill rules on metric names, account scope, or presenting results.

## Separate plays from an organic baseline

- Ask who generated the viewing before calling any view total a baseline. Owner, team, test, and repeated checking views, including viewing from changed networks, contaminate the total, and a public play count cannot separate them from organic viewers.

- Report the contaminated total as plays only, with the organic baseline stated as unknown or near zero when the evidence supports that, never as measured organic reach. Use unique viewers and traffic source from the platform analytics to separate them when available, and say plainly when that check still needs the account owner to open analytics from a trusted session.

- Treat a best post picked from contaminated plays as unproven. A handful of replays by one person is not evidence that its hook or format worked.

## Check what happens before a viewer sees the post

- Inventory the technical variables that act before any human judges the content. Cover the upload route and whether posts are public, account verification and feature eligibility, dormancy and theme changes, posting cadence and automation patterns, and any network or automated queries block touching the account or its pages.

- Present each technical variable as verified, ruled out, or unchecked, with the evidence for that state. Do not present an unconfirmed trust score or similar platform internal as a fact, and do not omit the whole class because the research started from scheduling or content literature.

- Name the one analytics check that would settle the open variables, such as impressions or shown in feed, viewed against swiped, unique viewers with traffic source, audience geography, and feature eligibility in one session. Do not start counting a test period until that check is done, because otherwise the test measures an unknown.

## Judge rates by their denominator

- State the denominator beside every rate. A viewed percentage, click rate, or retention figure from a small number of impressions carries a wide uncertainty range, so compute or estimate that range before blaming the hook or format.

- Split the decision by impression volume. Below roughly twenty impressions per post, treat the result as a distribution or account question and ignore the rate. In a middle band, pool posts in the same format before judging the rate. Only at a large denominator, roughly a hundred or more impressions per post, judge the rate post by post.

- Keep one format and one schedule fixed during a test window long enough to pool, and write the decision branches down before the window starts. Changing format, cadence, and timing together leaves no variable to credit or blame.

## Verify geography before using timezone logic

- Verify the account audience geography from its own analytics before choosing posting times from another timezone. A benchmark study of brands with a verified audience in one country does not transfer to an account whose geography is unknown or mostly elsewhere.

- Check the spacing a schedule creates, not only each slot time. Several posts clustered in a few hours followed by a long empty stretch is a different test from posts spread across windows, and a slot chosen as a geography probe should be labeled as a probe rather than a proven best time.

- Attack your own recommendation before presenting it. List the strongest alternative explanations, such as contamination, technical blocks, small samples, and wrong geography, and show what evidence would change the recommendation.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](<skill-library>), or build a custom connector.

### When available

- These connectors depend on the user's channel or devices. `muse.connector_search` shows which ones this session has.

- [vidIQ](<connector-docs>) for YouTube channel, video and subscriber analytics.

## Websites

- [YouTube Studio](https://studio.youtube.com/) for shown in feed, viewed against swiped, unique viewers, traffic source, geography, and feature eligibility. Carry the exact account and period into `browser.browse`, and verify each figure with its metric name before using it.

- [TikTok Studio](https://www.tiktok.com/tiktokstudio/) for TikTok account and post analytics. Carry the exact account and period into `browser.browse`, and verify each figure with its metric name before using it.

## Alternatives for better results

- Schedule the review for after the pooled test window matures, with the decision branches written down in advance, instead of rejudging the schedule after every post.
