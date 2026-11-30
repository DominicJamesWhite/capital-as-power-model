"""Tie the five locked stages together. ``run_pipeline`` is a pure function of
(images, config): same inputs + same seed => byte-identical output.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from pathlib import Path

import numpy as np

from .accumulate import accumulate
from .canvas import resolve_canvas
from .colour import Palette, build_palette
from .compose import compose
from .config import RunConfig
from .degrade import degrade
from .determinism import make_rng
from .extract import ExtractInfo, extract_one
from .io_utils import discover_project_images
from .warp import warp


@dataclass
class Result:
    slug: str
    rgb: np.ndarray            # HxWx3 uint8 — the final imprint
    palette: Palette
    infos: list[ExtractInfo]
    width: int
    height: int
    n_sources: int
    detail: np.ndarray         # stage-2 field (preview/debug)
    mass: np.ndarray           # stage-3 mass field (preview/debug)
    intensity: np.ndarray      # stage-3 composed field (preview/debug)


def run_pipeline(project_dir: str | Path, cfg: RunConfig) -> Result:
    project_dir = Path(project_dir)
    slug = project_dir.name

    # Fold the grain dial + any explicit CLI overrides into the grammar every stage
    # reads through. Single chokepoint, so warp/colour/degrade all see the overrides.
    cfg = replace(cfg, grammar=cfg.effective_grammar())

    sources = discover_project_images(project_dir)
    if not sources:
        raise ValueError(f"no images found in {project_dir}")

    shapes = [s.bgr.shape[:2] for s in sources]
    W, H = resolve_canvas(cfg, shapes)

    contributions: list[np.ndarray] = []
    infos: list[ExtractInfo] = []
    for s in sources:
        contribution, info = extract_one(s, W, H, cfg)
        contributions.append(contribution)
        infos.append(info)

    detail = accumulate(contributions, cfg)
    intensity, mass = compose(detail, cfg)
    intensity = warp(intensity, cfg, make_rng(cfg.seed, f"{slug}-warp"))
    palette = build_palette(sources, cfg, slug)

    rng = make_rng(cfg.seed, slug)
    rgb = degrade(intensity, palette, cfg, rng)

    return Result(
        slug=slug,
        rgb=rgb,
        palette=palette,
        infos=infos,
        width=W,
        height=H,
        n_sources=len(sources),
        detail=detail,
        mass=mass,
        intensity=intensity,
    )
