
from maze import generate_maze
from algorithms import solve_maze

# Generate a random maze
grid, start, goal = generate_maze(
    rows=21,
    cols=31,
    loop_probability=0.08,
    terrain_probability=0.12,
    seed=42
)

print("=" * 55)
print("             MAZE MIND - AI AGENT TEST")
print("=" * 55)

print("Maze size:", len(grid), "x", len(grid[0]))
print("Start:", start)
print("Goal:", goal)

algorithms = [
    "BFS",
    "DFS",
    "Dijkstra",
    "Greedy Best-First",
    "A*"
]

results = []

for algorithm in algorithms:

    result = solve_maze(
        grid,
        start,
        goal,
        algorithm
    )

    results.append(result)

    print("\nAlgorithm:", algorithm)
    print("Destination reached:", result["found"])
    print("Path length:", result["path_length"])
    print("Path cost:", result["path_cost"])
    print("Nodes explored:", result["nodes_explored"])
    print(
        "Execution time:",
        round(result["execution_time_ms"], 4),
        "ms"
    )

print("\n" + "=" * 55)
print("             ALGORITHM COMPARISON")
print("=" * 55)

print(
    f"{'Algorithm':<22}"
    f"{'Nodes':<10}"
    f"{'Length':<10}"
    f"{'Cost':<10}"
)

for result in results:

    print(
        f"{result['algorithm']:<22}"
        f"{result['nodes_explored']:<10}"
        f"{result['path_length']:<10}"
        f"{result['path_cost']:<10}"
    )

print("\nIntegration test completed!")
