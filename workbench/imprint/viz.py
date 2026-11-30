"""Preview contact sheet — stages side by side for visual tuning (not shipped)."""

from __future__ import annotations

import numpy as np

from .colour import colourize
from .config import RunConfig
from .pipeline import Result

_BG = 245


def _g2rgb(g: np.ndarray) -> np.ndarray:
    u = (np.clip(g, 0.0, 1.0) * 255.0 + 0.5).astype(np.uint8)
    return np.repeat(u[..., None], 3, axis=2)


def preview_sheet(result: Result, cfg: RunConfig, pad: int = 14) -> np.ndarray:
    """detail | intensity | continuous colour | final, with a palette ramp bar."""
    panels = [
        _g2rgb(result.detail),
        _g2rgb(result.intensity),
        (colourize(result.intensity, result.palette.lut) * 255.0 + 0.5).astype(np.uint8),
        result.rgb,
    ]
    h = panels[0].shape[0]
    sep = np.full((h, pad, 3), _BG, np.uint8)
    row = panels[0]
    for p in panels[1:]:
        row = np.concatenate([row, sep, p], axis=1)

    w = row.shape[1]
    ramp_idx = np.clip((np.linspace(0, 1, w) * 255).astype(int), 0, 255)
    ramp = (result.palette.lut[ramp_idx] * 255.0 + 0.5).astype(np.uint8)
    bar = np.repeat(ramp[None, :, :], 44, axis=0)
    gap = np.full((pad, w, 3), _BG, np.uint8)
    return np.concatenate([row, gap, bar], axis=0)
