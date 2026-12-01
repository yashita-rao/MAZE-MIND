# MAZE MIND - Intelligent AI Maze Solver

MAZE MIND is an interactive Python and Streamlit application that generates random mazes and compares five classical AI search algorithms. It provides live search visualization, animated AI agent movement, and performance analysis.

## Features

- Random maze generation using randomized Depth-First Search.
- Five AI pathfinding algorithms:
  - Breadth-First Search (BFS)
  - Depth-First Search (DFS)
  - Dijkstra's Algorithm
  - Greedy Best-First Search
  - A* Search
- Live search animation showing explored cells and the currently selected cell.
- AI robot visualization during exploration and final path traversal.
- Algorithm Battle to compare all five algorithms on the same maze.
- Weighted terrain:
  - Normal ground: movement cost 1
  - Sand: movement cost 3
  - Mud: movement cost 5
  - Wall: blocked
- Four-directional movement: up, down, left, and right.
- A* decision explanation using g(n), h(n), and f(n).
- Performance comparison using:
  - Nodes explored
  - Path length
  - Path cost
  - Execution time

## Technologies Used

- Python 3.11
- Streamlit 1.67.0
- HTML and CSS for maze visualization
- Python standard libraries:
  - heapq
  - time
  - collections
  - itertools
  - random

The project does not require NumPy or Matplotlib.

## Project Structure

```text
MAZE_MIND/
|
|-- app.py
|-- algorithms.py
|-- maze.py
|
|-- test_algorithms.py
|-- test_maze.py
|-- test_integration.py
|-- test_edge_cases.py
|
|-- README.md
|-- requirements.txt
|-- .gitignore
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd MAZE_MIND
```

Replace YOUR_GITHUB_REPOSITORY_URL with the actual GitHub repository URL.

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks script activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Run the Application

Execute:

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

## How to Use

1. Open MAZE MIND in your browser.
2. Select one of the five AI algorithms.
3. Adjust maze dimensions and generation probabilities in the sidebar if required.
4. Click Generate New Maze to create a new environment.
5. Click Run Selected Algorithm to watch the selected algorithm explore the maze.
6. Click Run Algorithm Battle to watch all five algorithms solve the same maze sequentially.
7. Observe the final path and performance metrics.
8. Select A* to inspect its decision trace and search calculations.

## Algorithms Explained

| Algorithm | Strategy | Optimality |
|---|---|---|
| BFS | Explores using a FIFO queue | Shortest number of moves; minimum cost only when traversable costs are equal |
| DFS | Explores using a LIFO stack | Not guaranteed |
| Dijkstra | Selects the lowest accumulated path cost | Optimal for non-negative movement costs |
| Greedy Best-First | Selects the lowest heuristic estimate | Not guaranteed |
| A* | Combines actual cost and estimated remaining cost | Optimal with the implemented admissible heuristic |

### A* Search

A* uses three values:

- g(n): Actual cost from the start to the current cell.
- h(n): Estimated remaining distance to the goal.
- f(n): Combined evaluation score.

Formula:

```text
f(n) = g(n) + h(n)
```

The application uses Manhattan distance:

```text
h(n) = |current_row - goal_row| + |current_col - goal_col|
```

Since movement is restricted to four directions and every traversable move costs at least 1, this heuristic does not overestimate the remaining travel cost.

## Terrain Encoding

| Value | Terrain | Movement Cost |
|---|---|---:|
| 0 | Normal ground | 1 |
| 1 | Wall | Blocked |
| 2 | Sand | 3 |
| 3 | Mud | 5 |

The path cost is calculated by adding the terrain costs of the cells entered after leaving the starting cell.

## Testing

The project includes four test programs.

Run them individually:

```bash
python test_algorithms.py
python test_maze.py
python test_integration.py
python test_edge_cases.py
```

The tests cover:

- Individual algorithm functionality.
- Maze generation.
- Integration of maze generation and pathfinding.
- Edge cases such as empty mazes, invalid positions, unreachable destinations, and start equal to goal.

## Performance Metrics

- Nodes Explored: Number of cells processed by the search algorithm.
- Path Length: Number of moves in the returned path, excluding the starting cell.
- Path Cost: Total terrain cost of the returned path.
- Execution Time: Algorithm execution time measured in milliseconds.

Execution time may vary depending on maze size, system performance, and system load.

## Important Notes

- BFS prioritizes the minimum number of moves, not necessarily the minimum weighted terrain cost.
- DFS and Greedy Best-First Search do not guarantee an optimal solution.
- Dijkstra and A* find minimum-cost paths under the implemented movement assumptions.
- Random maze generation can produce different results on each run.
- MAZE MIND demonstrates classical AI search techniques; it is not a machine-learning model.

## Project Objective

The objective of MAZE MIND is to demonstrate how different artificial intelligence search strategies explore an environment, find paths, and compare their performance.

The application provides an interactive environment for understanding uninformed search, cost-based search, and heuristic search through live visualization and measurable results.

**Project:** MAZE MIND - Intelligent AI Maze Solver  
**Module:** Artificial Intelligence  
**Technology:** Python and Streamlit
