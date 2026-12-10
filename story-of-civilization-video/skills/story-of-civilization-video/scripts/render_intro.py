"""给固定的金环片头排入本集的第二行，沿用母版原声。"""
import argparse
import os
from pathlib import Path
import subprocess
import tempfile

from PIL import Image, ImageFilter

from render_cover import lettering


ASSETS = Path(__file__).resolve().parents[1] / "assets" / "intro"
FRAME = (1920, 1080)
SECOND_LINE_Y = 830
GAP = 24
MAX_WIDTH = 1728


def second_line(text, font):
    number, sep, title = text.partition("·")
    number, title = number.strip(), title.strip()
    if not sep or not number or not title or len(text.splitlines()) != 1:
        raise ValueError("第二行请写作「第几集 · 当集标题」，例如「第五集 · 亚述」。")
    runs = [
        (lettering(number, font, 57, 5), (222, 201, 164)),
        (lettering("·", font, 52, 0), (207, 174, 118)),
        (lettering(title, font, 82, 6), (241, 226, 197)),
    ]
    width = sum(mask.width for mask, _ in runs) + 2 * GAP
    gap = GAP
    if width > MAX_WIDTH:
        scale = MAX_WIDTH / width
        gap = round(GAP * scale)
        runs = [
            (mask.resize((max(1, round(mask.width * scale)), max(1, round(mask.height * scale))),
                         Image.Resampling.LANCZOS), color)
            for mask, color in runs
        ]
        width = sum(mask.width for mask, _ in runs) + 2 * gap

    shadow = Image.new("L", FRAME)
    ink = Image.new("RGBA", FRAME)
    left = (FRAME[0] - width) / 2
    for mask, color in runs:
        x, y = round(left), round(SECOND_LINE_Y - mask.height / 2)
        shadow.paste(mask, (x, y + 3))
        glyphs = Image.new("RGBA", mask.size, (*color, 255))
        glyphs.putalpha(mask)
        ink.alpha_composite(glyphs, (x, y))
        left += mask.width + gap
    underlay = Image.new("RGBA", FRAME, (13, 13, 10))
    underlay.putalpha(shadow.filter(ImageFilter.GaussianBlur(4)).point(lambda a: round(a * .63)))
    return Image.alpha_composite(underlay, ink)


def render(text, output, font):
    master = ASSETS / "gold-ring-master.mp4"
    if output.suffix.lower() != ".mp4" or output.resolve() == master.resolve():
        raise ValueError("请指定独立的 MP4 输出文件。")
    overlay = second_line(text, font)
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        tmp = Path(tmp)
        episode = tmp / "episode.png"
        overlay.save(episode)
        graph = (
            "[1:v]format=rgba,fade=t=in:st=5.04:d=0.375:alpha=1[t];"
            "[2:v]format=rgba,fade=t=in:st=5.25:d=0.375:alpha=1[e];"
            "[0:v][t]overlay=shortest=1:format=yuv420[m];"
            "[m][e]overlay=shortest=1:format=yuv420,setsar=1[out]"
        )
        encoded = tmp / "intro.mp4"
        subprocess.run([
            "ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(master),
            "-loop", "1", "-framerate", "24", "-i", str(ASSETS / "series-daoliti.png"),
            "-loop", "1", "-framerate", "24", "-i", str(episode),
            "-filter_complex", graph, "-map", "[out]", "-map", "0:a:0", "-map_metadata", "0",
            "-metadata", f"title=文明的故事 · {text} · 片头",
            "-c:v", "libx264", "-preset", "fast", "-crf", "15", "-pix_fmt", "yuv420p",
            "-color_primaries", "bt709", "-color_trc", "iec61966-2-1", "-colorspace", "bt709",
            "-color_range", "tv", "-c:a", "copy", "-video_track_timescale", "90000",
            "-movflags", "+faststart+use_metadata_tags", str(encoded),
        ], check=True)
        encoded.replace(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("second_line", help="第几集 · 当集标题")
    parser.add_argument("output", type=Path)
    parser.add_argument("--wenkai-font", default=os.getenv("LXWK_FONT", "LXGWWenKai-Regular.ttf"),
                        help="霞鹜文楷 Regular 的 TTF 路径，也可设置 LXWK_FONT")
    args = parser.parse_args()
    try:
        render(args.second_line, args.output, args.wenkai_font)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"{error}\n")
