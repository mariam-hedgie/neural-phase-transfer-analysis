"""
generate_figure.py

Regenerates figures/example_output.png from the generic synthetic
signals in synthetic_demo.py — a polar phase-distribution plot and an
interval-distribution plot, in the same general style as the real
pipeline's output plots, but built entirely from made-up example values
(not real study data or parameters).

Run from the examples/ directory:
    python3 generate_figure.py

Dependencies: numpy, scipy, matplotlib
    pip install numpy scipy matplotlib
"""

import os
import numpy as np
import matplotlib.pyplot as plt

from examples.synthetic_demo import (
    FS, generate_example_signal, generate_example_mixture,
    bandpass_filter, instantaneous_phase, simulate_events,
)


def make_figure(save_path):
    rng = np.random.default_rng(seed=0)

    signal_a = generate_example_signal(freq=10.0, phase=0.0)
    signal_b = generate_example_mixture(
        freqs=[9, 11, 13], amplitudes=[1.0, 0.8, 0.6],
        phases=[0, np.pi / 5, np.pi / 3],
    )

    filt_a = bandpass_filter(signal_a, 8, 15)
    filt_b = bandpass_filter(signal_b, 8, 15)

    phase_a = instantaneous_phase(filt_a)
    phase_b = instantaneous_phase(filt_b)

    events_a = simulate_events(phase_a, rng=rng)
    events_b = simulate_events(phase_b, rng=rng)

    event_phase_a = phase_a[events_a]
    event_phase_b = phase_b[events_b]

    isi_a_ms = np.diff(events_a) / FS * 1000
    isi_b_ms = np.diff(events_b) / FS * 1000

    fig = plt.figure(figsize=(10, 4.5))

    # Panel 1: polar phase distribution, reference vs. example-alt signal
    ax1 = fig.add_subplot(1, 2, 1, projection="polar")
    for phases, label, color in [
        (event_phase_a, "Reference (example)", "tab:blue"),
        (event_phase_b, "Alt. source (example)", "tab:orange"),
    ]:
        bin_edges = np.linspace(-np.pi, np.pi, 21)
        counts, _ = np.histogram(phases, bins=bin_edges)
        probs = counts / counts.sum()
        centers = (bin_edges[:-1] + bin_edges[1:]) / 2
        ax1.plot(centers, probs, color=color, label=label)
        ax1.fill(centers, probs, color=color, alpha=0.25)
    ax1.set_title("Example event phase distribution", pad=20)
    ax1.legend(loc="upper right", bbox_to_anchor=(1.35, 1.1), fontsize=8)

    # Panel 2: interval distribution comparison
    ax2 = fig.add_subplot(1, 2, 2)
    bins = np.linspace(0, max(isi_a_ms.max(), isi_b_ms.max()), 25)
    ax2.hist(isi_a_ms, bins=bins, alpha=0.5, label="Reference (example)",
             color="tab:blue", density=True)
    ax2.hist(isi_b_ms, bins=bins, alpha=0.5, label="Alt. source (example)",
             color="tab:orange", density=True)
    ax2.set_xlabel("Inter-event interval (ms)")
    ax2.set_ylabel("Probability density")
    ax2.set_title("Example interval distribution")
    ax2.legend(fontsize=8)

    fig.suptitle(
        "Illustrative output on synthetic example data (not real study data)",
        fontsize=10,
    )
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    fig.savefig(save_path, dpi=150)
    print(f"Saved figure to {save_path}")


if __name__ == "__main__":
    out_dir = os.path.join(os.path.dirname(__file__), "..", "figures")
    os.makedirs(out_dir, exist_ok=True)
    make_figure(os.path.join(out_dir, "example_output.png"))
