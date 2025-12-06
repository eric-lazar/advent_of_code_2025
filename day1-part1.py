# Day 1
# https://adventofcode.com/2025/day/1

# The safe has a dial with only an arrow on it; around the dial are the numbers 0 through 99 in order. 
# As you turn the dial, it makes a small click noise as it reaches each number.

import time

dial_pos = 50
zero_count = 0


with open("day1-input.txt", "r") as f:
    puzzle_input = [line.strip() for line in f.readlines()]

print(f"puzzle_input: {len(puzzle_input)} lines")

for item in puzzle_input:
    item = item.strip()
    if not item:
        continue
    direction = item[0]
    try:
        amount = int(item[1:])
    except ValueError:
        raise ValueError(f"Invalid amount in line: {item}")

    if direction == "L":
        dial_pos = (dial_pos - amount) % 100


    elif direction == "R":
        dial_pos = (dial_pos + amount) % 100
    else:
        raise ValueError(f"Unknown direction: {direction}")
    
    if dial_pos == 0:
        zero_count += 1
    print(f"Turn {direction} {amount} to {dial_pos}")

    #time.sleep(1)

print(f"zero count: {zero_count}")
    