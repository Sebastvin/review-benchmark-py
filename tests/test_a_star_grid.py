import unittest

from algorithms.a_star_grid import a_star_grid, find_char


class TestAStarGrid(unittest.TestCase):
    def test_finds_path(self) -> None:
        grid = [
            "###########",
            "#S..#....G#",
            "#..##.##..#",
            "#.....#...#",
            "###########",
        ]
        start = find_char(grid, "S")
        goal = find_char(grid, "G")

        res = a_star_grid(grid, start, goal)
        self.assertIsNotNone(res)
        assert res is not None
        self.assertEqual(res.path[0], start)
        self.assertEqual(res.path[-1], goal)
        self.assertGreater(res.cost, 0)

    def test_no_path_returns_none(self) -> None:
        grid = [
            "#####",
            "#S#G#",
            "#####",
        ]
        start = find_char(grid, "S")
        goal = find_char(grid, "G")

        self.assertIsNone(a_star_grid(grid, start, goal))


if __name__ == "__main__":
    unittest.main()
