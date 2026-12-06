# Asset sourcing

Use this guide in [production design](../stages/03-design/references/procedure.md) to choose a source for each asset type. The choice must be able to deliver the layer's confirmed [style card](visual-style.md#style-card). Generators drift toward their default look, so prompt with the card's technique terms and check the first output against the card. Choose per asset, not per project. Mixing sources is normal: for example, generated environment plates, code-drawn overlays, and a voice service.

Before choosing, ask the user once which relevant tools or subscriptions they already have (image or video generators, voice services, 3D software, stock libraries). Prefer those over new purchases. Record the choices, and any cost or approval they need, in the production plan. Generating paid assets or uploading to a service needs the user's approval.

Fit below means how well an option can realise the style principles and the new identity ([inspiration boundaries](inspiration-boundaries.md)), not how closely it can copy the references. Effort means work per asset, not per video. Confirm a tool's current capabilities (transparency, export formats, language support, licence) in its official docs before relying on them. Do not rely on these general notes.

## Environment and backgrounds

| Option | Fit | Effort | What can go wrong |
| --- | --- | --- | --- |
| Generated still images used as plates, with a 2.5D treatment (split into 2-3 depth layers, blur, slow camera drift) | Good for blurred-background, slow-camera styles | Low | No true parallax on sideways moves. Plates from different generations drift in lighting and perspective, so give the generator a style or reference image |
| Generated video clips used as plates (camera move already baked in) | Good for motion, weaker for control | Low-medium | You can't re-time or re-frame the move. Clip lengths are fixed. Seams show when looping. Details change from shot to shot |
| Real-time 3D scene (e.g. Three.js inside the timeline, a game engine, or a 3D tool's real-time renderer) | Highest when the references show true parallax or orbiting cameras | High: models, materials and lighting must exist or be built | Code can't produce detailed sets from nothing. Assets must be sourced or modelled. Licences of downloaded models. Render time |
| Pre-rendered 3D footage or stills from a 3D tool | High | High | Needs a modeller and a separate render step. Changing anything means re-rendering |
| User-supplied footage or images | Varies | Low | Licence and resolution. Must fit the principles and the new identity |
| Code-drawn backgrounds (shapes, gradients) | Low for rich scenes, high for flat or graphic styles | Low | Silently replacing a rich scene with primitive geometry is not allowed. Label it a downgrade against the principles |

Decide between a 2.5D plate and real 3D by checking the references for parallax. Compare frames from a sideways or orbiting camera move: if near and far objects shift by different amounts, the scene is real 3D; if everything scales or slides together, a plate is enough.

## Characters

| Option | Fit | Effort | What can go wrong |
| --- | --- | --- | --- |
| Generated character sheet (turnaround, expression and mouth sets), then cut into rig parts | High for design and look | Medium-high per character | Generated images often have no transparency, so background removal is needed. Splitting into parts (head, torso, limbs, eye and mouth swaps) is mostly manual. Identity drifts between generations, so use the tool's reference or consistency feature and lock a canonical sheet |
| Code-drawn characters (SVG or vector parts) | Medium; can look generic | Medium once, then low | Clean layers and easy rigging, but the charm of hand-drawn references is hard to reach |
| User-drawn or commissioned layered artwork | Highest | High | Time and cost. Request a layered source (PSD, SVG) with named parts |
| Full video generation of characters in a shot | Looks rich in single shots | Low | You lose control of character motion, timing and consistency across shots. The motion style (cut-out, rigged, frame-by-frame) usually doesn't match. Use it only when the references themselves are generated video, and say so |
| Rigged 3D models | High for 3D-character styles only | High | Wrong choice when the references use 2D cut-outs. Confirm the render look first (see the [watcher](watcher.md) and the analysis evidence) |

Match the rig to the observed motion style: cut-out (part rotation and drawing swaps), skeletal 3D, or frame-by-frame. Record the new characters' identity anchors in the style spec. Do not feed reference frames or reference characters into a generator as inputs: describe the principles in words instead.

## Overlays and graphics

| Option | Fit | Effort | What can go wrong |
| --- | --- | --- | --- |
| Code-drawn (SVG/CSS/canvas) inside the timeline | High for flat graphic overlays: callouts, cards, icons, frames, effect lines | Low | Hand-painted or textured overlays look too clean. Fonts need licences and full diacritic coverage for the script language |
| Generated or stock images and stickers | Medium-high | Low-medium | Transparency, licence, and consistency of the set |
| Pre-made motion graphics templates | Medium | Low | Look rarely matches. Licence |

Default to code for overlays: they are timed against the narration and change per video.

## Voice and narration

| Option | Fit | Effort | What can go wrong |
| --- | --- | --- | --- |
| User-recorded narration | Highest when the references use a human voice | Medium per video | Recording quality, and it needs timing data afterwards (see Caption timing) |
| Text-to-speech or voice service | Medium-high, depending on language, accent and voice choice | Low | Language or regional accent support. A voice that is too neutral for a comic or emotional delivery. Licence and commercial-use terms. Credit limits |
| No voice (music and text only) | Only if the references have no narration | None | — |

When the principles call for a human-sounding voice, a synthetic voice is a tradeoff. State it in the production plan. Never clone or imitate the reference narrator's voice, or any real person's voice without their permission.

## Music

| Option | Fit | Effort | What can go wrong |
| --- | --- | --- | --- |
| Licensed library track | Medium-high for genre and mood | Low | Licence scope (platform, commercial use). Fixed length, so edit at phrase boundaries |
| Generated music | Medium-high | Low | Licence terms. Length limits. Weak structure for long arcs; generate per section if the mood changes |
| User-supplied | Varies | Low | Licence |

Never reuse the reference videos' audio, or recreate their recognisable themes or stings.

## Sound effects

| Option | Fit | Effort | What can go wrong |
| --- | --- | --- | --- |
| Licensed library | High for common effects | Low | Licence. Searching for cartoon-specific sounds |
| Generated sound effects | Medium-high | Low | Licence terms. Inconsistent loudness, so normalise. Length limits |

Effects land on visual frames, so the timeline owns their timing, not the audio files.

## Caption timing

Captions synchronised to narration (karaoke highlight, word-by-word reveal) need word timings. Use the first source that applies:

1. **The voice tool's timestamps.** Many text-to-speech services can return character- or word-level timings with the audio. Request them when generating, store them next to the audio file, and derive word start and end times from them. Check once that they line up with the audio, and that they work for the script language.
2. **Forced alignment** of known text to recorded audio, if a tool is available: for user recordings or a voice tool without timestamps.
3. **Whisper fallback.** Transcribe with the [inspection toolkit](inspection-toolkit.md#audio) recipe. It gives one timing per phrase, so spread each phrase's duration across its words in proportion to their character counts. Take the wording from the script, not the transcript. Label the resulting caption timing as estimated.

Record the timing source in the production plan. Caption timing is part of the representative validation: check that highlights land on the spoken word.
