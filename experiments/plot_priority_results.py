
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / "experiments" / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

# Find summary CSV in either location
possible_paths = [
    RESULTS_DIR / "priority_ordering_summary.csv",
    BASE_DIR / "priority_ordering_summary.csv"
]

csv_path = next(
    (path for path in possible_paths if path.exists()),
    None
)

if csv_path is None:
    raise FileNotFoundError(
        "priority_ordering_summary.csv not found. "
        "Run priority_strategies.py first."
    )

df = pd.read_csv(csv_path)

strategies = [
    "random",
    "shortest_first",
    "longest_first"
]

plots = [
    ("success_rate", "Priority Ordering: Success Rate",
     "Success Rate (%)", "priority_success_rate.png"),
    ("average_runtime", "Priority Ordering: Average Runtime",
     "Runtime (seconds)", "priority_runtime.png"),
    ("average_cost", "Priority Ordering: Average Solution Cost",
     "Total Path Cost", "priority_cost.png")
]

for column, title, ylabel, filename in plots:

    pivot = df.pivot(
        index="agents",
        columns="strategy",
        values=column
    )

    pivot = pivot.reindex(columns=strategies)

    ax = pivot.plot(kind="bar", figsize=(9, 5))

    ax.set_title(title)
    ax.set_xlabel("Number of Agents")
    ax.set_ylabel(ylabel)
    ax.legend(title="Strategy")

    if column == "success_rate":
        ax.set_ylim(0, 100)

    plt.tight_layout()

    plt.savefig(
        RESULTS_DIR / filename,
        dpi=300
    )

    plt.close()

    print(f"Saved: {filename}")

print("\nAll priority ordering plots generated successfully!")

