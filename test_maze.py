
from maze import generate_maze, print_maze

# Generate a random maze
grid, start, goal = generate_maze(
    rows=21,
    cols=31
)

print("MAZE MIND - RANDOM MAZE")
print("Starting point:", start)
print("Destination:", goal)

print("\nGenerated Maze:\n")

print_maze(grid, start, goal)

print("\nMaze dimensions:")
print(len(grid), "rows x", len(grid[0]), "columns")
