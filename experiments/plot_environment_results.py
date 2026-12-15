from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = BASE_DIR / "experiments" / "results"

csv_path = RESULTS_DIR / "environment_complexity_summary.csv"

if not csv_path.exists():
    raise FileNotFoundError(f"File not found: {csv_path}")

df = pd.read_csv(csv_path)

required = {
    "algorithm", "obstacle_density", "agents",
    "success_rate", "average_runtime", "average_cost"
}

missing = required - set(df.columns)
if missing:
    raise ValueError(f"Missing columns in CSV: {missing}")

plots = [
    ("success_rate", "Success Rate vs Obstacle Density",
     "Success Rate (%)", "environment_success_rate.png"),
    ("average_runtime", "Runtime vs Obstacle Density",
     "Average Runtime (seconds)", "environment_runtime.png"),
    ("average_cost", "Solution Cost vs Obstacle Density",
     "Average Solution Cost", "environment_cost.png")
]

for column, title, ylabel, filename in plots:
    fig, ax = plt.subplots(figsize=(9, 5))

    for algorithm in sorted(df["algorithm"].unique()):
        for agents in sorted(df["agents"].unique()):
            subset = df[
                (df["algorithm"] == algorithm) &
                (df["agents"] == agents)
            ].sort_values("obstacle_density")

            if subset.empty:
                continue

            label = f"{algorithm} - {agents} agents"
            ax.plot(
                subset["obstacle_density"] * 100,
                subset[column],
                marker="o",
                label=label
            )

    ax.set_title(title)
    ax.set_xlabel("Obstacle Density (%)")
    ax.set_ylabel(ylabel)
    ax.legend(fontsize=8)
    ax.grid(True, alpha=0.3)

    if column == "success_rate":
        ax.set_ylim(0, 105)

    fig.tight_layout()
    fig.savefig(RESULTS_DIR / filename, dpi=300)
    plt.close(fig)

    print(f"Saved: {filename}")

print("Environment complexity plots generated successfully!")