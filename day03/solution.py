import sys
from pathlib import Path


def parse(text):
    return text.split()


def is_tree(grid, row, col):
    # True only if (row, col) is inside the grid AND has a tree
    rows = len(grid)
    cols = len(grid[0])
    if row < 0 or row >= rows or col < 0 or col >= cols:
        return False  # off the edge of the map, so no tree there
    return grid[row][col] == "#"


def part1(grid):
    rows = len(grid)      
    cols = len(grid[0])   
    count = 0

    for row in range(rows):
        for col in range(cols):
            if grid[row][col] != "#":
                continue  
            for k in range(1, min(rows - row, cols - col)):
                if grid[row + k][col + k] == "#" and grid[row + k][col] == "#" and grid[row][col + k] == "#":
                    count += 1
    return count


def part2(grid):
    rows = len(grid)
    cols = len(grid[0])
    count = 0

    for row in range(rows):
        for col in range(cols):
            if grid[row][col] != "#":
                continue  
            for dr in range(0, rows - row):
                for dc in range(1, cols - col):
                    if not is_tree(grid, row + dr, col + dc):
                        continue  
                    d = is_tree(grid, row + dc, col - dr)
                    c = is_tree(grid, row + dr + dc, col + dc - dr)
                    if d and c:
                        count += 1

    return count


if __name__ == "__main__":
    # Usage: python solution.py [example.txt]   (defaults to input.txt)
    name = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    grid = parse((Path(__file__).parent / name).read_text())
    print("Part 1:", part1(grid))
    print("Part 2:", part2(grid))
