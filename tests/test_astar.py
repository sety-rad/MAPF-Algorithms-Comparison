
from environment.grid import Grid
from algorithms.astar import AStar


def run_tests():
    print("\n===== A* TESTS =====")

    grid = Grid(5, 5)
    astar = AStar(grid)

    # Test 1: Basic path
    path = astar.find_path((0, 0), (4, 4))
    assert path is not None
    assert path[0] == (0, 0)
    assert path[-1] == (4, 4)
    print("PASS: Basic pathfinding")

    # Test 2: Obstacle avoidance
    grid = Grid(5, 5, {(0, 1)})
    astar = AStar(grid)
    path = astar.find_path((0, 0), (0, 2))
    assert path is not None
    assert (0, 1) not in path
    print("PASS: Obstacle avoidance")

    # Test 3: Vertex constraint
    grid = Grid(5, 5)
    astar = AStar(grid)

    constraints = [{
        "type": "vertex",
        "position": (0, 1),
        "time": 1
    }]

    path = astar.find_path(
        (0, 0), (0, 2), constraints
    )

    assert path is not None
    assert path[1] != (0, 1)
    print("PASS: Vertex constraint")

    # Test 4: Edge constraint
    constraints = [{
        "type": "edge",
        "from": (0, 0),
        "to": (0, 1),
        "time": 1
    }]

    path = astar.find_path(
        (0, 0), (0, 2), constraints
    )

    assert path is not None
    assert not (
        path[0] == (0, 0)
        and path[1] == (0, 1)
    )
    print("PASS: Edge constraint")

    # Test 5: Waiting action
    constraints = [{
        "type": "vertex",
        "position": (0, 1),
        "time": 1
    }]

    path = astar.find_path(
        (0, 0), (0, 2), constraints
    )

    assert path is not None
    assert path[0] == path[1]
    print("PASS: Waiting action")

    print("A* TESTS COMPLETED")


if __name__ == "__main__":
    run_tests()
