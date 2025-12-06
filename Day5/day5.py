# AoC 2024
# Day1 n
#
# Dr Bob

INPUT_FILE_TEST = "input_test.txt"
INPUT_FILE = "input.txt"

PUZZLE_1_TEST_RESULT = 3
PUZZLE_2_TEST_RESULT = 14


def do_puzzle1(input):
    split=input.index("")
    ranges=[r.split("-") for r in input[:split]]
    fresh=set()
    for i in [int(x) for x in input[split+1:]]:
        if any ([int(r[0]) <= i <= int(r[1]) for r in ranges]):
            fresh.add(i)

    return len(fresh)


def do_puzzle2(input):
    ranges=[[int(x) for x in r.split("-")] for r in input[:input.index("")]]
    ranges = sorted(ranges, key=lambda r: r[0])
    merged = [ranges[0]]

    for current in ranges[1:]:
        prev = merged[-1]
        if current[0] <= prev[1]:
            prev[1] = max(prev[1], current[1])
        else:
            merged.append(current)

    return sum([y - x for (x, y) in merged]) + len(merged)
# slurp file into a list
def read_file(_filename):
    with open(_filename, 'r') as f:
        lines = f.readlines()
    return [e.strip() for e in lines]


# check we're being run directly
if __name__ == '__main__':
    # assertions against known, worked examples
    # puzzle 1 example
    result = do_puzzle1(read_file(INPUT_FILE_TEST))
    assert result == PUZZLE_1_TEST_RESULT, f"Failed Puzzle 1 assertion: expected {PUZZLE_1_TEST_RESULT}, got {result}"

    # puzzle 1
    result = do_puzzle1(read_file(INPUT_FILE))
    print(f"puzzle1 result: {result}")

    # puzzle 2 example
    result = do_puzzle2(read_file(INPUT_FILE_TEST))
    assert result == PUZZLE_2_TEST_RESULT, f"Failed Puzzle 2 assertion: expected {PUZZLE_2_TEST_RESULT}, got {result}"

    # puzzle 2
    result = do_puzzle2(read_file(INPUT_FILE))
    print(f"puzzle2 result: {result}")
