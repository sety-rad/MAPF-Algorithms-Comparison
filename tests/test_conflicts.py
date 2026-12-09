
from environment.conflicts import (
    detect_conflict,
    get_position
)


def run_tests():
    print("\n===== CONFLICT TESTS =====")

    # Test 1: Vertex conflict
    path1 = [(0, 0), (0, 1), (0, 2)]
    path2 = [(1, 0), (0, 1), (1, 2)]

    conflict = detect_conflict(path1, path2)

    assert conflict is not None
    assert conflict["type"] == "vertex"
    assert conflict["time"] == 1
    print("PASS: Vertex conflict detection")

    # Test 2: Edge conflict
    path1 = [(0, 0), (0, 1)]
    path2 = [(0, 1), (0, 0)]

    conflict = detect_conflict(path1, path2)

    assert conflict is not None
    assert conflict["type"] == "edge"
    print("PASS: Edge conflict detection")

    # Test 3: No conflict
    path1 = [(0, 0), (0, 1)]
    path2 = [(1, 0), (1, 1)]

    conflict = detect_conflict(path1, path2)

    assert conflict is None
    print("PASS: No conflict detection")

    # Test 4: Agent stays at goal
    path = [(0, 0), (0, 1)]

    assert get_position(path, 5) == (0, 1)
    print("PASS: Goal persistence")

    # Test 5: Conflict after arrival
    path1 = [(0, 0), (0, 1)]
    path2 = [(1, 1), (0, 1), (0, 0)]

    conflict = detect_conflict(path1, path2)

    assert conflict is not None
    assert conflict["type"] == "vertex"
    print("PASS: Conflict after arrival")

    print("CONFLICT TESTS COMPLETED")


if __name__ == "__main__":
    run_tests()
