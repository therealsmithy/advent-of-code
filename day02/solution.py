import sys
from pathlib import Path


def parse(text):
    return text.strip()  # the program as one string, e.g. "obbvb"

def get_distance(start, end):
    colors = "roygbv"
    start_index = colors.index(start)
    end_index = colors.index(end)
    distance = end_index - start_index
    if distance <= 0:
        distance += 6
    return distance

def part1(journey):
    colors = "roygbv"
    current = 0  # robot starts on red, which is index 0
    total = 0

    for step in journey:
        target = colors.index(step)  # where the robot is going, e.g. "b" -> 4
        distance = get_distance(colors[current], step)
        total += distance
        current = target

    return total


def part2(journey):
    counts = {}
    for letter in journey:
        counts[letter] = counts.get(letter, 0) + 1

    current = "r"  
    total = 0

    for _ in range(len(journey)):
        best_color = None
        best_distance = 0

        for color in counts:
            if counts[color] == 0:
                continue  
            else:
                distance = get_distance(current, color)
                if best_color is None or distance > best_distance:
                    best_color = color
                    best_distance = distance

        total += best_distance
        counts[best_color] -= 1
        current = best_color

    return total


if __name__ == "__main__":
    # Usage: python solution.py [example.txt]   (defaults to input.txt)
    name = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    journey = parse((Path(__file__).parent / name).read_text())
    print("Part 1:", part1(journey))
    print("Part 2:", part2(journey))
