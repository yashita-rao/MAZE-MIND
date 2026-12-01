
from algorithms import solve_maze

# 0 = Open path
# 1 = Wall
# 2 = Sand
# 3 = Mud

maze = [
    [0, 0, 1, 0, 0],
    [1, 0, 1, 0, 1],
    [0, 0, 0, 2, 0],
    [0, 1, 1, 0, 0],
    [0, 0, 0, 0, 0]
]

start = (0, 0)
goal = (4, 4)

algorithms = [
    "BFS",
    "DFS",
    "Dijkstra",
    "Greedy Best-First",
    "A*"
]

for algorithm in algorithms:
    result = solve_maze(maze, start, goal, algorithm)

    print("\nAlgorithm:", algorithm)
    print("Destination reached:", result["found"])
    print("Path:", result["path"])
    print("Path length:", result["path_length"])
    print("Path cost:", result["path_cost"])
    print("Nodes explored:", result["nodes_explored"])
    print("Execution time:", round(result["execution_time_ms"], 4), "ms")
