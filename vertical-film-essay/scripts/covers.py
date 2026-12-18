"""Render two film-essay covers from clean stills; never overwrite an existing cover."""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps


def crop(image, width, height, focus, anchor):
    scale = max(width / image.width, height / image.height)
    w, h = round(width / scale), round(height / scale)
    x = max(0, min(image.width - w, round(image.width * focus - w * anchor)))
    y = (image.height - h) // 2
    return image.crop((x, y, x + w, y + h)).resize((width, height), Image.Resampling.LANCZOS)


def label(canvas, lines, path, size, limit, top, left):
    draw = ImageDraw.Draw(canvas)
    for n in range(size, 39, -2):
        font = ImageFont.truetype(str(path), n)
        if max(draw.textlength(line, font) for line in lines) <= limit:
            break
    else:
        raise ValueError("标题过长，请精简或手工排版")
    for line in lines:
        draw.text((left, top), line, font=font, anchor="lt", fill="#fff4dc",
                  stroke_width=1, stroke_fill="#272624")
        top += round(n * 1.08)


def render(args, face, scene, wide):
    w, h = (1920, 1440) if wide else (1440, 1920)
    fx, sx = args.landscape_focus if wide else args.portrait_focus
    split = int(h * (0.54 if wide else 0.60))
    overlap = 130
    out = Image.new("RGB", (w, h))
    out.paste(crop(face, w, split + overlap, fx, 0.75), (0, 0))
    shade = Image.new("L", (w, 1))
    shade.putdata([round(179 * max(0, 1 - x / (w * 0.72))) for x in range(w)])
    out.paste("#07151c", (0, 0, w, split + overlap), shade.resize((w, split + overlap)))
    mask = Image.new("L", (1, h - split))
    mask.putdata([min(255, round(255 * y / overlap)) for y in range(h - split)])
    out.paste(crop(scene, w, h - split, sx, 0.55), (0, split), mask.resize((w, h - split)))
    lines = [args.title]
    if not wide and len(args.title) >= 4:
        cut = (len(args.title) + 1) // 2
        lines = [args.title[:cut], args.title[cut:]]
    left = round(w * 0.055)
    label(out, lines, args.title_font, 232, w * (0.49 if wide else 0.40),
          195 if wide else 240, left)
    label(out, [args.subtitle], args.subtitle_font, 100, w * 0.52,
          510 if wide else 825, left)
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("face", type=Path)
    p.add_argument("scene", type=Path)
    for flag in ("title", "subtitle"):
        p.add_argument("--" + flag, required=True)
        p.add_argument("--" + flag + "-font", type=Path, required=True)
    for layout in ("portrait", "landscape"):
        p.add_argument("--" + layout + "-focus", type=float, nargs=2,
                       default=(0.5, 0.5), metavar=("FACE_X", "SCENE_X"))
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    if any(not 0 <= x <= 1 for x in (*args.portrait_focus, *args.landscape_focus)):
        p.error("焦点坐标必须在 0 到 1 之间")
    if any(not t.strip() or len(t.splitlines()) != 1 for t in (args.title, args.subtitle)):
        p.error("请分别提供单行片名和副题")
    targets = [args.out / name for name in ("cover-3x4.jpg", "cover-4x3.jpg")]
    if any(path.exists() for path in targets):
        p.error("输出文件已存在，请换一个目录")
    with Image.open(args.face) as a, Image.open(args.scene) as b:
        images = [ImageOps.exif_transpose(i).convert("RGB") for i in (a, b)]
    covers = [render(args, *images, wide) for wide in (False, True)]
    args.out.mkdir(parents=True, exist_ok=True)
    for cover, path in zip(covers, targets):
        with path.open("xb") as stream:
            cover.save(stream, format="JPEG", quality=96, subsampling=0)
        print(path, cover.size)


if __name__ == "__main__":
    main()
