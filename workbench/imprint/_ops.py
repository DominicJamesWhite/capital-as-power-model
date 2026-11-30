"""Low-level image operations with pure NumPy + Pillow fallbacks when OpenCV is absent."""

from __future__ import annotations

import numpy as np
from PIL import Image

try:
    import cv2 as _cv2
except ImportError:
    _cv2 = None


def resize_cubic(grid: np.ndarray, size: tuple[int, int]) -> np.ndarray:
    """Resize 2D float32 array to (w, h) with bicubic interpolation."""
    w, h = size
    if _cv2 is not None:
        return _cv2.resize(grid, (w, h), interpolation=_cv2.INTER_CUBIC)
    im = Image.fromarray(grid.astype(np.float32), mode="F")
    return np.asarray(im.resize((w, h), Image.Resampling.BICUBIC), dtype=np.float32)


def gaussian_blur(arr: np.ndarray, sigma: float) -> np.ndarray:
    """2D Gaussian blur matching OpenCV's default reflect-101 border handling."""
    if sigma <= 0.0:
        return arr.astype(np.float32, copy=True)
    if _cv2 is not None:
        return _cv2.GaussianBlur(arr, (0, 0), sigmaX=sigma, sigmaY=sigma)
    radius = max(1, int(round(3.5 * sigma)))
    x = np.arange(-radius, radius + 1, dtype=np.float32)
    k = np.exp(-0.5 * (x / sigma) ** 2)
    k /= k.sum()
    pad_y = min(radius, max(0, arr.shape[0] - 1))
    pad_x = min(radius, max(0, arr.shape[1] - 1))
    tmp = np.pad(arr.astype(np.float32), ((0, 0), (pad_x, pad_x)), mode="reflect")
    if pad_x < radius:
        tmp = np.pad(tmp, ((0, 0), (radius - pad_x, radius - pad_x)), mode="edge")
    out = np.apply_along_axis(lambda m: np.convolve(m, k, mode="valid"), 1, tmp)
    tmp = np.pad(out, ((pad_y, pad_y), (0, 0)), mode="reflect")
    if pad_y < radius:
        tmp = np.pad(tmp, ((radius - pad_y, radius - pad_y), (0, 0)), mode="edge")
    out = np.apply_along_axis(lambda m: np.convolve(m, k, mode="valid"), 0, tmp)
    return out.astype(np.float32)


def _reflect_coord(c: np.ndarray, n: int) -> np.ndarray:
    """Match cv2.BORDER_REFLECT (fedcba|abcdefgh|hgfedcb)."""
    if n <= 1:
        return np.zeros_like(c)
    period = 2.0 * n
    m = np.mod(c + 0.5, period)
    m = np.where(m >= n, period - m, m) - 0.5
    return np.clip(m, 0.0, n - 1.0)


def remap_linear_reflect(img: np.ndarray, map_x: np.ndarray, map_y: np.ndarray) -> np.ndarray:
    """Bilinear remap with reflect borders, matching cv2.remap(..., INTER_LINEAR, BORDER_REFLECT)."""
    if _cv2 is not None:
        return _cv2.remap(
            img, map_x, map_y, interpolation=_cv2.INTER_LINEAR, borderMode=_cv2.BORDER_REFLECT
        )
    h, w = img.shape
    x = _reflect_coord(map_x, w)
    y = _reflect_coord(map_y, h)
    x0 = np.floor(x).astype(np.int32)
    y0 = np.floor(y).astype(np.int32)
    x1 = np.minimum(x0 + 1, w - 1)
    y1 = np.minimum(y0 + 1, h - 1)
    wx = (x - x0).astype(np.float32)
    wy = (y - y0).astype(np.float32)
    v00 = img[y0, x0]
    v01 = img[y0, x1]
    v10 = img[y1, x0]
    v11 = img[y1, x1]
    top = v00 * (1.0 - wx) + v01 * wx
    bot = v10 * (1.0 - wx) + v11 * wx
    return (top * (1.0 - wy) + bot * wy).astype(np.float32)
