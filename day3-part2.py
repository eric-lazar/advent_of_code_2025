with open('day3-input.txt', 'r') as f:
    lines = [line.rstrip('\n') for line in f]
    total_largest_values = 0
    for line in lines:
        largest_value_str = ""
        largest_value = 0
        values_remaining = 12
        print(f"\n\n -- line (input): {line}")
        # find largest number in the line (excluding last 11 digits)

        start_pos = 0
        while values_remaining > 0:

            next_largest_number = 0

            for next_number_pos in range(start_pos, len(line)-values_remaining+1):
                # next_number_pos is an int
                next_number_str = line[next_number_pos]
                #next_number_str = str(next_number)
                #print(f" --- start_pos: {start_pos} - {len(line)-values_remaining} - next_number_pos: {next_number_pos} -  str(next_number): {next_number_str}")
                #if next_number_pos != first_number_pos:
                if int(next_number_str) > next_largest_number:
                    next_largest_value_str = next_number_str
                    next_largest_number = int(next_number_str)
                    largest_number_pos = next_number_pos

                    #print(f"         NEW LARGEST:  pos: {next_number_pos}  from start_pos: {start_pos} - current_number_str: {next_number_str}, largest_value: {next_largest_value_str}")

                # done with next_number_pos

            start_pos = largest_number_pos + 1
            # done with line

            largest_value_str = largest_value_str + str(next_largest_value_str)
            largest_value = int(largest_value_str)
            #print(f" ==================  largest_value after checking all next numbers: {largest_value}")
            values_remaining -= 1
            #print(f"  values_remaining: {values_remaining}")

        total_largest_values += int(largest_value)        
        print(f"LARGEST VALUE IN LINE: {largest_value}")

    
print(f"TOTAL LARGEST VALUES: {total_largest_values}")



