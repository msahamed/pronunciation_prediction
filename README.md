# Predicting pronunciation and knowing when to defer


I trained a model on CMUdict to predict how a word is pronounced from its spelling, including which syllables to stress. I then used the model’s confidence to decide which pronunciations to accept and which to send for human review.

For more context on how I built the model and chose the review cutoff, [read the half-page technical note](technical_notes.md).

## Reproduce the results

With [uv](https://docs.astral.sh/uv/) installed, run this command from the project folder.

```bash
uv run --with-requirements requirements.txt reproduce.py
```

This rebuilds the data splits and scores the baseline, BiGRU and Transformer using the saved model weights. It skips training.

## Notebook order

Follow the notebooks in numerical order, from **01 to 04**. Each notebook includes my saved results.

| Notebook | Purpose |
| --- | --- |
| [01 · Data and baseline](01_data_and_baseline.ipynb) | Prepare and split CMUdict data and evaluate the nearest neighbour baseline. |
| [02 · BiGRU](02_bigru.ipynb) | Train and evaluate the BiGRU model. |
| [03 · BiGRU error analysis](03_bigru_error_analysis.ipynb) | Identify common pronunciation errors. |
| [04 · Transformer](04_transformer.ipynb) | Train and evaluate the Transformer and set the human review cutoff. |

## Test results

Each pair shows **word accuracy / phoneme error rate** for the words the model answered. I used greedy decoding for both neural models.

| Coverage | Baseline (nearest neighbour) | BiGRU | Transformer |
| --- | --- | --- | --- |
| 100% | 6.47% / 32.79% | 57.82% / 11.78% | 61.98% / 10.39% |
| 75% | 8.34% / 27.10% | 70.66% / 6.80% | 73.42% / 6.02% |
| 50% | 10.53% / 23.34% | 83.04% / 3.79% | 84.79% / 3.34% |

## When I’d ask for human review

I’d aim for **50% coverage** if reviewers can handle half the words. At 75% coverage, only one in four words needs review, but the Transformer’s accuracy drops from 84.79% to 73.42%.

For individual words, I used the median validation confidence score (**93.91** out of 100, rounded) as the cutoff. With that fixed cutoff, the Transformer answered 50.20% of test words with 84.72% accuracy and a 3.36% phoneme error rate. The score ranks predictions and isn’t a calibrated probability.

[Word accuracy](figures/coverage_accuracy.png) · [Phoneme error rate](figures/coverage_per.png) · [Confidence and review cutoff](figures/confidence_threshold.png)
