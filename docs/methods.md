# Methods

## Frequency bands and synthetic signal parameters

| Band | Single-freq sine | Multi-freq sine (Hz) | Amplitudes | Phases (rad) |
|---|---|---|---|---|
| Beta | 19 Hz | 18, 20, 22, 24 | 8, 7, 6, 5 | 0, π/6, π/3, π/2 |
| Theta | 6 Hz | 4, 5, 6, 7, 8 | 8, 7, 6, 5, 4 | 0, π/6, π/3, π/2, 2π/3 |

Synthetic signals are generated at 1000 Hz for 100 s; a 1000-sample
(1 s) window is used as the AR training baseline, matching the window
length used for subject-specific baselines.

## AR model fitting

A short baseline window (the first 1000 samples, 1 second) of the source
signal is used to fit an autoregressive model, following the same
general model-fitting procedure used elsewhere in the PDS pipeline for
phase prediction.

## Transfer + evaluation run

Every trained AR model (regardless of source) is evaluated by running
peak-targeting PDS (target phase = signal peak) on the same held-out
evaluation recording — subject 1 of the respective frequency-band group —
using a fixed high-performance (HP) parameter set:

| Band, Algorithm | Prediction limit | Delay compensation |
|---|---|---|
| Beta, Hilbert | 7 | 9 |
| Beta, NRO | 8 | 0 |
| Theta, Hilbert | 46 | 5 |
| Theta, NRO | 36 | 0 |

Keeping the evaluation recording and HP parameters fixed while varying
only the AR training source isolates the effect of training-data choice
from every other pipeline variable.

## Distribution extraction

- **Stimulation phase:** the instantaneous phase (via Hilbert transform
  of the fully filtered signal) at each triggered stimulation sample.
- **Stimulation ISI:** the sample-to-sample interval between consecutive
  triggered stimulation events, converted to milliseconds.
- **Target-phase ISI (reference):** the same interval statistic computed
  on the ground-truth target-phase crossings, independent of the AR
  model, used as the ISI similarity reference.

## Similarity scoring

**Phase distribution overlap**
- Each training source's stimulation phase distribution is compared to
  the subject-specific same-source-same-target run for that band/algorithm
  by computing the percentage of histogram overlap between the two
  distributions.

**ISI distribution overlap**
- ISI histogram: 45 bins, values trimmed to 0–500 ms
- Compared against the target-phase ISI distribution (same reference for
  every training source) by computing percentage histogram overlap

## About the included demo

`examples/synthetic_demo.py` in this repo is a small, generic
illustration of the general idea behind histogram-overlap similarity
scoring, using made-up example signals — it does not use the actual
study parameters and is not a reproduction of the production pipeline.
