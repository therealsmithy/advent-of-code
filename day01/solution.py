import sys
from pathlib import Path


def parse(text):
    return [int(line) for line in text.split()]


def part1(ids):
    counts = {}
    for n in ids:
        counts[n] = counts.get(n, 0) + 1
    top3 = sorted(counts, key=lambda n: counts[n], reverse=True)[:3]
    result  = 1
    for n in top3:
        result *= n
    return result

def part2(ids):
    counts = {}
    for n in ids:
        counts[n] = counts.get(n, 0) + 1
    bottom3 = sorted(counts, key=lambda n: counts[n], reverse=True)[-3:]
    result  = 1
    for n in bottom3:
        result *= n
    return result


if __name__ == "__main__":
    # Usage: python solution.py [example.txt]   (defaults to input.txt)
    name = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    ids = parse((Path(__file__).parent / name).read_text())
    print("Part 1:", part1(ids))
    print("Part 2:", part2(ids))
