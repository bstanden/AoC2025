# AoC 2024
# Day1 n
#
# Dr Bob

INPUT_FILE_TEST = "input_test.txt"
INPUT_FILE = "input.txt"

PUZZLE_1_TEST_RESULT = 3
PUZZLE_2_TEST_RESULT = 6


def do_puzzle1(input):
    pos=50
    count = 0
    for i in input:
        dir=i[0]
        num=int(i[1:])
        if dir=="R":
            pos += num

        else:
            pos -= num


        pos %= 100
        if pos==0:
            count+=1

    return count


def do_puzzle2(input):
    pos=50
    count = 0
    for i in input:
        dir=i[0]
        num=int(i[1:])
        count += (num//100)
        if dir=="R":
            pos += (num%100)
            if pos>=100:
                count+=1
        else:
            pos -= (num%100)
            if -(num%100) < pos <= 0:
                count += 1

        pos %= 100
        # if pos == 0:
        #     count += 1


    return count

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
