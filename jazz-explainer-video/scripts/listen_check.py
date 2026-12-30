#!/usr/bin/env python3
"""Check repeated listening passages, intentional silence and edit boundaries offline."""
import argparse
import array
import math
from pathlib import Path
import statistics
import subprocess
import sys
import wave

RATE = 48000
SECOND = 2 * RATE  # interleaved signed 16-bit samples


def decode(movie, start, length):
    """Use the first audio stream. No time shifting or gain matching."""
    if start < 0 or length < 2 / RATE or not math.isfinite(start + length):
        raise ValueError("need a nonnegative start and at least two audio frames")
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-protocol_whitelist", "file",
           "-ss", f"{start:.9f}", "-i", str(movie), "-map", "0:a:0", "-t", f"{length:.9f}",
           "-ac", "2", "-ar", str(RATE), "-f", "s16le", "pipe:1"]
    result = subprocess.run(cmd, capture_output=True)
    if result.returncode:
        raise ValueError(result.stderr.decode(errors="replace").strip() or "ffmpeg failed")
    samples = array.array("h", result.stdout)
    if sys.byteorder != "little":
        samples.byteswap()
    frames = len(samples) // 2
    if frames < 2 or frames < round(length * RATE) - 1:
        raise ValueError(f"short or empty audio at {start:g}s: got {frames / RATE:.6f}s, need {length:g}s")
    return samples


def db(value):
    return 20 * math.log10(value / 32768) if value else -math.inf


def rms(samples):
    return db(math.sqrt(sum(x * x for x in samples) / len(samples)))


def pair(movie, a, b, duration):
    if a == b:
        raise ValueError("pair start times must differ")
    first, second = decode(movie, a, duration), decode(movie, b, duration)
    ok = True
    for ch, name in enumerate("LR"):
        n = min(len(first), len(second))
        x, y = first[ch:n:2], second[ch:n:2]
        l1, l2 = rms(x), rms(y)
        if min(l1, l2) < -60 or min(x) == max(x) or min(y) == max(y):
            print(f"  {name}: too quiet or constant to compare")
            ok = False
            continue
        corr = statistics.correlation(x, y)
        gain = l2 - l1
        print(f"  {name}: zero-lag correlation {corr:.7f}, second minus first {gain:+.4f} dB")
        ok &= corr >= .995 and abs(gain) <= .5
    return ok


def silence(movie, start, duration):
    sound = decode(movie, start, duration)
    ok = True
    for ch, name in enumerate("LR"):
        samples = sound[ch::2]
        level, peak = rms(samples), db(max(map(abs, samples)))
        print(f"  {name}: RMS {level:.1f}, peak {peak:.1f} dBFS")
        ok &= level <= -60 and peak <= -45
    return ok


def join(movie, time, folder):
    sound = decode(movie, time - 2, 4)
    mid, span, step = SECOND * 2, SECOND // 4, SECOND // 50
    left, right = rms(sound[mid-span:mid]), rms(sound[mid:mid+span])
    longest = run = 0
    for pos in range(mid - step * 5, mid + step * 5, step):
        run = run + 20 if rms(sound[pos:pos+step]) <= -60 else 0
        longest = max(run, longest)
    jump = db(max(abs(sound[mid+i] - sound[mid+i-2]) for i in (0, 1)))
    risk = longest >= 80 or abs(right - left) > 12 or jump > -6
    print(f"  RMS before/after (250 ms): {left:.1f} / {right:.1f} dBFS, "
          f"quiet run near cut: {longest} ms, sample jump: {jump:.1f} dBFS")
    print("  Possible gap or abrupt change." if risk else "  No obvious level discontinuity.")
    if folder:
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / f"join-{time}.wav"
        with path.open("xb") as out, wave.open(out, "wb") as wav:
            wav.setparams((2, 2, RATE, 0, "NONE", "not compressed"))
            if sys.byteorder != "little":
                sound.byteswap()
            wav.writeframes(sound.tobytes())
        print(f"  Ear check: {path} (cut at 2 s)")
    return not risk


def seconds(value):
    x = float(value)
    if not math.isfinite(x) or x < 0:
        raise argparse.ArgumentTypeError("expected finite, nonnegative seconds")
    return x


def main():
    ap = argparse.ArgumentParser(description=__doc__, epilog="Times in seconds. Repeat any check.")
    ap.add_argument("movie", type=Path)
    ap.add_argument("--pair", type=seconds, nargs=3, action="append", default=[],
                    metavar=("FIRST", "SECOND", "DURATION"), help="L/R correlation >= .995, gain within 0.5 dB")
    ap.add_argument("--silence", type=seconds, nargs=2, action="append", default=[],
                    metavar=("START", "DURATION"), help="per channel RMS <= -60 and peak <= -45 dBFS")
    ap.add_argument("--join", type=seconds, action="append", default=[], metavar="CUT",
                    help="check for >=80 ms gap, >12 dB step or sample jump above -6 dBFS")
    ap.add_argument("--extract", type=Path, help="save 4 s WAVs centred on joins, never overwrite")
    args = ap.parse_args()
    if not args.movie.is_file() or not args.movie.stat().st_size:
        ap.error("MOVIE must be a nonempty local file")
    if not (args.pair or args.silence or args.join):
        ap.error("specify --pair, --silence or --join")
    if args.extract and not args.join:
        ap.error("--extract requires --join")
    failed = False
    for check, rows in ((pair, args.pair), (silence, args.silence), (join, [(t,) for t in args.join])):
        for row in rows:
            print(check.__name__, *row)
            try:
                options = {"folder": args.extract} if check is join else {}
                ok = check(args.movie.resolve(), *row, **options)
            except (OSError, ValueError, wave.Error) as exc:
                print(f"  {exc}", file=sys.stderr)
                ok = False
            print("  PASS" if ok else "  CHECK")
            failed |= not ok
    if args.join:
        print("Listen across each cut. Levels alone cannot identify a track change.")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
