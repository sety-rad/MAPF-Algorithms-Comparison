
import time

from environment.grid import Grid
from environment.conflicts import detect_conflict
from algorithms.prioritized_planning import PrioritizedPlanning
from algorithms.cbs import CBS


def calculate_cost(paths):
    return sum(len(path) - 1 for path in paths)


def validate_paths(paths):
    if paths is None:
        return False

    for i in range(len(paths)):
        for j in range(i + 1, len(paths)):
            if detect_conflict(paths[i], paths[j]) is not None:
                return False

    return True


def run_experiment(name, planner, agents):

    print("\n" + "=" * 50)
    print(name)
    print("=" * 50)

    start_time = time.perf_counter()

    paths = planner.plan(agents)

    runtime = time.perf_counter() - start_time

    success = validate_paths(paths)

    print(f"Success: {success}")
    print(f"Runtime: {runtime:.6f} seconds")

    if success:

        total_cost = calculate_cost(paths)

        for agent, path in zip(agents, paths):
            print(f"\nAgent {agent['id']}")
            print("Path:", path)
            print("Cost:", len(path) - 1)

        print("\nTotal Path Cost:", total_cost)

    else:
        total_cost = None
        print("No valid solution found!")

    return {
        "algorithm": name,
        "success": success,
        "runtime": runtime,
        "cost": total_cost
    }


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
        {"id": 2, "start": (0, 7), "goal": (7, 0)},
        {"id": 3, "start": (7, 0), "goal": (0, 7)}
    ]

    pp = PrioritizedPlanning(grid)
    cbs = CBS(grid)

    results = []

    results.append(
        run_experiment(
            "Prioritized Planning",
            pp,
            agents
        )
    )

    results.append(
        run_experiment(
            "Conflict-Based Search (CBS)",
            cbs,
            agents
        )
    )

    print("\n" + "=" * 50)
    print("FINAL COMPARISON")
    print("=" * 50)

    for result in results:
        print(f"\n{result['algorithm']}")
        print("Success:", result["success"])
        print(f"Runtime: {result['runtime']:.6f}")

        if result["cost"] is not None:
            print("Total Cost:", result["cost"])


if __name__ == "__main__":
    main()
