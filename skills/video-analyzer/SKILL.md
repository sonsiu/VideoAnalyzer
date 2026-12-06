---
name: video-analyzer
description: Analyze 2-3 reference videos and author a reusable, evidence-backed video-production skill inspired by them (their principles, with an original identity, not a copy) with stage-specific references, style rules, asset guidance, and a starter project. Use when asked to turn reference videos into a reusable production skill or template, e.g. "make a skill from these videos" or "capture this video style so I can reuse it". Not for editing footage or making a single video in a learned style; use a video-editing or production skill for that.
---

# Video analyzer

Turn a small reference set into a **separate production skill** that makes new videos **inspired by** the references. The skill carries over why they work (their principles) and gives the new videos their own identity. It never reproduces what identifies the reference creator (their signatures). The deliverable is a usable skill package, not a description of the references, a recreated video, or a template for copying a creator. Read [inspiration boundaries](references/inspiration-boundaries.md) first: it defines principles, signatures, surface details, distance levels and the checks.

Work within the host's permissions and the user's approved scope. This skill does not authorize installation, external uploads, paid generation, or changes outside that scope. Keep it portable between Claude and other file-based skill hosts; do not depend on Codex-only tools or undisclosed helper skills.

## Start here

1. Read [intake and inspection](stages/01-intake/references/procedure.md). Establish the reference inputs, available capabilities, target output, and missing decisions. If no videos are supplied, gather those inputs before making style claims. An explicitly requested scaffold may be produced but must be labeled unvalidated.
2. Read [comparative analysis](stages/02-analysis/references/procedure.md). Inspect the videos, including motion and audio where tools permit. If the host cannot watch video, the optional [watcher](references/watcher.md) delegates perception only to Gemini, with the user's consent. Extract shared rules with timestamped evidence and confidence, and classify each one as a principle, signature or surface detail.
3. Read [production design](stages/03-design/references/procedure.md). Confirm the style cards, let the user choose a production pipeline (researched by Gemini where available), define the new skill's own identity (a replacement for each signature), implement the chosen pipeline's stack, pick a source for each asset with the [asset-sourcing guide](references/asset-sourcing.md), and specify scene grammar, asset continuity, and permitted variation. **Checkpoint:** get the user's approval of the style spec and plan before assembly.
4. Read [skill assembly](stages/04-assembly/references/procedure.md) and the [output contract](references/output-contract.md). Write the generated skill and its supporting materials.
5. Read [representative validation](stages/05-validation/references/procedure.md). Test the characteristic motion and assets in a short render, then inspect frames and playback. Check that principles are achieved, that no signatures appear, and that the identity is distinct.
6. Read [reuse and delivery](stages/06-delivery/references/procedure.md). Test materially different content, report limitations, and hand over the package.

Read each stage's references when reaching that stage, rather than loading the whole library at once. Carry forward evidence and decisions through files; do not rely on conversation memory.

Token use: viewing images is the main cost. Follow the viewing budget in the [inspection toolkit](references/inspection-toolkit.md#viewing-budget), and find IDs in large files with a text search rather than re-reading them.

## Inputs and outputs

Typical input: 2-3 accessible videos plus a desired use case. Preserve local source files. If given links, use available authorized retrieval tools and record access limitations. Ask only for inputs that materially block progress; proceed with independent analysis while waiting.

Default authoring destination: `generated-skills/<identity-slug>/` relative to the user's workspace. `<identity-slug>` is named after the new identity the user chooses at the stage-03 checkpoint, never after the reference creator, unless they specify another location. This is an output directory, not an installation destination. Inspect an existing destination before changing it; preserve unrelated work. Do not write into a host's active skill directory as a side effect of authoring.

Builder work folder: `generated-skills/.work/run-<YYYYMMDD>-<n>/`, for example `run-20261206-1`. Create it at intake, before anything about the references is known. Keep its name neutral: never use creator names, handles, channel names, characters or catchphrases in folder or file names (source IDs `S1`, `S2`, … are enough). Record the run's purpose and the eventual identity slug in `notes.md`. Keep it outside the package so it never ships. It holds extracted evidence (`evidence/`), test renders (`renders/`), and `notes.md` (current stage, user decisions and waivers, open questions). When resuming, read `notes.md` first. Copy only permitted evidence into the package's `assets/reference-evidence/` during assembly. Leave the work folder in place after delivery; deleting it is the user's choice.

Use [generated skill template](assets/templates/generated-skill.md), [style specification template](assets/templates/style-spec.md), [evidence template](assets/templates/evidence-index.json), [style tokens template](assets/templates/style-tokens.json), [production plan template](assets/templates/production-plan.md), [validation report template](assets/templates/validation-report.md), and [stage reference template](assets/templates/stage-reference.md) as starting points. Follow the [ID scheme](references/output-contract.md#id-scheme). Replace their authoring markers with real findings before calling a generated package ready. Preserve unknowns explicitly; never fill evidence gaps with plausible-looking measurements.

## Completion

Distinguish these outcomes:

- **Draft:** package authored; missing inputs, assets, or render checks remain.
- **Representative sequence validated:** one representative sequence rendered and reviewed; reuse remains untested.
- **Reuse validated:** new content also rendered and reviewed against the same principles and signature checks.

Report the actual outcome and remaining work. A valid Markdown file or successful encode alone does not establish that the principles carry over, or that the output is distinct from the references. With 2-3 examples, extracted rules are provisional and must identify exceptions and uncertainty.
