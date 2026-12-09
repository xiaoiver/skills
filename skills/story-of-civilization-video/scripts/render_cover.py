"""将片名与系列行排进已构图的无字底图，输出带署名的 sRGB JPEG。"""
import argparse
import io
import json
import os
import tempfile
from dataclasses import dataclass, replace
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

from PIL import Image, ImageCms, ImageDraw, ImageFont, ImageOps

from resolve_daoliti import resolve


@dataclass(frozen=True)
class Layout:
    x: int
    y: int  # 片名可见字形左上角的纵坐标
    title_px: int
    title_tracking: float
    series_px: int
    series_tracking: float
    gap: int


PRESETS = {
    "4:3": ((2048, 1536), Layout(125, 1140, 273, 8, 64, 1.7, 52)),
    "3:4": ((1536, 2048), Layout(99, 1676, 313, 9, 65, 2, 35)),
}


def lettering(text, font_path, size, tracking):
    if not text.strip() or size <= 0:
        raise ValueError("请填写文字，并指定正数的字号")
    font = ImageFont.truetype(str(font_path), size * 2)
    width = sum(font.getlength(char) for char in text) + (len(text) - 1) * tracking * 2
    mask = Image.new("L", (int(width + size * 4), size * 4))
    draw = ImageDraw.Draw(mask)
    x = size
    for char in text:
        draw.text((x, size * 2.62), char, font=font, fill=255, anchor="ls")
        x += font.getlength(char) + tracking * 2
    mask = mask.crop(mask.getbbox())
    return mask.resize((round(mask.width / 2), round(mask.height / 2)), Image.Resampling.LANCZOS)


def metadata(config):
    fields = []
    for key, tag in (("title", "title"), ("description", "description"), ("rights", "rights")):
        if config.get(key):
            fields.append(f'<dc:{tag}><rdf:Alt><rdf:li xml:lang="x-default">'
                          f'{escape(config[key])}</rdf:li></rdf:Alt></dc:{tag}>')
    if config.get("credit"):
        fields.append(f"<photoshop:Credit>{escape(config['credit'])}</photoshop:Credit>")
    if config.get("sources"):
        items = "".join(f"<rdf:li>{escape(url)}</rdf:li>" for url in config["sources"])
        fields.append(f"<dc:source><rdf:Bag>{items}</rdf:Bag></dc:source>")
    if config.get("license_url"):
        fields.append(f"<cc:license rdf:resource={quoteattr(config['license_url'])}/>")
    return ('<x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF '
            'xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"><rdf:Description rdf:about="" '
            'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:cc="http://creativecommons.org/ns#" '
            'xmlns:photoshop="http://ns.adobe.com/photoshop/1.0/">' + "".join(fields) +
            '</rdf:Description></rdf:RDF></x:xmpmeta>').encode("utf-8")


def render(args):
    config = json.loads(args.config.read_text(encoding="utf-8"))
    size, preset = PRESETS[args.ratio]
    layout = replace(preset, **config.get("layout", {}).get(args.ratio, {}))
    profile = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB"))
    with Image.open(args.plate) as source:
        image = ImageOps.exif_transpose(source)
        if abs((image.width / image.height) / (size[0] / size[1]) - 1) > 0.03:
            raise ValueError(f"请为 {args.ratio} 提供该画幅的无字底图，当前为 {image.size}")
        if image.info.get("icc_profile"):
            embedded = ImageCms.ImageCmsProfile(io.BytesIO(image.info["icc_profile"]))
            image = ImageCms.profileToProfile(image, embedded, profile, outputMode="RGB")
        image = ImageOps.fit(image.convert("RGB"), size, Image.Resampling.LANCZOS)

    title_font = resolve(args.title_font, args.cache_dir)
    title = lettering(config["title"], title_font, layout.title_px, layout.title_tracking)
    series = lettering(config["series_line"], args.series_font, layout.series_px, layout.series_tracking)
    lines = [(title, (layout.x, layout.y), (250, 237, 211)),
             (series, (layout.x + 3, layout.y - series.height - layout.gap), (233, 211, 174))]
    for mask, (x, y), color in lines:
        if min(x, y) < 0 or x + mask.width > image.width or y + mask.height > image.height:
            raise ValueError("文字超出版面，请在 layout 中调整该画幅的字号或位置")
        image.paste(color, (x, y), mask)

    if args.output.resolve() == args.plate.resolve():
        raise ValueError("成图与无字底图需要使用不同的文件名")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=args.output.parent, delete=False) as temp:
        pending = Path(temp.name)
    try:
        image.save(pending, "JPEG", quality=96, subsampling=0, optimize=True, progressive=True,
                   icc_profile=profile.tobytes(), xmp=metadata(config))
        with Image.open(pending) as written:
            if written.info.get("xmp") != metadata(config):
                raise ValueError("此 Pillow 版本未保存 JPEG 的 XMP，请升级后重试")
        os.replace(pending, args.output)
    finally:
        pending.unlink(missing_ok=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plate", type=Path, help="当前画幅的无字底图")
    parser.add_argument("output", type=Path, help="成品 JPG 路径")
    parser.add_argument("--ratio", choices=PRESETS, required=True)
    parser.add_argument("--config", type=Path, required=True, help="本集文字、署名和可选版式 JSON")
    parser.add_argument("--series-font", type=Path, required=True, help="霞鹜文楷 Regular 字体路径")
    parser.add_argument("--title-font", type=Path, help="本集选定的阿里妈妈刀隶体 TTF 路径")
    parser.add_argument("--cache-dir", type=Path, default=Path("work/fonts"))
    try:
        render(parser.parse_args())
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"{error}\n")
