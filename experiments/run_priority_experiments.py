
import csv
import time
import statistics

from environment.grid import Grid
from algorithms.prioritized_planning import PrioritizedPlanning
from experiments.priority_strategies import get_priority_order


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

    agents = [
        {"id": 1, "start": (0, 0), "goal": (7, 7)},
        {"id": 2, "start": (0, 7), "goal": (3, 0)},
        {"id": 3, "start": (7, 0), "goal": (0, 4)}
    ]

    planner = PrioritizedPlanning(grid)

    strategies = [
        "random",
        "shortest_first",
        "longest_first"
    ]

    num_runs = 30
    all_results = []

    for strategy in strategies:

        runtimes = []
        costs = []
        successes = 0

        print("\nRunning:", strategy)

        for seed in range(num_runs):

            ordered_agents = get_priority_order(
                agents,
                strategy,
                seed=seed
            )

            start = time.perf_counter()

            paths = planner.plan(ordered_agents)

            runtime = time.perf_counter() - start

            runtimes.append(runtime)

            if paths is not None:

                successes += 1

                total_cost = sum(
                    len(path) - 1 for path in paths
                )

                costs.append(total_cost)

            else:
                total_cost = None

            all_results.append({
                "strategy": strategy,
                "seed": seed,
                "agent_order": "-".join(
                    str(a["id"]) for a in ordered_agents
                ),
                "success": paths is not None,
                "runtime": runtime,
                "total_cost": total_cost
            })

        success_rate = successes / num_runs * 100

        avg_runtime = statistics.mean(runtimes)

        runtime_std = statistics.pstdev(runtimes)

        avg_cost = (
            statistics.mean(costs)
            if costs else None
        )

        cost_std = (
            statistics.pstdev(costs)
            if costs else None
        )

        print("\nResults:", strategy)
        print(f"Success Rate: {success_rate:.2f}%")
        print(f"Average Runtime: {avg_runtime:.6f} seconds")
        print(f"Runtime Std: {runtime_std:.6f} seconds")
        print(f"Average Path Cost: {avg_cost}")
        print(f"Path Cost Std: {cost_std}")

    # Save individual experiment results
    with open(
        "experiments/priority_results.csv",
        "w",
        newline=""
    ) as file:

        fieldnames = [
            "strategy",
            "seed",
            "agent_order",
            "success",
            "runtime",
            "total_cost"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(all_results)

    print("\nResults saved to priority_results.csv")


if __name__ == "__main__":
    main()
