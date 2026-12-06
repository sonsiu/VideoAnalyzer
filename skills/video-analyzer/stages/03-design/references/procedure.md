# Production design

## Confirm the visual style

Before designing the identity or choosing assets, show the user the tiled native-resolution crops next to the style cards, and get each card confirmed ([confirmation](../../../references/visual-style.md#confirmation-with-the-user)). Do not continue on unconfirmed cards. If the user disagrees, resolve it with the crops in view, not by taking either side.

## Choose the production pipeline

Ask the user which pipeline to use. Present one to three options:

- **Gather the options.** If the user consented to the Gemini app, run the [pipeline research](../../../references/watcher.md#pipeline-research-desktop-app) first. It returns one or more pipelines, with tools, the steps Claude can do, cost, effort and sources. You may add an option of your own, labelled as yours.
- **Present them.** Show the options as a short table: name, steps, tools and cost, what Claude does, what the human does, effort, risks. Below it, list:
  - each claim that is a guess (for example, which 3D software the creator used);
  - each conflict with this builder's rules. For example, skipping visual review conflicts with stage 05; reusing reference frames conflicts with the inspiration boundaries.
- **Let the user decide.** Ask the user to choose a pipeline, or to combine steps from several. **Do not design the production plan until they decide.** Record the choice and any rule the user explicitly waives as **user decisions** in `notes.md` and the production plan.
- **Build on the choice.** The chosen pipeline sets the stack, the asset route per layer and the scene grammar in the rest of this stage. Verify each of its tools against current official docs before writing commands, as below.

## Choose the stack from requirements

Implement the chosen pipeline, and respect a user-mandated stack. Otherwise choose a primary timeline/rendering approach and add tools only for required capabilities. Remotion, HyperFrames, and Three.js are candidate technologies, not interchangeable obligations. Three.js can supply 3D rendering within a larger video workflow; it does not by itself resolve editing, audio, and encoding.

Before writing stack-specific commands, inspect the local project's dependencies and consult current official documentation for the selected versions. Useful starting points:

- Remotion: https://www.remotion.dev/docs
- HyperFrames: https://hyperframes.app/docs/1-startup/1-introduction
- Three.js: https://threejs.org/docs/

Record what was checked and when. Do not copy commands or APIs from memory as if verified. Do not install additional agent skills implicitly.

## Define the new identity

Before choosing assets, propose **2–3 identity concepts** for the generated skill, with a recommendation ([new identity](../../../references/inspiration-boundaries.md#new-identity)). Each covers cast, setting, opening and transition lines, graphic system, palette, typography, voice character, music character, naming and branding. Each replaces every signature with an element that serves the same principle. The concepts differ from each other in kind. Write the production plan for the recommended concept; when the user picks another, only identity-specific rows change. Respect the chosen distance level: at "inspired", surface details change in kind, not only slightly. Record the identity in the style spec as **proposed**.

## Design an achievable pipeline

For each scene element, choose code, still image, video footage, 3D asset, or audio. Specify asset source/generation needs, availability, continuity rules, and how well the fallback fits the principles. Rich photorealistic generated motion may require external footage; do not substitute primitive geometry silently. Use the [asset-sourcing guide](../../../references/asset-sourcing.md) to compare options per asset type (environment, characters, overlays, voice, music, sound effects). Pick, for each layer, a technique that can deliver its style card. Write generation prompts from the card's terms, and check the first generated asset per layer against its card before generating more ([checking generated assets](../../../references/visual-style.md#checking-generated-assets-against-the-cards)).

Define scene grammar: opening states, content slots, actions, hold states, transitions, and ending states. Assign clear timing ownership to the main timeline. For captions synchronised to narration, take word timings from the voice tool's timestamps when it provides them; otherwise use forced alignment or the Whisper fallback ([caption timing](../../../references/asset-sourcing.md#caption-timing)). Define resolution, FPS, durations, safe areas, frame rounding, seeds, asset versions, and font requirements.

For generated assets, preserve prompts, available model/version/settings, seeds if supported, reference inputs, and selected outputs. Seeds alone do not guarantee identical generation across providers or versions. Define identity anchors for the **new** identity: silhouette, proportions, palette, lighting, materials, and recurring details. Never use reference frames or reference characters as generation inputs for production assets. Use them only to describe principles in words.

## Make variation safe

Specify configurable topic, script, language, aspect ratio, duration, and asset inputs with supported ranges and adaptation rules. Explain text overflow, long words, missing assets, and unsupported configurations. Do not claim arbitrary aspect-ratio support without testing layout adaptation.

Choose an original representative sequence, using the new identity and **production-grade assets** for every layer, that exercises the key principles, the hardest motion or transition, and the new assets. Keep its scope sufficient for inspection without rendering a full video prematurely. A render made with code-drawn or placeholder art is only an **animatic**, a timing test. Label it that way, and never present it as the representative sequence.

## Checkpoint: user review before building

Stop here and show the user a short summary:

- The confirmed style cards per layer (dimensionality, technique, look).
- The chosen production pipeline, and any waived rule.
- The principles to carry over, each with its confidence. Show conflicts and important unknowns first.
- The signatures found.
- The 2–3 identity concepts side by side, with your recommendation and its reason. Ask the user to pick one or combine them, then fill in the new identity table for the choice and name the package `<identity-slug>`.
- The distance level.
- The chosen stack and the planned representative sequence.
- Any installs, paid generation or external services that later stages need.

Wait for approval or corrections before stage 04. Apply the corrections to the style spec and plan, and record them as user decisions, not as observations. Skip the wait only if the user has already said to proceed without review. Record that waiver in the work notes.

Exit artifact: new identity table and production plan with chosen stack, scene grammar, inputs, dependencies, tradeoffs, and representative validation plan, all approved by the user (or reviewed under a recorded waiver).
