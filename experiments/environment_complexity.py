
import random
import time
from collections import deque
from pathlib import Path

import pandas as pd

from environment.grid import Grid
from environment.conflicts import detect_conflict
from algorithms.cbs import CBS
from algorithms.prioritized_planning import PrioritizedPlanning


ROWS = 10
COLS = 10

OBSTACLE_DENSITIES = [0.1, 0.2, 0.3, 0.4]
AGENT_COUNTS = [2, 3, 4]
TRIALS = 30

BASE_SEED = 42


def generate_scenario(density, num_agents, seed):
    rng = random.Random(seed)

    all_cells = [
        (r, c)
        for r in range(ROWS)
        for c in range(COLS)
    ]

    obstacle_count = int(ROWS * COLS * density)

    obstacles = set(
        rng.sample(all_cells, obstacle_count)
    )

    free_cells = [
        cell for cell in all_cells
        if cell not in obstacles
    ]

    if len(free_cells) < 2 * num_agents:
        raise ValueError("Not enough free cells for agents.")

    selected = rng.sample(free_cells, 2 * num_agents)

    agents = []

    for i in range(num_agents):
        agents.append({
            "id": i,
            "start": selected[2 * i],
            "goal": selected[2 * i + 1]
        })

    grid = Grid(ROWS, COLS, obstacles)

    return grid, agents


MAX_RESAMPLES = 1000
CBS_MAX_EXPANSIONS = 5000


def goal_reachable(grid, start, goal):
    """BFS on the static grid (ignores other agents)."""
    queue = deque([start])
    seen = {start}

    while queue:
        position = queue.popleft()

        if position == goal:
            return True

        for neighbor in grid.get_neighbors(position):
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)

    return False


def generate_reachable_scenario(density, num_agents, seed):
    """
    Resample random scenarios until every agent's goal is reachable
    from its start. Returns (grid, agents, discarded) where `discarded`
    is how many unreachable scenarios were thrown away first.
    Attempt 0 uses the original seed, so scenarios that were already
    valid are reproduced exactly.
    """
    for attempt in range(MAX_RESAMPLES):
        grid, agents = generate_scenario(
            density,
            num_agents,
            seed + attempt * 1_000_000
        )

        if all(
            goal_reachable(grid, a["start"], a["goal"])
            for a in agents
        ):
            return grid, agents, attempt

    raise RuntimeError(
        f"No reachable scenario found for density={density}, "
        f"agents={num_agents}, seed={seed}"
    )


def validate_paths(paths):
    if paths is None:
        return False

    for i in range(len(paths)):
        for j in range(i + 1, len(paths)):
            if detect_conflict(paths[i], paths[j]) is not None:
                return False

    return True


def calculate_cost(paths):
    return sum(len(path) - 1 for path in paths)


def run_algorithm(algorithm_name, grid, agents):
    start_time = time.perf_counter()

    if algorithm_name == "CBS":
        solver = CBS(grid, max_expansions=CBS_MAX_EXPANSIONS)
    else:
        solver = PrioritizedPlanning(grid)

    paths = solver.plan(agents)

    runtime = time.perf_counter() - start_time

    success = validate_paths(paths)

    if success:
        cost = calculate_cost(paths)
    else:
        cost = None

    gave_up = bool(getattr(solver, "hit_limit", False))

    return success, runtime, cost, gave_up


def main():
    results = []

    algorithms = ["CBS", "Prioritized Planning"]

    total_runs = (
        len(OBSTACLE_DENSITIES)
        * len(AGENT_COUNTS)
        * TRIALS
        * len(algorithms)
    )

    print(f"Starting {total_runs} experiments...")

    for density in OBSTACLE_DENSITIES:
        for num_agents in AGENT_COUNTS:
            for trial in range(TRIALS):

                seed = (
                    BASE_SEED
                    + int(density * 1000) * 10000
                    + num_agents * 100
                    + trial
                )

                grid, agents, discarded = generate_reachable_scenario(
                    density,
                    num_agents,
                    seed
                )

                for algorithm in algorithms:
                    success, runtime, cost, gave_up = run_algorithm(
                        algorithm,
                        grid,
                        agents
                    )

                    results.append({
                        "algorithm": algorithm,
                        "obstacle_density": density,
                        "agents": num_agents,
                        "trial": trial + 1,
                        "discarded_unreachable": discarded,
                        "success": int(success),
                        "hit_node_limit": int(gave_up),
                        "runtime": runtime,
                        "cost": cost
                    })

                    print(
                        f"{algorithm} | "
                        f"Obstacles: {density:.0%} | "
                        f"Agents: {num_agents} | "
                        f"Trial: {trial + 1} | "
                        f"Success: {success}"
                    )

    df = pd.DataFrame(results)

    output_dir = Path("experiments/results")
    output_dir.mkdir(parents=True, exist_ok=True)

    raw_path = output_dir / "environment_complexity_raw.csv"
    df.to_csv(raw_path, index=False)

    summary = (
        df.groupby(
            ["algorithm", "obstacle_density", "agents"]
        )
        .agg(
            success_rate=("success", "mean"),
            average_runtime=("runtime", "mean"),
            runtime_std=("runtime", "std"),
            average_cost=("cost", "mean"),
            cost_std=("cost", "std")
        )
        .reset_index()
    )

    summary["success_rate"] *= 100

    summary_path = (
        output_dir / "environment_complexity_summary.csv"
    )

    summary.to_csv(summary_path, index=False)

    # How often a random grid was unusable (some goal unreachable).
    cbs_rows = df[df["algorithm"] == "CBS"]
    unreachable = (
        cbs_rows.groupby(["obstacle_density", "agents"])
        .agg(
            valid=("trial", "count"),
            discarded=("discarded_unreachable", "sum")
        )
        .reset_index()
    )
    unreachable["unreachable_rate"] = (
        unreachable["discarded"]
        / (unreachable["discarded"] + unreachable["valid"])
    )
    unreachable.to_csv(
        output_dir / "environment_unreachable_rate.csv",
        index=False
    )
    print("\n===== SHARE OF RANDOM SCENARIOS WITH AN UNREACHABLE GOAL =====")
    print(unreachable.to_string(index=False))

    print("\n===== ENVIRONMENT COMPLEXITY RESULTS =====")
    print(summary.to_string(index=False))

    print("\nFiles saved:")
    print(raw_path)
    print(summary_path)


if __name__ == "__main__":
    main()
