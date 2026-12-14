# Dependencies and setup

## Default production with YouMind

Run `bash <skill-dir>/scripts/check-env.sh` on the host that will assemble the ad. It reports the local media tools and checks whether HyperFrames is available directly or through offline npx. Verify browser readiness by rendering the actual overlay. YouMind media availability is checked in the active workspace.

| Component | When needed | Setup |
| --- | --- | --- |
| FFmpeg and FFprobe | Local edit, render and media inspection | Install the FFmpeg package (macOS: `brew install ffmpeg`, Windows: `winget install --id Gyan.FFmpeg.Shared -e`, Linux: use the distribution package). Verify `ffmpeg -version` and `ffprobe -version`. |
| Node.js, HyperFrames CLI and rendering browser | All caption and motion authoring, including static subtitles | From the project use `npx hyperframes --version` to resolve the CLI, or use an installed `hyperframes`. Follow the [local rendering guide](https://github.com/heygen-com/hyperframes/blob/main/docs/guides/rendering.mdx) for browser setup. |
| Python 3 | Editable ASS sidecar | The [caption helper](captions.md) uses the standard library and FFmpeg’s built-in subtitle conversion. The optional ASS-only burn path also needs the libass filter. |
| YouMind media tools | Generation of new images, video or audio | In YouMind, use the native tools exposed to the current session. Check only the media types the planned shots need. |
| YouMind CLI | When accessing YouMind through its OpenAPI from an external host | Follow the installed `youmind` skill for setup and authentication. Discover operations with `youmind search` and inspect inputs with `youmind info <apiName>`. Native tools do not require this CLI. |
| Python, OpenCV and Pillow | Local reference frame sampler | See [Reference analysis](#reference-analysis) for an isolated install. |
| whisper.cpp and compatible model weights | Local speech transcription when using Whisper | See [Reference analysis](#reference-analysis). A supplied timecoded transcript also works. |

For each generated asset, retrieve the returned media and check its type and duration before placing it in the edit. If using a YouMind chat from an external host, use the intended workspace context and verify that the reply actually returns a usable asset. CLI or chat access alone does not establish video or audio generation capability. If access or quota blocks a needed shot, identify that shot and continue the rest of the edit with available assets.

## Explicitly requested Hypit production

Only for a request to use Hypit, run `bash <skill-dir>/scripts/check-env.sh --hypit` and read the installed `hypit` skill. If needed, install the skill with `npx skills add hypit-ai/hypit -g` and the separate CLI with `npm install --global @hypit/hypit`. Check the release's Node requirement and reuse an existing global or project-local installation. Verify with `hypit version` or `npm exec --no -- hypit version` in the project. Follow the selected project's Profile for renderer preparation, provider-specific access, build and review.

## Reference analysis

From the installed skill directory, sample the local clip into a fresh working directory. Python 3, OpenCV and Pillow power the Creatify frame sampler. With uv, the following runs it in an isolated environment. Alternatively install `opencv-python-headless` and `Pillow` in a Python virtual environment and invoke the same script there.

```sh
uv run --isolated --no-project --with opencv-python-headless --with Pillow python scripts/extract_frames.py input.mp4 --output-dir frames --num-frames 20
```

Open the resulting images in timestamp order. The sampler combines evenly spaced frames with visual-change candidates. Its frame-index times assume a constant frame rate. Use decoded presentation timestamps for precise timing on variable-frame-rate footage.

For a clip with speech, use a local transcriber or a provided transcript. With FFmpeg, whisper.cpp's `whisper-cli` and a compatible model file, this produces an SRT without uploading the clip. Set `WHISPER_MODEL` to the model file and use the language spoken in the clip. On macOS the CLI can be installed with `brew install whisper-cpp`; model weights are separate. See [whisper.cpp model downloads](https://github.com/ggml-org/whisper.cpp/tree/master/models).

```sh
ffmpeg -v error -i input.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le speech.wav
whisper-cli -m "${WHISPER_MODEL}" -f speech.wav -l en -osrt -of speech
```

Check uncertain words against the supplied audio and captions. Use the visual-only portions of the template when audio is missing. If audio exists but cannot be transcribed or monitored, name the unchecked evidence.
