# AoC 2025
# Day 6
#
# Dr Bob

import math

INPUT_FILE_TEST = "input_test.txt"
INPUT_FILE = "input.txt"

PUZZLE_1_TEST_RESULT = 4277556
PUZZLE_2_TEST_RESULT = 3263827


def do_puzzle1(input):
    trimmed = [[x for x in i.split(" ") if x] for i in input]
    rotated = [list(x) for x in zip(*trimmed[::-1])]
    return sum([sum([int(i) for i in test[1:]]) if test[0] == "+" else math.prod([int(i) for i in test[1:]]) for test in
                rotated])


def do_puzzle2(input):
    rotated = list(zip(*input))[::-1]
    rotated = [list(row) for row in rotated]
    total = 0
    question = []
    for number in rotated:
        number_str = ("".join(number[:-1])).replace(" ", "")
        if number_str != "":
            question.append(int(number_str))
            if number[-1] == "*":
                total += math.prod(question)
                question = []
            elif number[-1] == "+":
                total += sum(question)
                question = []

    return total


# slurp file into a list
def read_file(_filename):
    with open(_filename, 'r') as f:
        return f.readlines()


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
