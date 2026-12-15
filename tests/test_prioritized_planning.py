
from environment.grid import Grid
from environment.conflicts import detect_conflict
from algorithms.prioritized_planning import PrioritizedPlanning


def validate_paths(paths):
    if paths is None:
        return False

    for i in range(len(paths)):
        for j in range(i + 1, len(paths)):
            if detect_conflict(paths[i], paths[j]) is not None:
                return False

    return True


def run_tests():
    print("\n===== PRIORITIZED PLANNING TESTS =====")

    grid = Grid(5, 5)

    # Test 1: Basic planning
    agents = [
        {"start": (0, 0), "goal": (0, 2)},
        {"start": (1, 0), "goal": (1, 2)}
    ]

    paths = PrioritizedPlanning(grid).plan(agents)

    assert paths is not None
    assert validate_paths(paths)
    print("PASS: Basic planning")

    # Test 2: Shared destination
    agents = [
        {"start": (0, 0), "goal": (2, 2)},
        {"start": (0, 4), "goal": (2, 2)}
    ]

    paths = PrioritizedPlanning(grid).plan(agents)

    assert paths is None
    print("PASS: Shared destination rejection")

    # Test 3: Same start position
    agents = [
        {"start": (0, 0), "goal": (1, 0)},
        {"start": (0, 0), "goal": (2, 0)}
    ]

    paths = PrioritizedPlanning(grid).plan(agents)

    assert paths is None
    print("PASS: Same start conflict rejection")

    # Test 4: Obstacle avoidance
    obstacle_grid = Grid(
        5, 5,
        {(1, 1), (1, 2), (1, 3)}
    )

    agents = [
        {"start": (1, 0), "goal": (1, 4)}
    ]

    paths = PrioritizedPlanning(
        obstacle_grid
    ).plan(agents)

    assert paths is not None
    assert validate_paths(paths)
    print("PASS: Obstacle avoidance")

    print("PRIORITIZED PLANNING TESTS COMPLETED")


if __name__ == "__main__":
    run_tests()
