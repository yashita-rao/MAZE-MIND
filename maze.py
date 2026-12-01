
import random


# Maze cell types
WALL = 1
NORMAL = 0
SAND = 2
MUD = 3


def generate_maze(
    rows=21,
    cols=31,
    loop_probability=0.08,
    terrain_probability=0.12,
    seed=None
):
    """
    Generate a connected random maze using
    Randomized Depth-First Search (DFS).

    Returns:
        grid: 2D maze
        start: starting position
        goal: destination position
    """

    if rows < 5 or cols < 5:
        raise ValueError("Maze dimensions must be at least 5.")

    if rows % 2 == 0 or cols % 2 == 0:
        raise ValueError("Maze dimensions must be odd numbers.")

    if not 0 <= loop_probability <= 1:
        raise ValueError("Loop probability must be between 0 and 1.")

    if not 0 <= terrain_probability <= 1:
        raise ValueError("Terrain probability must be between 0 and 1.")

    rng = random.Random(seed)

    # Begin with every cell as a wall
    grid = [
        [WALL for _ in range(cols)]
        for _ in range(rows)
    ]

    start = (1, 1)
    goal = (rows - 2, cols - 2)

    # Open the starting cell
    grid[start[0]][start[1]] = NORMAL

    # Directions move two cells at a time
    directions = [
        (-2, 0),
        (2, 0),
        (0, -2),
        (0, 2)
    ]

    # Stack for iterative DFS
    stack = [start]

    while stack:

        current_row, current_col = stack[-1]

        possible_moves = []

        # Find unvisited cells two steps away
        for dr, dc in directions:

            nr = current_row + dr
            nc = current_col + dc

            if (
                1 <= nr < rows - 1
                and 1 <= nc < cols - 1
                and grid[nr][nc] == WALL
            ):
                possible_moves.append((nr, nc, dr, dc))

        if possible_moves:

            # Randomly select an unexplored direction
            nr, nc, dr, dc = rng.choice(possible_moves)

            # Remove the wall between current and next cell
            wall_row = current_row + dr // 2
            wall_col = current_col + dc // 2

            grid[wall_row][wall_col] = NORMAL
            grid[nr][nc] = NORMAL

            # Continue from the newly discovered cell
            stack.append((nr, nc))

        else:

            # Backtrack when no unexplored direction exists
            stack.pop()

    # Open additional walls to create alternative routes
    for r in range(1, rows - 1):
        for c in range(1, cols - 1):

            if grid[r][c] != WALL:
                continue

            horizontal_open = (
                c > 1
                and c < cols - 2
                and grid[r][c - 1] != WALL
                and grid[r][c + 1] != WALL
            )

            vertical_open = (
                r > 1
                and r < rows - 2
                and grid[r - 1][c] != WALL
                and grid[r + 1][c] != WALL
            )

            if (
                (horizontal_open or vertical_open)
                and rng.random() < loop_probability
            ):
                grid[r][c] = NORMAL

    # Add weighted terrain to open cells
    for r in range(1, rows - 1):
        for c in range(1, cols - 1):

            if (r, c) in (start, goal):
                continue

            if grid[r][c] == NORMAL:

                if rng.random() < terrain_probability:

                    # Randomly select sand or mud
                    grid[r][c] = rng.choice([SAND, MUD])

    return grid, start, goal


def print_maze(grid, start, goal):
    """Print a text representation of the maze."""

    symbols = {
        WALL: "██",
        NORMAL: "  ",
        SAND: "SS",
        MUD: "MM"
    }

    for r, row in enumerate(grid):

        line = ""

        for c, cell in enumerate(row):

            if (r, c) == start:
                line += "ST"

            elif (r, c) == goal:
                line += "GO"

            else:
                line += symbols[cell]

        print(line)
