"""Stage 2 — Accumulate. Sum the normalised edge fields into one buffer; a gamma
curve is the single dial for how hard shared structure reinforces vs. how much
stays ghostly. Summation is order-independent, so the result is deterministic.
"""

from __future__ import annotations

import numpy as np

from .config import RunConfig


def accumulate(contributions: list[np.ndarray], cfg: RunConfig) -> np.ndarray:
    if not contributions:
        raise ValueError("nothing to accumulate")
    acc = np.zeros_like(contributions[0], dtype=np.float32)
    for c in contributions:
        acc += c

    clip = float(np.percentile(acc, cfg.grammar.accum_clip_pct))
    if clip <= 1e-9:
        clip = float(acc.max()) or 1.0
    detail = np.clip(acc / clip, 0.0, 1.0) ** cfg.gamma
    return detail.astype(np.float32)
