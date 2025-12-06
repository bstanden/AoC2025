# AoC 2024
# Day1 n
#
# Dr Bob

import math

INPUT_FILE_TEST = "input_test.txt"
INPUT_FILE = "input.txt"

PUZZLE_1_TEST_RESULT = 1227775554
PUZZLE_2_TEST_RESULT = 4174379265


def do_puzzle1_not(input):
    total=0
    for i in input:
        invalids=[]
        lower,upper=get_limits(i)
        print (f"from {lower} ({int(math.log(lower,10))}) to {upper} ({int(math.log(upper,10))})")
        lower_str, upper_str = i.split('-')
        if len(lower_str)%2==0:
            candidate_part=lower_str[0:len(lower_str)//2]
            candidate_invalid=int(f"{candidate_part}{candidate_part}")
            if candidate_invalid in range(lower,upper+1):
                invalids.append(candidate_invalid)

        if len(upper_str)%2==0:
            candidate_part=upper_str[:len(upper_str)//2]
            candidate_invalid=int(f"{candidate_part}{candidate_part}")
            if candidate_invalid in range(lower,upper+1):
                invalids.append(candidate_invalid)

        print (invalids)

        total += sum(set(invalids))

    return total

def do_puzzle1_stillnot(input):
    total=0
    for i in input:
        lower_str, upper_str = i.split('-')
        if len(lower_str)%2==0 and len(upper_str)%2==0: # both even
            lower_partial=int(lower_str[0:len(lower_str)//2])
            upper_partial=int(upper_str[0:len(upper_str)//2])
            for c in range(lower_partial, upper_partial+1):
                if int(f"{c}{c}") in range( int(lower_str), int(upper_str)+1):
                    print(f"Found: {c}{c}")
                    total+=int(f"{c}{c}")

            pass
        elif len(lower_str)%2==1 and len(upper_str)%2==0: # lower is odd
            upper_partial=int(upper_str[0:len(upper_str)//2])
            lower_partial=int(10**int(math.log(upper_partial)-1))

            for c in range(lower_partial, upper_partial+1):
                if int(f"{c}{c}") in range( int(lower_str), int(upper_str)+1):
                    print(f"Found: {c}{c}")
                    total+=int(f"{c}{c}")

        elif len(lower_str)%2==0 and len(upper_str)%2==1: # upper is odd
            lower_partial=int(lower_str[0:len(lower_str)//2])
            upper_partial=10**int(math.log(lower_partial)+1)

            for c in range(lower_partial, upper_partial+1):
                if int(f"{c}{c}") in range( int(lower_str), int(upper_str)+1):
                    print(f"Found: {c}{c}")
                    total+=int(f"{c}{c}")



    return total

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
                    print(f"{lower}-{upper} has {candidate}")
                    total.add(candidate)
    return sum(total)


# slurp file into a list
def read_file(_filename):
    with open(_filename, 'r') as f:
        lines = f.readlines()
    return "".join([l.strip() for l in lines]).split(',')


# check we're being run directly
if __name__ == '__main__':
    # # assertions against known, worked examples
    # # puzzle 1 example
    # result = do_puzzle1(read_file(INPUT_FILE_TEST))
    # assert result == PUZZLE_1_TEST_RESULT, f"Failed Puzzle 1 assertion: expected {PUZZLE_1_TEST_RESULT}, got {result}"
    #
    # # puzzle 1
    # result = do_puzzle1(read_file(INPUT_FILE))
    # print(f"puzzle1 result: {result}")

    # puzzle 2 example
    result = do_puzzle2(read_file(INPUT_FILE_TEST))
    assert result == PUZZLE_2_TEST_RESULT, f"Failed Puzzle 2 assertion: expected {PUZZLE_2_TEST_RESULT}, got {result}"

    # puzzle 2
    result = do_puzzle2(read_file(INPUT_FILE))
    print(f"puzzle2 result: {result}")
