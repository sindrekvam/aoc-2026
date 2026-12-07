"""Day 04 Puzzle Solution"""

import argparse

import numpy as np


def split_and_truncate(barcode: str, previous_valid_value=None):

    print(barcode)

    # If we have a unique string with no wildcards
    # return the size
    if len(barcode) == len("".join(set(barcode))):
        if "?" not in barcode:
            return len(barcode)

    # Ensure we get a even barcode
    if len(barcode) % 2 != 0:
        barcode += "?"

    # Split in two to see if we can merge the halves
    mid = len(barcode) // 2
    first_half, second_half = (
        np.array(list(barcode[:mid])),
        np.array(list(barcode[mid:])),
    )

    # Find all common parts or values that atleast contain one wildcard ("?")
    wildcard_idx = (
        (first_half == "?") | (second_half == "?") | (first_half == second_half)
    )

    # If there are no collisions, combine into a single barcode and perform split again
    if np.all(wildcard_idx):
        # Check if we have halved as many times as possible
        if len(wildcard_idx) == 1:
            return 1

        previous_valid_value = len(wildcard_idx)

        # Combine and check if more patterns
        combined_halves = first_half[:]
        for idx in range(len(second_half)):
            if first_half[idx] == "?":
                combined_halves[idx] = second_half[idx]

        # TODO: I am doing too much truncation:
        # ??y?r -> ?ry -> -> yr 2 values, but that is not possible, the space is removed
        return split_and_truncate("".join(combined_halves), previous_valid_value)

    # If there are collisions increase the size to see if there are repeating patterns elsewhere
    if previous_valid_value is None and (len(wildcard_idx) > 1):
        return split_and_truncate(barcode + "?", previous_valid_value)

    # If no new valid values are found, return old ones
    return previous_valid_value


def solution1(data):
    """Solution to part 1"""

    total = 0
    for barcode in data:
        print("----")
        value = split_and_truncate(barcode)
        print(value)
        total += value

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
