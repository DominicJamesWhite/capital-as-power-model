"""Text-seeded imprints. Writing pieces have no source images, so the detail
field and palette are synthesised from a string (a piece's title + link) instead
of distilled from pixels. Everything downstream of the detail field — compose,
warp, the colour ramp, degrade — is the SAME machinery the image path uses, so a
text-seeded tile lands in the same visual family as the project imprints.
"""

from __future__ import annotations

from dataclasses import replace

import numpy as np

from .colour import _hue_dist, build_palette_from_accents
from .compose import compose
from .config import ASPECTS, RunConfig
from .degrade import degrade
from .determinism import fallback_hue, make_rng
from .noise import value_noise
from .pipeline import Result
from .warp import warp

# Title length drives the tile's proportion on a continuum — short titles read as
# tall portraits, long ones as wide landscapes — so the writing tiles vary in
# shape across the scatter instead of all sharing one ratio.
_LEN_LO, _LEN_HI = 14, 46
_AR_LO, _AR_HI = 0.72, 1.85  # ~18:25 portrait → ~16:8.6 landscape


def _resolve_text_canvas(text: str, cfg: RunConfig) -> tuple[int, int]:
    """Pick (W, H). With aspect 'native' (no image to measure) the ratio is
    derived from the title's length; otherwise honour the explicit aspect."""
    if cfg.aspect == "native":
        title = text.split("\n", 1)[0].strip()
        t = (len(title) - _LEN_LO) / (_LEN_HI - _LEN_LO)
        t = min(1.0, max(0.0, t))
        ar = _AR_LO + (_AR_HI - _AR_LO) * t
    else:
        aw, ah = ASPECTS[cfg.aspect]
        ar = aw / ah
    if ar >= 1.0:
        W, H = cfg.size, max(1, round(cfg.size / ar))
    else:
        H, W = cfg.size, max(1, round(cfg.size * ar))
    return int(W), int(H)


def text_accents(text: str, n: int, cfg: RunConfig) -> list[tuple[float, float]]:
    """n hue/chroma accents from the text hash. Chroma sits in the upper accent
    band so the hue reads as a filled mass (not a grey wash); hues are kept
    apart by the same min-separation the image path uses."""
    gram = cfg.grammar
    chroma = gram.accent_C_low + 0.75 * (gram.accent_C_high - gram.accent_C_low)
    picked: list[tuple[float, float]] = []
    i = 0
    while len(picked) < n and i < 64:
        hue = fallback_hue(text if i == 0 else f"{text}#{i}")
        i += 1
        if any(_hue_dist(hue, ph) < gram.accent_hue_min_sep for ph, _ in picked):
            continue
        picked.append((hue, chroma))
    return picked


def synth_detail(text: str, W: int, H: int, cfg: RunConfig) -> np.ndarray:
    """A [0,1] density field seeded from the text: a broad low-frequency mass
    (which carries the colour after compose's blur) modulated by finer ridge
    lines (the mid-scale 'trace'), then sparsified so compose can carve austere
    negative space rather than a uniform cloud."""
    shape = (H, W)
    long_edge = max(H, W)
    rng = make_rng(cfg.seed, f"text-detail::{text}")

    base = value_noise(shape, 0.30 * long_edge, 3, rng)
    # Bias the mass dark so it concentrates into ~a third of the frame and the
    # rest reads as ink ground — the austere fill of the project imprints.
    mass = np.clip(0.35 + base / 2.2, 0.0, 1.0)
    ridges = 1.0 - np.abs(value_noise(shape, 0.085 * long_edge, 4, rng))  # line-like

    d = mass * (0.7 + 0.3 * ridges)  # delicate trace only where there is mass
    d = np.clip(d, 0.0, 1.0)
    d = d / (float(d.max()) or 1.0)
    d = d ** 1.8  # push mid-low tone down, keep the dense ridges
    return d.astype(np.float32)


def run_pipeline_from_text(text: str, slug: str, cfg: RunConfig) -> Result:
    """Same shape as run_pipeline, but the structure + palette come from ``text``
    rather than from a project's images."""
    cfg = replace(cfg, grammar=cfg.effective_grammar())

    W, H = _resolve_text_canvas(text, cfg)
    detail = synth_detail(text, W, H, cfg)
    intensity, mass = compose(detail, cfg)
    intensity = warp(intensity, cfg, make_rng(cfg.seed, f"{text}-warp"))
    palette = build_palette_from_accents(
        text_accents(text, cfg.treatment_spec["accents"], cfg), cfg
    )
    rgb = degrade(intensity, palette, cfg, make_rng(cfg.seed, text))

    return Result(
        slug=slug,
        rgb=rgb,
        palette=palette,
        infos=[],
        width=W,
        height=H,
        n_sources=0,
        detail=detail,
        mass=mass,
        intensity=intensity,
    )
