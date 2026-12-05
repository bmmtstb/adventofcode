import math
import unittest

from typing import Callable


ButtonPress = Callable[[int], int]


# ####### #
# Buttons #
# ####### #


def append(curr: int, a: int) -> int:
    """[A]: Appends A to the displayed value. If the displayed value was 0, it is replaced with A instead.
    So, if the screen currently shows 0, pushing [3] once would change the value to 3,
    and pushing it a second time would change the value to 33."""
    return curr * 10 + a


def multiply(curr: int, a: int) -> int:
    """When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would
    leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353"""
    return curr * a


def divide(curr: int, a: int) -> int:
    """When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118,
    pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2."""
    if curr <= 0:
        return 0
    return math.floor(curr / a)


def replace(curr: int, a: str, b: str) -> int:
    """When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101,
    pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the
    value to 8."""
    curr_str = str(curr)
    curr_str = curr_str.replace(a, b)
    return int(curr_str)


def octal(curr: int) -> int:
    """When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently
    shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255"""
    return int(str(oct(curr))[2:])


def backspace(curr: int) -> int:
    """When pressed, removes the rightmost digit of the displayed value. If the displayed value only had one digit,
    the value becomes 0 instead. If the screen currently shows 26, pushing [bksp] would change the value to 2;
    pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0."""
    return (curr - (curr % 10)) // 10


# ##### #
# Parts #
# ##### #


def button_result(buttons: list[ButtonPress]) -> int:
    """Press the buttons given a start number."""
    start: int = 0
    for button in buttons:
        start = button(start)
    return start


def part1(commands: list[ButtonPress]) -> int:
    """Part1: sum of numbers reachable with at most three button presses"""
    permutations: list[list[ButtonPress]] = []
    # add null-move
    commands.append(lambda x: x)
    # generate permutations
    for a in commands:
        for b in commands:
            for c in commands:
                permutations.append([a, b, c])
    return sum(set(button_result(perm) for perm in permutations))


def part2(commands: list[ButtonPress]) -> int:
    """Part2: sum of every number reachable in any number of button presses"""
    start_values: set[int] = {0}
    any_value_changed: bool = True
    while any_value_changed:
        # reset after this iteration
        any_value_changed = False
        new_values: set[int] = set()

        for command in commands:
            for start_value in start_values:
                new_value = command(start_value)
                if new_value >= 10_000:
                    continue
                if new_value in start_values:
                    continue
                new_values.add(new_value)
                any_value_changed = True
        start_values.update(new_values)

    return sum(start_values)


class Test2026Day05(unittest.TestCase):

    # test_data = load_data()
    test_data: list[ButtonPress] = [
        lambda x: append(x, 9),
        lambda x: multiply(x, 9),
        lambda x: divide(x, 2),
        lambda x: replace(x, "1", "9"),
        lambda x: octal(x),
        lambda x: backspace(x),
    ]

    def test_append(self):
        for A, curr, new in [
            (3, 0, 3),
            (3, 3, 33),
            (3, 33, 333),
            (3, 333, 3333),
            (5, 0, 5),
            (5, 3, 35),
        ]:
            with self.subTest(msg="A: {}, curr: {}, new: {}".format(A, curr, new)):
                self.assertEqual(new, append(curr, A))

    def test_multiply(self):
        for A, curr, new in [
            (3, 0, 0),
            (3, 1, 3),
            (11, 123, 1353),
        ]:
            with self.subTest(msg="A: {}, curr: {}, new: {}".format(A, curr, new)):
                self.assertEqual(new, multiply(curr, A))

    def test_divide(self):
        for A, curr, new in [
            (7, 118, 16),
            (7, 16, 2),
        ]:
            with self.subTest(msg="A: {}, curr: {}, new: {}".format(A, curr, new)):
                self.assertEqual(new, divide(curr, A))

    def test_replace(self):
        for A, B, curr, new in [
            (1, 8, 101, 808),
            (0, 8, 101, 181),
            (0, 8, 0, 8),
        ]:
            with self.subTest(msg="A: {}, curr: {}, new: {}".format(A, curr, new)):
                self.assertEqual(new, replace(curr, str(A), str(B)))

    def test_octal(self):
        for curr, new in [
            (123, 173),
            (173, 255),
        ]:
            with self.subTest(msg="curr: {}, new: {}".format(curr, new)):
                self.assertEqual(new, octal(curr))

    def test_backspace(self):
        for curr, new in [
            (26, 2),
            (2, 0),
            (0, 0),
        ]:
            with self.subTest(msg="curr: {}, new: {}".format(curr, new)):
                self.assertEqual(new, backspace(curr))

    def test_button_result(self):
        for result, presses in [
            (0, []),
            (1, [self.test_data[0], self.test_data[4], self.test_data[5]]),
            (2, [self.test_data[0], self.test_data[2], self.test_data[2]]),
            (4, [self.test_data[0], self.test_data[2]]),
            (9, [self.test_data[0]]),
        ]:
            with self.subTest(msg="result: {}, presses: {}".format(result, presses)):
                self.assertEqual(result, button_result(presses))

    def test_p1(self):
        self.assertEqual(4268, part1(self.test_data))

    def test_p2(self):
        self.assertEqual(35332647, part2(self.test_data))


if __name__ == "__main__":
    print(">>> Start Main 05:")
    # [/3] [*5] [*8] [bksp] [9] [1->9] [2] [oct] [0->3]
    puzzle_data: list[ButtonPress] = [
        lambda x: divide(x, 3),
        lambda x: multiply(x, 5),
        lambda x: multiply(x, 8),
        lambda x: backspace(x),
        lambda x: append(x, 9),
        lambda x: replace(x, "1", "9"),
        lambda x: append(x, 2),
        lambda x: octal(x),
        lambda x: replace(x, "0", "3"),
    ]
    print("Part 1): ", part1(puzzle_data))
    print("Part 2): ", part2(puzzle_data))
    print("End Main 05<<<")
