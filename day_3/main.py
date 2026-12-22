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
      

def part1(data: str) -> int | str | None:
    # Use data.splitlines() for line-based input.
    split_data = data.splitlines()
    print(data)
    print(type(data))


    tree_grid = []
    
    for line in split_data:
        temp = []
        temp.extend(line)
        tree_grid.append(temp)
        
    print(tree_grid)
    
    squares = []
    
    for y_index, y_row in enumerate(tree_grid):
        occurances_of_bang = [i for i, x in enumerate(y_row) if x == '#']
        
        for index_of_found_array, tl_col_point in enumerate(occurances_of_bang):
            tl = (y_index, tl_col_point)
            
            # Get distance between this bang and the next one in the same row
            for something in range(index_of_found_array+1, len(occurances_of_bang)):
                
                
                try:
                    distance = occurances_of_bang[something] - tl_col_point
                except:
                    continue
                
                tr = (y_index, tl_col_point+distance)
                
                # Check for out of bounds
                if (y_index+distance) >= len(tree_grid):
                    continue
                    
                
                # Check bottom Left 
                bl_coord_to_check = (y_index+distance, tl_col_point)
                br_coord_to_check = (y_index+distance, tl_col_point+distance)
                # print("bl_coord_to_check: ", bl_coord_to_check)
                
                if tree_grid[bl_coord_to_check[0]][ bl_coord_to_check[1]] == '#':
                    pass
                else:
                    continue
                
                # Check bottom Right
                if tree_grid[br_coord_to_check[0]][br_coord_to_check[1]] == '#':
                    pass
                else:
                    continue
                
                
                squares.append([tl, tr, bl_coord_to_check, br_coord_to_check])
            
            
            
    print(squares)
    
    return len(squares)
    


def part2(data: str) -> int | str | None:
    return None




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
