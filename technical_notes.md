# Predicting pronunciation and knowing when to defer

**Sabber Ahamed**

### What I built

I started with a simple nearest neighbour baseline, which reached 6.47% word accuracy at full coverage. My first neural model, a bidirectional GRU (BiGRU), reached 57.82%. I then trained a Transformer to predict phonemes from spelling, including vowel stress. It pronounced **61.98%** of test words correctly at full coverage. See the [first notebook](01_data_and_baseline.ipynb) for details on the baseline.

### How I split the data

I grouped all CMUdict pronunciations by spelling and split the words 80/10/10 for training, validation and testing. This kept every pronunciation of the same word in one split. I also balanced the splits by word length and whether a word had multiple pronunciations.

### What I learned from the errors

The BiGRU struggled with longer words. That led me to try a Transformer to see whether attention across the whole word would help. I also used dropout to reduce overfitting.

For the Transformer, single-vowel substitutions accounted for about a third of validation mistakes. I found 274 mix-ups between `AH` and `IH`.

### When I’d ask for human review

I averaged the log probabilities of the predicted sounds and the end signal, then exponentiated that average and multiplied it by 100. I used the median validation score (**93.91**, rounded) as the cutoff for human review.

**I’d ship at 50% coverage** if reviewers can handle half the words. The fixed cutoff accepted 50.20% of test words with 84.72% accuracy. At 75% coverage, only one in four words needs review, but accuracy drops to 73.42%. I’d adjust the cutoff based on the cost of a mistake and the team’s review capacity.

### With another week

I’d look more closely at which spellings trigger vowel mix-ups and how often those mistakes slip past the review cutoff. That might help me decide whether to focus on the training data or the model architecture.
