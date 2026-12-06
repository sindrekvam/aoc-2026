"""Day 03 Puzzle Solution"""

import argparse

import numpy as np
from scipy.signal import fftconvolve


def solution1(data):
    """Solution to part 1"""

    data = data == "#"

    squares = 0
    for n in range(1, len(data) + 1):
        kernel = np.zeros((n, n), dtype=int)
        kernel[0, 0] = 1
        kernel[0, -1] = 1
        kernel[-1, 0] = 1
        kernel[-1, -1] = 1

        # convolved = convolve2d(data, kernel)
        # squares += np.count_nonzero(convolved == 4)
        convolved = fftconvolve(data, kernel, mode="same")
        squares += np.count_nonzero(np.isclose(convolved, 4, atol=1e-4))

    return squares


def solution2(data):
    """Solution to part 2"""

    data = data == "#"

    squares = 0
    for n in range(2, len(data) + 1):
        for rotation in range(n - 1):
            kernel = np.zeros((n, n), dtype=int)
            kernel[0, rotation] = 1
            kernel[rotation, -1] = 1
            kernel[-1 - rotation, 0] = 1
            kernel[-1, -1 - rotation] = 1

            # convolved = convolve2d(data, kernel)
            # squares += np.count_nonzero(convolved == 4)
            convolved = fftconvolve(data, kernel)
            squares += np.count_nonzero(np.isclose(convolved, 4, atol=1e-4))

    return squares


if __name__ == "__main__":
    # Parse arguments
    parser = argparse.ArgumentParser()
    parser.add_argument("-d", "--debug", action="store_true")
    args = parser.parse_args()

    filename = "day-03/input.txt" if not args.debug else "day-03/example_input.txt"

    # Read the input file
    with open(filename, "r", encoding="utf-8") as f:
        data = f.readlines()

    data = [x.strip() for x in data]
    data = np.array([list(row) for row in data])

    answ1 = solution1(data)
    print(f"Solution 1: {answ1}")

    answ2 = solution2(data)
    print(f"Solution 2: {answ2}")
