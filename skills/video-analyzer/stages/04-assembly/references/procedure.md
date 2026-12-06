# Skill assembly

Read the [output contract](../../../references/output-contract.md) before writing the generated package. Use the templates under `assets/templates/` at the builder root as authoring aids; generated skills must contain their own completed instructions.

Write a narrowly scoped skill name/description so it activates for the intended style and production task. Route the production agent through story, storyboard, assets, animation, audio, and review. Each of these stages gets a populated `references/guide.md`.

Populate each guide with actual findings from the supplied videos. Include relevant evidence/rule IDs, source timestamps, concrete examples, input/output expectations, and acceptance criteria. If evidence is absent, explain what is unknown and its effect on production. Do not present generic advice as a reference-derived finding.

Guides teach the principles and the new identity. They never instruct reproducing a signature. Put the signature list in the generated skill as a do-not-use list, so future production can check against it. Label bundled reference evidence "reference only, do not reproduce".

Keep canonical tokens and style rules in their shared files. Stage guides link them and add only stage-specific decisions. Do not create contradictory copies of timings or palettes.

Build reusable scenes with content parameters rather than hardcoded reference wording. Put actual template code and reusable production assets under `assets/`; instruction prose and analysis belong in references. Avoid runtime downloads of original reference videos.

Include the actual render/review procedure and known tool requirements. Add scripts only when they automate repeated work or materially improve reliability; run new scripts before calling them verified. Respect the host's approval boundaries for dependency installation or external generation.

Exit artifact: self-contained generated skill package. At this stage it is a draft pending rendering and review, even if structural checks pass.
