"""Day 02 Puzzle Solution"""

import argparse


def solution1(waypoints: str, program: str):
    """Solution to part 1"""

    distance = 0
    for char in program:
        distance = waypoints.find(char, distance + 1, len(waypoints))

    return distance


def solution2(waypoints: str, program: str):
    """Solution to part 2"""

    alphabet = "rvbgyo"
    order = {char: idx for idx, char in enumerate(alphabet)}

    sorted_program = "".join(sorted(program, key=lambda word: [order[c] for c in word]))

    return solution1(waypoints, sorted_program)


if __name__ == "__main__":
    # Parse arguments
    parser = argparse.ArgumentParser()
    parser.add_argument("-d", "--debug", action="store_true")
    args = parser.parse_args()

    filename = "day-02/input.txt" if not args.debug else "day-02/example_input.txt"

    # Read the input file
    with open(filename, "r", encoding="utf-8") as f:
        data = f.readlines()

    data = [x.strip() for x in data]

    for program in data:
        waypoints = "roygbv" * len(program)
        answ1 = solution1(waypoints, program)
        print(f"Solution 1: {answ1}")

        # waypoints = "rvbgyo"
        answ2 = solution2(waypoints, program)
        print(f"Solution 2: {answ2}")
