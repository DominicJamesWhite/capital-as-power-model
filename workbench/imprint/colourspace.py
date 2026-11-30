"""Vectorised sRGB <-> OKLab <-> OKLCh (Bjorn Ottosson's transform).

Used for bulk pixel work (palette extraction) where calling a colour library
per pixel would be far too slow. All pure NumPy, so fully deterministic.
"""

from __future__ import annotations

import numpy as np

# linear sRGB -> LMS
_M1 = np.array(
    [
        [0.4122214708, 0.5363325363, 0.0514459929],
        [0.2119034982, 0.6806995451, 0.1073969566],
        [0.0883024619, 0.2817188376, 0.6299787005],
    ],
    dtype=np.float64,
)
# l'm's' -> OKLab
_M2 = np.array(
    [
        [0.2104542553, 0.7936177850, -0.0040720468],
        [1.9779984951, -2.4285922050, 0.4505937099],
        [0.0259040371, 0.7827717662, -0.8086757660],
    ],
    dtype=np.float64,
)
_M2_INV = np.linalg.inv(_M2)
_M1_INV = np.linalg.inv(_M1)


def _srgb_to_linear(c: np.ndarray) -> np.ndarray:
    c = np.clip(c, 0.0, 1.0)
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def _linear_to_srgb(c: np.ndarray) -> np.ndarray:
    c = np.clip(c, 0.0, 1.0)
    return np.where(c <= 0.0031308, c * 12.92, 1.055 * (c ** (1 / 2.4)) - 0.055)


def srgb_to_oklab(rgb: np.ndarray) -> np.ndarray:
    """rgb in [0,1], shape (..., 3) -> OKLab, same shape."""
    lin = _srgb_to_linear(rgb.astype(np.float64))
    lms = lin @ _M1.T
    lms_ = np.cbrt(lms)
    return lms_ @ _M2.T


def oklab_to_srgb(lab: np.ndarray) -> np.ndarray:
    """OKLab (..., 3) -> sRGB in [0,1] (gamut-clipped), same shape."""
    lms_ = lab @ _M2_INV.T
    lms = lms_ ** 3
    lin = lms @ _M1_INV.T
    return _linear_to_srgb(lin)


def oklab_to_oklch(lab: np.ndarray) -> np.ndarray:
    """OKLab -> (L, C, H[deg]) with hue in [0, 360)."""
    L = lab[..., 0]
    a = lab[..., 1]
    b = lab[..., 2]
    C = np.hypot(a, b)
    H = np.degrees(np.arctan2(b, a)) % 360.0
    return np.stack([L, C, H], axis=-1)


def oklch_to_oklab(lch: np.ndarray) -> np.ndarray:
    L = lch[..., 0]
    C = lch[..., 1]
    H = np.radians(lch[..., 2])
    return np.stack([L, C * np.cos(H), C * np.sin(H)], axis=-1)


def oklch_to_srgb(lch: np.ndarray) -> np.ndarray:
    return oklab_to_srgb(oklch_to_oklab(lch))
