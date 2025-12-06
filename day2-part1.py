total_dupes = 0

with open('day2-input.txt', 'r') as file:
    number_ranges = file.read().strip().split(',')
    number_ranges = [r.strip() for r in number_ranges]
    #print(ranges)
    for current_range in number_ranges:
        start, end = map(int, current_range.split('-'))
        #print(f"Range: {start} to {end}")
        for number_in_range in range(start, end +1):
            #print(f"  Number: {number_in_range}")
            # look for numbers that duplicate the digits
            str_num = str(number_in_range)
            mid = len(str_num) // 2
            first_half = str_num[:mid]
            second_half = str_num[mid:]
            if first_half == second_half:
                print(f"    Match found: {first_half} == {second_half}")
                range_dupe_num = int(str(first_half) +str(second_half))
                print(f"       Duplicate number: {range_dupe_num}")
                total_dupes += range_dupe_num

        # go through each number in the range and check for duplicates
        
        # Day 2
print (f"Total duplicate numbers: {total_dupes}")