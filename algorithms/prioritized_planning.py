
from algorithms.astar import AStar


class PrioritizedPlanning:

    def __init__(self, grid):
        self.grid = grid
        self.astar = AStar(grid)

    def plan(self, agents):

        paths = []

        for agent in agents:

            start = agent["start"]
            goal = agent["goal"]

            constraints = []

            # Constraints from previously planned agents
            for previous_path in paths:

                # Reserve all positions along the path
                for time, position in enumerate(previous_path):

                    constraints.append({
                        "type": "vertex",
                        "position": position,
                        "time": time
                    })

                    if time > 0:

                        constraints.append({
                            "type": "edge",
                            "from": previous_path[time],
                            "to": previous_path[time - 1],
                            "time": time
                        })

                # Permanently reserve the previous agent's goal
                constraints.append({
                    "type": "permanent_vertex",
                    "position": previous_path[-1],
                    "time": len(previous_path) - 1
                })

            # Plan current agent
            path = self.astar.find_path(
                start,
                goal,
                constraints
            )

            if path is None:
                return None

            paths.append(path)

        return paths
