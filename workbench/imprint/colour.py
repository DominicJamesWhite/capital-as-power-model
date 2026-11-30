"""Stage 4 — Colour. The structure is the constant; colour is the variable. The
palette is clustered from the project's OWN pixels (k-means in OKLab), then the
operation that maps the intensity field through that palette is identical for
every project. Chroma/lightness are clamped into a fixed band so HUE is the main
thing that differs between tiles, and the darkest slot is replaced by a shared
near-black ink so every imprint sits on the same ground.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .colourspace import oklab_to_oklch, oklch_to_srgb, srgb_to_oklab
from .config import RunConfig
from .determinism import fallback_hue, seed_for


@dataclass
class Palette:
    ink: np.ndarray          # OKLCh [L, C, H]
    accents: list            # list of OKLCh [L, C, H]
    lut: np.ndarray          # (256, 3) sRGB in [0,1]


def _hue_dist(a: float, b: float) -> float:
    d = abs((a - b) % 360.0)
    return min(d, 360.0 - d)


def _lerp_hue(h0: float, h1: float, t: float) -> float:
    d = ((h1 - h0 + 180.0) % 360.0) - 180.0
    return (h0 + d * t) % 360.0


def _sample_oklab(sources) -> np.ndarray:
    import cv2
    chunks = []
    for s in sources:
        small = cv2.resize(s.bgr, (64, 64), interpolation=cv2.INTER_AREA)
        rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0
        chunks.append(rgb.reshape(-1, 3))
    return srgb_to_oklab(np.concatenate(chunks, axis=0))


def _pick_accents(sources, cfg: RunConfig, slug: str) -> list[tuple[float, float]]:
    """Return up to n (hue, chroma) accents, vivid and hue-separated."""
    from sklearn.cluster import KMeans
    gram = cfg.grammar
    n = cfg.treatment_spec["accents"]
    lab = _sample_oklab(sources)
    km = KMeans(
        n_clusters=cfg.palette,
        n_init=10,
        algorithm="lloyd",
        random_state=seed_for(cfg.seed, slug),
    )
    labels = km.fit_predict(lab)
    counts = np.bincount(labels, minlength=cfg.palette).astype(np.float64)
    lch = oklab_to_oklch(km.cluster_centers_)
    L, C, H = lch[:, 0], lch[:, 1], lch[:, 2]

    # Favour chromatic, mid-lightness, well-populated clusters.
    midness = 1.0 - np.abs(L - 0.6) / 0.6
    score = C * (0.5 + 0.5 * np.clip(midness, 0, 1)) * np.log1p(counts)

    picked: list[tuple[float, float]] = []
    for idx in np.argsort(-score):
        hue = float(H[idx]) if C[idx] >= 0.01 else fallback_hue(f"{slug}-{len(picked)}")
        chroma = float(C[idx])
        if any(_hue_dist(hue, ph) < gram.accent_hue_min_sep for ph, _ in picked):
            continue
        picked.append((hue, chroma))
        if len(picked) >= n:
            break
    # Pad (e.g. a near-monochrome corpus) with deterministic fallback hues.
    i = 0
    while len(picked) < n:
        hue = fallback_hue(f"{slug}-pad-{i}")
        i += 1
        if any(_hue_dist(hue, ph) < gram.accent_hue_min_sep for ph, _ in picked):
            continue
        picked.append((hue, gram.accent_C_low))
    return picked


def _build_lut(stops: np.ndarray, n: int = 256) -> np.ndarray:
    pos = np.linspace(0.0, 1.0, len(stops))
    out = np.zeros((n, 3), dtype=np.float32)
    for i, x in enumerate(np.linspace(0.0, 1.0, n)):
        j = int(np.clip(np.searchsorted(pos, x, side="right") - 1, 0, len(stops) - 2))
        span = pos[j + 1] - pos[j]
        t = 0.0 if span <= 1e-9 else (x - pos[j]) / span
        L = stops[j, 0] + (stops[j + 1, 0] - stops[j, 0]) * t
        C = stops[j, 1] + (stops[j + 1, 1] - stops[j, 1]) * t
        Hh = _lerp_hue(stops[j, 2], stops[j + 1, 2], t)
        out[i] = oklch_to_srgb(np.array([L, C, Hh], dtype=np.float64))
    return np.clip(out, 0.0, 1.0)


def build_palette_from_accents(raw: list[tuple[float, float]], cfg: RunConfig) -> Palette:
    """Ground + lightness band + LUT — the part that is identical for every tile.
    ``raw`` is the list of (hue, chroma) accents, whether clustered from a
    project's pixels or derived from a text seed."""
    gram = cfg.grammar
    light = cfg.ground == "light"

    # Ground = the low-intensity (negative-space) end of the ramp. On a light
    # ground the marks are DARK accents on paper; on a dark ground they are LIGHT
    # accents on ink. The operation is otherwise identical across both/all tiles.
    if light:
        ground = np.array([gram.paper_L, gram.paper_C, gram.paper_H], dtype=np.float64)
        L_lo, L_hi = gram.mark_L_low, gram.mark_L_high
    else:
        ground = np.array([gram.ink_L, gram.ink_C, gram.ink_H], dtype=np.float64)
        L_lo, L_hi = gram.accent_L_low, gram.accent_L_high

    n = len(raw)
    marks = []
    for i, (hue, chroma) in enumerate(raw):
        # Spread marks across the lightness band; clamp chroma into the band.
        if n == 1:
            L = 0.5 * (L_lo + L_hi)
        else:
            L = L_lo + (L_hi - L_lo) * (i / (n - 1))
        C = float(np.clip(chroma if chroma > 1e-4 else gram.accent_C_low, gram.accent_C_low, gram.accent_C_high))
        marks.append(np.array([L, C, hue], dtype=np.float64))
    # Order so the ramp moves monotonically away from the ground: dark ground ->
    # ascending lightness (climb to light marks); light ground -> descending.
    marks.sort(key=lambda a: a[0], reverse=light)

    stops = np.vstack([ground, *marks])
    lut = _build_lut(stops)
    return Palette(ink=ground, accents=marks, lut=lut)


def build_palette(sources, cfg: RunConfig, slug: str) -> Palette:
    """Image path: cluster accents from the project's own pixels, then build the
    shared ramp."""
    return build_palette_from_accents(_pick_accents(sources, cfg, slug), cfg)


def colourize(intensity: np.ndarray, lut: np.ndarray) -> np.ndarray:
    """Map the intensity field through the palette LUT (continuous, pre-degrade)."""
    idx = np.clip(np.round(intensity * 255.0), 0, 255).astype(np.int32)
    return lut[idx]
