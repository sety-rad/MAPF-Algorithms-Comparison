
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = ROOT / "experiments" / "results"

FILES = {
    "scalability": RESULTS_DIR / "scalability_summary.csv",
    "environment": RESULTS_DIR / "environment_complexity_summary.csv",
    "priority": RESULTS_DIR / "priority_ordering_summary.csv",
}

for name, path in FILES.items():
    if not path.exists():
        raise FileNotFoundError(f"Missing {name} file: {path}")

scalability = pd.read_csv(FILES["scalability"])

# Aggregate results across agent counts
metrics = {
    "success_rate": "Success Rate (%)",
    "average_runtime": "Average Runtime (seconds)",
    "average_cost": "Average Path Cost",
}

for column, ylabel in metrics.items():
    summary = scalability.groupby("algorithm")[column].mean()

    plt.figure(figsize=(8, 5))
    summary.plot(kind="bar")

    plt.ylabel(ylabel)
    plt.title(f"Algorithm Comparison: {ylabel}")
    plt.xticks(rotation=0)
    plt.tight_layout()

    filename = {
        "success_rate": "success_rate_comparison.png",
        "average_runtime": "average_runtime_comparison.png",
        "average_cost": "average_cost_comparison.png",
    }[column]

    plt.savefig(RESULTS_DIR / filename, dpi=300)
    plt.close()

print("Final comparison plots generated!")
print("Saved in:", RESULTS_DIR)


