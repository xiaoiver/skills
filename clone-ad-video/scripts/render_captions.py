#!/usr/bin/env python3
"""Prepare an editable ASS from a timed SRT, or burn a reviewed ASS into an SDR MP4."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


def ffmpeg(*args, **options):
    return subprocess.run(
        ["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", *args],
        check=True, **options,
    )


def prepare(args, output):
    style = args.style.read_text(encoding="utf-8-sig").partition("[Events]")[0]
    if not any(line.startswith("Style: Default,") for line in style.splitlines()):
        raise ValueError("The reference ASS needs a style named Default.")
    converted = ffmpeg("-f", "srt", "-i", args.srt, "-f", "ass", "pipe:1",
                       stdout=subprocess.PIPE).stdout.decode("utf-8-sig")
    events = converted.partition("[Events]")[2]
    if not any(line.startswith("Dialogue:") for line in events.splitlines()):
        raise ValueError("The aligned SRT contains no readable cues.")
    output.write_text(style.rstrip() + "\n\n[Events]" + events, encoding="utf-8")


def burn(args, output):
    # A stable filter path also works for input names containing colons or quotes.
    with tempfile.TemporaryDirectory() as staging:
        shutil.copyfile(args.ass, Path(staging) / "captions.ass")
        overlay = "ass=filename=captions.ass"
        if args.fonts_dir:
            shutil.copytree(args.fonts_dir, Path(staging) / "fonts")
            overlay += ":fontsdir=fonts"
        ffmpeg("-i", args.master.resolve(), "-map", "0:v:0", "-map", "0:a?",
               "-vf", overlay, "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
               "-c:a", "copy", "-movflags", "+faststart", "-f", "mp4", output, cwd=staging)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    prep = commands.add_parser("prepare", help="combine final voice timing with reference styles")
    prep.add_argument("srt", type=Path)
    prep.add_argument("style", type=Path)
    prep.add_argument("output", type=Path)
    render = commands.add_parser("burn", help="render from the clean picture and final mix")
    render.add_argument("master", type=Path)
    render.add_argument("ass", type=Path)
    render.add_argument("output", type=Path)
    render.add_argument("--fonts-dir", type=Path)
    args = parser.parse_args()
    dest = args.output.resolve()
    preparing = args.command == "prepare"
    sources = (args.srt, args.style) if preparing else (args.master, args.ass)
    if dest in (p.resolve() for p in sources):
        parser.error("Choose an output path distinct from the inputs.")
    if dest.suffix.lower() != (".ass" if preparing else ".mp4"):
        parser.error("Use .ass for prepare or .mp4 for burn.")
    # A failed re-render must leave any existing delivery intact.
    with tempfile.TemporaryDirectory(dir=dest.parent) as temp:
        output = Path(temp) / dest.name
        if preparing:
            prepare(args, output)
        else:
            burn(args, output)
        os.replace(output, dest)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        raise SystemExit(str(exc))
