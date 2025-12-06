total_dupes = 0

with open('day2-input.txt', 'r') as file:
    number_ranges = file.read().strip().split(',')
    number_ranges = [r.strip() for r in number_ranges]
    #print(ranges)
    for current_range in number_ranges:
        start, end = map(int, current_range.split('-'))
        for number_in_range in range(start, end +1):
            # look for numbers that duplicate the digits
            str_num = str(number_in_range)

            for num_length in range(1, len(str_num)):
                num_part = str_num[:num_length]
                if int(num_part * (len(str_num) // num_length)) == number_in_range:
                    print(f"    Match found: {num_part} repeated")
                    range_dupe_num = int(num_part * (len(str_num) // num_length))
                    print(f"       Duplicate number: {range_dupe_num}")
                    total_dupes += range_dupe_num
                    break



print (f"Total duplicate numbers: {total_dupes}")