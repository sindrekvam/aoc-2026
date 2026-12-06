"""Day 01 Puzzle Solution"""

import argparse

import numpy as np


def find_common_values(values, num_values, most_common = True):

    _values: np.ndarray
    _values, _count = np.unique(values, return_counts=True)
    if most_common:
        _indexes = np.argsort(_count)[-num_values:]
    else:
        _indexes = np.argsort(_count)[:num_values]

    return _values[_indexes]


def solution1(data):
    """Solution to part 1"""

    data = np.array(data, dtype=int)

    values = find_common_values(data, num_values=3)
    return np.prod(values)


def solution2(data):
    """Solution to part 2"""

    data = np.array(data, dtype=int)

    values = find_common_values(data, num_values=3, most_common=False)
    return np.prod(values)


if __name__ == "__main__":
    # Parse arguments
    parser = argparse.ArgumentParser()
    parser.add_argument("-d", "--debug", action="store_true")
    args = parser.parse_args()

    filename = "day-01/input.txt" if not args.debug else "day-01/example_input.txt"

    # Read the input file
    with open(filename, "r", encoding="utf-8") as f:
        data = f.readlines()

    answ1 = solution1(data)
    print(f"Solution 1: {answ1}")

    answ2 = solution2(data)
    print(f"Solution 2: {answ2}")
