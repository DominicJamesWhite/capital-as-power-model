"""Stage 3 — Compose (the load-bearing stage). Pure accumulation trends toward a
uniform busy grey. Pair the fine detail field with a low-frequency "mass" pass
that locates where structure is densest, then carve tone and negative space back
in. This detail-plus-mass pairing is what separates an austere imprint from a
busy hash.
"""

from __future__ import annotations

import numpy as np

from ._ops import gaussian_blur
from .config import RunConfig


def _smoothstep(lo: float, hi: float, x: np.ndarray) -> np.ndarray:
    t = np.clip((x - lo) / max(hi - lo, 1e-6), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def compose(detail: np.ndarray, cfg: RunConfig) -> tuple[np.ndarray, np.ndarray]:
    """Return (intensity, mass) — mass returned for preview/debug only."""
    gram = cfg.grammar
    long_edge = max(detail.shape)

    sigma = max(1.0, cfg.mass_blur * long_edge)
    mass = gaussian_blur(detail, sigma)
    mass_n = mass / (float(mass.max()) or 1.0)

    # Filled mid-tone mass + crisp line detail on top. The mass term gives colour
    # an actual AREA to live in (so hue reads), while the detail term keeps the
    # structural line-work legible. Without the mass term the tile is just thin
    # bright lines that all land at the top of the ramp -> washed-out greyscale.
    field = np.clip(gram.mass_weight * mass_n + gram.line_weight * detail, 0.0, 1.0)

    # Threshold against the mass field: only high-overlap regions keep full
    # weight; everywhere else decays toward the floor (negative space).
    tau = float(np.percentile(mass_n, gram.mass_threshold_pct))
    knee = _smoothstep(tau - gram.mass_threshold_width, tau + gram.mass_threshold_width, mass_n)
    composed = field * (gram.compose_floor + (1.0 - gram.compose_floor) * knee)

    hi = float(np.percentile(composed, 99.5)) or float(composed.max()) or 1.0
    intensity = np.clip(composed / hi, 0.0, 1.0)

    # Final softening so nothing reads as a razor-sharp screenshot edge.
    fb = gram.final_blur_frac * long_edge
    if fb > 0.5:
        intensity = gaussian_blur(intensity, fb)
    return intensity.astype(np.float32), mass_n.astype(np.float32)
