
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "experiments" / "results"

FILES = {
    "Environment": RESULTS / "environment_complexity_raw.csv",
    "Scalability": RESULTS / "scalability_results.csv",
    "Priority": RESULTS / "priority_ordering_results.csv",
}

for name, path in FILES.items():

    if not path.exists():
        print(f"Missing file: {path}")
        continue

    df = pd.read_csv(path)

    print("\n" + "=" * 60)
    print(f"{name.upper()} FAILURE ANALYSIS")
    print("=" * 60)

    total = len(df)
    failed = df[df["success"] == False]
    successful = df[df["success"] == True]

    print("Total experiments:", total)
    print("Successful experiments:", len(successful))
    print("Failed experiments:", len(failed))

    if total:
        print(
            "Success rate:",
            round(len(successful) / total * 100, 2), "%"
        )
        print(
            "Failure rate:",
            round(len(failed) / total * 100, 2), "%"
        )

    dimensions = [
        "algorithm",
        "obstacle_density",
        "agents",
        "strategy"
    ]

    for column in dimensions:

        if column in df.columns:
            print(f"\nResults by {column}:")

            report = df.groupby(column)["success"].agg(
                total="count",
                successes="sum",
                success_rate="mean"
            )

            report["failure_rate"] = (
                100 - report["success_rate"] * 100
            )

            report["success_rate"] *= 100

            print(report.round(2))

    # Save failed experiments for further investigation
    failed.to_csv(
        RESULTS / f"{name.lower()}_failures.csv",
        index=False
    )

print("\nFailure analysis completed!")

