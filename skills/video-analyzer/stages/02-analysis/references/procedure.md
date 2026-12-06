# Comparative style analysis

Build a scene/shot timeline for each source. Use the recipes and the viewing budget in the [inspection toolkit](../../../references/inspection-toolkit.md).

Record each visual finding in the evidence index right after viewing the image. Later stages work from that text. Reopen an image only to settle a specific doubt. For each segment, record its communication purpose, duration, layout, dominant asset, action, camera, text, transition, and audio event where observable.

## Inspect separately

1. Story: hook, information progression, reveal structure, payoff, ending.
2. Frame design: hierarchy, alignment, negative space, subject scale, safe areas.
3. Typography: characteristics, size ratios, wrapping, emphasis, timing. Separate a likely substitute from a verified font.
4. Look and technique: follow [visual style identification](../../../references/visual-style.md). Take native-resolution crops for each layer (characters, environment, props, graphics, camera and lens), including a moment where a character turns. Run the dimensionality tests, name each layer's technique from the style vocabulary, and write one style card per layer. Also record palette, contrast, light direction, material, shadows, texture and grain.
5. Motion: start/end state, path, duration, delay, stagger, acceleration, overshoot, settle. Compare subject motion with camera motion.
6. Editing: shot-length distribution, cuts, transitions, pauses, tempo changes.
7. Identity: character proportions, recurring props, environment, asset treatment.
8. Audio: narration, music, effects, silence, synchronization, perceived balance. Quantify loudness only with appropriate measurement tools. Take timing from the spectrogram, silences and transcript. Take sound identity (human or TTS voice, music genre, what each effect is) from listening, from the watcher's report, or from the user's answers.

## Synthesize rules

Give observations evidence IDs and proposed rules stable rule IDs, following the [ID scheme](../../../references/output-contract.md#id-scheme). Use source timestamps and frames/clips as support. Distinguish **observed**, **inferred**, **user-reported** (told by the user, not checked by the agent), **gemini-reported** (perceived by the [watcher](../../../references/watcher.md); cross-check before a rule relies on it), and **proposed implementation**; add confidence with a short reason.

Compare all accessible sources in a rule-by-source matrix. Mark agreement, exceptions, and missing evidence. Do not average incompatible styles into an unrequested hybrid. If references conflict substantially, ask which source governs the conflicting property or offer distinct variants while continuing compatible analysis.

Describe behavior in measurable terms where evidence supports it: normalized placement, size ratios, approximate duration ranges, or beat-relative timing. Do not invent precise easing curves, color values, or 3D camera parameters from insufficient evidence.

Classify every rule as a **principle**, **signature** or **surface detail** ([inspiration boundaries](../../../references/inspiration-boundaries.md#three-kinds-of-finding)). State each principle independently of its execution: say why it works, not only what it looks like. Split mixed findings. Work through the [signature checklist](../../../references/inspiration-boundaries.md#signature-checklist) and list every signature found, with evidence. When unsure, treat it as a signature.

Separate reusable style from topic, exact wording, and one-off props. Identify invariants, configurable values, and content-specific decisions. A visually apparent AI artifact is evidence of appearance, not proof of a generator or pipeline.

Exit artifacts: style cards per layer with their crop evidence, evidence index (each rule with its kind), draft style specification with the signature list, and proposed style tokens with uncertainty preserved.
