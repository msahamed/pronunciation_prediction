"""Rebuild the data splits and score the saved models without retraining."""

import json
import os
from pathlib import Path


def run_notebook(filename):
    print(f"\n{filename}", flush=True)
    notebook = json.loads(Path(filename).read_text(encoding="utf-8"))
    namespace = {}

    # Only run cells tagged for reproduction, in notebook order.
    for cell in notebook["cells"]:
        if cell["cell_type"] == "code" and "reproduce" in cell["metadata"].get("tags", []):
            source = "".join(cell["source"])
            exec(compile(source, f"{filename}:{cell['id']}", "exec"), namespace)


if __name__ == "__main__":
    os.chdir(Path(__file__).resolve().parent)
    run_notebook("01_data_and_baseline.ipynb")
    run_notebook("02_bigru.ipynb")
    run_notebook("04_transformer.ipynb")
