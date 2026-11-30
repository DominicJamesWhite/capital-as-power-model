"""Bring heterogeneous sources onto one common canvas — fit/letterbox, never
stretch. The letterbox seam is masked out so it never registers as a fake edge.
"""

from __future__ import annotations

import numpy as np

try:
    import cv2
except ImportError:
    cv2 = None

from .config import ASPECTS, RunConfig


def resolve_canvas(cfg: RunConfig, source_shapes: list[tuple[int, int]]) -> tuple[int, int]:
    """Return (W, H) in px. ``native`` uses the median source aspect ratio."""
    if cfg.aspect == "native":
        # Keep the project's CURRENT cover ratio — the cover sorts first in the
        # deduped source list, so it's source_shapes[0].
        if source_shapes:
            h0, w0 = source_shapes[0]
            ar = w0 / h0
        else:
            ar = 1.6
    else:
        if cfg.aspect not in ASPECTS:
            raise ValueError(f"unknown aspect {cfg.aspect!r}; choose {list(ASPECTS)} or 'native'")
        aw, ah = ASPECTS[cfg.aspect]
        ar = aw / ah
    if ar >= 1.0:
        W = cfg.size
        H = max(1, round(cfg.size / ar))
    else:
        H = cfg.size
        W = max(1, round(cfg.size * ar))
    return int(W), int(H)


def place_on_canvas(
    img: np.ndarray, W: int, H: int, pad_value: float
) -> tuple[np.ndarray, np.ndarray]:
    """Fit ``img`` inside WxH preserving aspect; pad with ``pad_value``.

    Returns (canvas, valid_mask) as float32. ``valid_mask`` is 1 where real
    pixels landed, 0 on the letterbox padding.
    """
    h, w = img.shape[:2]
    scale = min(W / w, H / h)
    new_w = max(1, round(w * scale))
    new_h = max(1, round(h * scale))
    interp = cv2.INTER_AREA if scale < 1.0 else cv2.INTER_CUBIC
    resized = cv2.resize(img, (new_w, new_h), interpolation=interp)

    canvas = np.full((H, W), float(pad_value), dtype=np.float32)
    mask = np.zeros((H, W), dtype=np.float32)
    y0 = (H - new_h) // 2
    x0 = (W - new_w) // 2
    canvas[y0 : y0 + new_h, x0 : x0 + new_w] = resized.astype(np.float32)
    mask[y0 : y0 + new_h, x0 : x0 + new_w] = 1.0
    return canvas, mask
