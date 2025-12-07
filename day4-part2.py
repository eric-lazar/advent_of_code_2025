# This is totally vibe coded!

# Read the file into an array
with open('day4-input.txt', 'r') as f:
    grid = [line.rstrip('\n') for line in f.readlines()]

# Function to count ampersand around a position
def count_surrounding_amps(grid, row, col):
    count = 0
    # Check all 8 directions: up, down, left, right, and 4 diagonals
    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1)
    ]
    
    for dr, dc in directions:
        new_row, new_col = row + dr, col + dc
        if 0 <= new_row < len(grid) and 0 <= new_col < len(grid[new_row]):
            if grid[new_row][new_col] == '@':
                count += 1
    
    return count


def remove_roll(grid, row, col):
    # Convert the string row to a list to modify it
    row_list = list(grid[row])
    row_list[col] = '.'
    # Convert back to string and update the grid
    grid[row] = ''.join(row_list)



total_amps = 0
total_rolls_removed = 0
rolls_can_be_removed = True


while rolls_can_be_removed:
    # Iterate through grid and count ampersand around each ampersand
    print("\n\nStarting new pass through grid:")
    total_amps = 0
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if grid[row][col] == '@':
                amp_count = count_surrounding_amps(grid, row, col)
                #print(f"Ampersand at ({row}, {col}) has {amp_count} amps around it")
                #print(f"amp_count: {amp_count}")
                if amp_count < 4:

                    # This is a roll that can be removed
                    remove_roll(grid, row, col)
                    total_rolls_removed += 1
                    

                    print(f"Ampersand at ({row}, {col}) has {amp_count} amps around it")

                    print("\n\nGrid after removal:")
                    for line in grid:
                        print(line)
                    total_amps += 1


    if total_amps > 0:
        rolls_can_be_removed = True
    else:
        rolls_can_be_removed = False

print(f"--- total rolls removed: {total_rolls_removed} ---")