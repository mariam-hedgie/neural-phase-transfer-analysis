"""
synthetic_demo.py

A small, self-contained illustration of the general idea behind a
histogram-overlap similarity metric: generate a couple of example
signals, extract phase, and see how similar their distributions are.

This uses made-up example values for illustration only — it is not tied
to any particular study, dataset, or frequency band, and is not a
reproduction of any production pipeline.

Dependencies: numpy, scipy
    pip install numpy scipy
"""

import numpy as np
from scipy.signal import hilbert, butter, filtfilt

FS = 500  # Hz, arbitrary example sample rate
DURATION_S = 50


def generate_example_signal(freq, amplitude=1.0, phase=0.0,
                             fs=FS, duration_s=DURATION_S):
    """A single sine-wave example signal."""
    t = np.arange(0, duration_s, 1 / fs)
    return amplitude * np.sin(2 * np.pi * freq * t + phase)


def generate_example_mixture(freqs, amplitudes, phases,
                              fs=FS, duration_s=DURATION_S):
    """An example signal built from a mixture of sinusoids."""
    t = np.arange(0, duration_s, 1 / fs)
    signal = np.zeros_like(t)
    for f, a, p in zip(freqs, amplitudes, phases):
        signal += a * np.sin(2 * np.pi * f * t + p)
    return signal


def bandpass_filter(signal, low, high, fs=FS, order=4):
    nyq = fs / 2
    b, a = butter(order, [low / nyq, high / nyq], btype="band")
    return filtfilt(b, a, signal)


def instantaneous_phase(signal):
    return np.angle(hilbert(signal))


def simulate_events(phase, target_phase=0.0, jitter_std=0.15, rng=None):
    """Toy example: indices where phase crosses target_phase, with jitter."""
    rng = rng or np.random.default_rng()
    crossings = np.where(np.diff(np.sign(phase - target_phase)) > 0)[0]
    jitter = rng.normal(0, jitter_std, size=crossings.shape)
    jittered = np.clip(crossings + (jitter * FS).astype(int), 0, len(phase) - 1)
    return jittered


def histogram_overlap(values_a, values_b, n_bins=20, value_range=None):
    """
    Generic histogram intersection between two distributions.
    Returns a percentage: 100% = identical distributions.
    """
    if value_range is None:
        lo = min(values_a.min(), values_b.min())
        hi = max(values_a.max(), values_b.max())
    else:
        lo, hi = value_range

    edges = np.linspace(lo, hi, n_bins + 1)
    hist_a, _ = np.histogram(values_a, bins=edges)
    hist_b, _ = np.histogram(values_b, bins=edges)

    prob_a = hist_a / hist_a.sum()
    prob_b = hist_b / hist_b.sum()

    return float(np.sum(np.minimum(prob_a, prob_b)) * 100)


if __name__ == "__main__":
    rng = np.random.default_rng(seed=0)

    # Two arbitrary example signals -- not tied to any real study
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

    phase_overlap = histogram_overlap(
        phase_a[events_a], phase_b[events_b],
        n_bins=20, value_range=(-np.pi, np.pi),
    )

    isi_a_ms = np.diff(events_a) / FS * 1000
    isi_b_ms = np.diff(events_b) / FS * 1000
    isi_overlap = histogram_overlap(isi_a_ms, isi_b_ms, n_bins=20)

    print(f"Example phase distribution overlap: {phase_overlap:.1f}%")
    print(f"Example interval distribution overlap: {isi_overlap:.1f}%")
