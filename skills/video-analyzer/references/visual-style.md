# Visual style identification

Identify **how each visual layer is made**: its technique, its dimensionality and its look. Do this before any asset is designed or generated. A wrong identification here poisons everything downstream: the identity concepts, the asset prompts, the stack and the validation.

Short-form videos often **mix techniques**. For example: flat 2D vector characters inside a 3D diorama, live footage with 2D overlays, or a 3D character over a painted background. So identify each layer separately, never "the video's style" as a whole.

## Layers

Make one style card per layer that appears in the references:

| Layer | What it covers |
| --- | --- |
| Characters | Recurring figures: people, animals, mascots |
| Environment | Backgrounds and sets |
| Props | Objects characters hold or interact with |
| Graphics and overlays | Effect lines, icons, cards, callouts, frames |
| Text | Captions, titles, labels (typography belongs to [stage 02](../stages/02-analysis/references/procedure.md)'s typography item) |
| Camera and lens | Depth of field, tilt-shift, bloom, grain, colour grade |

## Evidence: native-resolution crops

Contact sheets and burst sheets are too small to judge technique. For each layer, extract **native-resolution crops** with the [toolkit](inspection-toolkit.md) "Full-resolution crop" recipe. Name them `S<n>_crop_<layer>_t<time>.jpg`:

1. **Characters:**
   - A face close-up.
   - A full-body view.
   - At least one moment where the character **turns or shows its side or back**. This is the most decisive evidence for 2D vs 3D.
2. **Environment:** a wide view, plus one detail of surfaces and edges.
3. **Props:** one detail crop.
4. **Graphics and camera:** one crop each where they are clearest.

Tile the crops for one source into one image when viewing, to save tokens. These crops are part of the **detail** pass of the [viewing budget](inspection-toolkit.md#viewing-budget). Spend them here first.

## Dimensionality tests

Run every test on every layer. Record what you saw, not what you expect.

| Cue | Points to 2D | Points to 3D | Points to 2.5D |
| --- | --- | --- | --- |
| Turning or rotation | Silhouette swaps to a separately drawn view; parts slide or flip flat | New geometry appears continuously; the silhouette changes smoothly with perspective | Flat layers move at different depths; the turn is faked by sliding parts |
| Shading | Flat fills; shading painted in and does not change with light or pose | Shading and highlights change as the object or the light moves | Painted shading on flat layers |
| Outline | Constant-width vector stroke, the same on every edge | Toon-shader outline: thickness varies with distance and angle, and appears only on silhouette edges | Stroke baked into flat layers |
| Contact and occlusion | No contact shadow, or a drawn blob shadow; overlaps look like stacked stickers | Correct contact shadows, self-shadowing, occlusion by scene geometry | Drop shadows between layers |
| Perspective | No foreshortening; a front-on "sticker" look in a perspective set | Foreshortening that matches the camera | Each layer flat, but layers in perspective depth |
| Surface | Solid colour, gradients, vector texture | Material response: specular, roughness, subsurface, fur or cloth | Painted texture on planes |
| Parallax | None inside the object | Inside the object (a nose passes in front of a cheek) | Only between layers |

Conclude per layer: **2D**, **2.5D** or **3D**, with the cues that decided it. If the cues conflict, say so and lower the confidence.

## Style vocabulary

Name each layer's technique with the most specific term that fits, then list the closest alternatives you ruled out and why. Precise terms matter, because they become generation prompts and stack choices.

- **2D:**
  - Flat vector (thick constant outline, flat fills)
  - Cel animation (hand-drawn, frame by frame)
  - Cut-out / puppet (rigged flat parts)
  - Paper cutout / collage
  - Painterly
  - Pixel art
  - Motion-graphics shapes
- **3D:**
  - Toon or cel-shaded 3D
  - Stylised PBR ("animated-film" look)
  - Low-poly faceted (visible flat facets)
  - Clean stylised low-poly game assets (simple smooth geometry, modular props)
  - Clay or plush (soft material)
  - Voxel
  - Photoreal
- **2.5D:**
  - Layered parallax planes
  - 2D characters composited into a 3D scene
  - Projection-mapped stills
- **Live or mixed:**
  - Live footage
  - Live footage with 2D overlays
  - Rotoscope
- **Camera and lens:**
  - Shallow depth of field and bokeh
  - Tilt-shift miniature (diorama look)
  - Bloom
  - Grain
  - Chromatic aberration
  - Colour-grade description

## Style card

Write one card per layer in the style spec ([template](../assets/templates/style-spec.md)):

| Field | Content |
| --- | --- |
| Layer | e.g. Characters |
| Dimensionality | 2D / 2.5D / 3D |
| Technique term | from the vocabulary, as specific as possible |
| Look descriptors | outline, fill and shading, palette, proportions, material, lighting |
| Deciding cues | the dimensionality-test results that decided it, each with its crop path and timestamp |
| Ruled out | the closest alternatives, and why |
| Production implication | what it means for assets and stack, e.g. "vector parts animated as cut-outs; image generators drift to 3D, so prompt with explicit flat-vector terms" |
| Confidence | high / medium / low, with a reason |
| Confirmed by | the user's confirmation, or "unconfirmed" |

## Confirmation with the user

Style identification is **not settled by the agent, the watcher, or the user alone**:

1. Show the user the tiled native-resolution crops and the style cards together.
2. If the user disagrees with a card, **do not just accept the change**. Point to the deciding cues in the crops, and if useful extract an extra crop of the disputed moment. Then record the resolution, and the evidence behind it, as a user decision.
3. If the [watcher](watcher.md) disagrees with the cards, extract a crop at the moment it cites and decide from the cue.
4. A card is final only when it is **confirmed by the user with the crops in view**.

## Checking generated assets against the cards

Image and video generators drift toward their default look, often plush or "animated-film" 3D. In production design and assembly:

- **Write generation prompts from the style card's terms.**
  - Name the technique ("flat 2D vector illustration, thick uniform outline, flat colour fills, no shading").
  - Add exclusions for the default look ("no 3D render, no fur, no subsurface lighting").
- **Check the first generated asset of each layer against its card** before generating more or animating. Compare it with the matching reference crop, side by side. A technique or dimensionality mismatch is a defect even if the asset looks good.
- **Assign each layer the technique that can deliver its card.** For example, flat 2D characters with gag-specific motion suit vector parts animated in code. Video generation suits environments and camera moves.
