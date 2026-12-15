#!/usr/bin/env python3
"""Check local video, optional dry voice, SRT and covers without modifying inputs."""
import argparse
import json
import re
import subprocess
from fractions import Fraction
from pathlib import Path


def probe(path, kind):
    name = Path(path).resolve(strict=True)
    data = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(name)])
    for stream in json.loads(data)["streams"]:
        if stream["codec_type"] == kind and not stream.get("disposition", {}).get("attached_pic"):
            return stream
    raise ValueError(f"{path} 未找到 {kind} 流")


def dimensions(stream):
    w, h = stream["width"], stream["height"]
    rotation = stream.get("tags", {}).get("rotate", 0)
    for side in stream.get("side_data_list", []):
        rotation = side.get("rotation", rotation)
    return (h, w) if int(rotation) % 180 == 90 else (w, h)


def duration(stream):
    if stream.get("duration_ts") is not None:
        return int(stream["duration_ts"]) * Fraction(stream["time_base"])
    if stream.get("duration") is None:
        raise ValueError("缺少独立流时长，请先核实封装或时间戳")
    return Fraction(stream["duration"])


def timestamp(s):
    h, m, sec, ms = map(int, re.split("[:,]", s))
    if m >= 60 or sec >= 60:
        raise ValueError(f"无效时码 {s}")
    return h * 3600 + m * 60 + sec + Fraction(ms, 1000)


def check_srt(path, limit):
    stamp = r"(\d{2,}:[0-5]\d:[0-5]\d,\d{3})"
    text = Path(path).read_text(encoding="utf-8-sig").strip()
    last = 0
    blocks = re.split(r"\n[ \t]*\n+", text)
    for number, block in enumerate(blocks, 1):
        lines = block.strip().splitlines()
        match = re.fullmatch(stamp + r"\s+-->\s+" + stamp, lines[1].strip()) if len(lines) >= 3 else None
        if not match or not lines[0].strip().isdigit() or not "".join(lines[2:]).strip():
            raise ValueError(f"第 {number} 条 SRT 格式或正文有误")
        start, end = map(timestamp, match.groups())
        if not last <= start < end <= limit + Fraction(1, 1000):
            raise ValueError(f"第 {number} 条字幕重叠、倒序或越界")
        last = end
    return len(blocks)


def check_size(stream, expected, name):
    size = "%dx%d" % dimensions(stream)
    if expected and size != expected.lower():
        raise ValueError(f"{name} 实际 {size}，期望 {expected}")
    return size


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("video")
    p.add_argument("--size", help="1080x1920")
    p.add_argument("--fps", help="24 或 30000/1001 等")
    p.add_argument("--srt")
    p.add_argument("--dry")
    p.add_argument("--cover", nargs=2, action="append", default=[], metavar=("FILE", "WIDTHxHEIGHT"))
    p.add_argument("--decode", action="store_true", help="完整解码视频与声音")
    a = p.parse_args()
    try:
        video = probe(a.video, "video")
        size = check_size(video, a.size, a.video)
        fps = Fraction(video["avg_frame_rate"])
        if fps <= 0 or (a.fps and abs(fps - Fraction(a.fps)) > Fraction(1, 1000)):
            raise ValueError(f"实际平均帧率 {fps}，期望 {a.fps or '正数'}")
        length = duration(video)
        if length <= 0:
            raise ValueError("成片时长异常")
        print(f"{size}  {fps} fps  {float(length):.3f} s")
        for path in [a.video] + ([a.dry] if a.dry else []):
            audio = probe(path, "audio")
            delta = Fraction(audio.get("start_time", "0")) - Fraction(video.get("start_time", "0"))
            end_delta = delta + duration(audio) - length
            if max(abs(delta), abs(end_delta)) > 1 / fps + Fraction(1, 1000000):
                raise ValueError(f"{path} 音轨起止偏差 {float(delta):.4f}s / {float(end_delta):.4f}s，超过一帧")
            print(f"{path}  {audio['codec_name']}  {audio['sample_rate']} Hz  {audio['channels']} ch")
        if a.srt:
            print(f"{check_srt(a.srt, length)} 条字幕")
        for path, expected in a.cover:
            print(path, check_size(probe(path, "video"), expected, path))
        if a.decode:
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i",
                            str(Path(a.video).resolve()), "-map", "0:v:0", "-map", "0:a:0",
                            "-f", "null", "-"], check=True)
            print("完整解码通过")
    except (ValueError, OSError, KeyError, ArithmeticError, subprocess.CalledProcessError) as e:
        p.error(str(e))


if __name__ == "__main__":
    main()
