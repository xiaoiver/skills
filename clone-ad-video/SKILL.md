---
name: clone-ad-video
description: Clone a reference ad for a new product, offer or selling point while preserving the original people, voices and setting by default. Use for ad variants, 广告复刻, 换卖点, 广告拆解, 爆款广告同款 and reusable ad templates. Use a general video remake workflow for faithful reconstruction without product adaptation.
---

# Clone an ad video

**Keep the original cast, each speaker's voice and the setting in every variant by default.** Change only the lines and advertising assets needed for the new brief. A request for variants, a new hook or a different selling point leaves these defaults intact. Change a person, voice or location only when the user explicitly requests that change. A new location keeps the same people and voices. Apply each exception only to the named shots or variants.

Deliver a finished video and editable project when production is requested. Respect analysis-only, script-only and storyboard-only requests. Communicate in the user's language.

## Dependencies and first run

For production, use YouMind for media generation, HyperFrames for caption and motion design, and FFmpeg for the final composite by default. Go straight to this workflow without asking the user to choose a backend. Run `bash <skill-dir>/scripts/check-env.sh` and follow [setup](references/setup.md) for the YouMind tools available in the current environment. Skip Hypit profiles, HypiHub credentials and login on this path. Honor an explicitly requested alternative. Analysis-only requests go straight to reference analysis.

## 1. Establish the brief

Identify the reference video (file or accessible link), product, audience, goal, platform, language, deliverable and any requested variations. Inspect supplied sources first. For a redo, return to the user's original reference unless they designate a new one. Ask only for missing essentials, such as an inaccessible clip or an unidentified product. A reference alone is sufficient for analysis.

Keep each speaker’s original voice, accent and delivery by default without asking the user to reconfirm. Reuse original audio for unchanged lines and match the same speaker’s timbre for revised dialogue. Respect any limits on use of the source material. If a required capability is missing, explain which shot is affected, continue independent work and ask only for what is needed. Never silently substitute a lookalike, a preset voice or a new setting. Do not imply a real endorsement or fabricate testimony.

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

Before generation, fill in the [production map](references/production.md) for each speaker and shot. Match each visible person and off-camera voice to the original source timecodes. Preserve wardrobe, backdrop, framing, lighting, performance, ambient sound and shot order wherever the brief allows. Mark exactly what changes in each variant, such as a product line, screen insert, logo, caption or CTA. Keep unaffected dialogue, reactions and footage intact. Fit the new copy to natural delivery and use accurate product visuals and claims.

For a script-only request, deliver the script and stop. For production, reuse verified common shots across variants and produce only the requested differences.

## 4. Produce and review

Follow the [shot and voice workflow](references/production.md#shot-and-voice-workflow). Edit in place first. For changed speech, preserve each speaker's timbre across dialogue and voiceover. For visible speech, synchronize the mouth to the final words. When generation is needed, supply the actual visual and voice references to supported tools. A text description alone cannot establish continuity. Validate a changed shot before producing the rest.

Retrieve the resulting media and assemble it with local FFmpeg. Keep the source assets, captions, audio tracks and rerunnable edit script with the rendered ad so the project remains editable. Use the installed `hypit` skill and its setup instructions only when the user explicitly requests Hypit.

Use [HyperFrames overlay authoring](references/captions.md) for all captions and motion graphics, including static captions, callouts and overlays in ads without narration. Match the reference: keep static text still unless the brief calls for animation. Align spoken captions to the final voice, render the transparent overlay, then use FFmpeg to composite it once over the clean picture with the final mix. Deliver the editable HyperFrames project and assets, plus the timed SRT and base-style ASS for captioned ads. Honor an explicit caption-free or sidecar-only request.

Use supplied/licensed assets and generation as appropriate; describe missing source material and material costs or service prerequisites before committing to substantial paid generation. If the preferred service is unavailable, make as much of the real project as feasible and explain precisely what prevents completion. Do not claim that a storyboard or placeholder render is a finished ad.

Run the [preview checks](references/production.md#preview-and-handoff) on every rendered variant. Repair unexpected changes in people, voices or settings, mismatched lips and stray frames before delivery. If a required match remains unverified or impossible, label that version incomplete and report the specific gap. Deliver the playable video and editable project with a short account of what changed. Never promise ad performance.
