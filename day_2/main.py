#!/usr/bin/env python3
"""Advent of Code starter.

Run both parts with input.txt:
    python3 day01.py

Run one part:
    python3 day01.py sample.txt --part 1
"""

from __future__ import annotations

import argparse
from pathlib import Path
from time import perf_counter
from collections import Counter


def part1(data: str) -> int | str | None:
    
    
    waypoints = list("roygbv" * 10000)
    
    program = list(data)
    
    num_of_moves = 0
    current_index = 0
    
    
    for next_point in program:
        next_index = waypoints.index(next_point, current_index + 1)
        
        distance_moved = next_index-current_index
        num_of_moves += distance_moved
        current_index = next_index
    
    
    # print(waypoints)
    return num_of_moves


def part2(data: str) -> int | str | None:

    waypoints = list("roygbv" * 10000)
    
    unsorted_program = Counter(list(data))
    occurences_in_program = unsorted_program.most_common()
    
    # Determine using distance from red
    golden_order = ['r', 'v', 'b', 'g', 'y', 'o']
    
    program = []
    
    for key in golden_order:
        match = next((item for item in occurences_in_program if item[0] == key), None)
        
        if match:
            program.extend(match[0] * match[1])
    
    # print(program)
    
    num_of_moves = 0
    current_index = 0
    
    
    for next_point in program:
        next_index = waypoints.index(next_point, current_index + 1)
        
        distance_moved = next_index-current_index
        # print(distance_moved)
        num_of_moves += distance_moved
        current_index = next_index
    
    
    # print(waypoints)
    return num_of_moves



def main() -> None:
    parser = argparse.ArgumentParser(description="Run an Advent of Code solution.")
    parser.add_argument(
        "input_file",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("input.txt"),
        help="path to the puzzle input (defaults to input.txt next to this script)",
    )
    parser.add_argument("--part", type=int, choices=(1, 2), help="run only this part")
    args = parser.parse_args()

    try:
        data = args.input_file.read_text(encoding="utf-8")
    except OSError as error:
        parser.error(str(error))

    for part, solve in enumerate((part1, part2), start=1):
        if args.part is None or args.part == part:
            started = perf_counter()
            answer = solve(data)
            elapsed_ms = (perf_counter() - started) * 1_000
            print(f"Part {part}: {'TODO' if answer is None else answer} ({elapsed_ms:.3f} ms)")


if __name__ == "__main__":
    main()
