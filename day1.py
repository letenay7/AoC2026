import math
from collections import Counter

from util import read_input_lines


def parse_input(lines: list[str]) -> Counter[str]:
    return Counter(lines)

def select_three(frequency: Counter[str], max: bool=True) -> list[int]:
    sorted_by_values = sorted(frequency.items(), key=lambda item: item[1], reverse=max)
    most_frequent = [int(item[0]) for item in sorted_by_values[:3]]
    print(most_frequent)
    return most_frequent


def part1(lines: list[str]) -> int:
    frequency = parse_input(lines)
    three = select_three(frequency, True)
    return math.prod(three)


def part2(lines: list[str]) -> int:
    frequency = parse_input(lines)
    three = select_three(frequency, False)
    return math.prod(three)

if __name__ == "__main__":
    inputs = read_input_lines('input_files/day1.txt')
    print(part1(inputs))
    print(part2(inputs))