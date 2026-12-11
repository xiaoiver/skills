"""Join the finished action and a title at 24 fps. Keep clean and music mixes separate."""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile


def probe(path):
    output = subprocess.check_output(["ffprobe", "-v", "error", "-show_streams",
                                      "-show_format", "-of", "json", str(path)])
    return json.loads(output)


def run(*args):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-nostdin", "-n", *map(str, args)], check=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", type=Path)
    p.add_argument("title", type=Path, help="Only this clip's picture is used")
    p.add_argument("output_dir", type=Path)
    p.add_argument("--audio", type=Path, help="Replace action audio with a clean synced voice/SFX stem starting at 0")
    p.add_argument("--mute-action", action="store_true", help="Discard the generated audio")
    p.add_argument("--bgm", type=Path, help="Local music file, mixed once from timeline 0")
    p.add_argument("--music-db", type=float, default=-5)
    args = p.parse_args()
    if args.audio and args.mute_action:
        p.error("Choose a replacement stem or mute.")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    dry, mix = [args.output_dir / name for name in ["intro-no-bgm.mp4", "intro-with-bgm.mp4"]]
    if dry.exists() or (args.bgm and mix.exists()):
        p.error("Choose a new output directory or move the existing deliverables.")
    streams = probe(args.action)["streams"]
    video = next(s for s in streams if s["codec_type"] == "video")
    w, h = (int(video[k]) // 2 * 2 for k in ("width", "height"))
    standard = (f"setpts=PTS-STARTPTS,fps=24,scale={w}:{h}:force_original_aspect_ratio=decrease,"
                f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p")
    filters = (f"[0:v:0]{standard}[a];[1:v:0]{standard}[b];"
               "[a][b]concat=n=2:v=1:a=0[v]")
    with tempfile.TemporaryDirectory(dir=args.output_dir) as temp:
        folder = Path(temp)
        picture = folder / "picture.mp4"
        run("-i", args.action, "-i", args.title, "-filter_complex", filters, "-map", "[v]",
            "-an", "-c:v", "libx264", "-crf", "17", picture)
        duration = float(probe(picture)["streams"][0]["duration"])
        audio_source = args.audio
        if not audio_source and not args.mute_action and any(s["codec_type"] == "audio" for s in streams):
            audio_source = args.action
        audio_input = ["-i", audio_source] if audio_source else ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
        audio_format = "aresample=48000,aformat=channel_layouts=stereo,asetpts=PTS-STARTPTS"
        clean_filter = f"[1:a:0]{audio_format},apad,atrim=duration={duration}[clean]"
        output_flags = ["-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart"]
        run("-i", picture, *audio_input, "-filter_complex", clean_filter,
            "-map", "0:v:0", "-map", "[clean]", *output_flags, folder / dry.name)
        if args.bgm:
            music_info = probe(args.bgm)
            music_duration = min(duration, float(music_info["format"]["duration"]))
            fade = min(.35, music_duration)
            music_filter = (f"[2:a:0]{audio_format},volume={args.music_db}dB,"
                            f"afade=t=out:st={music_duration-fade}:d={fade}[music];"
                            "[clean][music]amix=inputs=2:duration=first:normalize=0,"
                            "alimiter=limit=0.95:level=0:latency=1[out]")
            run("-i", picture, *audio_input, "-i", args.bgm, "-filter_complex",
                f"{clean_filter};{music_filter}", "-map", "0:v:0", "-map", "[out]",
                *output_flags, folder / mix.name)
        (folder / dry.name).rename(dry)
        if args.bgm:
            (folder / mix.name).rename(mix)


if __name__ == "__main__":
    main()
