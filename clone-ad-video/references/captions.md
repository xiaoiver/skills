# Finish captions on the final voice track

## Fit the reference

Inspect captioned frames from each layout plus a frame with no captions. Record frame size, typeface or closest available substitute, weight, glyph height, fill, outline, shadow, line breaks, horizontal anchor and vertical position as a fraction of the frame. Separate spoken captions from product UI, titles and CTA artwork. Use clean plates when available to avoid displaying the old and new lines together.

Express the reference style and per-layout anchors in the HyperFrames composition. For the YouMind example, use short bold white phrases with a black stroke, centered at chest height in the selfie layout and at the boundary in split screen. Choose a font with coverage for the spoken language. Include licensed project fonts where needed.

## Align the new take

Lock the picture edit and the **new** narration. Use a clean voice stem on the final timeline, including its leading silence, pauses, cuts and speed changes. Prefer word or phrase timestamps returned for this exact take. If speech was generated in separate phrase clips, use their measured speech boundaries and their offsets in the final edit. For a continuous recording without timings, transcribe the final stem with the local path below, then correct the cue edges against the recording or waveform. Use a multilingual model for non-English speech.

```sh
ffmpeg -i voice-on-final-timeline.wav -vn -ar 16000 -ac 1 -c:a pcm_s16le alignment.wav
whisper-cli -m "$WHISPER_MODEL" -f alignment.wav -l "$VOICE_LANGUAGE" -osrt -of aligned
```

Proofread against the performed words and approved script, especially names and prices. Group by spoken phrases and the reference's reading rhythm. Place new breaks at measured word boundaries. For word highlighting, drive each word’s emphasis on the HyperFrames timeline from its measured start and end. Sentence-only ASR estimates need refinement for that effect. Preserve pauses and an unvoiced end card. Re-align affected cues whenever narration placement, words or speed change.

## Default caption and motion composition

Use HyperFrames for fixed captions as well as animated typography, callouts, transitions and foreground effects. Match the composition's canvas, duration and frame rate to the clean master. Place each spoken phrase on a caption track using the corrected SRT's text and time window. Give independent graphics their own tracks. Keep unanimated text fixed, animate children of timed clips when called for, and keep caption-free gaps clear. For projects without speech, schedule graphics from visual beats. Use the master as a preview background and render the overlay on transparency.

For reusable styles, search the HyperFrames registry with `npx hyperframes catalog --tag caption-style --json`. Match the reference before choosing a preset. For captions moving through a talking-head scene, see the optional community [camera-3d-captions skill](https://github.com/heygen-com/hyperframes-community-skills/tree/master/skills/camera-3d-captions).

Render a local ProRes 4444 overlay and composite it over the **clean** master. Set FPS to the master frame rate. MP4 inherits the final mix and duration from the master.

```sh
npx hyperframes render ./motion --format mov --fps "$FPS" --output overlay.mov
ffmpeg -i clean-master.mp4 -i overlay.mov -filter_complex "[0:v:0][1:v:0]overlay=eof_action=pass:repeatlast=0[v]" -map "[v]" -map "0:a?" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a copy -movflags +faststart final.mp4
```

Keep the editable HyperFrames project and assets as the visual source. For captioned ads, retain the corrected SRT and create a base-style ASS sidecar. Mirror the actual font, color, outline and per-layout positions into the sidecar; keep coordinated animation in the composition.

```sh
# Set SKILL_DIR to the installed clone-ad-video directory.
cp "$SKILL_DIR/assets/reference-style.ass" style.ass
# Fit the ASS style and canvas to the composition before running prepare.
python3 "$SKILL_DIR/scripts/render_captions.py" prepare aligned.srt style.ass captions.ass
```

Assign layout-specific styles to the corresponding ASS cues. Refresh sidecars after timing or text edits. For an explicitly requested ASS render, the helper's `burn` command accepts a clean master, edited ASS and output MP4. On the default path the HyperFrames layer already contains the captions.

## Handoff and quality check

Deliver the composited MP4 and editable composition. Include ASS and SRT when the ad contains captions. Compare frames from the reference and export at viewing size for each layout. Check onset, phrase changes and silence on the new audio timeline, glyph coverage, line wrapping, face/UI clearance, and the end card. Check that the export retains the full picture duration and final mix, and that captions are visible with player subtitle tracks disabled.
