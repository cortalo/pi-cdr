"""Step 1: what the CDR has to follow."""

import matplotlib.pyplot as plt
import numpy as np

from data import data_edge_phase

n = 200_000  # UI; 64 us at 3.125 Gb/s
rng = np.random.default_rng(0)

cases = {
    "ppm = 100": data_edge_phase(n, ppm=100),
    "SJ 0.5 UI @ f_baud/20000": data_edge_phase(n, sj_amp=0.5, sj_freq=1 / 20000),
    "RJ 0.02 UI rms": data_edge_phase(n, rj_rms=0.02, rng=rng),
}

fig, axes = plt.subplots(3, 1, figsize=(8, 7), sharex=True)
for ax, (name, phi) in zip(axes, cases.items()):
    ax.plot(phi, lw=0.5)
    ax.set_ylabel("phi_d (UI)")
    ax.set_title(name)
axes[-1].set_xlabel("edge index k (UI)")
fig.tight_layout()
fig.savefig("out/step1_data.png", dpi=120)
