# Day 1
# https://adventofcode.com/2025/day/1

# The safe has a dial with only an arrow on it; around the dial are the numbers 0 through 99 in order. 
# As you turn the dial, it makes a small click noise as it reaches each number.

import time

dial_pos = 50
zero_count = 0
item_number = 0
left_from_zero = 0


with open("day1-input.txt", "r") as f:
    puzzle_input = [line.strip() for line in f.readlines()]

print(f"puzzle_input: {len(puzzle_input)} lines")

for item in puzzle_input:
    item = item.strip()
    if not item:
        continue
    direction = item[0]
    amount = int(item[1:])


    item_number += 1

    print(f"start item: {item_number} - {item}, start dial_pos: {dial_pos} - starting zero_count: {zero_count}")

    if direction == "L":
        crossed_zero = False        # This is just use to determine whether to print debug info

        times_past_dial = 0


        dial_new_pos = (dial_pos - amount) % 100
        if (dial_pos - amount) < 0:
            crossed_zero = True
            print(f"   Moving left {amount} from {dial_pos}")
            for i in range(1, amount):
                if (dial_pos - i) % 100 == 0:
                    #print(f"   Passed dial 0 at position {i} ")
                    times_past_dial += 1

            zero_count += times_past_dial
            if dial_pos == 0 and times_past_dial > 0:               # starting at 0 going left, don't count this zero
                left_from_zero += 1
                #zero_count -= 1
            #if dial_new_pos == 0:
            #    zero_count -= 1

        if dial_new_pos == 0:       # Dial landed on zero exactly, +1 to count
            print(f" !!!!!!!! laneded on 0 !!!!!!!!")
            zero_count += 1
        if crossed_zero:
            print(f"    -- times past dial: {times_past_dial}  ---")
            print(f" Turn {direction} - from {dial_pos}, {amount} to {dial_new_pos}   - zero_count: {zero_count}")


    elif direction == "R":
        crossed_zero = False

        dial_new_pos = (dial_pos + amount) % 100
        if dial_pos + amount > 99:
            crossed_zero = True
            times_past_dial = ((dial_pos + amount) // 100) 
            zero_count += times_past_dial
            # if dial_pos == 0:
            #     zero_count -= 1
            if dial_new_pos == 0:
                zero_count -= 1

        if dial_new_pos == 0:        # Dial landed on zero exactly, +1 to count
            zero_count += 1

        if crossed_zero:
            print(f" --- crossed 0 +++")
            print(f"  vv Passed dial {times_past_dial} times   - {dial_pos - amount}")
            print(f" Turn {direction} - from {dial_pos}, {amount} to {dial_new_pos}   - zero_count: {zero_count}")


    else:
        raise ValueError(f"Unknown direction: {direction}")
    
    # if dial_new_pos == 0:
    #     zero_count += 1

    #print(f" Turn {direction} - from {dial_pos}, {amount} to {dial_new_pos}   - zero_count: {zero_count}")

    dial_pos = dial_new_pos
    #time.sleep(1)

print(f"\n\nzero count: {zero_count}")
print(f"left from zero count: {left_from_zero}")
    