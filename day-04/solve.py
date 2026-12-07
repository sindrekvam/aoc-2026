"""Day 04 Puzzle Solution"""

import argparse

import numpy as np


def split_and_truncate(barcode, previous_valid_value=0):

    # Check if there is an odd number of values
    is_odd = len(barcode) % 2
    # In case of odd, ensure that the first half gets the extra value
    mid = (len(barcode) + 1) // 2
    first_half, second_half = (
        np.array(list(barcode[:mid])),
        np.array(list(barcode[mid:])),
    )
    print(first_half, second_half)

    # Find all common parts or values that atleast contain one wildcard ("?")
    wildcard_idx = (
        (first_half == "?") | (second_half == "?") | (first_half == second_half)
    )

    print(wildcard_idx)

    # TODO: Add a check in the case where another substring works

    # Check if there are no collisions if we were to overlap the two halves.
    if is_odd:
        no_collisions = np.all(wildcard_idx[:-1])
    else:
        no_collisions = np.all(wildcard_idx)

    # If there are no collisions, combine and check if an even smaller part works...
    if no_collisions:
        # Check if we have halved as many times as possible
        if len(wildcard_idx) == 1:
            return 1

        combined_halves = first_half[:]
        for idx in range(len(second_half)):
            if first_half[idx] == "?":
                combined_halves[idx] = second_half[idx]

        return split_and_truncate(combined_halves, len(wildcard_idx))


def solution1(data):
    """Solution to part 1"""

    total = 0
    for barcode in data:
        value = split_and_truncate(barcode)
        total += value

        print(value, total)
        print("-------")

    return total


def solution2(data):
    """Solution to part 2"""

    return


if __name__ == "__main__":
    # Parse arguments
    parser = argparse.ArgumentParser()
    parser.add_argument("-d", "--debug", action="store_true")
    args = parser.parse_args()

    filename = "day-04/input.txt" if not args.debug else "day-04/example_input.txt"

    # Read the input file
    with open(filename, "r", encoding="utf-8") as f:
        data = f.readlines()

    data = [x.strip() for x in data]

    answ1 = solution1(data)
    print(f"Solution 1: {answ1}")

    answ2 = solution2(data)
    print(f"Solution 2: {answ2}")
