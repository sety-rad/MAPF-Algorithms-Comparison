class Grid:
    def __init__(self, rows, cols, obstacles=None):
        self.rows = rows
        self.cols = cols
        self.obstacles = set(obstacles) if obstacles else set()

    def is_valid(self, position):
        row, col = position

        return (
            0 <= row < self.rows
            and 0 <= col < self.cols
        )

    def is_obstacle(self, position):
        return position in self.obstacles

    def is_walkable(self, position):
        return (
            self.is_valid(position)
            and not self.is_obstacle(position)
        )

    def get_neighbors(self, position):
        row, col = position

        possible_moves = [
            (row - 1, col),  # Up
            (row + 1, col),  # Down
            (row, col - 1),  # Left
            (row, col + 1),  # Right
        ]

        return [
            neighbor
            for neighbor in possible_moves
            if self.is_walkable(neighbor)
        ]

    def display(self):
        for row in range(self.rows):
            line = ""

            for col in range(self.cols):
                if (row, col) in self.obstacles:
                    line += "# "
                else:
                    line += ". "

            print(line)

        print()