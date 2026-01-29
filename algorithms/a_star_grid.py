"""A* pathfinding on a 2D grid.

This implementation is intentionally small and dependency-free.

Grid representation:
- Use a list of strings, where '#' is a wall and any other char is walkable.
- Coordinates are (row, col) tuples, 0-based.
"""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
import heapq
from typing import Callable, TypeAlias


Coord: TypeAlias = tuple[int, int]


@dataclass(frozen=True)
class PathResult:
    path: list[Coord]
    cost: int
    visited: int


def manhattan(a: Coord, b: Coord) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def neighbors_4(pos: Coord) -> Iterable[Coord]:
    r, c = pos
    yield r - 1, c
    yield r + 1, c
    yield r, c - 1
    yield r, c + 1


def is_walkable_ascii(grid: list[str], pos: Coord) -> bool:
    r, c = pos
    if r < 0 or c < 0:
        return False
    if r >= len(grid) or c >= len(grid[r]):
        return False
    return grid[r][c] != "#"


def a_star_grid(
    grid: list[str],
    start: Coord,
    goal: Coord,
    *,
    is_walkable: Callable[[list[str], Coord], bool] = is_walkable_ascii,
    heuristic: Callable[[Coord, Coord], int] = manhattan,
) -> PathResult | None:
    """Return shortest path from start to goal, or None if no path exists.

    Movement cost is 1 per step (4-directional).
    """
    if not is_walkable(grid, start) or not is_walkable(grid, goal):
        return None

    open_heap: list[tuple[int, int, Coord]] = []
    counter = 0

    g_score: dict[Coord, int] = {start: 0}
    came_from: dict[Coord, Coord] = {}
    closed: set[Coord] = set()

    heapq.heappush(open_heap, (heuristic(start, goal), counter, start))
    visited = 0

    while open_heap:
        _, _, current = heapq.heappop(open_heap)
        if current in closed:
            continue
        visited += 1

        if current == goal:
            path = _reconstruct_path(came_from, current)
            return PathResult(path=path, cost=g_score[current], visited=visited)

        closed.add(current)
        base_g = g_score[current]

        for nxt in neighbors_4(current):
            if nxt in closed:
                continue
            if not is_walkable(grid, nxt):
                continue

            tentative_g = base_g + 1
            prev_g = g_score.get(nxt)
            if prev_g is not None and tentative_g >= prev_g:
                continue

            came_from[nxt] = current
            g_score[nxt] = tentative_g
            counter += 1
            f = tentative_g + heuristic(nxt, goal)
            heapq.heappush(open_heap, (f, counter, nxt))

    return None


def _reconstruct_path(came_from: dict[Coord, Coord], current: Coord) -> list[Coord]:
    out = [current]
    while current in came_from:
        current = came_from[current]
        out.append(current)
    out.reverse()
    return out


def find_char(grid: list[str], ch: str) -> Coord:
    if len(ch) != 1:
        raise ValueError("ch must be a single character")
    for r, row in enumerate(grid):
        c = row.find(ch)
        if c != -1:
            return (r, c)
    raise ValueError(f"character not found: {ch!r}")


def overlay_path(grid: list[str], path: list[Coord], *, mark: str = "*") -> list[str]:
    """Return a copy of grid with path cells marked (except endpoints)."""
    if not path:
        return list(grid)
    g = [list(row) for row in grid]
    for (r, c) in path[1:-1]:
        if 0 <= r < len(g) and 0 <= c < len(g[r]) and g[r][c] != "#":
            g[r][c] = mark
    return ["".join(row) for row in g]


if __name__ == "__main__":
    demo = [
        "###########",
        "#S..#....G#",
        "#..##.##..#",
        "#.....#...#",
        "###########",
    ]
    s = find_char(demo, "S")
    g = find_char(demo, "G")
    res = a_star_grid(demo, s, g)
    if res is None:
        raise SystemExit("No path")
    print(f"cost={res.cost} visited={res.visited}")
    print("\n".join(overlay_path(demo, res.path)))
