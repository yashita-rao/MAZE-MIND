
import heapq
import time
from collections import deque
from itertools import count


# Movement: Up, Down, Left, Right
DIRECTIONS = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]


# Terrain costs
TERRAIN_COSTS = {
    0: 1,  # Normal ground
    2: 3,  # Sand
    3: 5   # Mud
}


def is_valid(grid, row, col):
    """Check whether a cell is inside the maze and not a wall."""
    return (
        0 <= row < len(grid)
        and 0 <= col < len(grid[0])
        and grid[row][col] != 1
    )


def get_neighbors(grid, position):
    """Return all valid neighboring cells."""
    row, col = position
    neighbors = []

    for dr, dc in DIRECTIONS:
        nr, nc = row + dr, col + dc

        if is_valid(grid, nr, nc):
            neighbors.append((nr, nc))

    return neighbors


def heuristic(a, b):
    """Manhattan distance used by heuristic search algorithms."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def reconstruct_path(parent, start, goal):
    """Reconstruct the path from goal back to start."""
    if goal != start and goal not in parent:
        return []

    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()
    return path


def calculate_path_cost(grid, path):
    """Calculate the total cost of travelling along a path."""
    if not path:
        return 0

    return sum(
        TERRAIN_COSTS[grid[row][col]]
        for row, col in path[1:]
    )



# --------------------------------------------------
# 1. BREADTH-FIRST SEARCH (BFS)
# --------------------------------------------------

def bfs(grid, start, goal, on_step=None):

    queue = deque([start])
    visited = {start}
    parent = {start: None}
    explored = []

    while queue:

        current = queue.popleft()
        explored.append(current)

        report_step(
            on_step, "BFS", current, explored, queue,
            "Removing the oldest cell from the FIFO queue.",
            {"queue_size": len(queue)}
        )

        if current == goal:
            break

        for neighbor in get_neighbors(grid, current):

            if neighbor not in visited:

                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

                report_step(
                    on_step, "BFS", current, explored, queue,
                    f"Adding neighbour {neighbor} to the queue.",
                    {"new_neighbor": neighbor}
                )

    return reconstruct_path(parent, start, goal), explored


def report_step(
    on_step,
    algorithm,
    current,
    explored,
    frontier,
    message,
    details=None
):
    """Send the current search state to the live visualizer."""

    if on_step is None:
        return

    on_step({
        "algorithm": algorithm,
        "current": current,
        "explored": explored.copy(),
        "frontier": list(frontier),
        "message": message,
        "details": details or {}
    })


# --------------------------------------------------
# 2. DEPTH-FIRST SEARCH (DFS)
# --------------------------------------------------

def dfs(grid, start, goal, on_step=None):

    stack = [start]
    visited = {start}
    parent = {start: None}
    explored = []

    while stack:

        current = stack.pop()
        explored.append(current)

        report_step(
            on_step, "DFS", current, explored, stack,
            "Popping the newest cell from the LIFO stack.",
            {"stack_size": len(stack)}
        )

        if current == goal:
            break

        for neighbor in get_neighbors(grid, current):

            if neighbor not in visited:

                visited.add(neighbor)
                parent[neighbor] = current
                stack.append(neighbor)

                report_step(
                    on_step, "DFS", current, explored, stack,
                    f"Pushing neighbour {neighbor} onto the stack.",
                    {"new_neighbor": neighbor}
                )

    return reconstruct_path(parent, start, goal), explored


# --------------------------------------------------
# 3. DIJKSTRA'S ALGORITHM
# --------------------------------------------------

def dijkstra(grid, start, goal, on_step=None):

    serial = count()
    priority_queue = [(0, next(serial), start)]

    distance = {start: 0}
    parent = {start: None}
    explored = []

    while priority_queue:

        cost, _, current = heapq.heappop(priority_queue)

        if cost != distance.get(current):
            continue

        explored.append(current)

        report_step(
            on_step, "Dijkstra", current, explored,
            [item[2] for item in priority_queue],
            "Selecting the cell with the lowest accumulated cost.",
            {"g": cost}
        )

        if current == goal:
            break

        for neighbor in get_neighbors(grid, current):

            nr, nc = neighbor
            new_cost = cost + TERRAIN_COSTS[grid[nr][nc]]

            if new_cost < distance.get(neighbor, float("inf")):

                distance[neighbor] = new_cost
                parent[neighbor] = current

                heapq.heappush(
                    priority_queue,
                    (new_cost, next(serial), neighbor)
                )

                report_step(
                    on_step, "Dijkstra", current, explored,
                    [item[2] for item in priority_queue],
                    f"Updating the cost of neighbour {neighbor}.",
                    {"g": new_cost, "new_neighbor": neighbor}
                )

    return reconstruct_path(parent, start, goal), explored


# --------------------------------------------------
# 4. GREEDY BEST-FIRST SEARCH
# --------------------------------------------------

def greedy_best_first(grid, start, goal, on_step=None):

    serial = count()

    priority_queue = [
        (heuristic(start, goal), next(serial), start)
    ]

    visited = {start}
    parent = {start: None}
    explored = []

    while priority_queue:

        h_value, _, current = heapq.heappop(priority_queue)
        explored.append(current)

        report_step(
            on_step, "Greedy Best-First", current,
            explored, [item[2] for item in priority_queue],
            "Selecting the cell with the lowest heuristic value.",
            {"h": h_value}
        )

        if current == goal:
            break

        for neighbor in get_neighbors(grid, current):

            if neighbor not in visited:

                visited.add(neighbor)
                parent[neighbor] = current

                neighbor_h = heuristic(neighbor, goal)

                heapq.heappush(
                    priority_queue,
                    (neighbor_h, next(serial), neighbor)
                )

                report_step(
                    on_step, "Greedy Best-First", current,
                    explored, [item[2] for item in priority_queue],
                    f"Adding neighbour {neighbor} using its heuristic.",
                    {"h": neighbor_h, "new_neighbor": neighbor}
                )

    return reconstruct_path(parent, start, goal), explored


# --------------------------------------------------
# 5. A* SEARCH
# --------------------------------------------------

def astar(grid, start, goal, on_step=None):
    """Run A* and record its decision values."""

    serial = count()
    start_h = heuristic(start, goal)

    priority_queue = [
        (start_h, next(serial), 0, start)
    ]

    g_score = {start: 0}
    parent = {start: None}
    explored = []
    decision_trace = []

    while priority_queue:

        f_value, _, queued_g, current = heapq.heappop(
            priority_queue
        )

        if queued_g != g_score.get(current):
            continue

        current_g = g_score[current]
        current_h = heuristic(current, goal)

        explored.append(current)

        decision_trace.append({
            "row": current[0],
            "col": current[1],
            "g": current_g,
            "h": current_h,
            "f": current_g + current_h
        })

        report_step(
            on_step, "A*", current, explored,
            [item[3] for item in priority_queue],
            "Selecting the cell with the lowest f(n) = g(n) + h(n).",
            {
                "g": current_g,
                "h": current_h,
                "f": current_g + current_h
            }
        )

        if current == goal:
            break

        for neighbor in get_neighbors(grid, current):

            nr, nc = neighbor

            movement_cost = TERRAIN_COSTS[grid[nr][nc]]
            tentative_g = current_g + movement_cost

            if tentative_g < g_score.get(
                neighbor, float("inf")
            ):

                g_score[neighbor] = tentative_g
                parent[neighbor] = current

                neighbor_h = heuristic(neighbor, goal)
                neighbor_f = tentative_g + neighbor_h

                heapq.heappush(
                    priority_queue,
                    (
                        neighbor_f,
                        next(serial),
                        tentative_g,
                        neighbor
                    )
                )

                report_step(
                    on_step, "A*", current, explored,
                    [item[3] for item in priority_queue],
                    f"Updating neighbour {neighbor} with a new f-score.",
                    {
                        "g": tentative_g,
                        "h": neighbor_h,
                        "f": neighbor_f,
                        "new_neighbor": neighbor
                    }
                )

    path = reconstruct_path(parent, start, goal)

    return path, explored, decision_trace



# --------------------------------------------------
# MAIN AGENT INTERFACE
# --------------------------------------------------

ALGORITHMS = {
    "BFS": bfs,
    "DFS": dfs,
    "Dijkstra": dijkstra,
    "Greedy Best-First": greedy_best_first,
    "A*": astar
}



def solve_maze(grid, start, goal, algorithm, on_step=None):
    """Run the selected AI algorithm and return its results."""

    # 1. Validate the maze
    if not grid or not grid[0]:
        raise ValueError("Maze cannot be empty.")

    if any(len(row) != len(grid[0]) for row in grid):
        raise ValueError("Maze must be rectangular.")

    # 2. Validate cell values
    valid_cells = {0, 1, 2, 3}

    if any(cell not in valid_cells for row in grid for cell in row):
        raise ValueError("Maze contains an invalid cell value.")

    # 3. Validate start and goal positions
    def valid_position(position):
        return (
            isinstance(position, (tuple, list))
            and len(position) == 2
            and all(
                isinstance(value, int) and not isinstance(value, bool)
                for value in position
            )
            and is_valid(grid, *position)
        )

    if not valid_position(start):
        raise ValueError("Starting position is invalid.")

    if not valid_position(goal):
        raise ValueError("Destination position is invalid.")

    # 4. Validate algorithm
    if algorithm not in ALGORITHMS:
        raise ValueError("Unknown algorithm.")

    # 5. Run the selected algorithm
    start_time = time.perf_counter()

    if algorithm == "A*":
        path, explored, decision_trace = astar(grid, start, goal)
    else:
        path, explored = ALGORITHMS[algorithm](grid, start, goal)
        decision_trace = []

    execution_time = (time.perf_counter() - start_time) * 1000

    # 6. Calculate optimality
    optimal = (
        algorithm in ("Dijkstra", "A*")
        or (
            algorithm == "BFS"
            and len({
                TERRAIN_COSTS[cell]
                for row in grid
                for cell in row
                if cell != 1
            }) == 1
        )
    )

    # 7. Return results
    return {
        "algorithm": algorithm,
        "found": bool(path),
        "path": path,
        "explored": explored,
        "path_length": len(path) - 1 if path else 0,
        "path_cost": calculate_path_cost(grid, path),
        "nodes_explored": len(explored),
        "execution_time_ms": execution_time,
        "decision_trace": decision_trace,
        "optimal": optimal
    }
