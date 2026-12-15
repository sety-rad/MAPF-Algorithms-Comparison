
import heapq
import itertools

from algorithms.astar import AStar
from environment.conflicts import detect_conflict


class CBS:

    def __init__(self, grid, max_expansions=None):
        self.grid = grid
        self.astar = AStar(grid)

        # Optional cap on high-level node expansions. CBS is complete but
        # can take exponential time on hard instances; with a cap, plan()
        # returns None and `hit_limit` is set so callers can tell a
        # "gave up" result apart from a proven "no solution".
        self.max_expansions = max_expansions
        self.hit_limit = False

    def plan(self, agents):

        self.hit_limit = False
        expansions = 0

        root = {
            "constraints": [],
            "paths": [],
            "cost": 0
        }

        # Initial paths
        for agent in agents:

            path = self.astar.find_path(
                agent["start"],
                agent["goal"],
                []
            )

            if path is None:
                return None

            root["paths"].append(path)

        root["cost"] = sum(
            len(path) - 1
            for path in root["paths"]
        )

        counter = itertools.count()

        open_list = []

        heapq.heappush(
            open_list,
            (
                root["cost"],
                next(counter),
                root
            )
        )

        while open_list:

            _, _, node = heapq.heappop(open_list)

            expansions += 1

            if (
                self.max_expansions is not None
                and expansions > self.max_expansions
            ):
                self.hit_limit = True
                return None

            conflict_info = self.find_conflict(node["paths"])

            # No conflicts: solution found
            if conflict_info is None:
                return node["paths"]

            agent1, agent2, conflict = conflict_info

            # Create two child nodes
            for agent_index in [agent1, agent2]:

                child = {
                    "constraints": list(node["constraints"]),
                    "paths": list(node["paths"]),
                    "cost": 0
                }

                new_constraint = self.create_constraint(
                    agent_index,
                    conflict,
                    agent1
                )

                child["constraints"].append(new_constraint)

                agent = agents[agent_index]

                new_path = self.astar.find_path(
                    agent["start"],
                    agent["goal"],
                    [
                        c for c in child["constraints"]
                        if c["agent"] == agent_index
                    ]
                )

                if new_path is None:
                    continue

                child["paths"][agent_index] = new_path

                child["cost"] = sum(
                    len(path) - 1
                    for path in child["paths"]
                )

                heapq.heappush(
                    open_list,
                    (
                        child["cost"],
                        next(counter),
                        child
                    )
                )

        return None

    def find_conflict(self, paths):

        for i in range(len(paths)):
            for j in range(i + 1, len(paths)):

                conflict = detect_conflict(
                    paths[i],
                    paths[j]
                )

                if conflict is not None:
                    return i, j, conflict

        return None

    def create_constraint(
        self,
        agent_index,
        conflict,
        agent1
    ):

        if conflict["type"] == "vertex":

            return {
                "agent": agent_index,
                "type": "vertex",
                "position": conflict["position"],
                "time": conflict["time"]
            }

        if conflict["type"] == "edge":

            if agent_index == agent1:

                return {
                    "agent": agent_index,
                    "type": "edge",
                    "from": conflict["agent1_from"],
                    "to": conflict["agent1_to"],
                    "time": conflict["time"]
                }

            return {
                "agent": agent_index,
                "type": "edge",
                "from": conflict["agent2_from"],
                "to": conflict["agent2_to"],
                "time": conflict["time"]
            }
