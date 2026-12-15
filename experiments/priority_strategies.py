
import random
import time
from pathlib import Path

import pandas as pd

from environment.grid import Grid
from algorithms.prioritized_planning import PrioritizedPlanning
from environment.conflicts import detect_conflict


ROWS = 8
COLS = 8
AGENT_COUNTS = [3, 5, 8]
TRIALS = 50

OBSTACLES = {
    (2, 2),
    (2, 3),
    (3, 3),
    (4, 3)
}

OUTPUT_DIR = Path("experiments/results")

STRATEGIES = [
    "random",
    "shortest_first",
    "longest_first"
]


def path_distance(agent):
    start = agent["start"]
    goal = agent["goal"]

    return (
        abs(start[0] - goal[0])
        + abs(start[1] - goal[1])
    )


def validate_paths(paths):
    if paths is None:
        return False

    for i in range(len(paths)):
        for j in range(i + 1, len(paths)):
            if detect_conflict(paths[i], paths[j]):
                return False

    return True


def generate_agents(num_agents, seed, obstacles=OBSTACLES):
    rng = random.Random(seed)

    # Only free cells may be used as starts or goals.
    cells = [
        (r, c)
        for r in range(ROWS)
        for c in range(COLS)
        if (r, c) not in obstacles
    ]

    selected = rng.sample(cells, 2 * num_agents)

    agents = []

    for i in range(num_agents):
        agents.append({
            "start": selected[i],
            "goal": selected[i + num_agents]
        })

    return agents


def order_agents(agents, strategy, seed):
    ordered = list(agents)

    if strategy == "random":
        rng = random.Random(seed)
        rng.shuffle(ordered)

    elif strategy == "shortest_first":
        ordered.sort(key=path_distance)

    elif strategy == "longest_first":
        ordered.sort(
            key=path_distance,
            reverse=True
        )

    return ordered


def main():

    results = []

    for num_agents in AGENT_COUNTS:

        for trial in range(TRIALS):

            seed = 2000 + trial + num_agents * 100

            agents = generate_agents(num_agents, seed, OBSTACLES)

            obstacles = OBSTACLES

            for strategy in STRATEGIES:

                grid = Grid(
                    ROWS,
                    COLS,
                    obstacles.copy()
                )

                ordered_agents = order_agents(
                    agents,
                    strategy,
                    seed
                )

                start_time = time.perf_counter()

                try:

                    paths = PrioritizedPlanning(
                        grid
                    ).plan(ordered_agents)

                    runtime = (
                        time.perf_counter() - start_time
                    )

                    success = validate_paths(paths)

                    cost = (
                        sum(len(path) - 1 for path in paths)
                        if success else None
                    )

                except Exception as error:

                    print(
                        f"Error | Agents={num_agents} "
                        f"| Strategy={strategy} "
                        f"| {error}"
                    )

                    runtime = (
                        time.perf_counter() - start_time
                    )

                    success = False
                    cost = None

                results.append({
                    "agents": num_agents,
                    "strategy": strategy,
                    "trial": trial + 1,
                    "success": success,
                    "runtime": runtime,
                    "cost": cost
                })

            print(
                f"Agents={num_agents}, "
                f"Trial={trial + 1}/{TRIALS}"
            )

    df = pd.DataFrame(results)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    df.to_csv(
        OUTPUT_DIR / "priority_ordering_results.csv",
        index=False
    )

    # Failures (kept for the failure analysis plots / README).
    df[~df["success"]].to_csv(
        OUTPUT_DIR / "priority_failures.csv",
        index=False
    )

    # Paired comparison: cost is only comparable on trials that ALL
    # strategies solved, otherwise each strategy is averaged over a
    # different subset of scenarios.
    solved_by_all = (
        df.groupby(["agents", "trial"])["success"]
        .all()
        .rename("solved_by_all")
        .reset_index()
    )
    df = df.merge(solved_by_all, on=["agents", "trial"])
    common = df[df["solved_by_all"]]

    summary = df.groupby(
        ["agents", "strategy"]
    ).agg(
        success_rate=("success", "mean"),
        average_runtime=("runtime", "mean"),
        runtime_std=("runtime", "std"),
    ).reset_index()

    cost_summary = common.groupby(
        ["agents", "strategy"]
    ).agg(
        trials_solved_by_all=("cost", "count"),
        average_cost=("cost", "mean"),
        cost_std=("cost", "std")
    ).reset_index()

    summary = summary.merge(
        cost_summary, on=["agents", "strategy"], how="left"
    )

    summary["success_rate"] *= 100

    summary.to_csv(
        OUTPUT_DIR / "priority_ordering_summary.csv",
        index=False
    )

    print("\nPRIORITY ORDERING SUMMARY")
    print(summary.to_string(index=False))

    print("\nResults saved successfully!")


if __name__ == "__main__":
    main()
