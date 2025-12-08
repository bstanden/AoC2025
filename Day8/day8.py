# AoC 2025
# Day 8
#
# Dr Bob
import math

INPUT_FILE_TEST = "input_test.txt"
INPUT_FILE = "input.txt"

PUZZLE_1_TEST_RESULT = 40
PUZZLE_2_TEST_RESULT = 25272


def distance(a, b):
    partial = [(a[i] - b[i]) ** 2 for i in range(len(a))]
    return math.sqrt(sum(partial))

def do_puzzle(input, n=False):
    boxes = [tuple([int(c) for c in i.split(",")]) for i in input]
    distances = sorted([{
        "distance": distance(boxes[i], boxes[j]),
        "endpoints": (boxes[i], boxes[j])
    }
        for i in range(len(boxes) - 1)
        for j in range(i + 1, len(boxes))],
        key=lambda d: d["distance"])

    circuits = []
    for i in range(len(distances) if not n else n):  # use entire set for puzzle 2, or n for puzzle 1
        included_a = [c for c in circuits if distances[i]['endpoints'][0] in c]
        included_b = [c for c in circuits if distances[i]['endpoints'][1] in c]
        excluded = [c for c in circuits if
                    distances[i]['endpoints'][0] not in c and distances[i]['endpoints'][1] not in c]
        if len(excluded) == len(circuits):
            new_set = set(distances[i]['endpoints'])
            circuits.append(new_set)
        else:
            new_set = set()
            if included_a:
                new_set = new_set.union(included_a[0])
            if included_b:
                new_set = new_set.union(included_b[0])

            circuits = excluded
            circuits.append(new_set.union(set(distances[i]['endpoints'])))

        if not n and len(circuits) == 1 and len(circuits[0]) == len(boxes):  # puzzle2 result
            return distances[i]['endpoints'][0][0] * distances[i]['endpoints'][1][0]

    lengths = [len(c) for c in circuits]
    lengths.sort(reverse=True)
    return lengths[0] * lengths[1] * lengths[2]  # puzzle 1 result


# slurp file into a list
def read_file(_filename):
    with open(_filename, 'r') as f:
        lines = f.readlines()
    return [e.strip() for e in lines]


# check we're being run directly
if __name__ == '__main__':
    # assertions against known, worked examples
    # puzzle 1 example
    result = do_puzzle(read_file(INPUT_FILE_TEST), 10)
    assert result == PUZZLE_1_TEST_RESULT, f"Failed Puzzle 1 assertion: expected {PUZZLE_1_TEST_RESULT}, got {result}"

    # puzzle 1
    result = do_puzzle(read_file(INPUT_FILE), 1000)
    print(f"puzzle1 result: {result}")

    # puzzle 2 example
    result = do_puzzle(read_file(INPUT_FILE_TEST))
    assert result == PUZZLE_2_TEST_RESULT, f"Failed Puzzle 2 assertion: expected {PUZZLE_2_TEST_RESULT}, got {result}"

    # puzzle 2
    result = do_puzzle(read_file(INPUT_FILE))
    print(f"puzzle2 result: {result}")
