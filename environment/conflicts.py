
def get_position(path, time):
    """
    Return agent position at a given time.
    If the agent has reached its goal,
    it stays there.
    """
    if time < len(path):
        return path[time]

    return path[-1]


def detect_conflict(path1, path2):
    """
    Detect the first conflict between two agents.

    Types:
    1. Vertex Conflict
    2. Edge Conflict

    Returns a dictionary or None.
    """

    max_time = max(len(path1), len(path2))

    for time in range(max_time):

        pos1 = get_position(path1, time)
        pos2 = get_position(path2, time)

        # Vertex Conflict
        if pos1 == pos2:
            return {
                "type": "vertex",
                "time": time,
                "position": pos1
            }

        # Edge Conflict
        if time > 0:

            prev1 = get_position(path1, time - 1)
            prev2 = get_position(path2, time - 1)

            if prev1 == pos2 and prev2 == pos1:
                return {
                    "type": "edge",
                    "time": time,
                    "agent1_from": prev1,
                    "agent1_to": pos1,
                    "agent2_from": prev2,
                    "agent2_to": pos2
                }

    return None
