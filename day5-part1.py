with open('day5-input.txt', 'r') as f:
    content = f.read()

# Parse the id ranges
lines = content.strip().split('\n')
id_ranges = {}
available_ingredients_list = []
unique_fresh_ingredients = []
after_break = False


for line in lines:
    if '-' in line:
        start, stop = line.split('-')
        print(f"Parsing range from {start} to {stop}")
        id_ranges[line] = (int(start), int(stop))
    if line == '':
        print(f" --- break ---")
        after_break = True
    if after_break:
        if line != '':
            print(f"available_ingredients id: {line}")
            available_ingredients_list.append(line)


for id in available_ingredients_list:
    for range_key, (start, stop) in id_ranges.items():
        id_int = int(id)
        if start <= id_int <= stop:
            print(f"ID {id} is fresh, because it's in {range_key}")
            unique_fresh_ingredients.append(id)
            

print(id_ranges)

print("Unique fresh ingredients IDs:")
print(set(unique_fresh_ingredients))    
print(f" count: {len(set(unique_fresh_ingredients))}")