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


total_amps = 0

# Iterate through grid and count ampersand around each ampersand
for row in range(len(grid)):
    for col in range(len(grid[row])):
        if grid[row][col] == '@':
            amp_count = count_surrounding_amps(grid, row, col)
            #print(f"Ampersand at ({row}, {col}) has {amp_count} amps around it")
            if amp_count < 4:
                print(f"Ampersand at ({row}, {col}) has {amp_count} amps around it")
                total_amps += 1

print(f"--- count: {total_amps} ---")