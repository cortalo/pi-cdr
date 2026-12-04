"""Incoming data, in the phase domain.

All phases are in UI. phi_d[k] is where the k-th data edge (between bit k-1
and bit k) actually is, relative to the ideal grid k * UI: 0 is on time,
+0.1 is 0.1 UI late.
"""

import numpy as np


def random_bits(n: int, rng: np.random.Generator) -> np.ndarray:
    return rng.integers(0, 2, n)


def data_edge_phase(
    n: int,
    ppm: float = 0.0,
    sj_amp: float = 0.0,
    sj_freq: float = 0.0,
    rj_rms: float = 0.0,
    rng: np.random.Generator | None = None,
) -> np.ndarray:
    """phi_d[k] for k = 0..n-1, in UI.

    ppm:     TX slower than RX by ppm; each edge lands ppm*1e-6 UI later than the last
    sj_amp:  sinusoidal jitter amplitude (UI, peak)
    sj_freq: SJ frequency / baud rate (cycles per UI)
    rj_rms:  random jitter, Gaussian, independent per edge (UI rms)
    """
    k = np.arange(n)
    phi = ppm * 1e-6 * k + sj_amp * np.sin(2 * np.pi * sj_freq * k)
    if rj_rms > 0:
        assert rng is not None
        phi = phi + rj_rms * rng.standard_normal(n)
    return phi
