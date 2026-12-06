# Inspiration boundaries

The generated skill makes videos **inspired by** the references, not copies of them. It carries over *why* the references work and gives the new videos their own identity. This file defines what may carry over, what must be replaced, and how both are checked. Every stage uses it.

## Three kinds of finding

Classify every rule from analysis as exactly one kind. Record the kind in the evidence index and the style spec.

| Kind | What it is | Examples | Treatment |
| --- | --- | --- | --- |
| **Principle** | A reason the style works, stated independently of how the references execute it | "Funny everyday premise, then a real study, then a callback punchline". "Captions highlight the word being spoken". "The camera stays calm while the characters carry the comedy". "Short shots during gags, longer holds on the reveal" | Carry over. These are what the generated skill exists to teach |
| **Signature** | Something that identifies the reference creator | See the signature checklist below | Never reproduce. Replace each one with a new element that serves the same principle |
| **Surface detail** | A specific execution choice that is not identifying on its own. A layer's rendering technique (e.g. flat vector characters in a 3D diorama) is usually a principle, because it is a generic craft choice. Treat it as a signature only when it is unique to the creator | Exact font, hex colours, exact durations and easing, exact caption position, a particular transition length | Vary according to the distance level |

A finding can be both: "yellow karaoke highlight on a white caption" is a principle (highlight the spoken word) executed with surface details (white and yellow). Split it: keep the principle as a rule and treat the execution as a surface detail.

When unsure whether something is a signature, treat it as one. Asking "would a regular viewer of the creator recognise this as theirs?" usually decides it.

## Signature checklist

Look for these in every reference set, and list each one found with its evidence:

- Names, handles, logos, watermarks, intros, outros, and channel-specific end cards (not platform end cards, which are excluded anyway).
- Recurring characters: designs, names, voices, and relationships.
- Catchphrases, exact opening lines, exact transition lines, and sign-offs.
- Distinctive recurring graphic designs used as-is: card layouts, lower thirds, badges, frames.
- A setting or world when it functions as the creator's brand.
- The narrator's own voice. Never clone or imitate a real person's voice.
- Music themes, stings, or jingles the creator reuses.
- Scripts, specific jokes, and topic sequences.

## Distance levels

Ask the user once at intake. The default is **inspired**.

| Level | Principles | Surface details | Signatures |
| --- | --- | --- | --- |
| **Homage** | Carry over | May reuse | Replace |
| **Inspired** (default) | Carry over | Change deliberately: a new palette, type, card and overlay designs, while keeping the function | Replace |
| **Loose** | Story, pacing and editing principles carry over; look and audio principles are optional | New | Replace |

Signatures are replaced at every level. A request to keep a signature (a creator's name, characters or voice) is a request to impersonate. Decline it and offer an original equivalent.

## New identity

In production design, propose **2–3 identity concepts**. Let the user choose one or combine them. Each concept:

- Is built from the principles: every element cites the principle it serves.
- Replaces every listed signature, including the premise's subject (species, profession, world) when the references are built around it.
- Differs from the other concepts in kind: a different world or subject, palette, graphic system and voice character, not variations of one idea.

Recommend one, with a short reason: how well it serves the principles, how much content it can sustain (for example, how much real research or material exists for the premise), and the production effort with the user's tools. The chosen concept, and any combination, is a **user decision**.

For the chosen concept, fill in this table, naming each replacement and the principle it serves:

| Element | Reference signature | New identity | Principle it serves |
| --- | --- | --- | --- |
| Cast | (the reference cast, described generically) | New characters with their own designs, names and personalities | e.g. "a named protagonist whose flaw drives every gag" |
| Opening line | (the creator's catchphrase) | A new opening formula | e.g. "open with a one-line absurd premise" |

Cover cast, setting, opening and transition lines, graphic system (cards, callouts, overlays), palette, typography, voice character, music character, and naming and branding. The concepts are design proposals, classified as **proposed**, not observed. They go in the style spec, and the checkpoint shows the concepts side by side with the recommendation.

## Checks

Run these in validation (stage 05) and again on the reuse test (stage 06):

1. **Principles achieved.** For each principle rule, say whether the render achieves it, with evidence. This replaces "does it match the reference?".
2. **Signature-free.** For each listed signature, confirm it is absent from the render, script, assets and file names. Any hit is a defect.
3. **Distinct identity.** Would a viewer mistake the render for the reference creator's work? The user decides, or the [watcher](watcher.md) does, with the user's consent. Ask the watcher to compare a render window with a reference window and to report what makes them look like the same creator. The answer should be only principles, never signatures.
4. **Distance respected.** At "inspired", surface details should differ in kind, not only slightly: a new palette rather than a shifted hue.

Side-by-side comparisons with the references remain useful, but their question changes. It is no longer "does it look the same?". It is "is the same principle at work, with a different execution?".
