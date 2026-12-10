"""Print the local path to Alimama DaoLiTi for the title renderer."""
import argparse
import hashlib
import os
import shutil
import tempfile
from pathlib import Path
from urllib.request import Request, urlopen

FONT = "AlimamaDaoLiTi-Regular.ttf"
OFFICIAL = f"https://fonts.alibabadesign.com/AlimamaDaoLiTi/AlimamaDaoLiTi-Regular/{FONT}"
RELEASE_SHA256 = "b90e683b090bc114b7fd21ac8f04265410f435885ca4b0e188f9fbd29403708c"
PLATFORM = "https://www.alibabafonts.com/"

def resolve(local, cache):
    for path in (local, Path(__file__).resolve().parents[1] / "assets" / "fonts" / FONT):
        if path is None:
            continue
        if path.is_file():
            with path.open("rb") as f:
                if f.read(4) != b"\x00\x01\x00\x00":
                    raise ValueError(f"无法读取 TrueType 字体：{path}")
            return path.resolve()
        if path == local:
            raise FileNotFoundError(path)
    path = cache / FONT
    if path.is_file():
        if hashlib.sha256(path.read_bytes()).hexdigest() == RELEASE_SHA256:
            return path.resolve()
        raise ValueError(f"缓存中已有另一版字体。使用 --local 明确选用它，或指定其他缓存目录：{path}")
    cache.mkdir(parents=True, exist_ok=True)
    req = Request(OFFICIAL, headers={"Referer": PLATFORM, "User-Agent": "CivilizationVideo/1.0"})
    with tempfile.NamedTemporaryFile(dir=cache, delete=False) as tmp:
        pending = Path(tmp.name)
    try:
        with urlopen(req, timeout=60) as response, pending.open("wb") as f:
            shutil.copyfileobj(response, f)
        if hashlib.sha256(pending.read_bytes()).hexdigest() != RELEASE_SHA256:
            raise ValueError(f"官方下载与已核验版本不同。请通过 {PLATFORM} 核对后以 --local 选用。")
        os.replace(pending, path)
    finally:
        pending.unlink(missing_ok=True)
    return path.resolve()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local", type=Path, help="使用指定的原版 TTF")
    parser.add_argument("--cache-dir", type=Path, default=Path("work/fonts"), help="当前制作工程的字体缓存")
    args = parser.parse_args()
    try:
        print(resolve(args.local, args.cache_dir))
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
