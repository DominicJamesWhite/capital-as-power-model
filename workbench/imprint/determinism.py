"""Seeded, cross-platform-stable randomness.

Python's builtin hash() is salted per-process, so it can never be used for
anything that must reproduce. Everything here derives from blake2b instead, so
the same (seed, slug) yields the same stream on any machine, any run.
"""

from __future__ import annotations

import hashlib

import numpy as np

_MASK64 = (1 << 64) - 1


def _digest_int(salt: str, nbytes: int) -> int:
    h = hashlib.blake2b(salt.encode("utf-8"), digest_size=nbytes).digest()
    return int.from_bytes(h, "big")


def make_rng(seed: int, salt: str = "") -> np.random.Generator:
    """A PCG64 generator keyed by (seed, salt). Stable across platforms."""
    combined = (int(seed) ^ _digest_int(salt, 8)) & _MASK64
    return np.random.Generator(np.random.PCG64(combined))


def seed_for(seed: int, salt: str = "") -> int:
    """A 31-bit int suitable for sklearn's ``random_state`` (needs < 2**32)."""
    return (int(seed) ^ _digest_int(salt, 4)) & 0x7FFFFFFF


def fallback_hue(salt: str) -> float:
    """A deterministic hue in [0, 360) for achromatic projects with no real hue.

    Keeps even a monochrome corpus distinguishable from its neighbours.
    """
    return float(_digest_int(salt, 4) % 360)
