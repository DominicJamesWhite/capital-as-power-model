"""Discovery, deterministic ordering, content-hash dedupe, and PNG IO."""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from PIL import Image

try:
    import cv2
except ImportError:
    cv2 = None

_EXTS = {".png", ".jpg", ".jpeg", ".webp"}
_JPEG_EXTS = {".jpg", ".jpeg"}


@dataclass
class Source:
    path: Path
    is_jpeg: bool
    bgr: np.ndarray  # HxWx3 uint8, alpha already flattened onto white


def _natural_key(p: Path) -> list:
    # cover.png sorts first; then img-0, img-1, ... img-10 in numeric order.
    rank = 0 if p.stem == "cover" else 1
    parts = [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", p.name)]
    return [rank, *parts]


def load_image(path: Path) -> np.ndarray:
    """Load as BGR uint8, compositing any alpha over white (so wordmarks with a
    transparent ground don't collapse to black)."""
    raw = cv2.imread(str(path), cv2.IMREAD_UNCHANGED)
    if raw is None:
        raise OSError(f"could not read image: {path}")
    if raw.ndim == 2:
        return cv2.cvtColor(raw, cv2.COLOR_GRAY2BGR)
    if raw.shape[2] == 4:
        bgr = raw[:, :, :3].astype(np.float32)
        alpha = (raw[:, :, 3:4].astype(np.float32)) / 255.0
        white = np.full_like(bgr, 255.0)
        out = bgr * alpha + white * (1.0 - alpha)
        return np.clip(out, 0, 255).astype(np.uint8)
    return raw[:, :, :3]


def content_hash(bgr: np.ndarray) -> str:
    """Hash of a 32x32 grayscale thumbnail — robust to re-encoding, catches the
    common case where cover.png is just a copy of images/img-0.png."""
    thumb = cv2.resize(cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY), (32, 32), interpolation=cv2.INTER_AREA)
    return hashlib.blake2b(thumb.tobytes(), digest_size=16).hexdigest()


def discover_project_images(project_dir: Path) -> list[Source]:
    """All images for a project (cover + images/*), naturally ordered and
    de-duplicated by content so nothing double-weights the accumulation."""
    project_dir = Path(project_dir)
    candidates: list[Path] = []
    cover = project_dir / "cover.png"
    if cover.exists():
        candidates.append(cover)
    images_dir = project_dir / "images"
    if images_dir.is_dir():
        candidates += [p for p in images_dir.iterdir() if p.suffix.lower() in _EXTS]
    candidates.sort(key=_natural_key)

    seen: set[str] = set()
    sources: list[Source] = []
    for p in candidates:
        bgr = load_image(p)
        h = content_hash(bgr)
        if h in seen:
            continue
        seen.add(h)
        sources.append(Source(path=p, is_jpeg=p.suffix.lower() in _JPEG_EXTS, bgr=bgr))
    return sources


def save_png(rgb_uint8: np.ndarray, path: Path) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(rgb_uint8, mode="RGB").save(path, format="PNG", optimize=True)
