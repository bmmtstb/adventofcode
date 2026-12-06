import math
import unittest

from helper.file import load_file_and_split
from helper.tuple import tuple_add_tuple, tuple_subtract_tuple

ConnectedGraph = dict[int, set[int]]
Position = tuple[int, int]


def load_data(fp: str) -> ConnectedGraph:
    lines = load_file_and_split(fp)
    graph: ConnectedGraph = {}
    for line in lines:
        s = line.split("-")
        assert len(s) == 2
        start, ends = s
        start = int(start)

        if start not in graph:
            graph[start] = set()
        end_ints = [int(e) for e in ends.split(",")]
        graph[start].update(end_ints)
        for end in end_ints:
            end = int(end)
            if end not in graph:
                graph[end] = set()
            graph[end].add(start)
    return graph


def draw_graph(graph: ConnectedGraph) -> dict[int, Position]:
    """Draw the graph to the console"""
    sidelength: int = int(math.sqrt(len(graph)))
    grid: list[list[int]] = [[-1 for _ in range(sidelength)] for _ in range(sidelength)]
    already_placed: set[int] = set()
    neighbors_to_analyze: set[int] = set()
    final_positions: dict[int, Position] = {}

    def place_in_direction(position: Position, direction: Position, node: int, count: int = sidelength - 1):
        """Place all values along an edge for `count` steps"""
        for _ in range(sidelength - 1):
            # get new position, then place new right node
            position = tuple_add_tuple(position, direction)
            grid[position[0]][position[1]] = node
            final_positions[node] = position
            already_placed.add(node)
            # get neighbors of right node, excluding already_placed, then find next edge / corner piece
            neighbors = graph[node].difference(already_placed)
            neighbors_to_analyze.update(neighbors)
            n = 0
            for n in neighbors:
                if len(graph[n]) in [2, 3]:
                    # we found an edge or a corner and will use that as next right
                    break
            assert len(graph[n]) in [2, 3]
            node = n

    # get one of the corners
    corner: int = -1
    for k, v in graph.items():
        if len(v) == 2:
            corner = k
            break
    assert corner != -1

    # place first corner at (0, 0)
    grid[0][0] = corner
    final_positions[corner] = (0, 0)
    already_placed.add(corner)
    # fill out first row and first column
    # choose one of the two neighbors as the right neighbor
    right = graph[corner].pop()
    place_in_direction((0, 0), (0, 1), right)
    # choose the second neighbor as down neighbor
    down = graph[corner].pop()
    place_in_direction((0, 0), (1, 0), down)

    assert all(x != -1 for x in grid[0]) and all(row[0] != -1 for row in grid)

    # exclude all values that have already been placed from the current list of neighbors
    neighbors_to_analyze.difference_update(already_placed)
    # now at least one of the nodes in neighbors_to_analyze has two already placed neighboring values
    while len(neighbors_to_analyze) > 0:
        for neighbor in neighbors_to_analyze:
            old_neigh: set[int] = graph[neighbor].intersection(already_placed)
            if len(old_neigh) == 2:
                a, b = old_neigh
                pos_a = final_positions[a]
                pos_b = final_positions[b]
                new_pos = (max(pos_a[0], pos_b[0]), max(pos_a[1], pos_b[1]))
                grid[new_pos[0]][new_pos[1]] = neighbor
                final_positions[neighbor] = new_pos
                already_placed.add(neighbor)
                neighbors_to_analyze.remove(neighbor)
                # try to add new neighbors
                neighbors_to_analyze.update(graph[neighbor].difference(already_placed))
                break

    assert all(all(num != -1 for num in row) for row in grid)

    for row in grid:
        print(" - ".join(str(number).rjust(4) for number in row))

    return final_positions


def part1(graph: ConnectedGraph) -> int:
    """Part1: The Elves would like to know the ID of the light which is exactly in the middle of the grid"""
    # we know that the data is a square with a clearly defined mid
    sidelength: int = int(math.sqrt(len(graph)))
    half_side: int = (sidelength - 1) // 2

    # get one of the corners
    corner: int = -1
    for k, v in graph.items():
        if len(v) == 2:
            corner = k
            break
    assert corner != -1

    # start in the corner and go to the middle, by finding two neighbors with the same neighbor
    already_visited: set[int] = set()
    for _ in range(half_side):
        already_visited.add(corner)
        neighbors = graph[corner].difference(already_visited)
        assert len(neighbors) == 2
        a, b = [graph[neigh] for neigh in neighbors]
        # set neighbors as already visited
        already_visited.update(neighbors)
        # exclude already visited
        a.difference_update(already_visited)
        # b.difference_update(already_visited)  # not necessary
        duplicates = a.intersection(b)
        assert len(duplicates) == 1
        corner = duplicates.pop()

    return corner


class Test2026Day06(unittest.TestCase):

    fp = "./data/06-test.txt"
    test_data = load_data(fp)

    def test_load_data(self):
        self.assertEqual(9, len(self.test_data))
        self.assertSetEqual({1, 9, 8, 5}, set(self.test_data[6]))

        for node, nof_connections in [
            (4, 2),
            (9, 3),
            (6, 4),
        ]:
            with self.subTest(msg="node: {}, nof_connections: {}".format(node, nof_connections)):
                self.assertEqual(nof_connections, len(self.test_data[node]))

    def test_p1(self):
        self.assertEqual(6, part1(self.test_data))


if __name__ == "__main__":
    print(">>> Start Main 06:")
    puzzle_data = load_data("./data/06.txt")
    fipos = draw_graph(puzzle_data)
    print("\n------------------------\n")
    print("Part 1): ", part1(puzzle_data))
    print("Part 2): Solved by Hand on a paper using the printed matrix and coordinates.")
    print(
        f"         In my own coordinate-system I get: 1 at {fipos[1]}, 2 at {fipos[2]}, 3 at {fipos[3]}, and 2026 at {fipos[2026]}."
    )
    print(f"         I used those to compute the local relative distances as e.g. 1->2: {tuple_subtract_tuple(fipos[2], fipos[1])}")
    print(
        f"         I further checked all other local distances 1->3, 2->3, and most importantly 2->2026 {tuple_subtract_tuple(fipos[2026], fipos[2])}"
    )
    print("         --------")
    print(f"         For the puzzle data I get with the relative distances 1->2: {(-18, 29)}, ...")
    print("         --------")
    print(f"         With a little observation one can see, that in puzzle-space 2->2026 must be {(4, -8)}")
    print(f"         and therefore we get the result 33,51")
    print("End Main 06<<<")
