
import heapq


class AStar:

    def __init__(self, grid):
        self.grid = grid

    def heuristic(self, position, goal):
        return (
            abs(position[0] - goal[0])
            + abs(position[1] - goal[1])
        )

    def find_path(self, start, goal, constraints=None):

        if constraints is None:
            constraints = []

        if not self.grid.is_walkable(start):
            return None

        if not self.grid.is_walkable(goal):
            return None

        # Validate initial position
        if self.has_constraint(start, start, 0, constraints):
            return None

        max_constraint_time = max(
            (c["time"] for c in constraints),
            default=0
        )

        max_time = (
            max_constraint_time
            + self.grid.rows * self.grid.cols
        )

        start_state = (start, 0)

        open_list = [
            (
                self.heuristic(start, goal),
                0,
                start_state
            )
        ]

        came_from = {}
        g_score = {start_state: 0}

        while open_list:

            _, current_cost, current_state = heapq.heappop(
                open_list
            )

            position, current_time = current_state

            if current_cost != g_score[current_state]:
                continue

            # Goal test:
            # The agent must be able to stay at its goal forever.
            if position == goal:

                can_stay = True

                for constraint in constraints:

                    if (
                        constraint["type"] == "vertex"
                        and constraint["position"] == goal
                        and constraint["time"] > current_time
                    ):
                        can_stay = False
                        break

                    if (
                        constraint["type"] == "permanent_vertex"
                        and constraint["position"] == goal
                        and constraint["time"] >= current_time
                    ):
                        can_stay = False
                        break

                if can_stay:
                    return self.reconstruct_path(
                        came_from,
                        current_state
                    )

            if current_time >= max_time:
                continue

            next_time = current_time + 1

            neighbors = self.grid.get_neighbors(position)

            # Waiting action
            neighbors.append(position)

            for neighbor in neighbors:

                if self.has_constraint(
                    position,
                    neighbor,
                    next_time,
                    constraints
                ):
                    continue

                next_state = (neighbor, next_time)
                new_cost = current_cost + 1

                if (
                    next_state not in g_score
                    or new_cost < g_score[next_state]
                ):

                    g_score[next_state] = new_cost

                    priority = (
                        new_cost
                        + self.heuristic(neighbor, goal)
                    )

                    came_from[next_state] = current_state

                    heapq.heappush(
                        open_list,
                        (
                            priority,
                            new_cost,
                            next_state
                        )
                    )

        return None

    def has_constraint(
        self,
        current,
        next_position,
        next_time,
        constraints
    ):

        for constraint in constraints:

            constraint_type = constraint["type"]

            if constraint_type == "vertex":

                if (
                    constraint["time"] == next_time
                    and constraint["position"] == next_position
                ):
                    return True

            elif constraint_type == "permanent_vertex":

                if (
                    next_time >= constraint["time"]
                    and constraint["position"] == next_position
                ):
                    return True

            elif constraint_type == "edge":

                if (
                    constraint["time"] == next_time
                    and constraint["from"] == current
                    and constraint["to"] == next_position
                ):
                    return True

        return False

    def reconstruct_path(self, came_from, current_state):

        path = [current_state[0]]

        while current_state in came_from:

            current_state = came_from[current_state]
            path.append(current_state[0])

        return path[::-1]
