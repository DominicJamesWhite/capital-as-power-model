"""Stage 3.5 — Warp. Organic, seeded displacement of the composed field so that
straight screenshot geometry stops reading as literal lines and rectangles. A
deterministic fractal value-noise field drives a per-pixel remap — the same
"hand-of-process" fluidity as the Emptyset/Welham reference. Seeded, so stable.
"""

from __future__ import annotations

import numpy as np

from ._ops import remap_linear_reflect
from .config import RunConfig
from .noise import value_noise


def warp(intensity: np.ndarray, cfg: RunConfig, rng: np.random.Generator) -> np.ndarray:
    gram = cfg.grammar
    if gram.warp_amp <= 0:
        return intensity
    h, w = intensity.shape
    long_edge = max(h, w)
    scale_px = gram.warp_scale * long_edge

    dx = value_noise(intensity.shape, scale_px, gram.warp_octaves, rng)
    dy = value_noise(intensity.shape, scale_px, gram.warp_octaves, rng)
    amp = gram.warp_amp * long_edge

    xs = np.arange(w, dtype=np.float32)[None, :]
    ys = np.arange(h, dtype=np.float32)[:, None]
    map_x = (xs + dx * amp).astype(np.float32)
    map_y = (ys + dy * amp).astype(np.float32)

    warped = remap_linear_reflect(intensity, map_x, map_y)
    return warped.astype(np.float32)
