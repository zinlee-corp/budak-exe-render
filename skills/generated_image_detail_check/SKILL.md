# Generated Image Detail Check

Use this when generating or editing an image where exact details matter or the result is a subjective likeness the user will judge, above all when the user has corrected an earlier version. A correction the user repeats is a check that did not happen.

## Turn the request into a detail list

- Write down each detail the user named as a checkable statement before generating, including exact placement, contact, posture, count, text, and what must stay unchanged from the reference.

- State spatial relations with their landmarks, such as which line, edge, hand, or surface a detail must connect to, rest on, or stay clear of. A relation the user can see is wrong at a glance needs that precision in the prompt and in the check.

- Carry every detail that already passed into the next edit prompt as a keep unchanged instruction, so fixing one detail does not break another the user already approved.

## Inspect the actual output before presenting it

- Open the generated image with `muse.read` and judge it against the detail list yourself. The generation result and your prompt are not evidence that the detail landed.

- Enlarge or crop the region each exact detail lives in when the full image is too small to judge it, and read that crop before deciding. If you cannot inspect at the scale the detail needs, say the detail is unverified rather than claiming it is fixed.

- Check contact and support relations explicitly. Confirm a held or worn object touches the right body part, a seated or standing figure rests on the named surface, and nothing floats beside the landmark it should connect to.

- Compare the output with the reference for the elements that had to stay the same, such as identity, clothing, style, and background, and name any drift you find.

## Regenerate or disclose, never hedge a miss into a success

- Regenerate or edit again when a named detail fails inspection, and change the prompt for that detail rather than resending the same words. Anchor the landmark again, state the wrong placement to avoid, and keep the passed details locked.

- Present an image with a remaining miss only as an attempt, naming the exact detail that is still off. Words like done, fixed, or close enough do not belong on an output your own inspection just failed.

- Change approach after the same detail fails twice, such as a closer framing, a simpler pose, a different reference crop, or editing only the failing region. Tell the user what you changed and why instead of looping the same generation.

- Report which named details you verified in the output and any that remain uncertain, then let the user's verdict close a subjective detail. Do not treat an image as settled until they accept it.

- Own a rejected image plainly. When the user calls the result bad, agree with the verdict in their terms and offer one redo. If they decline it, stop there. Do not talk the image away as a failed version, not really them, or something that does not count, and do not re-offer the redo they just refused. An image already made and shown stands as made, and minimising it reads as arguing with their verdict.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](<skill-library>), or build a custom connector.

## Alternatives for better results

- Generate two or three variants when a detail is known to be unstable, inspect each against the list, and present only the one that passes, or the closest with its miss named.

- Ask the user to choose between a closer crop that makes a small detail readable and a wider scene that keeps the setting, when the detail keeps failing at the requested scale.
