
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

# Project paths
ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "scalability_summary.csv"
OUTPUT_DIR = ROOT / "experiments" / "results"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load summary data
df = pd.read_csv(CSV_PATH)

required_columns = {
    "algorithm",
    "agents",
    "success_rate",
    "average_runtime",
    "average_cost",
}

missing = required_columns - set(df.columns)
if missing:
    raise ValueError(f"Missing columns: {missing}")

df = df.sort_values(["algorithm", "agents"])

# Consistent algorithm labels
algorithms = df["algorithm"].unique()

# 1. Success Rate
plt.figure(figsize=(8, 5))

for algorithm in algorithms:
    data = df[df["algorithm"] == algorithm]
    plt.plot(
        data["agents"],
        data["success_rate"],
        marker="o",
        linewidth=2,
        label=algorithm
    )

plt.xlabel("Number of Agents")
plt.ylabel("Success Rate (%)")
plt.title("Scalability: Success Rate vs Number of Agents")
plt.xticks(sorted(df["agents"].unique()))
plt.ylim(0, 105)
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "scalability_success_rate.png", dpi=300)
plt.close()


# 2. Runtime
plt.figure(figsize=(8, 5))

for algorithm in algorithms:
    data = df[df["algorithm"] == algorithm]
    plt.errorbar(
        data["agents"],
        data["average_runtime"],
        yerr=data["runtime_std"],
        marker="o",
        capsize=4,
        linewidth=2,
        label=algorithm
    )

plt.xlabel("Number of Agents")
plt.ylabel("Average Runtime (seconds)")
plt.title("Scalability: Runtime vs Number of Agents")
plt.xticks(sorted(df["agents"].unique()))
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "scalability_runtime.png", dpi=300)
plt.close()


# 3. Solution Cost
plt.figure(figsize=(8, 5))

for algorithm in algorithms:
    data = df[df["algorithm"] == algorithm]
    plt.errorbar(
        data["agents"],
        data["average_cost"],
        yerr=data["cost_std"],
        marker="o",
        capsize=4,
        linewidth=2,
        label=algorithm
    )

plt.xlabel("Number of Agents")
plt.ylabel("Average Total Path Cost")
plt.title("Scalability: Solution Cost vs Number of Agents")
plt.xticks(sorted(df["agents"].unique()))
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "scalability_cost.png", dpi=300)
plt.close()

print("Scalability plots generated successfully!")

print("\nGenerated files:")
print("- scalability_success_rate.png")
print("- scalability_runtime.png")
print("- scalability_cost.png")

print("\nScalability Summary:")
print(df.to_string(index=False))
