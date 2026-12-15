#!/usr/bin/env python3
"""Lay out measured clips in order. Local cue times are seconds after trimming."""
import argparse
import json
from fractions import Fraction
from pathlib import Path


def clock(ms):
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def layout(spec):
    fps = Fraction(str(spec.get("fps", 24)))
    if not 0 < fps <= 1000 or not spec["clips"]:
        raise ValueError("帧率或片段列表无效")
    frames, subtitles, seen = 0, [], set()
    result = {"fps": str(fps), "clips": []}
    for clip in spec["clips"]:
        name = clip["id"]
        if not isinstance(name, str) or not name.strip() or name in seen:
            raise ValueError(f"片段名为空或重复 {name!r}")
        seen.add(name)
        if ("frames" in clip) == ("seconds" in clip):
            raise ValueError(f"{name} 需指定 frames 或 seconds 其中一项")
        count = clip.get("frames")
        if "seconds" in clip:
            count = round(Fraction(str(clip["seconds"])) * fps)
        if type(count) is not int or count <= 0:
            raise ValueError(f"{name} 片段至少需要一帧")

        def position(seconds, endpoint=False):
            at = Fraction(str(seconds))
            offset = round(at * fps)
            if at < 0 or offset > count or (offset == count and not endpoint):
                raise ValueError(f"{name} 片段外的时间 {seconds}")
            return frames + offset

        row = {"id": name, "start": frames, "end": frames + count,
               "marks": {k: position(v) for k, v in clip.get("marks", {}).items()},
               "cues": []}
        previous = frames
        for begin, end, text in clip.get("cues", []):
            i = position(begin)
            j = position(end, endpoint=True)
            if not isinstance(text, str) or not text.strip() or any(
                    not line.strip() for line in text.strip().splitlines()):
                raise ValueError(f"{name} 空白字幕")
            if not previous <= i < j:
                raise ValueError(f"{name} 字幕重叠、倒序或不足一帧 {text}")
            previous = j
            row["cues"].append([i, j, text.strip()])
            stamps = [clock(round(f * 1000 / fps)) for f in (i, j)]
            subtitles.append(f"{len(subtitles)+1}\n{stamps[0]} --> {stamps[1]}\n{text.strip()}\n")
        result["clips"].append(row)
        frames += count
    result["frames"] = frames
    return result, "\n".join(subtitles)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec", type=Path)
    parser.add_argument("directory", type=Path, help="输出目录，生成 timeline.json 和 captions.srt")
    args = parser.parse_args()
    try:
        result, srt = layout(json.loads(args.spec.read_text(encoding="utf-8-sig")))
        args.directory.mkdir(exist_ok=True, parents=True)
        plan = args.directory / "timeline.json"
        sub = args.directory / "captions.srt"
        if args.spec.resolve() in (plan.resolve(), sub.resolve()):
            raise ValueError("源文件和输出路径相同")
        plan.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        sub.write_text(srt, encoding="utf-8")
        print(f"{len(result['clips'])} 段，{result['frames']} 帧，{result['fps']} fps")
    except (ValueError, KeyError, TypeError, AttributeError, OSError, ArithmeticError) as e:
        parser.error(str(e))


if __name__ == "__main__":
    main()
