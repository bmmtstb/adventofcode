import unittest
from turtledemo.penrose import start

from helper.file import read_lines_as_list

Barcode = str


def load_data(fp: str) -> list[Barcode]:
    return read_lines_as_list(fp, inst=str)


def find_repeating_pattern_without_blanks(s: Barcode) -> int:
    """Given a string without ? find the minimal repeating pattern, but the last pattern does not have to be complete"""
    next_index = 0
    while True:
        next_index = s.find(s[0], next_index + 1)
        if next_index == -1:
            return len(s)
        if next_index == len(s) - 1:
            return len(s) - 1
        splits = s[::next_index]
        first_split = splits[0]
        if all(split == first_split for split in splits[1:-1]) and splits[-1].startswith(first_split):
            return next_index


def find_repeating_pattern_with_blanks(code: Barcode) -> int:
    """Given a string with ? find the minimal repeating pattern, but the last pattern does not have to be complete"""

    def is_repeating(pattern: Barcode) -> bool:
        idx = len(pattern)
        while idx < len(code):
            for sub_idx, sub_s in enumerate(pattern):
                if idx + sub_idx < len(code) and code[idx + sub_idx] != "?":
                    # update current pattern with new information
                    if sub_s == "?":
                        pattern = pattern[:sub_idx] + code[idx + sub_idx] + pattern[sub_idx + 1 :]
                        continue
                    # if current pattern and actual string don't match we found a broken pattern
                    if idx + sub_idx < len(code) and sub_s != code[idx + sub_idx]:
                        return False
                    continue
            idx += len(pattern)
        return True

    unique_chars = set(code)
    unique_chars.remove("?")
    for i in range(len(code)):
        # skip sequences shorter than the number of characters
        if i < len(unique_chars):
            continue
        if is_repeating(code[:i]):
            return i
    return len(code)


def minimal_reproduction_cost(code: Barcode) -> int:
    """Compute the minimal reproduction cost for a single Barcode"""
    unique_chars = set(code)
    # if there is only one character present or only ?, we need one instruction
    if len(unique_chars) == 1:
        return 1
    # if we do not have to guess anything, find repeating
    if "?" not in unique_chars:
        return find_repeating_pattern_without_blanks(code)
    unique_chars.remove("?")
    # if there is only one character and arbitrary ?, we need one instruction
    if len(unique_chars) == 1:
        return 1
    return find_repeating_pattern_with_blanks(code)


def part1(barcodes: list[Barcode]) -> int:
    """Part1: get the sum of all individual minimum lengths"""
    return sum(minimal_reproduction_cost(code) for code in barcodes)


def part2(barcodes: list[Barcode]) -> int:
    """Part2: concat all barcodes and return total"""
    code = "".join(code for code in barcodes)
    return minimal_reproduction_cost(code)


class Test2026Day04(unittest.TestCase):

    test_data_p1 = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]
    test_data_p2 = [
        "rro??",
        "?g",
        "?g???",
        "??r?????",
        "??g?",
        "??",
        "yy?v?o",
        "???v",
        "b?g??",
        "?y??v?or",
        "????r?o",
        "??",
        "?????",
        "?r??v?r",
    ]

    def test_p1(self):
        self.assertEqual(16, part1(self.test_data_p1))

    def test_p2(self):
        self.assertEqual(16, part2(self.test_data_p2))

    def test_minimal_cost_per_code(self):
        for code, price in zip(self.test_data_p1, [3, 2, 5, 4, 1, 1]):
            with self.subTest(msg="code: {}, price: {}".format(code, price)):
                self.assertEqual(price, minimal_reproduction_cost(code))

    def test_minimal_cost_per_code_individual(self):
        for code, price in [
            ("v", 1),
            ("?", 1),
            ("?v", 1),
            ("????v", 1),
            ("?v?v", 1),
            ("?r?v", 3),
            ("o??v???y", 5),
            ("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r", 16),
        ]:
            with self.subTest(msg="code: {}, price: {}".format(code, price)):
                self.assertEqual(price, minimal_reproduction_cost(code))

    def test_find_repeating_pattern_without_blanks(self):
        for code, price in [("v", 1), ("rv", 2), ("rvr", 2), ("rvrv", 2), ("rrb", 3), ("rgbrgbrgbr", 3)]:
            with self.subTest(msg="code: {}, price: {}".format(code, price)):
                self.assertEqual(price, find_repeating_pattern_without_blanks(code))


if __name__ == "__main__":
    print(">>> Start Main 04:")
    puzzle_data = load_data("./data/04.txt")
    print("Part 1): ", part1(puzzle_data))
    print("Part 2): ", part2(puzzle_data))
    print("End Main 04<<<")
