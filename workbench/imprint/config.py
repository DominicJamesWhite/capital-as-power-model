"""Configuration: the locked grammar vs. the few tunable dials.

``Grammar`` holds the parameters that are IDENTICAL for every project — this is
what makes the imprints a family. ``RunConfig`` holds the handful of globally
tunable dials plus the treatment/aspect choices we explore. Nothing here is ever
derived from a single project: per-project difference comes only from the images.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace

# --- Treatments (stage 4/5 looks we explore, then lock one) -----------------
# stops      : how many accent hues (besides ink) the ramp uses
# levels     : tonal levels after dithering (few + flat = posterised)
# smooth     : interpolate within bands (False = hard flat poster bands)
TREATMENTS: dict[str, dict] = {
    "duotone": {"accents": 1, "levels": 6, "smooth": True},
    "gradient": {"accents": 2, "levels": 32, "smooth": True},
    "posterise": {"accents": 3, "levels": 4, "smooth": False},
}

ASPECTS: dict[str, tuple[int, int]] = {
    "16:10": (16, 10),
    "3:2": (3, 2),
    "4:3": (4, 3),
    "1:1": (1, 1),
    # Tall portraits for full-page-height backdrops (canvas.py handles ar < 1).
    "2:3": (2, 3),
    "9:21": (9, 21),
}

# Per-project FORMAT overrides (not aesthetic grammar — the look stays shared).
# onhand's native cover is a 2.4:1 banner dominated by its wordmark; a square
# canvas letterboxes the wordmark to a thin strip and lets the app screenshots'
# structure come through.
PROJECT_OVERRIDES: dict[str, dict] = {
    "onhand": {"aspect": "1:1"},
}


@dataclass(frozen=True)
class Grammar:
    """Locked across all projects. Tuned once against real output, then frozen."""

    # -- Extract -------------------------------------------------------------
    canny_sigma: float = 0.33          # auto-Canny band around per-image median
    photo_bilateral_d: int = 9
    photo_bilateral_sigma: float = 75.0
    graphic_close_frac: float = 0.016  # morph-close kernel, fraction of long edge
                                       # (merges text into blocks, not letterforms)
    graphic_blur_frac: float = 0.0015  # pre-edge blur (sigma frac of long edge);
                                       # minimal — coarsen+warp do the abstracting so
                                       # this must not erase sparse line art (onhand)
    coarse_div: float = 6.5            # collapse edges into a local-DENSITY field
                                       # at long_edge/coarse_div: individual lines
                                       # and words dissolve, dense regions survive
                                       # as mass. The main abstraction lever.
    ink_budget: float = 0.05           # target mean ink each image contributes
    ink_weight_clip: float = 6.0       # cap amplification of near-empty images
    photo_colourfulness: float = 14.0  # Hasler-Susstrunk threshold for "photo"
    photo_edge_density: float = 0.07   # below this (and colourful) => photo

    # -- Accumulate / compose ------------------------------------------------
    accum_clip_pct: float = 99.0       # normalise accumulator by this percentile
    mass_weight: float = 0.56          # large-scale tonal mass (carries the colour)
    line_weight: float = 0.70          # mid-scale density detail — enough that the
                                       # project's real structure reads as a trace
    mass_threshold_pct: float = 36.0   # mass percentile below which tone is carved
    mass_threshold_width: float = 0.16 # soft-knee half-width (in mass units)
    compose_floor: float = 0.07        # residual kept below the mass threshold
    final_blur_frac: float = 0.004     # soften the composed field — no razor edges

    # -- Warp (organic displacement; abstracts literal screenshot geometry) ---
    warp_amp: float = 0.040            # max displacement, fraction of long edge
                                       # (enough to scramble onhand's wordmark)
    warp_scale: float = 0.16           # noise feature size, fraction of long edge
    warp_octaves: int = 3              # fractal detail in the displacement field

    # -- Colour (OKLCh band; hue passes through as the project signature) -----
    ink_L: float = 0.14                # shared near-black ink lightness (OKLab L)
    ink_C: float = 0.014               # ink chroma (near-neutral, constant)
    ink_H: float = 255.0               # faint cool cast, constant for all projects
    accent_L_low: float = 0.50
    accent_L_high: float = 0.72
    accent_C_low: float = 0.065        # clamp chroma into a restrained but VISIBLE...
    accent_C_high: float = 0.185       # ...band, so hue reads without going neon
    accent_hue_min_sep: float = 35.0   # min hue separation between multiple accents

    # Light-ground variant — dark marks on the site's paper instead of light
    # marks on ink. Paper matches --paper-50 (#faf9f6) so a tile's negative
    # space reads as the page itself; only the marks show.
    paper_L: float = 0.982
    paper_C: float = 0.004
    paper_H: float = 91.0
    mark_L_low: float = 0.28            # dark-accent lightness band for marks on...
    mark_L_high: float = 0.46          # ...the light/paper ground (darker = more
                                       # contrast / density against the paper)

    # -- Degrade -------------------------------------------------------------
    grain_amp: float = 0.04            # luminance grain amplitude (RunConfig dial)


@dataclass
class RunConfig:
    """Tunable dials + the treatment/aspect we are exploring."""

    seed: int = 0
    palette: int = 5            # k for k-means colour clustering
    aspect: str = "native"      # key in ASPECTS, or "native" (chosen look)
    size: int = 1600            # long-edge px of the output canvas
    gamma: float = 0.50         # accumulation curve (stage 2 dial; lower = denser)
    mass_blur: float = 0.06     # mass-pass blur as fraction of long edge (stage 3)
    dither: str = "bayer8"      # bayer8 | bluenoise | none
    grain: float = 0.04         # luminance grain amplitude (stage 5)
    treatment: str = "duotone"  # key in TREATMENTS
    ground: str = "light"       # "light" (dark marks on paper) | "dark" (on ink)
    # Optional overrides for normally-locked Grammar dials. Default None = keep the
    # frozen grammar value; set (e.g. for the taller, louder "backdrop" preset) to
    # push warp/colour/fill without unfreezing the shared family.
    warp_amp: float | None = None
    warp_octaves: int | None = None
    accent_c_high: float | None = None
    mass_threshold_pct: float | None = None  # lower => less carved negative space
    compose_floor: float | None = None       # higher => tone fills the "empty" areas
    final_blur_frac: float | None = None      # lower => crisper marks (less softening)
    grammar: Grammar = field(default_factory=Grammar)

    def effective_grammar(self) -> "Grammar":
        """Grammar with the CLI grain dial and any explicit overrides folded in.

        Every pipeline stage reads ``cfg.grammar``; run_pipeline swaps the frozen
        grammar for this one so a handful of normally-locked dials can be pushed
        from the CLI (used by the backdrop preset) while staying off the per-tile
        grammar by default.
        """
        overrides: dict = {"grain_amp": self.grain}
        if self.warp_amp is not None:
            overrides["warp_amp"] = self.warp_amp
        if self.warp_octaves is not None:
            overrides["warp_octaves"] = self.warp_octaves
        if self.accent_c_high is not None:
            overrides["accent_C_high"] = self.accent_c_high
        if self.mass_threshold_pct is not None:
            overrides["mass_threshold_pct"] = self.mass_threshold_pct
        if self.compose_floor is not None:
            overrides["compose_floor"] = self.compose_floor
        if self.final_blur_frac is not None:
            overrides["final_blur_frac"] = self.final_blur_frac
        return replace(self.grammar, **overrides)

    @property
    def treatment_spec(self) -> dict:
        return TREATMENTS[self.treatment]
