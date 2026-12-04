# Production design

## Choose the stack from requirements

Respect a user-mandated stack. Otherwise choose a primary timeline/rendering approach and add tools only for required capabilities. Remotion, HyperFrames, and Three.js are candidate technologies, not interchangeable obligations. Three.js can supply 3D rendering within a larger video workflow; it does not by itself resolve editing, audio, and encoding.

Before writing stack-specific commands, inspect the local project's dependencies and consult current official documentation for the selected versions. Useful starting points:

- Remotion: https://www.remotion.dev/docs
- HyperFrames: https://hyperframes.app/docs/1-startup/1-introduction
- Three.js: https://threejs.org/docs/

Record what was checked and when. Do not copy commands or APIs from memory as if verified. Do not install additional agent skills implicitly.

## Design an achievable pipeline

For each scene element, choose code, still image, video footage, 3D asset, or audio. Specify asset source/generation needs, availability, continuity rules, and fallback fidelity. Rich photorealistic generated motion may require external footage; do not substitute primitive geometry silently.

Define scene grammar: opening states, content slots, actions, hold states, transitions, and ending states. Assign clear timing ownership to the main timeline. Define resolution, FPS, durations, safe areas, frame rounding, seeds, asset versions, and font requirements.

For generated assets, preserve prompts, available model/version/settings, seeds if supported, reference inputs, and selected outputs. Seeds alone do not guarantee identical generation across providers or versions. Define identity anchors: silhouette, proportions, palette, lighting, materials, and recurring details.

## Make variation safe

Specify configurable topic, script, language, aspect ratio, duration, and asset inputs with supported ranges and adaptation rules. Explain text overflow, long words, missing assets, and unsupported configurations. Do not claim arbitrary aspect-ratio support without testing layout adaptation.

Choose an original representative sequence that exercises the characteristic composition, hardest motion/transition, and any important asset identity. Keep its scope sufficient for inspection without rendering a full video prematurely.

## Checkpoint: user review before building

Stop here and show the user a short summary:

- The main style rules, each with its confidence. Show conflicts and important unknowns first.
- The chosen stack and the planned representative sequence.
- Any installs, paid generation or external services that later stages need.

Wait for approval or corrections before stage 04. Apply the corrections to the style spec and plan, and record them as user decisions, not as observations. Skip the wait only if the user has already said to proceed without review. Record that waiver in the work notes.

Exit artifact: production plan with chosen stack, scene grammar, inputs, dependencies, tradeoffs, and representative validation plan, all approved by the user (or reviewed under a recorded waiver).
