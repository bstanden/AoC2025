# AoC 2025
# Day 2
#
# Dr Bob

import math

INPUT_FILE_TEST = "input_test.txt"
INPUT_FILE = "input.txt"

PUZZLE_1_TEST_RESULT = 1227775554
PUZZLE_2_TEST_RESULT = 4174379265


def do_puzzle1(input):
    total=0
    for i in input:
        lower_str, upper_str = i.split('-')
        begin=lower_str[0:int(len(lower_str)//2)] or "1"
        end=upper_str[0:int(len(upper_str)//2+1)]
        for c in range( int(begin), int(end)+1):
            if int(f"{c}{c}") in range (int(lower_str), int(upper_str)+1):
                total+=int(f"{c}{c}")

    return total

def get_limits(limit_str):
    lower_str,upper_str=limit_str.split('-')
    return int(lower_str),int(upper_str)


def do_puzzle2(input):
    total=set()
    for c in range(1000000):
        c_str=f"{c}"
        for repeat in range(1,10//len(c_str)):
            candidate=int(c_str*(repeat+1))
            for i in input:
                lower,upper=get_limits(i)
                if candidate in range(lower, upper+1):
                    total.add(candidate)
    return sum(total)


# slurp file into a list
def read_file(_filename):
    with open(_filename, 'r') as f:
        lines = f.readlines()
    return "".join([l.strip() for l in lines]).split(',')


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
