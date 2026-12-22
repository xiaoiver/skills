# Sound design for a new ad

## Listen to the reference

Listen once without the picture, then replay with it. Note what draws attention during the hook, demonstration, reveal and end card. Record when music enters, changes or stops, which sounds belong to the location and which effects emphasize an edit or action. Distinguish deliberate silence from audio you could not inspect. Mark unknowns explicitly.

Follow the user's sound brief first. Otherwise carry over the reference's use of sound while composing for the new story. Keep the reference soundtrack out of the edit except for portions the user specifically asks to reuse. A voice sample used to guide new speech stays separate from the finished take.

## Plan the new soundtrack

In the [shot list](production.md#new-story-and-shot-list), give each cue a purpose, a trigger or time range on the new timeline and a proposed source. Estimate timing now and align it to the actual performances later. For analysis, script or storyboard requests, stop before sourcing or generating audio.

| Layer | Decision |
|---|---|
| Background music (BGM) | If the reference has none, leave it out by default. If music starts only at the reveal, preserve that contrast. Choose a new piece with a similar mood, instrumentation, tempo and energy curve. Land musical changes on the new story's turns. |
| Ambience | Establish the listener's position. Keep the same location audible through reverse angles and product cutaways. Change perspective when the scene moves. Preserve quiet beats. |
| Physical effects | Match the material, force and distance of the action. Place the audible impact on contact and let its decay follow. |
| Interface effects | Pick meaningful state changes such as a selection, release or completed result. Use a consistent sound per control. Leave routine pointer motion and decorative animation quiet. |
| Transitions | Match the reference's frequency and intensity. Reserve a sweep or accent for a change of focus that benefits from it. Align its peak with the motion. |
| Brand and CTA | Use the supplied brand sound when intended. Otherwise design a brief original accent if the reference calls for one. Leave space for the spoken CTA and the sound's tail. |

For example, in a music-free street interview, carry the new location sound under a phone close-up. Let the tap coincide with the selection, leave the drag quiet and place a soft release on the visible result. If the screen recording already contains that release, keep a single instance.

## Produce the cues

1. Listen to the new takes and supplied assets first. Request clean dialogue without baked-in music when generating performances. Keep usable native sounds, and flag unwanted score or speech for removal before mixing. Prefer matching supplied or licensed recordings for real places and physical events.
2. For missing cues, check the active tools and follow `youmind-audiogen` when available. On the default YouMind path, use `audio_generate_music` for a new score and `audio_generate_sfx` for isolated effects or ambience. Follow the active schema. Specify musical style, arrangement and a clean ending for a score. Prefer instrumental music under dialogue. Describe a single event or continuous texture, perspective and decay for an effect, excluding speech and music.
3. Submit each needed generation once. Keep the returned job ID and use `media_wait_jobs` until terminal. Continue an interrupted wait on the same job. Never resubmit a paid job automatically. Retrieve and audition the result, measure its usable duration and record the chosen file in the cue sheet. If a required cue is unavailable, complete independent work and report the gap. Honor explicit source or provider choices.

## Mix against the picture

Keep dialogue, music, ambience and added effects on separate editable tracks. Set dialogue first. Automate music ducking under speech, easing back up in meaningful gaps so the level stays steady between syllables. Lower or move competing effects. Crossfade ambience at edits and listen for loop seams. Align the audible onset or peak of each cue to the actual action, accounting for leading silence. Recheck after timing changes in each variant.

Keep the clean voice track for [caption alignment](captions.md#align-the-new-take). For a video with sound, put only the finished mix on the clean master as a single audio stream. The transparent overlay carries visuals only. Save the separate tracks, cue timings, source files, gain changes and fades with the editable project.

## Check the export

Play each final MP4 through at normal speed and again at low volume in mono. Check that the first and last words, product name and CTA remain clear. Listen for clipping, abrupt ambience changes, pumping, doubled effects, stray music and cut-off tails. Check critical impacts against the exact picture frames. Compare the export with the cue sheet, including planned silence and the music entry point. Fix and re-export failed sections, then verify the final file. Report any checks you could not perform.
