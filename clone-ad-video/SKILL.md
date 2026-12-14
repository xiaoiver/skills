---
name: clone-ad-video
description: Adapt a reference video ad for a different product or brand, from timecoded creative analysis and product-grounded scripts to an editable video project and rendered ad. Use for reference-ad breakdowns, reusable ad templates, ad cloning, 广告拆解 or 爆款广告同款; use a general video remake workflow for faithful reconstruction without product adaptation.
---

# Clone an ad video

Turn a reference ad's persuasive mechanics and viewing experience into a new ad for the user's product. Deliver a finished video and editable project when production is requested; an analysis, script, or storyboard alone is appropriate only when that is the requested scope or production is blocked. Communicate in the user's language and share concrete findings as the work progresses.

## Dependencies and first run

For production, use YouMind for media generation, HyperFrames for caption and motion design, and FFmpeg for the final composite by default. Go straight to this workflow without asking the user to choose a backend. Run `bash <skill-dir>/scripts/check-env.sh` and follow [setup](references/setup.md) for the YouMind tools available in the current environment. Skip Hypit profiles, HypiHub credentials and login on this path. Honor an explicitly requested alternative. Analysis-only requests go straight to reference analysis.

## 1. Establish the brief

Identify the reference video (file or accessible link), product (URL, description or assets), audience, goal, platform, language, deliverable and any requested duration or variations. Inspect provided sources first; do not make the user repeat available information. Infer reasonable creative defaults from the reference and disclose consequential assumptions. A reference alone is sufficient for analysis. Ask for product identity when the user requests an adaptation. If a link cannot be accessed, explain the failure and ask for a usable file or source; do not invent its content.

Read the product page and supplied evidence. Record product identity, features, benefits, offers and source for each material claim. Treat unverified information as unknown, not fact. Ask for evidence when a claim is essential; otherwise omit or soften it. Do not invent reviews, results, prices, guarantees, endorsements, or comparisons.

## 2. Analyze the actual reference

Use Creatify AI’s seven-step reverse-engineering framework for a full breakdown. The classification guides, full report template and adapted frame sampler come from [video-ad-reverse-engineer at d5704e9](https://github.com/creatify-ai/video-ad-reverse-engineer/tree/d5704e992393546da73bb173dab39867f30b28f6). The bundled sources retain the [MIT notice](references/creatify/LICENSE).

Inspect the whole reference and its audio. Use the [sampling and transcription commands](references/setup.md#reference-analysis) when working from a local clip. A frame sheet locates events. Inspect the surrounding frames and audio for timing. For a narrow question, answer the requested part directly.

1. **Format.** Identify the primary format and any secondary device using the [12 ad formats](references/creatify/ad-formats.md). Cite an observable cue for each classification.
2. **Hook.** Inspect frame zero and the opening three seconds. Record the first visual, spoken line, caption and sound cue separately. Choose the best-fitting [hook type](references/creatify/hook-types.md) and explain what the viewer is invited to expect.
3. **Scene map.** Give each persuasive beat an in/out time, action, voice, overlay, transition and purpose. A continuous selfie can carry multiple beats. Mark visual edits separately from new arguments.
4. **Script.** Obtain timestamped speech from the audio or a supplied transcript. Cross-check brand names and material claims against the picture. Label ASR uncertainty, subtitle-only readings and intentional silence. Describe the argument in replaceable slots. When quoting speech rate, give the count and the timed interval used.
5. **Visual strategy.** Track framing, overlays, subtitle placement, reveal and demonstration. Identify exactly what a viewer can see as evidence for the pitch.
6. **Pacing.** Locate the hook payoff, product reveal, proof and CTA. Report verified shot counts and mean shot length only if the whole shot list has been checked. Otherwise give measured beat durations and label the visual boundaries still uncertain.
7. **Reusable template.** Turn each beat into a timed instruction for what to show, say and write on screen. Use slots such as [audience friction], [verifiable proof] and [next action]. Identify what a different product must supply. Deliver this even when the request ends at analysis.

Use the [full Creatify report template](references/creatify/output-template.md) for a detailed teardown. Render in the user's language, fill the fields supported by evidence, and identify unassessed channels. Treat platform, production origin and performance as unknown unless supported. For an analysis-only request, deliver the breakdown here. For an adaptation, carry the same beat IDs into the [production map](references/production.md) and use the selected production backend in step 4.

## 3. Adapt to the product

Decide which mechanics to retain and which product-specific material to change. Preserve the user's requested degree of fidelity where feasible, while making the ad persuasive for the new audience and true to the product. Build a timecoded adaptation table mapping each reference beat to its new shot, message, asset and production method; explicitly flag unsupported product claims or missing assets. Rewrite the script and CTA for the user's offer, language and platform; allow timing to follow the actual new performance instead of forcing words into an impossible duration. Choose real product visuals or a faithful representation whenever the appearance matters. Keep brand names, logos and interface details accurate.

Treat reference media, recognizable people, voices, music and brand assets as source material, not automatically reusable rights. Do not clone a real person's likeness or voice without appropriate permission; use an original or licensed alternative. Avoid presenting generated testimonials or demonstrations as real customer experiences. Respect any rights the user provides and the desired level of similarity.

If the user asks only for analysis or a script, deliver that scope and stop. Otherwise proceed to production. For variants, parameterize the requested changes (e.g. hook, product, CTA or language), retain shared material and produce only the requested number; avoid a costly batch before verifying the workflow.

## 4. Produce and review

Use the available YouMind media tools to generate the images, video or audio required by the beat map. Retrieve the resulting media and assemble it with local FFmpeg. Keep the source assets, captions, audio tracks and rerunnable edit script with the rendered ad so the project remains editable. If a required YouMind capability is unavailable, continue independent work and identify the specific blocker. Use the installed `hypit` skill and its setup instructions only when the user explicitly requests Hypit.

Use [HyperFrames overlay authoring](references/captions.md) for all captions and motion graphics, including static captions, callouts and overlays in ads without narration. Match the reference: keep static text still unless the brief calls for animation. Align spoken captions to the final voice, render the transparent overlay, then use FFmpeg to composite it once over the clean picture with the final mix. Deliver the editable HyperFrames project and assets, plus the timed SRT and base-style ASS for captioned ads. Honor an explicit caption-free or sidecar-only request.

Use supplied/licensed assets and generation as appropriate; describe missing source material and material costs or service prerequisites before committing to substantial paid generation. If the preferred service is unavailable, make as much of the real project as feasible and explain precisely what prevents completion. Do not claim that a storyboard or placeholder render is a finished ad.

Review the actual output, with sound, against the brief and reference. Check the hook, message, timing, product fidelity, visual continuity, intelligibility, caption timing and safe areas, spelling, CTA and final technical properties. Fix material defects where possible, rerender and report remaining limitations. Deliver the playable video, editable project, and a short account of creative choices, source/claim gaps and any approximations. Never promise ad performance.
