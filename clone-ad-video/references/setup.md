# Dependencies and setup

Use the host that will execute and render the project. The `clone-ad-video` skill provides direction, not a renderer. Its preferred production backend is Hypit. Analysis or storyboard-only work does not require the Hypit CLI, a rendering browser, or a model account.

## What is needed

| Component | When needed | How to check |
| --- | --- | --- |
| Hypit skill | Hypit production workflow and up-to-date operational instructions | Find its `SKILL.md` in the agent's installed skills; read it. It is distinct from the executable. |
| Node.js and npm | Installing and running the Hypit executable | `node --version`, `npm --version`; check the selected release's npm `engines`. On 2026-12-11, `@hypit/hypit` 0.3.8 declares Node >=22.15.0; future releases can differ. |
| `@hypit/hypit` CLI | Hypit production | `hypit version`; also check project-local `npm exec --no -- hypit version` if global command is missing. |
| FFmpeg and FFprobe | Reference inspection and local media/render processing | `ffmpeg -version`, `ffprobe -version`; both must be reachable by the process running the work. |
| Rendering browser | Only for a selected local HTML renderer | Prepare the selected renderer Endpoint; a system browser alone does not prove it is ready. |
| `uv` and model resources | Only for selected managed local Python tools such as WhisperX | `uv --version`; follow the selected Provider's setup and model download instructions. |
| Model service and credentials | Only when the chosen generation, speech or alignment capability needs one | Inspect selected Profile and `hypit auth status <endpoint>`; use `hypit doctor --endpoint <endpoint>` to diagnose actual access. Presence of a credential alone does not prove quota or model access. |

No Creatify account or API is required for this skill's Hypit path. Creatify is a creative reference, not an implied integration.

## Check and install

Run `bash <skill-dir>/scripts/check-env.sh`. Interpret `MISSING` in the context of the requested work; `OPTIONAL` tools may be unnecessary. This script neither installs software nor checks network, Profile, selected browser or credentials. If Hypit is absent, check existing local/global package records before installing another copy:

```sh
npm ls @hypit/hypit --depth=0
npm ls --global @hypit/hypit --depth=0
```

Install the Hypit skill if it is missing using its current documented installer, for example `npx skills add hypit-ai/hypit -g`; read its instructions after installation. The executable is a separate install. For a shared machine installation:

```sh
npm install --global @hypit/hypit
hypit version
hypit --help
```

Alternatively, within an existing project using npm, install it as a project dependency with `npm install --save-dev @hypit/hypit` and use `npm exec --no -- hypit ...` instead of global `hypit ...`. Honor an existing project lockfile and selected versions. Verify the release's Node requirement before changing Node. If `hypit` remains missing, inspect `npm prefix --global` and the shell PATH; do not install it repeatedly.

On macOS, missing FFmpeg and uv can be installed with `brew install ffmpeg` and, only if needed, `brew install uv`. On Windows, Hypit's local-tools guide documents `winget install --id Gyan.FFmpeg.Shared -e` and `winget install --id astral-sh.uv -e`. On Linux use the distribution's package manager or the tools' official installation instructions. Verify `ffmpeg`, `ffprobe`, and, when required, `uv` in the execution shell. Preserve the user's existing tools and environment. Downloading binaries, browsers or model weights can take significant time and disk space.

## Prepare the actual project

From the project directory, read Hypit's installed `references/environment/distribution.md`, `profile.md`, `local-tools.md` and `model-and-provider.md` as relevant. Run `hypit paths` to inspect the selected paths. If this is a new project with no Profile, `hypit runtime init` creates a starter and `hypit paths` shows the selection; do not overwrite an existing Profile. Choose the Provider and account appropriate to the job, then prepare only the selected capabilities. Example: `hypit programs prepare --runtime <profile> --endpoint <render-instance>` prepares the selected renderer; substitute actual values from the project Profile. For a selected local helper use `hypit programs up --endpoint <instance>` where the Provider requires it. Consult its installed README for current options and requirements.

For hosted models, establish the user's service/account and spending choice; follow that Provider's secure authentication flow. For the HypiHub endpoint documented by the installed Profile, `hypit auth login hypihub.default` is one possible flow. Do not put secrets in source files, commands, logs or chat. Confirm model access, quota and costs where applicable. For the actual Run, use `hypit plan <run>` and the installed build instructions; if appropriate check `hypit doctor --endpoint <instance>` and `hypit programs status --endpoint <instance> --verbose`. Installation and login alone do not prove a video can be rendered. When ready, make and review a real project, not a simulated success message.

If a dependency, account, network, quota or hardware limitation blocks work, state the exact failure and continue independent analysis or project preparation. Do not silently switch providers or invent successful generation.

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
