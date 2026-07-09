# Architecture

## Pipeline overview

```mermaid
flowchart TD
    A1[Subject-specific baseline\nECoG, 1s / 1000 samples] --> E[Fit AR model\non baseline window]
    A2[Other-subject baseline\nECoG, same band] --> E
    A3[Synthetic single-frequency\nsine wave] --> E
    A4[Synthetic multi-frequency\nsine wave, sum of sinusoids] --> E
    E --> F[Run peak-targeting PDS\non held-out subject 1 data\nusing HP prediction-limit /\ndelay-compensation parameters]
    F --> G1[Stimulation phase distribution]
    F --> G2[Stimulation ISI distribution]
    G1 --> H1[Histogram overlap vs\nsubject-specific reference]
    G2 --> H2[Histogram overlap vs\ntarget-phase ISI reference]
    H1 --> I[Similarity score per\ntraining-source x band x algorithm]
    H2 --> I
```

## Components

**Source signal generation**
Four categories of AR-training source signal are produced per frequency
band (beta, theta): the subject's own baseline, each other subject's
baseline, a single-frequency sine wave at the band's representative
frequency, and a multi-frequency sine wave built as the sum of several
sinusoids spanning the band, each with distinct amplitude and phase
offset. All synthetic signals are generated at a fixed sample rate over a
long duration so an arbitrary training window can be drawn from them.

**AR model fitting**
A short baseline window (1 second) of the source signal is used to fit
an autoregressive model, following the same general procedure used
elsewhere in the PDS pipeline for phase prediction.

**Transfer + PDS run**
Each fitted AR model — regardless of which source it came from — is then
used to run peak-targeting PDS on the *same* held-out evaluation
recording (subject 1 of the relevant frequency-band group), using a
fixed high-performance (HP) parameter set for prediction limit and delay
compensation. This isolates the effect of the *training source* from
every other variable in the pipeline.

**Distribution extraction**
For each run, two distributions are extracted from the stimulation
output: the phase at which each stimulation pulse was triggered, and the
inter-stimulus interval (ISI) between consecutive triggers.

**Similarity scoring (histogram overlap)**
Both distributions are compared to a reference distribution — the
subject-specific same-source-same-target run for phase, and the true
target-phase ISI distribution for ISI — by computing the percentage of
histogram overlap between the two. This yields a single interpretable
percentage per training-source / band / algorithm combination.

See [`docs/methods.md`](./methods.md) for the parameters used and
[`docs/results.md`](./results.md) for the full metric tables.
