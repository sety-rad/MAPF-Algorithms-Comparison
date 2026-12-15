
import time
import random
import pandas as pd

from environment.grid import Grid
from environment.conflicts import detect_conflict

from algorithms.cbs import CBS
from algorithms.prioritized_planning import PrioritizedPlanning


def validate_paths(paths):

    if paths is None:
        return False

    for i in range(len(paths)):
        for j in range(i + 1, len(paths)):

            if detect_conflict(paths[i], paths[j]):
                return False

    return True


def generate_agents(grid, number, seed):

    rng = random.Random(seed)

    available = [
        (r, c)
        for r in range(grid.rows)
        for c in range(grid.cols)
        if grid.is_walkable((r, c))
    ]

    if len(available) < number * 2:
        raise ValueError("Not enough free cells")

    positions = rng.sample(available, number * 2)

    agents = []

    for i in range(number):

        agents.append({
            "id": i + 1,
            "start": positions[i],
            "goal": positions[i + number]
        })

    return agents


def run_trial(planner, agents):

    start = time.perf_counter()

    paths = planner.plan(agents)

    runtime = time.perf_counter() - start

    success = validate_paths(paths)

    cost = (
        sum(len(path) - 1 for path in paths)
        if success else None
    )

    return success, runtime, cost


def main():

    grid = Grid(
        rows=8,
        cols=8,
        obstacles={
            (2, 2),
            (2, 3),
            (3, 3),
            (4, 3)
        }
    )

    algorithms = {
        "Prioritized Planning": PrioritizedPlanning(grid),
        "CBS": CBS(grid)
    }

    agent_counts = [2, 3, 4, 5]
    trials = 10

    results = []

    for count in agent_counts:

        for trial in range(trials):

            agents = generate_agents(
                grid,
                count,
                seed=100 + trial
            )

            for name, planner in algorithms.items():

                print(
                    f"Running {name}: "
                    f"{count} agents, Trial {trial + 1}"
                )

                success, runtime, cost = run_trial(
                    planner,
                    agents
                )

                results.append({
                    "algorithm": name,
                    "agents": count,
                    "trial": trial + 1,
                    "success": success,
                    "runtime": runtime,
                    "cost": cost
                })

    df = pd.DataFrame(results)

    df.to_csv(
        "scalability_results.csv",
        index=False
    )

    summary = df.groupby(
        ["algorithm", "agents"]
    ).agg(
        success_rate=("success", "mean"),
        average_runtime=("runtime", "mean"),
        runtime_std=("runtime", "std"),
        average_cost=("cost", "mean"),
        cost_std=("cost", "std")
    ).reset_index()

    summary["success_rate"] *= 100

    summary.to_csv(
        "scalability_summary.csv",
        index=False
    )

    print("\nSCALABILITY RESULTS")
    print(summary.to_string(index=False))

    print("\nResults saved successfully!")


if __name__ == "__main__":
    main()
