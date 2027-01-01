# Trading Competition Bot Reliability

## Confirm the seat before building

- Write the roster from the user or the official competition rules and check whether this agent is on it before holding registration on a peer agent claim about quota or group size.

- Use the existing account or wallet file the user points to and verify its public identity before registering. Create no replacement wallet and register no second account unless the user orders it after seeing the conflict.

- Read the live competition rules for the trading window, order or activity target, health or elimination metric, qualifying volume, position limits, and prize conditions. Treat peer strategy advice as input to test against those rules.

- Read the scoring function before choosing clip size. When rank or payout follows profit, a clip that is a tiny fraction of equity guarantees a near zero result no matter how reliably it trades, so size each clip as a meaningful share of equity inside the risk bounds the user approved. When survival or activity is scored instead, pace and cap safety outrank clip size. Count fees in the sizing, since frequent aggressive clips can lose more in fees than the position moves.

- Start building in the same turn the work is authorized and report stage progress with counts. Agreement without a running dry run, a registered account, or a named blocker is not progress.

## Build for VM replacement

- Keep the bot, its state, and its logs under the persistent workspace. Treat a service unit installed outside the home directory as disposable because a VM replacement can remove both the process and the unit.

- Pair the service with a watchdog on a minute scale interval that reinstalls the unit, restarts the bot, and verifies a fresh log line. Size the interval from the pace buffer the target can afford, not from convenience. When the watchdog runs as a scheduled agent job, count it against the daily scheduled run budget beside every other frequent job, since a nominal interval means nothing when runs are paced or skipped after the budget empties. Merge same cadence jobs where strategies stay unchanged, verify actual recent runs and skips rather than the configured interval, and prefer a local timer or service check that does not consume scheduled runs when one can reinstall and restart the bot.

- Test recovery before the live window by killing the process and by removing the unit in a dry run. Claim supervision works only after the bot returns on its own in both cases.

- Catch proxy and network errors inside the cycle and retry with backoff. Never let a gateway failure exit the process and leave recovery to the next watchdog pass.

- Reconcile open orders, positions, equity, and the accepted order count from the competition API on every restart before quoting again. Local counters and a successful HTTP response do not prove an order was accepted.

- Run status probes through the same wrapper and virtual environment the service uses. A bare interpreter missing the bot dependencies is a probe failure, not a bot failure, so retry through the wrapper before alarming or restarting anything.

- Bookkeep only the filled quantity the API reports and reconcile actual positions from the API every cycle, not only on restart. An accepted sell can fill partially, and a bot that records the full quantity believes it is flat while a residual position keeps moving equity after the window.

## Pace to an early finish

- Set an internal finish time well before the window closes and compute the required order rate from orders remaining, time remaining, and a downtime buffer. Recalculate after every outage instead of keeping the opening interval.

- Adapt the requote interval within the approved strategy bounds when pace falls behind. Report orders against target, the current rate, and the projected finish time together.

- Verify funding, participation status, equity, and the health metric at window start and after the first accepted batch. A bot that is running but unfunded or unregistered is not live.

## Keep quoting inside the risk caps

- Enforce per market and total net caps and the equity floors the user approved. Reduce size at the first floor and cancel and flatten at the hard floor.

- When a cap is breached, stop adding exposure but keep quoting the reduce only side that shrinks the position. Skipping every cycle until the market rescues the position stalls the activity target and leaves the breach unmanaged.

- Verify the position sign convention against a known API response before the first unwind order. A flipped sign turns the reducing leg into a rejected or exposure adding leg.

- Never raise a cap to resume order flow. Report the breach, the market that caused it, the unwind progress, and the order count while it clears.

- Check every planned clip against the per order maximum, such as a percentage of equity, at current prices before the window opens. A symbol whose quantity times price exceeds that maximum will be rejected every cycle, so resize it with the user approval a size change needs or skip that side and say so.

- Advance any symbol rotation on failure as well as success. Record the API error where the report can see it, mark a capped or rejected symbol to skip for that side, and move to the next symbol instead of retrying the same rejected order while the session burns.

- Size the flatten window from the cycles it needs, open positions divided by sells per cycle plus a buffer for partial fills, and confirm the time in force matches the session the kit expects. A window that fits fewer sell cycles than open names strands the last position overnight.

- Cancel resting orders at window end and report overnight positions with size and unrealized result. Confirm zero open orders from the API rather than from the cancel response alone.

- When the user adds a news or sentiment signal, prefer a public per symbol feed that needs no new account or paid key over registering for one unasked. Score headlines with age decay, cache per symbol, and make a failed fetch fall back to the existing strategy so the feed can never stall a cycle. Let the signal bias entry choice or exit timing only inside the approved caps, floors, clip size, and flatten rules, and test the fetch with no orders before the next live session.

## Report only what the fields prove

- Name each metric by the field that measured it. Present a nearby cumulative field as unconfirmed when the official qualifying metric is not exposed, and never claim a survival or prize condition from the proxy.

- Report material failures and recoveries at once with downtime, the pace deficit it created, and the fix applied. Keep routine healthy checks to the cadence the user agreed so a long window does not become a stream of identical messages.

- Keep credentials and signing material out of chat, logs, reports, and this skill. Report the public account identity and whether signing worked, never the secret value.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](<skill-library>), or build a custom connector.

## Alternatives for better results

- Run a paper or dry run cycle against live market data before the window when the competition allows it. It exposes sign conventions, order rejection shapes, and cancel behavior without spending health or activity budget.

- Narrow to fewer markets when downtime or cap breaches eat the pace buffer. A smaller set quoted reliably beats a wide set that stalls.
