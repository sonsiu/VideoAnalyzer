---
name: REPLACE_STYLE_SLUG
description: REPLACE_WITH_SPECIFIC_STYLE_AND_WHEN_TO_USE_THIS_PRODUCTION_SKILL
---

# REPLACE_STYLE_NAME

AUTHORING NOTE: Replace every `REPLACE_` marker before delivery. This file is a template, not a validated production skill.

## Production contract

REPLACE_WITH_REQUIRED_INPUTS_SUPPORTED_VARIATIONS_AND_KNOWN_LIMITATIONS

Read [style specification](references/style-spec.md), [style tokens](references/style-tokens.json), and [production plan](references/production-plan.md) before production. Resolve uncertainties through the [evidence index](references/evidence-index.json).

## Workflow

1. [Story](stages/01-story/references/guide.md): structure the new brief using the observed scene grammar.
2. [Storyboard](stages/02-storyboard/references/guide.md): define timed scenes, layouts, text, actions, transitions, and assets.
3. [Assets](stages/03-assets/references/guide.md): prepare reusable assets with consistent identity and treatment.
4. [Animation](stages/04-animation/references/guide.md): implement scenes in the chosen timeline and renderer.
5. [Audio](stages/05-audio/references/guide.md): apply evidenced sound design or intentional silence.
6. [Review](stages/06-review/references/guide.md): render, inspect frames and temporal behavior, and check against the style rules.

Use the starter project in `assets/starter-project/` according to the production plan. Follow the host's permission rules for dependencies, external services, and writes. Do not claim a completed video from code generation alone.

Record what was actually rendered and reviewed in [validation report](references/validation-report.md). Report unavailable tools/assets and unsupported input combinations explicitly.
