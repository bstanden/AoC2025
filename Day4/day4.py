# AoC 2024
# Day1 n
#
# Dr Bob

INPUT_FILE_TEST = "input_test.txt"
INPUT_FILE = "input.txt"

PUZZLE_1_TEST_RESULT = 13
PUZZLE_2_TEST_RESULT = 43


def do_puzzle1(input):
    return len(get_removable(input))

def get_surround( x,y,data):
    return[
        "@" if (0<=x+dx<len(data[0]) and (0<=y+dy<len(data))) and not (dx==dy==0) and data[y+dy][x+dx]=="@" else "."
            for dx in [-1,0,1] for dy in [-1,0,1]
    ]


def do_puzzle2(input):
    total=0
    while removeable:=get_removable(input):
        total += len(removeable)
        for x,y in removeable:
            input[y][x]="."
    return total

def get_removable(data):
    return [(x,y) for y in range(len(data)) for x in range(len(data[0])) if data[y][x]=="@" and get_surround(x,y,data).count("@")<4 ]


# slurp file into a list
def read_file(_filename):
    with open(_filename, 'r') as f:
        lines = f.readlines()
    return [list(e.strip()) for e in lines]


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
