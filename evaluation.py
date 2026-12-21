"""Score a pronunciation against all valid references and report fixed coverage."""

from statistics import mean


def edit_distance(prediction, reference):
    row = list(range(len(reference) + 1))
    for i, sound in enumerate(prediction, 1):
        previous, row = row, [i]
        for j, target in enumerate(reference, 1):
            row.append(min(previous[j] + 1, row[-1] + 1,
                           previous[j-1] + (sound != target)))
    return row[-1]

def score_word(prediction, references):
    distances = [edit_distance(prediction, ref) for ref in references]
    edits = min(distances)
    closest = references[distances.index(edits)]
    return edits == 0, edits / len(closest)

def report_coverage(results):
    # Keep the original word order for tied scores.
    results = sorted(results, key=lambda row: row[0], reverse=True)

    print("Coverage   Word accuracy   Phoneme error rate")
    for coverage in [1, 0.75, 0.5]:
        answered = results[:round(coverage * len(results))]
        accuracy = mean(correct for _, correct, _ in answered)
        per = mean(error for _, _, error in answered)
        print(f"{coverage:8.0%}   {accuracy:13.2%}   {per:18.2%}")
