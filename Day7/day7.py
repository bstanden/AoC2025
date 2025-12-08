# AoC 2025
# Day 7
#
# Dr Bob

INPUT_FILE_TEST = "input_test.txt"
INPUT_FILE = "input.txt"

PUZZLE_1_TEST_RESULT = 21
PUZZLE_2_TEST_RESULT = 40


def do_puzzle1(input):
    graph = get_graph(input)
    return [len(graph[node]) > 1 for node in graph].count(True)


def get_graph(input):
    graph = {(-1, -1): {(0, input[0].index("S"))}}
    for i in range(1, len(input)):
        for j in range(len(input[i])):
            if (i - 1, j) in set().union(*graph.values()):
                if input[i][j] == "^":
                    graph[(i - 1, j)] = {(i, j - 1), (i, j + 1)}
                else:
                    graph[(i - 1, j)] = {(i, j)}
    return graph


def do_puzzle2(input):
    graph = get_graph(input)
    path_memo = {}

    def get_paths(node):
        if node in path_memo:
            pass
        elif node not in graph:
            path_memo[node] = 1
        else:
            path_memo[node] = sum([get_paths(child) for child in graph[node]])
        return path_memo[node]

    return get_paths((-1, -1))


# slurp file into a list
def read_file(_filename):
    with open(_filename, 'r') as f:
        lines = f.readlines()
    return [[c for c in e.strip()] for e in lines]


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
