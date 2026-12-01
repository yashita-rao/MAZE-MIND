import unittest
from algorithms import ALGORITHMS, solve_maze


class MazeEdgeCaseTests(unittest.TestCase):

    def test_start_equals_goal(self):
        for name in ALGORITHMS:
            result = solve_maze(
                [[0]], (0, 0), (0, 0), name
            )
            self.assertTrue(result["found"])
            self.assertEqual(result["path"], [(0, 0)])
            self.assertEqual(result["path_cost"], 0)

    def test_unreachable_goal(self):
        grid = [
            [0, 1, 0],
            [1, 1, 1],
            [0, 1, 0]
        ]
        for name in ALGORITHMS:
            result = solve_maze(
                grid, (0, 0), (2, 2), name
            )
            self.assertFalse(result["found"])
            self.assertEqual(result["path"], [])

    def test_one_row_corridor(self):
        grid = [[0, 0, 2, 0, 3]]
        for name in ALGORITHMS:
            result = solve_maze(
                grid, (0, 0), (0, 4), name
            )
            self.assertTrue(result["found"])

    def test_invalid_start(self):
        with self.assertRaises(ValueError):
            solve_maze([[1, 0]], (0, 0), (0, 1), "BFS")

    def test_invalid_goal(self):
        with self.assertRaises(ValueError):
            solve_maze([[0, 0]], (0, 0), (2, 2), "BFS")

    def test_empty_maze(self):
        with self.assertRaises(ValueError):
            solve_maze([], (0, 0), (0, 0), "BFS")

    def test_non_rectangular_maze(self):
        with self.assertRaises(ValueError):
            solve_maze([[0, 0], [0]], (0, 0), (1, 0), "BFS")

    def test_unknown_algorithm(self):
        with self.assertRaises(ValueError):
            solve_maze([[0, 0]], (0, 0), (0, 1), "Unknown")

    def test_invalid_terrain(self):
        with self.assertRaises(ValueError):
            solve_maze([[0, 4]], (0, 0), (0, 1), "BFS")


if __name__ == "__main__":
    unittest.main(verbosity=2)