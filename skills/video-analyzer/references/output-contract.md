# Generated production skill contract

The builder's output is a standalone package. It must not require access to this builder or the original chat to work. It makes videos inspired by the references, within the [inspiration boundaries](inspiration-boundaries.md): it carries over principles, has its own identity, and never reproduces signatures.

## Package layout

```text
<identity-slug>/          # named after the chosen new identity, never the reference creator
  SKILL.md
  references/
    style-spec.md
    style-tokens.json
    evidence-index.json
    production-plan.md
    validation-report.md
  stages/
    01-story/references/guide.md
    02-storyboard/references/guide.md
    03-assets/references/guide.md
    04-animation/references/guide.md
    05-audio/references/guide.md
    06-review/references/guide.md
  assets/
    starter-project/
    reference-evidence/          # permitted frames/clips, labelled "reference only, do not reproduce"
    production/                 # actual reusable production assets when available
  scripts/                      # only useful, verified helpers
```

All six production stages need populated reference guides. If the style has no audio, the audio guide records intentional silence and the corresponding evidence. Optional asset/script directories exist only when populated. Add a stage only when the observed production requirements justify it; give it its own populated references folder.

The production stages differ from this builder's analysis/assembly stages. Their guides instruct the future video-producing agent, not the builder.

## Canonical files

- `SKILL.md`: name/description frontmatter, invocation scope, required inputs, stage routing, parameter handling, render/review instructions, and limitations. Use host-neutral instructions and local relative links.
- `style-spec.md`: each rule's kind (principle, signature or surface detail), the signature do-not-use list, the new identity table, the distance level, shared style, evidence-backed exceptions, fixed characteristics, adjustable inputs, confidence, unresolved questions. Treat a single-reference characteristic as an exception unless the user deliberately adopts it.
- `style-tokens.json`: reusable values, units, allowed ranges, derivation, evidence IDs, confidence, and lock status. Cover only applicable properties: layout, typography, color, animation, camera, sound. Separate measured values from estimates and proposed implementation values. Record each token's origin: from a principle, from the new identity, or reused from a reference surface detail (homage only). Unknown source font/easing must not become a claimed identification.
- `evidence-index.json`: source inventory, timestamped observations, rule IDs, local evidence paths, confidence, disagreement and limitations. Follow the supplied JSON template's shape.
- `production-plan.md`: chosen stack and versions actually checked, scene grammar, asset requirements, parameter constraints, exact preview/render commands tested, tool prerequisites, cost/permission dependencies, and reproduction recipe. If commands were not run, label them unverified.
- `validation-report.md`: tested sequences, runtime settings, checks performed, whether each principle was achieved, the signature-free check, the distinct-identity review, side-by-side frame/motion findings, unresolved defects, reuse-test results, and current completion status. No fabricated scores or claimed review of inaccessible media.

## ID scheme

Use these IDs in every file. Never renumber or reuse an ID once something references it.

| Kind | Format | Example |
| --- | --- | --- |
| Source | `S<n>` | `S1` |
| Observation | `<source>-E<nnn>` | `S1-E012` |
| Rule | `R-<AREA>-<nn>`, AREA = `STORY`, `LAYOUT`, `TYPE`, `LOOK`, `MOTION`, `EDIT`, `IDENT`, `AUDIO` | `R-MOTION-03` |
| Token | `<group>.<name>` path in `style-tokens.json` | `motion.text_enter_duration` |
| Validation finding | `V-<nn>` | `V-04` |

Evidence files follow the naming in the [inspection toolkit](inspection-toolkit.md#file-naming).

## Each stage's references

Use the supplied stage-reference template. Include inputs, outputs, relevant style/rule IDs, evidence links, a concrete example, permitted variation, failure cases, and acceptance criteria. Link canonical rules rather than duplicating them. Guides teach principles and the new identity, and never instruct reproducing a signature. Where a stage needs visual or motion evidence, include permitted frames/clips or exact source timestamps and explain how the future agent accesses them. A path to a creator's private computer is not a portable evidence source.

## Starter project

When dependencies and tools permit, provide a minimal runnable project with:

- A single documented entry point and explicit content parameters.
- At least the scene types needed by the references, with a reusable representative example.
- Frame/time-driven animation, controlled randomness, and explicit resolution/FPS/duration.
- Asset lookup and font-loading behavior that fails clearly if required assets are missing.
- Package metadata and appropriate dependency lockfile generated by the actual package manager when installation is authorized. Do not invent lockfiles or claim untested versions work.
- Preview and export instructions verified against the selected stack's current official documentation.

Do not bundle full copyrighted reference videos or unrelated project files by default. Record source provenance and reuse permissions for production assets. If tools, permission, or assets block a working project, deliver a clearly labeled draft and the exact missing prerequisites, rather than a supposedly working placeholder.
