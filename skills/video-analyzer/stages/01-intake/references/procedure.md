# Intake and inspection

## Establish the assignment

Collect accessible references and the intended new-video use case. Ask about target duration/aspect ratio/language, content variability, required stack, and audio only if the references or existing request do not settle them. A forced stack is a constraint; surface any fidelity tradeoff.

Record source ID, filename/URL, accessible local location, duration, dimensions, FPS, audio streams, and inspection limitations. Use available metadata tools. The [inspection toolkit](../../../references/inspection-toolkit.md) has tested ffprobe/ffmpeg recipes and a viewing budget. Assign source IDs (`S1`, `S2`, …) per the [ID scheme](../../../references/output-contract.md#id-scheme). Record timestamps in source time, not assumed frame counts. When extraction changes timing or frame rate, record that mapping.

## Capability check

Check what is actually available for metadata, frame extraction, visual inspection, temporal inspection, audio playback/transcription, coding, preview, and rendering. Discover tool equivalents in the current host. Do not assume Claude can directly ingest or watch an arbitrary video attachment.

Inspect whole-video structure, then sample representative scenes and transition boundaries. Use denser samples or short clips for rapid motion. Label frame-derived motion hypotheses as such until checked temporally. A transcript does not establish sound design, music, or synchronization.

If a source is inaccessible, record it and request an accessible copy or permitted alternative. Analyze accessible sources without pretending the requested set is complete. Do not infer missing shots from a title, thumbnail, or another model's summary.

## Evidence handling

Preserve original sources. Store extracted evidence in the builder work folder, named as in the [toolkit](../../../references/inspection-toolkit.md#file-naming). Record extraction method and any cropping/scaling. Evidence should remain understandable without the conversation. Use relative paths inside the eventual package for permitted bundled excerpts; otherwise document the external dependency honestly.

Exit artifact: source inventory and capability/limitation notes in the evidence index. With no accessible video, stop style inference and ask for the references.
