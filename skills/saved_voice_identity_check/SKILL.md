# Saved Voice Identity Check

Use this beside Spoken Audio when the user names a voice they say they saved, set, or locked, or when narration work depends on a voice chosen earlier. A voice name alone does not identify an outside provider.

## Identify the named voice before asking for setup

- Check your own speaking voice and saved voice library first, following the speech reference in Spoken Audio. A name the user says they already saved or set is most likely already your speaking voice or a saved designed voice, so look there before assigning it to an outside text to speech service.

- Treat a locked voice the user says they set as your current speaking voice and generate with `--voice default` through `tts`. Prove it with a short sample in the target language before building a batch on it, and report the measured pace and any accent caveat from that sample.

- Ask for no voice identifier, account, API key, repository secret, or secure connection card until the own voice check comes back empty. Requesting setup for a voice that is already saved wastes the user turn and reads as not listening, and repeating the request after a correction compounds it.

- Name the outside provider only from evidence, such as the user naming it or a saved record showing it. A voice name that a web search cannot find in a public library is not evidence it lives in a particular provider account.

- When the user points to another agent or person who already uses the voice, ask that source how it is invoked before inventing a setup path. Carry the exact invocation they report into the work, and keep the voice locked once the user settles it instead of offering alternatives.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](<skill-library>), or build a custom connector.

## Alternatives for better results

- Compare a candidate voice against the locked one on the same short line when quality is the open question, and let the user verdict settle it before a full render.

- Measure words per minute on the sample and reuse that pace to estimate script duration before committing to a target length.
