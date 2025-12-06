# AoC 2024
# Day1 n
#
# Dr Bob

INPUT_FILE_TEST = "input_test.txt"
INPUT_FILE = "input.txt"

PUZZLE_1_TEST_RESULT = 357
PUZZLE_2_TEST_RESULT = 3121910778619


def do_puzzle1(input):
    ret_val=0
    for i in input:
        cells=[int(c) for c in i]
        max_ten=max(cells[:-1])
        max_pos=cells.index(max_ten)
        max_unit=max( cells[max_pos+1:])

        max_val=(max_ten*10+max_unit)
        ret_val += max_val
    return ret_val


def do_puzzle2(input):
    ret_val=0
    for i in input:
        cells=[int(c) for c in i]

        max_val = 0
        index = 0
        for digit in range(0,12):
            max_digit=max(cells[index:len(cells)-(11-digit)])
            index=cells.index(max_digit,index)+1
            max_val=(max_val*10)+max_digit

        ret_val+=max_val


    return ret_val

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
