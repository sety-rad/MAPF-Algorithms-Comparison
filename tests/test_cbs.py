
from environment.grid import Grid
from environment.conflicts import detect_conflict
from algorithms.cbs import CBS


def validate_paths(paths):
    if paths is None:
        return False

    for i in range(len(paths)):
        for j in range(i + 1, len(paths)):
            if detect_conflict(paths[i], paths[j]) is not None:
                return False

    return True


def run_tests():
    print("\n===== CBS TESTS =====")

    # Test 1: Basic two-agent planning
    grid = Grid(5, 5)

    agents = [
        {"start": (0, 0), "goal": (0, 2)},
        {"start": (1, 1), "goal": (1, 3)}
    ]

    paths = CBS(grid).plan(agents)

    assert paths is not None
    assert validate_paths(paths)
    print("PASS: Basic CBS planning")

    # Test 2: Vertex conflict scenario
    agents = [
        {"start": (1, 0), "goal": (1, 2)},
        {"start": (0, 1), "goal": (2, 1)}
    ]

    paths = CBS(grid).plan(agents)

    assert paths is not None
    assert validate_paths(paths)
    print("PASS: Vertex conflict resolution")

    # Test 3: Edge conflict scenario
    agents = [
        {"start": (2, 1), "goal": (2, 2)},
        {"start": (2, 2), "goal": (2, 1)}
    ]

    paths = CBS(grid).plan(agents)

    assert paths is not None
    assert validate_paths(paths)
    print("PASS: Edge conflict resolution")

    # Test 4: Impossible scenario
    small_grid = Grid(
        3, 3,
        {
            (0, 1), (1, 0), (1, 2), (2, 1)
        }
    )

    agents = [
        {"start": (0, 0), "goal": (2, 2)}
    ]

    paths = CBS(small_grid).plan(agents)

    assert paths is None
    print("PASS: Impossible scenario")

    print("CBS TESTS COMPLETED")


if __name__ == "__main__":
    run_tests()
