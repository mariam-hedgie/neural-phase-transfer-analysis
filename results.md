# Results

Histogram overlap (%) between stimulation phase/ISI distributions produced
by AR models trained on different sources, vs. the subject-specific
reference. Higher = more similar to using the subject's own baseline data.

## Beta band, Hilbert algorithm

| Training source | Peak-targeting phase overlap | Peak ISI overlap |
|---|---|---|
| Subject 2 | 96% | 91% |
| Subject 3 | 92% | 93% |
| Subject 4 | 93% | 93% |
| Subject 5 | 93% | 91% |
| Multi-frequency sine wave | 85% | 76% |
| Single-frequency sine wave | 89% | 78% |

## Beta band, NRO algorithm

| Training source | Peak-targeting phase overlap | Peak ISI overlap |
|---|---|---|
| Subject 2 | 95% | 86% |
| Subject 3 | 93% | 88% |
| Subject 4 | 91% | 84% |
| Subject 5 | 94% | 88% |
| Multi-frequency sine wave | 90% | 85% |
| Single-frequency sine wave | 94% | 88% |

## Theta band, Hilbert algorithm

| Training source | Peak-targeting phase overlap | Peak ISI overlap |
|---|---|---|
| Subject 2 | 81% | 78% |
| Subject 3 | 91% | 71% |
| Subject 4 | 96% | 72% |
| Subject 5 | 97% | 70% |
| Multi-frequency sine wave | 92% | 74% |
| Single-frequency sine wave | 95% | 66% |

## Theta band, NRO algorithm

| Training source | Peak-targeting phase overlap | Peak ISI overlap |
|---|---|---|
| Subject 2 | 95% | 54% |
| Subject 3 | 85% | 55% |
| Subject 4 | 95% | 56% |
| Subject 5 | 95% | 54% |
| Multi-frequency sine wave | 94% | 53% |
| Single-frequency sine wave | 93% | 50% |

## Headline takeaways

- **Cross-subject transfer:** peak-targeting phase distribution overlap
  was generally **>90%** when an AR model trained on one subject's
  baseline was used to run PDS on a different subject — across both
  frequency bands and both phase-detection algorithms.
- **Synthetic training signals:** single- and multi-frequency sine waves,
  containing no real neural data at all, produced phase-distribution
  overlap in the **85–95%** range — comparable to using another real
  subject's data.
- **ISI overlap was consistently lower than phase overlap**, and more so
  in the theta band than the beta band, suggesting timing statistics are
  more sensitive to training-source mismatch than phase-targeting
  accuracy itself.
- Together, these results support the feasibility of a **"plug-and-play"
  PDS system** that does not require lengthy per-patient baseline
  calibration before deployment.
