"""Make the light and dark images for modules that do not have one yet.

From the folder that holds full.py:

    python workbench/make_images.py                  make images for modules that have none
    python workbench/make_images.py failure ages     make images for named modules
    python workbench/make_images.py --force          remake every module's images

You need numpy and Pillow (PIL). Each module gets <module>.png and <module>-dark.png in
workbench/static/module_images/, 360 by 360 pixels, 48 colours, seeded from the module's key so
editing its text does not change its image.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import worker  # noqa: E402
from imprint.config import RunConfig  # noqa: E402
from imprint.text import run_pipeline_from_text  # noqa: E402

SIZE = 360
COLOURS = 48


def stem_of(key: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", key.lower()).strip("_")


def save_indexed(rgb, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    im = Image.fromarray(rgb, mode="RGB").quantize(
        colors=COLOURS, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE
    )
    im.save(path, format="PNG", optimize=True)


def make_pair(key: str, out_dir: Path, seed: int = 0) -> tuple[Path, Path, float]:
    stem = stem_of(key)
    light_path = out_dir / f"{stem}.png"
    dark_path = out_dir / f"{stem}-dark.png"
    hue = 0.0
    for ground, path in (("light", light_path), ("dark", dark_path)):
        cfg = RunConfig(
            seed=seed,
            aspect="1:1",
            size=SIZE,
            treatment="duotone",
            ground=ground,
            final_blur_frac=0.002,
        )
        res = run_pipeline_from_text(key, stem, cfg)
        hue = float(res.palette.accents[0][2])
        save_indexed(res.rgb, path)
    return light_path, dark_path, hue


def all_keys() -> list[str]:
    cat = worker.catalogue()
    seen: list[str] = []
    for item in cat.get("core", []) + cat.get("optional", []):
        k = item.get("key") or item.get("name")
        if k and k not in seen:
            seen.append(k)
    return seen


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Make light and dark module images for the workbench.")
    p.add_argument("modules", nargs="*", help="short module names from registry.py (default: all missing)")
    p.add_argument("--force", action="store_true", help="overwrite existing image files")
    p.add_argument("--seed", type=int, default=0, help="generator seed (default: 0)")
    p.add_argument("--out-dir", default=str(worker.IMAGES), help="output directory")
    args = p.parse_args(argv)

    out_dir = Path(args.out_dir)
    known = all_keys()
    if args.modules:
        unknown = [m for m in args.modules if m not in known]
        if unknown:
            print(f"No module is called {', '.join(unknown)}. Check registry.py.", file=sys.stderr)
            return 1
        targets = args.modules
    else:
        targets = known

    made = 0
    for key in targets:
        stem = stem_of(key)
        light_path = out_dir / f"{stem}.png"
        dark_path = out_dir / f"{stem}-dark.png"
        if light_path.is_file() and dark_path.is_file() and not args.force and not args.modules:
            continue
        if light_path.is_file() and dark_path.is_file() and not args.force and args.modules:
            print(f"skip {key} (already exists; pass --force to overwrite)")
            continue
        lp, dp, hue = make_pair(key, out_dir, seed=args.seed)
        made += 1
        print(f"{key:<24} {hue:5.0f} deg  -> {lp.name}, {dp.name}")

    if made == 0 and not args.modules:
        print("Every module already has both images. Pass --force or name modules to remake them.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
