import unittest

from isort.sorting import naturally

from helper.tuple import tuple_add_tuple, tuple_subtract_tuple

from helper.file import read_lines_as_list

TreeMap = list[str]
TreePos = tuple[int, int]


def load_data(fp: str) -> TreeMap:
    return read_lines_as_list(fp, inst=str, split=None)


def part1(tm: TreeMap) -> int:
    """Part1: Find all grid aligned squares in the given tree map and return their count."""
    count = 0
    for i, row in enumerate(tm[:-1]):
        if "#" not in row:
            continue
        for j, char in enumerate(row[:-1]):
            if char != "#":
                continue
            # check for square
            for square_size, candidate_char in enumerate(row[j + 1 :], start=1):
                if candidate_char != "#":
                    continue
                if i + square_size >= len(tm) or j + square_size >= len(row):
                    continue
                if tm[i + square_size][j] == "#" and tm[i + square_size][j + square_size] == "#":
                    count += 1
    return count


def part2(tm: TreeMap) -> int:
    """Part2: Find all squares including rotated ones in the given tree map and return their count."""
    tree_positions: set[TreePos] = set((i, j) for (i, row) in enumerate(tm) for (j, char) in enumerate(row) if char == "#")
    count: int = 0
    analyzed_positions: set[TreePos] = set()

    while len(not_analyzed_trees := tree_positions.difference(analyzed_positions)) != 0:
        current: TreePos = not_analyzed_trees.pop()
        for other in not_analyzed_trees:
            dist = tuple_subtract_tuple(other, current)
            if (
                    tuple_add_tuple(current, (dist[1], -dist[0])) in not_analyzed_trees and
                    tuple_add_tuple(other, (dist[1], -dist[0])) in not_analyzed_trees):
                count += 1
        analyzed_positions.add(current)
    return count


class Test2026Day03(unittest.TestCase):

    # 1 square
    s1_1 = ["#...#", ".....", ".....", ".....", "#...#"]
    s1_2 = [".#..#", ".....", ".....", ".#..#", "....."]
    s1_3 = [".....", ".....", ".##..", ".##..", "....."]
    s1_4 = ["#.###", ".##.#", "##.##", ".#.#.", ".##.#"]
    # 2 squares
    s2_1 = ["#..#", ".##.", ".##.", "#..#"]
    s2_2 = ["#...#", ".....", "..#.#", ".....", "#.#.#"]
    s2_3 = ["#...#..", ".......", "..#...#", ".......", "#...#..", ".......", "..#...#"]
    s2_4 = [".##..", ".##.#", ".....", "#.##.", "..##."]
    # 5 squares
    s5_1 = ["#.#.#", ".....", "#.#.#", ".....", "#.#.#"]
    # 30 squares
    s30_1 = ["#####", "#####", "#####", "#####", "#####"]
    # 1 square incl rotation
    r1_1 = [".#...", "....#", ".....", "#....", "...#."]
    r1_2 = ["..#..", ".....", "#...#", ".....", "..#.."]
    r1_3 = ["....#..", ".......", "#......", ".......", "......#", ".......", "..#...."]
    # 5 squares incl rotation
    r5_1 = ["#.###", ".##.#", "##.##", ".#.#.", ".##.#"]
    # 6 squares incl rotation
    r6_1 = ["#..#..#", ".......", ".......", "#..#..#", ".......", ".......", "#..#..#"]
    r6_2 = ["..#....", "....#..", ".#....#", "...#...", "#....#.", "..#....", "....#.."]
    # 196 squares incl rotation
    r196_1 = ["#######", "#######", "#######", "#######", "#######", "#######", "#######"]

    def test_p1(self):
        for tree_map, count in [
            (self.s1_1, 1),
            (self.s1_2, 1),
            (self.s1_3, 1),
            (self.s1_4, 1),
            (self.s2_1, 2),
            (self.s2_2, 2),
            (self.s2_3, 2),
            (self.s2_4, 2),
            (self.s5_1, 5),
            (self.s30_1, 30),
        ]:
            with self.subTest(msg="tree_map: {}, count: {}".format(tree_map, count)):
                self.assertEqual(count, part1(tree_map))

    def test_p2(self):
        for tree_map, count in [
            (self.r1_1, 1),
            (self.r1_2, 1),
            (self.r1_3, 1),
            (self.r5_1, 5),
            (self.r6_1, 6),
            (self.r6_2, 6),
            (self.r196_1, 196),
        ]:
            with self.subTest(msg="tree_map: {}, count: {}".format(tree_map, count)):
                self.assertEqual(count, part2(tree_map))


if __name__ == "__main__":
    print(">>> Start Main 03:")
    puzzle_data = load_data("./data/03.txt")
    print("Part 1): ", part1(puzzle_data))
    print("Part 2): ", part2(puzzle_data))
    print("End Main 03<<<")
