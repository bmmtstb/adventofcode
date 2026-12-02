import unittest

from helper.file import load_file_and_split


def load_data(fp: str) -> list[int]:
    return load_file_and_split(fp, inst=int)


def get_unique_counts(data: list[int]) -> dict[int, int]:
    """For each unique value, get how often it appears in data"""
    unique = set(data)
    return {u: data.count(u) for u in unique}


def part1(data: list[int]) -> int:
    """Part1: 3 most common counts in list"""
    counts = get_unique_counts(data)
    sorted_counts = list(sorted(counts.items(), key=lambda item: item[1]))
    a, b, c = sorted_counts[-3:]
    return a[0] * b[0] * c[0]


def part2(data: list[int]) -> int:
    """Part2: 3 least common counts in list"""
    counts = get_unique_counts(data)
    sorted_counts = list(sorted(counts.items(), key=lambda item: item[1]))
    a, b, c = sorted_counts[:3]
    return a[0] * b[0] * c[0]


class Test2026Day01(unittest.TestCase):

    fp = "./data/01-test.txt"
    test_data = load_data(fp)

    def test_get_unique_counts(self):
        data = [1, 2, 2, 3, 3, 3]
        expected = {1: 1, 2: 2, 3: 3}
        self.assertEqual(expected, get_unique_counts(data))

    def test_p1(self):
        self.assertEqual(186276, part1(self.test_data))

    def test_p2(self):
        self.assertEqual(193050, part2(self.test_data))


if __name__ == '__main__':
    print(">>> Start Main 01:")
    puzzle_data = load_data("./data/01.txt")
    print("Part 1): ", part1(puzzle_data))
    print("Part 2): ", part2(puzzle_data))
    print("End Main 01<<<")
