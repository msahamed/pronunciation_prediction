# Predicting pronunciation and knowing when to defer

### Sabber Ahamed


1. I trained a Transformer to predict phonemes from spelling, including vowel stress. After training, it pronounced 61.98% of test words correctly at full coverage. Initially i trained a simple model that reached 57.82% where as the baseline reached 6.47%. The baseline is simple nearest neighbour based. See the first notebook for details. 

2. As a part of data processing, I grouped all CMUdict pronunciations by spelling and split the words 80/10/10 for training, validation and testing. This kept every pronunciation of a word in one split and avoid leage of same word. I futher balanced the splits by word length and whether a word had multiple pronunciations.

3. For the production, I used confidence as another tool to decides when not to trust prediction. Normalized considence score is simply by averaging the log probabilities of the predicted sounds and the end signal, then converting that average to a 0–100 score. I used the median validation score (93.91) as the cutoff for human review. The method of selecting the threshold can be decided based on business need. 

4. Fir the deployment I’d ship at 50% coverage if reviewers can handle half the words. The fixed cutoff accepted 50.20% of test words with 84.72% accuracy. At 75% coverage, review volume falls to one in four words, but accuracy drops to 73.42%.
