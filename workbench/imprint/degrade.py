"""Stage 5 — Degrade. The texture/grain pass, applied last. Dithering *to* the
limited palette (ordered or blue-noise) reinforces the few-colours identity, and
a touch of seeded luminance grain gives the hand-of-process quality. Ordered
dither is RNG-free; grain is seeded, so the whole stage is deterministic.
"""

from __future__ import annotations

import numpy as np

from ._ops import gaussian_blur
from .colour import Palette
from .config import RunConfig
from .determinism import make_rng

# Classic 8x8 Bayer matrix (recursive ordered dither), values 0..63.
_BAYER8 = np.array(
    [
        [0, 32, 8, 40, 2, 34, 10, 42],
        [48, 16, 56, 24, 50, 18, 58, 26],
        [12, 44, 4, 36, 14, 46, 6, 38],
        [60, 28, 52, 20, 62, 30, 54, 22],
        [3, 35, 11, 43, 1, 33, 9, 41],
        [51, 19, 59, 27, 49, 17, 57, 25],
        [15, 47, 7, 39, 13, 45, 5, 37],
        [63, 31, 55, 23, 61, 29, 53, 21],
    ],
    dtype=np.float32,
)


def _bayer_threshold(shape: tuple[int, int]) -> np.ndarray:
    base = (_BAYER8 + 0.5) / 64.0 - 0.5  # centred in [-0.5, 0.5)
    ty = (shape[0] + 7) // 8
    tx = (shape[1] + 7) // 8
    return np.tile(base, (ty, tx))[: shape[0], : shape[1]]


def _bluenoise_threshold(shape: tuple[int, int], cfg: RunConfig) -> np.ndarray:
    # Seeded white noise, high-passed to approximate blue noise. Derived from its
    # own stream so the grain pattern is unaffected by the dither choice.
    r = make_rng(cfg.seed, f"bluenoise-{shape[0]}x{shape[1]}")
    n = r.random(shape).astype(np.float32)
    hp = n - gaussian_blur(n, 2.0)
    hp -= hp.min()
    return hp / (float(hp.max()) or 1.0) - 0.5


def degrade(intensity: np.ndarray, palette: Palette, cfg: RunConfig, rng: np.random.Generator) -> np.ndarray:
    levels = cfg.treatment_spec["levels"]
    q = np.clip(intensity, 0.0, 1.0) * (levels - 1)

    if cfg.dither == "bayer8":
        thr = _bayer_threshold(intensity.shape)
    elif cfg.dither == "bluenoise":
        thr = _bluenoise_threshold(intensity.shape, cfg)
    elif cfg.dither == "none":
        thr = 0.0
    else:
        raise ValueError(f"unknown dither {cfg.dither!r}")

    lvl = np.clip(np.round(q + thr), 0, levels - 1).astype(np.int32)
    pos = lvl.astype(np.float32) / (levels - 1) if levels > 1 else np.zeros_like(lvl, dtype=np.float32)
    idx = np.clip(np.round(pos * 255.0), 0, 255).astype(np.int32)
    rgb = palette.lut[idx]  # HxWx3 in [0,1]

    if cfg.grain > 0:
        grain = rng.normal(0.0, cfg.grain, size=intensity.shape).astype(np.float32)[..., None]
        rgb = np.clip(rgb + grain, 0.0, 1.0)

    return (rgb * 255.0 + 0.5).astype(np.uint8)
