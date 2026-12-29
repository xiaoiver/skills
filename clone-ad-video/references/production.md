# Ad clone working notes

Use these compact structures as working aids, not rigid forms. Store alongside the production so another editor can follow the decisions.

## Evidence and brief

- Reference: source, availability, duration, dimensions, audio; any viewing or transcription limitations.
- Product: name, URL/assets, audience, desired action, platform/language, aspect ratio/duration, required and prohibited claims.
- Claim ledger: claim | supporting source or supplied evidence | use / omit / needs confirmation. Distinguish what the product page says from independently verified outcomes.
- Record any stated limits on each source and any explicit changes the user requested, including which variant they apply to.

## Cast, voice and setting references

Assign each participant a stable role label. Link it to clear source frames, scene and wardrobe details, and clean speech intervals or a matching voice ID. Include narrators and off-screen questions. Keep different interviewees separate even if they share a role. Trace every new line to its speaker, including lines spanning a cut to a product demo.

Keep a small source list with the editable project from the first take. For each variant and shot, save stable file IDs or project paths, source time ranges and roles (appearance, setting, motion, voice, final audio, product). Record permitted timeline reuse separately. Keep originals, approved stills and generated takes distinct. Save the model, mode and actual input IDs for each take. Resolve fresh URLs from the IDs when needed.

## Revising an existing ad

1. Recover the selected variant's sources from the project, earlier attachments and tool results. Check availability before asking for a re-upload. A repeated upload of the same asset restores access without changing its role.
2. Apply the requested changes to that variant. For a new subject and room, build a clean still from the new subject and desired setting. On YouMind, pass direct full-resolution raster URLs in `sourceImageUrls` and state each image's role in order. Inspect the still before animating it. Rebuild from clean sources if detail degrades. Keep previous renders for comparison and use one as input only for an intentional edit of that take.
3. Choose the timing source below. Check the actual inputs before submitting. If a required reference is missing or incompatible, explain the affected shot and available options. Never silently drop the reference or substitute a text approximation. Keep the previous version intact and regenerate only affected shots.

| What must stay in sync | Inputs and checks |
| --- | --- |
| Same performance with a new subject or setting | Use the clean still for appearance and the original performance clip for motion. Identify each role in the prompt. Preserve the relevant time range, pauses and gestures. Use the original recording in the edit only when requested. |
| New dialogue or a new pitch | Time mouth movement to the new final lines. Retain approved appearance and voice references. If a gesture must still land at a specific moment, keep that action cue from the performance clip while syncing lips to the new dialogue. |
| Only a starting pose or composition matters | A keyframe can be sufficient when neither motion matching nor audio conditioning is required. |

On YouMind, `media_generate_video` in `reference` mode takes `referenceImages` (image objects), `referenceVideos` (URLs) and, when supported and needed, `referenceAudio` (URLs). Map each reference to its purpose. `keyframe` uses `firstFrameImage` and excludes those reference inputs. If an exact first frame and motion sync are both required, use a compatible staged workflow and verify both results, or surface the tradeoff before generating.

## New story and shot list

Start each variant with the product asset and the specific result it can prove. Describe what a character wants, what they try, what changes on screen and how that result motivates the next line or action. Give each shot a time on the new timeline. Keep source timecodes in the reference notes.

| New shot and time | Character action and framing | Speaker and exact line | Product asset and visible result | Sound cue and timing | Sources |
|---|---|---|---|---|---|
| … | … | … | … | … | New take, speaker reference, product insert, audio files |

Use this table as the [sound cue sheet](sound-design.md#plan-the-new-soundtrack). Mark cues that span multiple shots once. Update their timings and sources after the picture and dialogue are locked.

For example, a street interview about subscription costs could become a challenge to fix a typo on a finished slide. The interviewer points out the error. The designer edits the title and hands the phone back. The interviewer checks that the chart stayed in place. Use this premise only if the supplied demo supports it. The interaction gives each new shot a purpose.

## Shot and voice workflow

1. **New performances.** Check the tool's supported inputs. Attach the relevant person and setting references to each generation call. Direct the new actions, eyelines, camera movement and reactions from the shot list. Verify that each take performs the new action. Reject a retimed, cropped or dubbed replay of the original scene.
2. **New dialogue.** Use a fresh recording by each speaker or generate their lines using an isolated sample or matching voice ID. Check the actual voice inputs before submitting a job. Match timbre, accent and room tone through cutaways while adjusting emotion and pace to the new scene.
3. **Lip sync.** Generate synchronized performances with identity and voice control, or synchronize the new takes to the final recording. A motion reference can guide gestures but does not guarantee syllable timing. Volume peaks and written timestamps only estimate phrasing. Laying audio over a silent take does not correct mouth movement. If required controls are unavailable, follow the missing-capability rule in the brief.
4. **Product proof.** Integrate the new assets where the characters use or reveal them. Check hands, screen content and reactions against the demonstrated action. Never repurpose a reference answer as an endorsement of a different product.
5. **Variants.** Render independent takes for different performances. Share newly produced material only when it serves the same action in both scripts. If splitting a take, locate each real cut in decoded frames and check speech boundaries in the audio. Prompt timestamps are estimates.

## Preview and handoff

Trace each clip and audio segment in the final edit to its source. Remove reference excerpts unless the user requested their reuse. Confirm that the new action, dialogue and product demonstration tell the planned story. A lightly edited reference with replacement titles, screens or audio fails this check for a new ad.

Watch each export end-to-end with sound. Compare it side by side with the original and the other variants. Check each speaker's face, hair, clothes, surroundings and voice at the first appearance, every return and each handoff to voiceover. Listen to adjacent original and edited lines from the same speaker. Verify visible consonants and pauses against the final audio at playback speed and frame by frame where needed.

For timing-sensitive shots, compare the first mouth opening, a mid-line closure or breath, the final closure and any requested gesture at corresponding timestamps. Check the raw take against the clean still and the export against the take at the same moments. Look for doubled edges, mottled shadows, lost texture and background drift. Avoid adding artificial grain or noise unless it is part of the requested look. If the raw take is degraded, revisit the references and generation settings. If only the export is affected, inspect scaling, compositing and encoding. Record unresolved mismatches with timestamps and mark the affected take incomplete.

Inspect every frame in the first and last half-second and within half a second of each splice. Remove stray frames, clipped syllables and audio from neighboring takes. Repeat these checks after the final export. A sparse contact sheet can miss a brief change of person.

Run the [final mix checks](sound-design.md#check-the-export) on each MP4. Check claims, product details, spelling, CTA, caption timing and safe areas, dimensions and duration. Report which lines and assets changed and any checks that could not be completed. Flag illustrative demos and keep simulated endorsements distinct from real customer testimony.
