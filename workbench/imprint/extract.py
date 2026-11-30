"""Stage 1 — Extract. Every image, whatever its type, reduced to a normalised
edge field. The one primitive a screenshot, a logo, a photo and a block of text
all share. Each image's contribution is equalised so the busiest input can't
bury the rest.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

try:
    import cv2
except ImportError:
    cv2 = None

from .canvas import place_on_canvas
from .config import RunConfig
from .io_utils import Source


@dataclass
class ExtractInfo:
    name: str
    is_photo: bool
    colourfulness: float
    edge_density: float
    weight: float


def _odd(x: float) -> int:
    n = int(round(x))
    n = max(1, n)
    return n if n % 2 == 1 else n + 1


def _colourfulness(bgr: np.ndarray) -> float:
    """Hasler-Susstrunk metric — high for photos, low for flat UI."""
    arr = bgr.astype(np.float32)
    b, g, r = arr[..., 0], arr[..., 1], arr[..., 2]
    rg = r - g
    yb = 0.5 * (r + g) - b
    std = np.hypot(rg.std(), yb.std())
    mean = np.hypot(rg.mean(), yb.mean())
    return float(std + 0.3 * mean)


def _auto_canny(gray_u8: np.ndarray, sigma: float) -> np.ndarray:
    v = float(np.median(gray_u8))
    lo = int(max(0, (1.0 - sigma) * v))
    hi = int(min(255, (1.0 + sigma) * v))
    return cv2.Canny(gray_u8, lo, hi)


def _classify(bgr: np.ndarray, gram) -> tuple[bool, float, float]:
    small = cv2.resize(bgr, (256, 256), interpolation=cv2.INTER_AREA)
    gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
    density = float((_auto_canny(gray, gram.canny_sigma) > 0).mean())
    cf = _colourfulness(small)
    is_photo = cf > gram.photo_colourfulness and density < gram.photo_edge_density
    return is_photo, cf, density


def extract_one(src: Source, W: int, H: int, cfg: RunConfig) -> tuple[np.ndarray, ExtractInfo]:
    gram = cfg.grammar
    long_edge = max(W, H)
    is_photo, cf, density = _classify(src.bgr, gram)

    gray = cv2.cvtColor(src.bgr, cv2.COLOR_BGR2GRAY)
    pad = float(np.median(gray))  # blend the letterbox into the image's own tone
    canvas, mask = place_on_canvas(gray, W, H, pad)
    canvas_u8 = np.clip(canvas, 0, 255).astype(np.uint8)

    if is_photo:
        # Tame continuous tone so it yields dominant contours, not thousands of
        # weak texture edges.
        pre = cv2.bilateralFilter(
            canvas_u8, gram.photo_bilateral_d, gram.photo_bilateral_sigma, gram.photo_bilateral_sigma
        )
    else:
        # Collapse glyphs/dense UI into bars and blocks before edge detection —
        # text becomes mass, not transcription.
        k = _odd(gram.graphic_close_frac * long_edge)
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
        closed = cv2.morphologyEx(canvas_u8, cv2.MORPH_CLOSE, kernel)
        # Heavy pre-blur smears text-scale detail away (regardless of light-on-dark
        # or dark-on-light) so Canny finds only large structure, never letterforms.
        bsig = gram.graphic_blur_frac * long_edge
        pre = cv2.GaussianBlur(closed, (0, 0), sigmaX=bsig, sigmaY=bsig)

    edges = (_auto_canny(pre, gram.canny_sigma) > 0).astype(np.float32)

    # Mask out the letterbox seam so it never registers as a fake rectangle.
    er = _odd(max(3.0, 0.004 * long_edge))
    valid = cv2.erode(mask, cv2.getStructuringElement(cv2.MORPH_RECT, (er, er)))
    edges *= valid

    # Coarsen: collapse fine structure (text glyphs, thin wireframe strokes) into
    # a smooth LOCAL-DENSITY field by averaging down to long_edge/coarse_div then
    # smoothly back up. Individual lines and words dissolve; only dense regions
    # survive, as soft mass. You should not be able to read a word or trace a
    # single wireframe stroke in the result. This is the main abstraction lever.
    small = max(8, int(round(long_edge / gram.coarse_div)))
    fx = small / float(max(W, H))
    density = cv2.resize(edges, (0, 0), fx=fx, fy=fx, interpolation=cv2.INTER_AREA)
    density = cv2.resize(density, (W, H), interpolation=cv2.INTER_CUBIC)
    density = np.clip(density, 0.0, None)

    # Ink-budget normalisation — the key fairness step.
    m = float(density.mean())
    weight = 0.0 if m <= 1e-6 else min(gram.ink_budget / m, gram.ink_weight_clip)
    contribution = density * weight

    info = ExtractInfo(src.path.name, is_photo, cf, density, weight)
    return contribution.astype(np.float32), info
