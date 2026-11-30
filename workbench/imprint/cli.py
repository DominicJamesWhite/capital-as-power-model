"""Command-line entry point.

  imprint <project_dir>      # one project
  imprint --all             # batch over src/content/work/*/

Flags expose only the globally tunable dials (seed, palette, aspect, size, gamma,
mass-blur, dither, grain, treatment). Per-project look is NEVER a flag — it is
derived from that project's own images.
"""

from __future__ import annotations

import argparse
from dataclasses import replace
from pathlib import Path

from .config import ASPECTS, PROJECT_OVERRIDES, TREATMENTS, RunConfig
from .io_utils import save_png
from .pipeline import run_pipeline
from .text import run_pipeline_from_text
from .viz import preview_sheet


def repo_root() -> Path:
    # tools/imprint/imprint/cli.py -> parents[3] == repo root
    return Path(__file__).resolve().parents[3]


def default_work_root() -> Path:
    return repo_root() / "src" / "content" / "work"


def default_writing_root() -> Path:
    return repo_root() / "src" / "content" / "writing"


def _read_frontmatter(path: Path) -> dict[str, str]:
    """Minimal YAML-frontmatter scanner — enough to pull scalar `title:` /
    `externalUrl:` from a writing entry without a YAML dependency."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    out: dict[str, str] = {}
    for line in text[3:end].splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, _, val = line.partition(":")
        out[key.strip()] = val.strip().strip('"').strip("'")
    return out


def _iter_writing(writing_root: Path) -> list[tuple[str, str, str]]:
    """(slug, title, externalUrl) for every writing entry, naturally ordered."""
    entries: list[tuple[str, str, str]] = []
    for p in sorted(writing_root.glob("*.md")):
        fm = _read_frontmatter(p)
        entries.append((p.stem, fm.get("title", p.stem), fm.get("externalUrl", "")))
    return entries


def _is_project(p: Path) -> bool:
    return p.is_dir() and (
        (p / "index.md").exists() or (p / "index.mdx").exists() or (p / "cover.png").exists()
    )


def _iter_projects(work_root: Path) -> list[Path]:
    return sorted((p for p in work_root.iterdir() if _is_project(p)), key=lambda p: p.name)


def _apply_overrides(cfg: RunConfig, slug: str) -> RunConfig:
    """Apply any per-project FORMAT override (e.g. onhand -> square)."""
    ov = PROJECT_OVERRIDES.get(slug)
    return replace(cfg, **ov) if ov else cfg


def _cfg_from_args(a: argparse.Namespace) -> RunConfig:
    return RunConfig(
        seed=a.seed,
        palette=a.palette,
        aspect=a.aspect,
        size=a.size,
        gamma=a.gamma,
        mass_blur=a.mass_blur,
        dither=a.dither,
        grain=a.grain,
        treatment=a.treatment,
        ground=a.ground,
        warp_amp=a.warp_amp,
        warp_octaves=a.warp_octaves,
        accent_c_high=a.accent_c_high,
        mass_threshold_pct=a.mass_threshold_pct,
        compose_floor=a.compose_floor,
        final_blur_frac=a.final_blur_frac,
    )


def _outputs(project: Path, a: argparse.Namespace) -> tuple[Path, Path]:
    """Return (image_path, preview_path)."""
    if a.out_dir:
        out_dir = Path(a.out_dir)
        tag = a.tag or a.treatment
        stem = f"{project.name}-{tag}" if tag else project.name
        return out_dir / f"{stem}.png", out_dir / f"{stem}_preview.png"
    img = project / a.out_name
    return img, img.with_name(f"{img.stem}_preview.png")


def _hues(result) -> str:
    return ", ".join(f"{a[2]:.0f}°" for a in result.palette.accents)


def parse_args(argv=None) -> argparse.Namespace:
    p = argparse.ArgumentParser(prog="imprint", description="Distil a project's images into one abstract tile.")
    p.add_argument("project", nargs="?", help="a single src/content/work/<slug>/ directory")
    p.add_argument("--all", action="store_true", help="batch over every project under --work-root")
    p.add_argument("--work-root", default=str(default_work_root()))
    p.add_argument("--writing", action="store_true",
                   help="text-seeded mode: distil each writing entry's title+link into a tile")
    p.add_argument("--writing-root", default=str(default_writing_root()), dest="writing_root")
    p.add_argument("--out-name", default="imprint.png", help="filename written into each project dir")
    p.add_argument("--out-dir", default=None, help="write to this dir as <slug>[-<tag>].png instead")
    p.add_argument("--tag", default=None, help="suffix for --out-dir filenames (defaults to treatment)")
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--palette", type=int, default=5)
    p.add_argument("--aspect", default="native", choices=[*ASPECTS, "native"])
    p.add_argument("--size", type=int, default=1600)
    p.add_argument("--gamma", type=float, default=0.50)
    p.add_argument("--mass-blur", type=float, default=0.06, dest="mass_blur")
    p.add_argument("--dither", default="bayer8", choices=["bayer8", "bluenoise", "none"])
    p.add_argument("--grain", type=float, default=0.04)
    # Normally-locked grammar dials, exposed so the taller/louder backdrop preset can
    # push warp + colour. Default None = keep the frozen grammar value.
    p.add_argument("--warp-amp", type=float, default=None, dest="warp_amp",
                   help="override grammar warp displacement (fraction of long edge)")
    p.add_argument("--warp-octaves", type=int, default=None, dest="warp_octaves",
                   help="override grammar warp fractal octaves")
    p.add_argument("--accent-c-high", type=float, default=None, dest="accent_c_high",
                   help="override grammar accent chroma ceiling (more colour)")
    p.add_argument("--mass-threshold-pct", type=float, default=None, dest="mass_threshold_pct",
                   help="override mass percentile carved to negative space (lower = fuller fill)")
    p.add_argument("--compose-floor", type=float, default=None, dest="compose_floor",
                   help="override residual tone kept in 'empty' areas (higher = fuller fill)")
    p.add_argument("--final-blur", type=float, default=None, dest="final_blur_frac",
                   help="override final softening of the composed field (lower = crisper marks)")
    p.add_argument("--treatment", default="duotone", choices=list(TREATMENTS))
    p.add_argument("--ground", default="light", choices=["light", "dark"],
                   help="light = dark marks on paper; dark = light marks on ink")
    p.add_argument("--no-overrides", action="store_true", dest="no_overrides",
                   help="ignore PROJECT_OVERRIDES (e.g. onhand->1:1); the explicit "
                        "--aspect wins. Used by the tall backdrop preset.")
    p.add_argument("--preview", action="store_true", help="also write a stage contact sheet")
    p.add_argument("--dry-run", action="store_true", dest="dry_run", help="compute + report; write nothing")
    p.add_argument("--force", action="store_true", help="overwrite an existing imprint")
    p.add_argument("--quiet", action="store_true")
    return p.parse_args(argv)


def _run_writing(a: argparse.Namespace, cfg: RunConfig) -> int:
    writing_root = Path(a.writing_root)
    entries = _iter_writing(writing_root)
    if not entries:
        print(f"error: no writing entries found under {writing_root}", flush=True)
        return 1
    out_dir = Path(a.out_dir) if a.out_dir else writing_root / "imprints"

    for slug, title, url in entries:
        img_path = out_dir / f"{slug}.png"
        if img_path.exists() and not a.force and not a.dry_run:
            if not a.quiet:
                print(f"skip {slug} (exists; --force to overwrite)")
            continue

        seed_text = f"{title}\n{url}" if url else title
        result = run_pipeline_from_text(seed_text, slug, cfg)

        if not a.quiet:
            print(
                f"{slug:<24} {result.width}x{result.height}  "
                f"{a.treatment:<9} hues[{_hues(result)}]"
            )
        if a.dry_run:
            continue
        save_png(result.rgb, img_path)
        if not a.quiet:
            print(f"  -> {img_path}")
    return 0


def main(argv=None) -> int:
    a = parse_args(argv)
    cfg = _cfg_from_args(a)

    if a.writing:
        return _run_writing(a, cfg)

    if a.all:
        projects = _iter_projects(Path(a.work_root))
    elif a.project:
        projects = [Path(a.project)]
    else:
        print("error: pass a project directory or --all", flush=True)
        return 2
    if not projects:
        print(f"error: no projects found under {a.work_root}", flush=True)
        return 1

    for project in projects:
        img_path, preview_path = _outputs(project, a)
        if img_path.exists() and not a.force and not a.dry_run:
            if not a.quiet:
                print(f"skip {project.name} (exists; --force to overwrite)")
            continue

        run_cfg = cfg if a.no_overrides else _apply_overrides(cfg, project.name)
        result = run_pipeline(project, run_cfg)

        if not a.quiet:
            print(
                f"{result.slug:<16} {result.width}x{result.height}  "
                f"{result.n_sources:>2} imgs  {a.treatment:<9} hues[{_hues(result)}]"
            )

        if a.dry_run:
            continue

        save_png(result.rgb, img_path)
        if not a.quiet:
            print(f"  -> {img_path}")
        if a.preview:
            save_png(preview_sheet(result, cfg), preview_path)
            if not a.quiet:
                print(f"  -> {preview_path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
