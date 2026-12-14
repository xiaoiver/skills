# Finish captions on the final voice track

## Fit the reference

Inspect captioned frames from each layout plus a frame with no captions. Record frame size, typeface or closest available substitute, weight, glyph height, fill, outline, shadow, line breaks, horizontal anchor and vertical position as a fraction of the frame. Separate spoken captions from product UI, titles and CTA artwork. Use clean plates when available to avoid displaying the old and new lines together.

Copy `assets/reference-style.ass` into the project as `style.ass`. It is an editable starting point fitted to the YouMind example (1080 × 1920, white bold text, black outline). Set PlayResX/Y to the display canvas and fit the styles to the actual reference. Check a rendered frame: ASS font size includes metrics above and below the visible letters. Use a font with coverage for the spoken language and bundle licensed font files when needed. For a layout change, define a named ASS style and assign it to the affected Dialogue events. If a cue crosses the visual change, split its display interval at the cut while preserving speech timing.

## Align the new take

Lock the picture edit and the **new** narration. Use a clean voice stem on the final timeline, including its leading silence, pauses, cuts and speed changes. Prefer word or phrase timestamps returned for this exact take. If speech was generated in separate phrase clips, use their measured speech boundaries and their offsets in the final edit. For a continuous recording without timings, transcribe the final stem with the local path below, then correct the cue edges against the recording or waveform. Use a multilingual model for non-English speech.

```sh
ffmpeg -i voice-on-final-timeline.wav -vn -ar 16000 -ac 1 -c:a pcm_s16le alignment.wav
whisper-cli -m "$WHISPER_MODEL" -f alignment.wav -l "$VOICE_LANGUAGE" -osrt -of aligned
```

Proofread against the performed words and approved script, especially names and prices. Group by spoken phrases and the reference's reading rhythm. Place new breaks at measured word boundaries. For word highlighting, obtain word timings and author the ASS karaoke tags from those times. Sentence-only ASR estimates need refinement for that effect. Preserve pauses and an unvoiced end card. Re-align affected cues whenever narration placement, words or speed change.

## Reference-style captions using ASS

Start with the clean, correctly oriented, square-pixel SDR master containing the final audio mix (AAC for MP4). Keep `aligned.srt` and `style.ass` in the project. From that directory run:

```sh
python3 "$SKILL_DIR/scripts/render_captions.py" prepare aligned.srt style.ass captions.ass
# Edit captions.ass: choose per-scene styles, line breaks and any timed emphasis.
python3 "$SKILL_DIR/scripts/render_captions.py" burn clean-master.mp4 captions.ass final.mp4
```

Set `SKILL_DIR` to the installed clone-ad-video directory. Use `--fonts-dir ./fonts` on the burn command for project fonts. After ASS edits, rerun **burn** directly; prepare regenerates the ASS. If wording or timing changed in ASS, refresh the SRT with `ffmpeg -y -i captions.ass -c:s srt aligned.srt`. Keep the styled ASS as the visual master.

## Animated captions and graphics using HyperFrames

Use HyperFrames for coordinated motion (e.g. a phrase springing into place alongside a product callout) or compositing text behind a subject. When installed, consult its caption and overlay examples. Build a transparent HTML composition on the master canvas, duration and frame rate. Drive phrase clips and word highlights from the same verified cue and word times. Keep text, styles, foreground mattes and animation as editable layers. Put the animation on children of timed clips and end each cue in its measured window. Use the master as a preview background only. Check that silent frames are transparent and that there is just one visible caption treatment.

Render a local ProRes 4444 overlay and composite it over the **clean** master. Set FPS to the master frame rate. MP4 inherits the final mix and duration from the master.

```sh
npx hyperframes render ./motion --format mov --fps "$FPS" --output overlay.mov
ffmpeg -i clean-master.mp4 -i overlay.mov -filter_complex "[0:v:0][1:v:0]overlay=eof_action=pass:repeatlast=0[v]" -map "[v]" -map "0:a?" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a copy -movflags +faststart final.mp4
```

Retain the HyperFrames source and its assets with the timed subtitles so the animation can be revised. ASS preserves the base caption styling. HTML owns the animation on this path.

## Handoff and quality check

Deliver the burned MP4 plus editable ASS and SRT. Compare frames from the reference and export at viewing size for each layout. Check onset, phrase changes and silence on the new audio timeline, glyph coverage, line wrapping, face/UI clearance, and the end card. Check that the export retains the full picture duration and final mix, and that captions are visible with player subtitle tracks disabled.
