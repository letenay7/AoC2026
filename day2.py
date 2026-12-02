from operator import itemgetter

from util import read_input_file

def part1(program: str) -> int:
    result = 0
    pattern = 'roygbv'
    position = pattern[0]
    for char in program:
        travel, target = calculate_travel(pattern, position, char)
        result += travel
        position = pattern[target]
    return result

def part2(program: str) -> int:
    result = 0
    pattern = 'roygbv'
    position = pattern[0]
    stack = list(program)
    while stack:
        distances = {letter: calculate_travel(pattern, position, letter) for letter in stack}
        travel, target = max(distances.values(), key=itemgetter(0))
        result += travel
        position = pattern[target]
        stack.remove(position)

    return result

def calculate_travel(pattern: str, position: str, char: str ) -> tuple[int, int]:
    limit = len(pattern)
    start = pattern.index(position)
    target = pattern.index(char)
    travel = target - start

    if travel == 0:
        travel = limit
    elif travel < 0:
        travel = limit - abs(travel)
    return travel, target



if __name__ == '__main__':
    program = read_input_file('input_files/day2.txt')
    print(part1(program))
    print(part2(program))
