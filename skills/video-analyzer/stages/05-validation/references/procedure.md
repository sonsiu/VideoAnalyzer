# Representative validation

## Structural checks

Verify frontmatter, readable relative links, referenced evidence paths, source IDs/timestamps, parsed JSON, populated production-stage guides, and absence of unresolved template markers. Ensure a token's evidence IDs exist. Keep unknowns explicit instead of manufacturing values to satisfy checks.

Check that the generated package does not depend on this builder's directory, the original conversation, or undeclared local paths. Confirm preview/render commands correspond to the selected project. Structural validity is distinct from successful runtime behavior.

## Render and review

Render the planned representative sequence if tools/assets/permissions permit. Inspect metadata and sampled frames at meaningful scene states and transition boundaries. Also inspect temporal behavior through playback or burst sheets; a few attractive stills do not verify motion.

Keep review cheap. Use the [inspection toolkit](../../../references/inspection-toolkit.md) to view output as burst sheets and side-by-side comparisons at the reduced viewing size, one comparison per rule group, not one per frame. Look up rules and evidence by ID with a text search instead of re-reading whole JSON files.

Compare reference and output evidence at equivalent semantic moments rather than blindly matching absolute timestamps. The question is "is the same principle at work, with a different execution?", not "does it look the same?". Run the [inspiration checks](../../../references/inspiration-boundaries.md#checks): principles achieved, signature-free, distinct identity, distance respected. Also check:

- Each layer's technique and dimensionality against its confirmed style card, judged on native-resolution crops of the output beside the matching reference crops. A mismatch is a defect.
- Composition, hierarchy, typography, palette and materials, judged against the principles and the new identity, not against the reference's exact values.
- Action timing, trajectory, acceleration, holds, cuts, transitions, and camera behavior.
- Caption timing, where captions follow narration: check that highlights land on the spoken word, and note whether the timings came from the voice tool, forced alignment or estimated Whisper timing.
- Audio cues, silence, mix, and synchronization where applicable and inspectable. Without playback, compare reference and output spectrograms side by side, and compare their loudness and silence readouts. If the user consented, run the watcher's detail pass on the render and on the matching reference window, and compare the two reports.
- Missing assets, text overflow, clipping, flicker, fonts, render errors, and duration/FPS.

Any signature found in the render, script, assets or file names is a defect, even if it looks right. For each principle not achieved or other defect, cite the rule and observation, explain its impact, and identify a correction. Prefer explicit criteria or human judgment over invented similarity scores. Record estimated measurements as estimates.

Correct within the authorized scope and recheck affected behavior. If the same mismatch persists after two focused correction attempts, report the cause and remaining gap before broad redesign or further paid generation. Do not loop indefinitely or hide unsuccessful attempts.

Exit artifact: validation report with actual checks, evidence paths, unresolved findings, and status. If rendering or audio review is unavailable, state precisely which checks remain unperformed and keep the corresponding readiness claim limited.
