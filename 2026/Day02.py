import unittest

steps: dict[str, dict[str, int]] = {
    "r": {
        "r": 6,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
    },
    "o": {
        "r": 5,
        "o": 6,
        "y": 1,
        "g": 2,
        "b": 3,
        "v": 4,
    },
    "y": {
        "r": 4,
        "o": 5,
        "y": 6,
        "g": 1,
        "b": 2,
        "v": 3,
    },
    "g": {
        "r": 3,
        "o": 4,
        "y": 5,
        "g": 6,
        "b": 1,
        "v": 2,
    },
    "b": {
        "r": 2,
        "o": 3,
        "y": 4,
        "g": 5,
        "b": 6,
        "v": 1,
    },
    "v": {
        "r": 1,
        "o": 2,
        "y": 3,
        "g": 4,
        "b": 5,
        "v": 6,
    },
}


def part1(program: str) -> int:
    """Part1: compute traveled distance"""
    dist: int = steps["r"][program[0]]
    for i in range(len(program) - 1):
        dist += steps[program[i]][program[i + 1]]
    return dist


def part2(program: str) -> int:
    """Part2: max distance"""
    if "r" not in program:
        raise LookupError("no 'r' within given Program, but robot has to start at 'r'")
    unique_values: set[str] = set(program)
    prev_char: str = "r"
    max_len: int = program.count("r") * 6
    unique_values.remove("r")
    while len(unique_values) > 0:
        sorted_chars = list(sorted(steps[prev_char].items(), key=lambda item: item[1], reverse=True))
        # find next best value
        new_dist = 0
        for (c, _) in sorted_chars:
            if c in unique_values:
                new_dist = steps[prev_char][c]
                prev_char = c
                break
        max_len += new_dist
        max_len += (program.count(prev_char) - 1) * 6
        unique_values.remove(prev_char)

    return max_len


class Test2026Day02(unittest.TestCase):

    def test_short_examples_p1(self):
        for program, distance in [
            ("obbvb", 16),
            ("roygbv", 11),
            ("vbgyor", 30),
            ("vvvvvv", 35),
        ]:
            with self.subTest(msg="program: {}, distance: {}".format(program, distance)):
                self.assertEqual(distance, part1(program))

    def test_short_examples_p2(self):
        for program, distance in [
            ("rr", 12),
            ("rybryb", 32),
            ("ryb", 6 + 4 + 4),
            ("vrvbvg", 33),
            ("groovyyoyo", 55),
            ("roygbvroygbvroygbv", 103),
            ("rvv", 6 + 5 + 6),
        ]:
            with self.subTest(msg="program: {}, distance: {}".format(program, distance)):
                self.assertEqual(distance, part2(program))


if __name__ == "__main__":
    print(">>> Start Main 02:")
    puzzle_data = "vroryryvooyvvvgovvvvvvyroyvvgvggrggrvyvrgyovygogygorvgyvgoyvgoyovogvoovvoorogvvgooyyvvovooryoovooyvyyorvoovoogooovygvvvgoroooorgrvogggoyoyrvyggorvryvyyrvvyrrrygvorvrryygggygygyvgyvygygogrgooyvgyvgyrrovoogyggggoovoggogvrvvrrgyyorrogvgyvvvvrogovoygogorryyooryyvyvyyoggvrooyrgvorvorvvvogoovvovgyvrvyyggyvovggrvyrorryyorovogyogooorogoorgrvvoyryryyvoryvvryyyrygyvgvyyrovggvvryvvyvgvygyvyggroygogorovrvovgrvroovvgrvrvyoyggvyroorrvorogyvggvgogvvgyvryvvvyvovoooyyoyggvoryvyvvrvygvvvgrvvvygryyyoyrvoorrryygyyvvryvgovgrorvgyyvogrgyogoyovgvgvrrroggvvvgggvyryvgvygvrgvoooooovovrrvygvyyvrvvvvgovgrvrgovovvvvvryyvygrrygygryyrvvovrorvvvovogrovrggvygvvoyrrvvyovyoyvrvrvovroyyggrgoyrvyvgorvvyvvyvooygvyovoygyrvrgvvorrovrvrvyggryrvovgoogogyoyrvyyovgyrrvogygyygovrrvgvorrvroyoyrvyvroyrogrggvovyvovovgggvrgvvvgyoyovrorvgyygygvvvogygvyrggvvryvryyogvgoryyoggvgvovggyorryyoygvvryorogoyvoyvgvovyvvoogrgvyrgovvyogrvoovgygyryggrggvryryyrvygvrrggrgyyryvggovgvyoroorrrorvvvvvvrvyvgygvgyogoovyvvogoovogvvvroroyoggvorvogvyoogvrvvoovrvggrvroyyvygrovorvvvrgovvygvryovgvovyv"
    print("Part 1): ", part1(puzzle_data))
    print("Part 2): ", part2(puzzle_data))
    print("End Main 02<<<")
