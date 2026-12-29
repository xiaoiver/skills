---
name: clone-ad-video
description: Create a new ad story, script and shots from product materials using the reference ad’s cast, voices and setting. Use for ad variants, 广告复刻, 换卖点, 广告拆解, 爆款广告同款 and reusable ad templates. Use a general video remake workflow for faithful reconstruction without product adaptation.
---

# Clone an ad video

**Build a fresh story around the new materials. Keep the reference cast, each speaker's voice and the setting by default.** Write new dialogue and direct new performances for that story. Change a person, voice or location only when explicitly requested, and only for the specified variants.

Use the reference ad to guide identity, sound and visual style. Keep its footage and audio off the final timeline unless the user explicitly requests a recut or specifies a portion to reuse. For example, if the user asks to keep the original outro, reuse only that outro. Use the supplied product assets directly where the new story calls for them.

**For revisions**, read the [revision workflow](references/production.md#revising-an-existing-ad) first. Change only the requested elements of the selected variant. Reuse the existing breakdown and script where unchanged.

Deliver a finished video and editable project when production is requested. Respect analysis-only, script-only and storyboard-only requests. Communicate in the user's language.

## Dependencies and first run

For production, use YouMind for media generation, HyperFrames for caption and motion design, and FFmpeg for the final composite by default. Go straight to this workflow without asking the user to choose a backend. Run `bash <skill-dir>/scripts/check-env.sh` and follow [setup](references/setup.md) for the YouMind tools available in the current environment. Skip Hypit profiles, HypiHub credentials and login on this path. Honor an explicitly requested alternative. Analysis-only requests go straight to reference analysis.

**Prefer Nano Banana for image generation and editing**, including character references, backgrounds, storyboards and keyframes. On YouMind, explicitly select Nano Banana 3 (`model: "gemini-nano-banana-3"`, `outputType: "image"`) in `media_generate_image` when supported. Check the live schema and prefer another compatible Nano Banana model before GPT Image. Avoid `auto` when it could silently switch families. Honor an explicit model choice. If no Nano Banana model can do the job, explain the limitation and disclose any fallback before using it. This preference applies only to still images.

## 1. Establish the brief

Identify the reference video (file or accessible link), product, audience, goal, platform, language, deliverable and any requested variations. Inspect supplied sources first. For a redo, return to the user's original reference unless they designate a new one. Ask only for missing essentials, such as an inaccessible clip or an unidentified product. A reference alone is sufficient for analysis.

Preserve each speaker’s timbre, accent and speaking style without asking the user to reconfirm. Respect any limits on use of the source material. If a required capability is missing, identify the affected shots, continue independent work and ask only for what is needed. Never fall back to a recut, a lookalike, a preset voice or a new setting without the user's agreement. Do not imply a real endorsement or fabricate testimony.

Read the product page and supplied evidence. Record product identity, features, benefits, offers and source for each material claim. Treat unverified information as unknown, not fact. Ask for evidence when a claim is essential; otherwise omit or soften it. Do not invent reviews, results, prices, guarantees, endorsements, or comparisons.

## 2. Analyze the actual reference

Use Creatify AI’s seven-step reverse-engineering framework for a full breakdown. The classification guides, full report template and adapted frame sampler come from [video-ad-reverse-engineer at d5704e9](https://github.com/creatify-ai/video-ad-reverse-engineer/tree/d5704e992393546da73bb173dab39867f30b28f6). The bundled sources retain the [MIT notice](references/creatify/LICENSE).

Inspect the whole reference and its audio. Use the [sampling and transcription commands](references/setup.md#reference-analysis) when working from a local clip. A frame sheet locates events. Inspect the surrounding frames and audio for timing. For a narrow question, answer the requested part directly. For production or a sound breakdown, read the [sound design guide](references/sound-design.md) and map where music, ambience, effects and silence shape the reference.

1. **Format.** Identify the primary format and any secondary device using the [12 ad formats](references/creatify/ad-formats.md). Cite an observable cue for each classification.
2. **Hook.** Inspect frame zero and the opening three seconds. Record the first visual, spoken line, caption and sound cue separately. Choose the best-fitting [hook type](references/creatify/hook-types.md) and explain what the viewer is invited to expect.
3. **Scene map.** Give each persuasive beat an in/out time, action, voice, overlay, transition and purpose. A continuous selfie can carry multiple beats. Mark visual edits separately from new arguments.
4. **Script.** Obtain timestamped speech from the audio or a supplied transcript. Cross-check brand names and material claims against the picture. Label ASR uncertainty, subtitle-only readings and intentional silence. Describe the argument in replaceable slots. When quoting speech rate, give the count and the timed interval used.
5. **Visual strategy.** Track framing, overlays, subtitle placement, reveal and demonstration. Identify exactly what a viewer can see as evidence for the pitch.
6. **Pacing.** Locate the hook payoff, product reveal, proof and CTA. Report verified shot counts and mean shot length only if the whole shot list has been checked. Otherwise give measured beat durations and label the visual boundaries still uncertain.
7. **Reusable template.** Turn each beat into a timed instruction for what to show, say and write on screen. Use slots such as [audience friction], [verifiable proof] and [next action]. Identify what a different product must supply. Deliver this even when the request ends at analysis.

Use the [full Creatify report template](references/creatify/output-template.md) for a detailed teardown. Render in the user's language, fill the fields supported by evidence, and identify unassessed channels. Treat platform, production origin and performance as unknown unless supported. For an analysis-only request, deliver the breakdown here. For production, use the breakdown to identify the format, pacing and persuasive techniques worth carrying forward. Give the new story its own timeline.

## 3. Write the new story and script

Inspect the new assets before writing. Choose a concrete problem the characters can encounter and a visible result the product can demonstrate. Work backward from that result to the opening question, actions, dialogue, reactions and CTA. If swapping the product name would leave the scene equally convincing, rewrite it around something specific the supplied material shows.

Write a premise, complete script and [shot list](references/production.md#new-story-and-shot-list) for each requested version before generating footage. Let the new action and speech determine shots, order and timing. Plan [sound cues](references/sound-design.md#plan-the-new-soundtrack) on that timeline. If the reference has no background music, keep the new ad music-free unless the user requests it. Give open-ended variants distinct situations or demonstrations. Honor a narrower request such as two hooks for the same story. Stop at the requested deliverable for planning-only work.

## 4. Produce and review

Follow the [shot and voice workflow](references/production.md#shot-and-voice-workflow). Generate new character shots for the script using the actual visual and speaker references. Verify one representative performance against the reference for appearance, setting, timbre and lip sync before extending production. A text description alone cannot establish continuity.

Retrieve the resulting media and assemble it with local FFmpeg. [Source and mix the planned sound cues](references/sound-design.md#produce-the-cues) against the actual performances and picture before the caption composite. Keep the source assets, captions, audio tracks and rerunnable edit script with the rendered ad so the project remains editable. Use the installed `hypit` skill and its setup instructions only when the user explicitly requests Hypit.

Use [HyperFrames overlay authoring](references/captions.md) for all captions and motion graphics, including static captions, callouts and overlays in ads without narration. Match the reference: keep static text still unless the brief calls for animation. Align spoken captions to the final voice, render the transparent overlay, then use FFmpeg to composite it once over the clean picture with the final mix. Deliver the editable HyperFrames project and assets, plus the timed SRT and base-style ASS for captioned ads. Honor an explicit caption-free or sidecar-only request.

Use supplied/licensed assets and generation as appropriate; describe missing source material and material costs or service prerequisites before committing to substantial paid generation. If the preferred service is unavailable, make as much of the real project as feasible and explain precisely what prevents completion. Do not claim that a storyboard or placeholder render is a finished ad.

Run the [preview checks](references/production.md#preview-and-handoff) on every rendered variant. Repair unexpected changes in people, voices or settings, mismatched lips and stray frames before delivery. If a required match remains unverified or impossible, label that version incomplete and report the specific gap. Deliver the playable video and editable project with a short account of what changed. Never promise ad performance.
