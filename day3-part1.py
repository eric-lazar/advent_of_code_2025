with open('day3-input.txt', 'r') as f:
    lines = [line.rstrip('\n') for line in f]
    total_largest_values = 0
    for line in lines:
        largest_value = 0
        print(line)
        # find largest number in the line
        for first_number_pos in range(0, len(line)-1):
            # first_number is an int
            first_number = line[first_number_pos]
            
            for second_number_pos in range(int(first_number_pos), len(line)):
                # second_number is an int
                second_number = line[second_number_pos]
                if second_number_pos != first_number_pos:
                    #print(f"   str(first_number): {str(first_number)}, str(second_number): {str(second_number)}")
                    current_number_str = str(first_number) + str(second_number)
                    #print(f"   current_number_str: {current_number_str}")
                    if int(current_number_str) > largest_value:
                        largest_value = int(current_number_str)
                        #print(f"  NEW LARGEST:  current_number_str: {current_number_str}, largest_value: {largest_value}")
        total_largest_values += int(largest_value)        
        print(f"LARGEST VALUE IN LINE: {largest_value}")
    print(f"TOTAL LARGEST VALUES: {total_largest_values}")



