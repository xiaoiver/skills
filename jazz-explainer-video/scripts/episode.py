"""Start an editable jazz short or compile its frame plan. No network access."""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from html import escape
from pathlib import Path

FPS = 30
STARTER = Path(__file__).resolve().parents[1] / "assets" / "starter"


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def number(n):
    return type(n) is int and n >= 0


def label(s):
    return isinstance(s, str) and s.strip() and s.isprintable()


def check_file(root, src, kinds):
    require(isinstance(src, str) and src.startswith("assets/") and
            not any(c in src for c in "\\?#%:") and ".." not in src.split("/"),
            f"Use paths under assets/ without URL escapes: {src!r}")
    p = (root / src).resolve()
    require(p.is_relative_to(root / "assets") and p.suffix.lower() in kinds and
            p.is_file() and p.stat().st_size, f"Missing or invalid asset: {src}")
    return p


def check_audio(path, n):
    result = subprocess.run([
        "ffprobe", "-v", "error", "-protocol_whitelist", "file", "-select_streams", "a:0",
        "-show_entries", "stream=duration,sample_rate", "-of", "json", str(path)
    ], capture_output=True)
    require(not result.returncode, f"Cannot probe WAV: {path.name}")
    streams = json.loads(result.stdout)["streams"]
    require(streams and int(streams[0]["sample_rate"]) == 48000, f"Expected 48 kHz WAV: {path.name}")
    require(float(streams[0]["duration"])*FPS + .001 >= n,
            f"Audio shorter than declared: {path.name}")


def clock(f):
    m, ms = divmod(round(1000*f/FPS), 60000)
    return f"{m//60:02}:{m%60:02}:{ms//1000:02},{ms%1000:03}"


def meta(s):
    return re.sub(r"([\\;#=])", r"\\\1", s)


def compile_plan(root, plan):
    require(label(plan["title"]) and plan["scenes"], "Set title and at least one scene")
    for field in ("scenes", "audio", "captions"):
        require(isinstance(plan[field], list) and all(isinstance(item, dict) for item in plan[field]),
                f"{field} must be a list of objects")
    chapters = [";FFMETADATA1", "title=" + meta(plan["title"])]
    t = 0
    for i, scene in enumerate(plan["scenes"], 1):
        n = scene["frames"]
        require(number(n) and n > 0 and all(label(scene[k]) for k in ("head", "accent", "tag", "art")),
                f"Scene {i}: use positive frames and single-line text")
        if scene["art"] == "photo":
            check_file(root, scene["src"], {".png", ".jpg", ".jpeg", ".webp"})
        if scene["art"] == "beats":
            require(number(scene.get("first", 1)) and 1 <= scene.get("first", 1) <= 4,
                    f"Scene {i}: first must be 1, 2, 3 or 4")
            beats = scene["beats"]
            require(isinstance(beats, list) and beats and all(number(b) and b < n for b in beats)
                    and beats == sorted(set(beats)), f"Scene {i}: use increasing local beat frames")
            marks = scene.get("accents", [])
            require(isinstance(marks, list) and all(number(b) and b < n for b in marks)
                    and marks == sorted(set(marks)), f"Scene {i}: use increasing local accent frames")
        scene["start"] = t
        chapters += ["[CHAPTER]", "TIMEBASE=1/30", f"START={t}", f"END={t+n}",
                     "title=" + meta(scene["head"] + scene["accent"])]
        t += n

    srt, prev = [], 0
    for i, cue in enumerate(plan["captions"], 1):
        a, b, text = cue["start"], cue["end"], cue["text"]
        require(number(a) and number(b) and prev <= a < b <= t and label(text),
                f"Caption {i}: overlap, invalid text or out of range")
        if "focus" in cue or "at" in cue:
            require(label(cue["focus"]) and text.count(cue["focus"]) == 1 and
                    number(cue["at"]) and a <= cue["at"] < b, f"Caption {i}: ambiguous focus or time")
        srt.append(f"{i}\n{clock(a)} --> {clock(b)}\n{text}\n")
        prev = b

    audio = []
    for i, clip in enumerate(plan["audio"], 1):
        a, n = clip["start"], clip["frames"]
        require(number(a) and number(n) and n and a+n <= t, f"Audio {i}: outside timeline")
        src = clip["src"]
        check_audio(check_file(root, src, {".wav"}), n)
        audio.append(f'<audio id="audio-{i}" class="clip" data-start="{a/FPS:.9f}" '
                     f'data-duration="{n/FPS:.9f}" data-track-index="{i}" src="{escape(src)}"></audio>')
    layout = (root / "layout.html.in").read_text(encoding="utf-8")
    values = {"TITLE": escape(plan["title"]), "TIME": f"{t/FPS:.9f}", "TRACKS": "\n  ".join(audio)}
    html = re.sub("@@(TITLE|TIME|TRACKS)@@", lambda m: values[m[1]], layout)
    plan["frames"] = t
    return {"index.html": html, "captions.srt": "\n".join(srt),
            "chapters.ffmeta": "\n".join(chapters)+"\n",
            "assets/plan.js": "window.episode = "+json.dumps(plan, ensure_ascii=False, indent=2)+";\n"}


def prepare(root):
    dep = root / "node_modules"
    font = dep / "@fontsource-variable/noto-sans-sc"
    gsap = dep / "gsap/dist/gsap.min.js"
    require(gsap.is_file() and (font/"index.css").is_file(), "Run npm ci --ignore-scripts in the episode folder first")
    plan = json.loads((root / "episode.json").read_text(encoding="utf-8"))
    out = compile_plan(root, plan)
    target = root / "assets"
    require(target.is_dir() and not target.is_symlink(), "Expected a local assets directory")
    local = target / "font"
    if not local.exists():
        with tempfile.TemporaryDirectory(dir=target) as d:
            stage = Path(d) / "font"
            shutil.copytree(font / "files", stage / "files")
            for name in ("index.css", "LICENSE"):
                shutil.copyfile(font / name, stage / name)
            stage.rename(local)
    require(not local.is_symlink() and (local/"index.css").is_file(), "Check assets/font")
    for path in (target / "gsap.min.js", *(root / name for name in out)):
        require(not path.is_symlink(), f"Refusing to write through symlink: {path}")
    shutil.copyfile(gsap, target / "gsap.min.js")
    for path, content in out.items():
        (root / path).write_text(content, encoding="utf-8")
    sound = f"{len(plan['audio'])} audio clips" if plan["audio"] else "silent draft"
    print(f"{plan['frames']} frames at {FPS} fps, {len(plan['captions'])} captions, {sound}")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["new", "build"])
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    root = args.directory.resolve()
    if args.action == "new":
        require(not args.directory.is_symlink() and not root.exists(), "Choose a new episode directory")
        shutil.copytree(STARTER, root)
        print(f"Created {root}. Run npm ci --ignore-scripts there, then build.")
    else:
        prepare(root)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, KeyError) as exc:
        sys.exit(f"episode: {exc}")
