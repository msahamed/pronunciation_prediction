# Predicting pronunciation and knowing when to defer

I predict a word’s pronunciation, including stress, and use the model’s confidence to decide when to ask for human review.

[Read the half-page technical note](writeup.md)

## Reading order

| Notebook | Purpose |
| --- | --- |
| [01 · Data and baseline](01_data_and_baseline.ipynb) | Data processing + split + baseline (nearest neighbour). |
| [02 · BiGRU](02_bigru.ipynb) | Train and evaluate the recurrent model with attention. |
| [03 · BiGRU error analysis](03_bigru_error_analysis.ipynb) | Inspect validation mistakes and common vowel mix-ups. This step helped me decide for the transformed based model. |
| [04 · Transformer](04_transformer.ipynb) | Train the final model, score predictions and set the review cutoff on validation words. |

## Running the notebooks

From the project folder, install the dependencies and open JupyterLab.

```bash
python3 -m pip install -r requirements.txt jupyterlab matplotlib
python3 -m jupyter lab
```

Run the notebooks in order from the project folder. The original dictionary is in `data/cmudict.dict`. Notebook 01 writes the training, validation and test splits to `data/`. Skip section 4 of each model notebook to use the included weights. Running section 4 trains from scratch and saves a separate file with the prefix `run_`. Each training run has a 19-minute budget. The number of completed epochs and resulting scores depend on the hardware.

The notebooks include saved results. To refresh the two coverage charts after saving notebooks 01, 02 and 04, run `python3 plot_coverage.py`. The last cell of 04 creates the confidence chart.

## Test results

Each pair shows **word accuracy / phoneme error rate** on the words answered. I use greedy decoding for both neural models.

| Coverage | Baseline (nearest neighbour) | BiGRU | Transformer |
| --- | --- | --- | --- |
| 100% | 6.47% / 32.79% | 57.82% / 11.78% | 61.98% / 10.39% |
| 75% | 8.34% / 27.10% | 70.66% / 6.80% | 73.42% / 6.02% |
| 50% | 10.53% / 23.34% | 83.04% / 3.79% | 84.79% / 3.34% |

I use the median validation confidence as the cutoff for individual words. At the saved cutoff of 93.91 (rounded), the Transformer answered 50.20% of test words with 84.72% accuracy and 3.36% phoneme error rate. The score ranks predictions and is not a calibrated probability.

[Word accuracy](figures/coverage_accuracy.png) · [Phoneme error rate](figures/coverage_per.png) · [Confidence and review cutoff](figures/confidence_threshold.png)
