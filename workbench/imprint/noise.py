"""Deterministic fractal value-noise — a smooth field built by upsampling and
summing random grids at halving scales. Shared by the warp displacement (stage
3.5) and the text-seeded detail synthesis, so both draw from the same family of
organic, seeded structure.
"""

from __future__ import annotations

import numpy as np

from ._ops import resize_cubic


def value_noise(shape: tuple[int, int], scale_px: float, octaves: int, rng) -> np.ndarray:
    """Smooth fractal noise normalised to ~zero-mean, unit-std (roughly [-1, 1]):
    a sum of upsampled random grids at halving feature sizes."""
    h, w = shape
    field = np.zeros(shape, dtype=np.float32)
    amp, total = 1.0, 0.0
    for o in range(octaves):
        s = max(2.0, scale_px / (2**o))
        gh = max(2, int(round(h / s)))
        gw = max(2, int(round(w / s)))
        grid = rng.standard_normal((gh, gw)).astype(np.float32)
        field += amp * resize_cubic(grid, (w, h))
        total += amp
        amp *= 0.5
    field /= total
    return (field - field.mean()) / (field.std() + 1e-6)
