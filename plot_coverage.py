"""Build both coverage charts from saved notebook outputs. No training required."""
import json
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter


def test_results(notebook):
    cells = json.loads(Path(notebook).read_text())["cells"]
    for cell in cells:
        for output in cell.get("outputs", []):
            text = "".join(output.get("text", [])).strip()
            if text.startswith(("Coverage ", "Test\nCoverage ")):
                rows = [line.replace("%", "").split() for line in text.splitlines() if "%" in line]
                return {int(c): (float(acc), float(per)) for c, acc, per in rows}
    raise ValueError(f"Save the test results in {notebook} first.")


models = [
    ("Baseline (nearest neighbour)", "01_data_and_baseline.ipynb", "#637185", "s", ":"),
    ("BiGRU", "02_bigru.ipynb", "#ba5017", "^", "--"),
    ("Transformer", "04_transformer.ipynb", "#006e70", "o", "-"),
]
coverage = [50, 75, 100]


def plot(metric, title, limit, filename):
    fig, ax = plt.subplots(figsize=(7, 4), layout="constrained")
    for name, notebook, color, marker, style in models:
        results = test_results(notebook)
        values = [results[c][metric] for c in coverage]
        ax.plot(coverage, values, label=name, color=color, marker=marker,
                linestyle=style, linewidth=2)
    ylabel = "Word accuracy (%)" if metric == 0 else "Phoneme error rate (%)"
    ax.set(title=title, xlabel="Coverage (% of test words answered)",
           ylabel=ylabel, xticks=coverage, ylim=(0, limit))
    ax.xaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    ax.yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", alpha=0.2)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.19), ncol=3, frameon=False)
    Path("figures").mkdir(exist_ok=True)
    fig.savefig(Path("figures") / filename, dpi=160)
    plt.close(fig)


plot(0, "Word accuracy by coverage", 100, "coverage_accuracy.png")
plot(1, "Phoneme error rate by coverage", 40, "coverage_per.png")
