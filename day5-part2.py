import itertools



with open('day5-examples.txt', 'r') as f:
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



# loop through the ranges and remove ones that are contained in others
print(f" id_ranges count: {len(id_ranges)}")
largest_range = 1
largest_range_name = ""
largest_start = 0
largest_stop = 0
for range_key, (start, stop) in id_ranges.items():
    if stop - start + 1 > largest_range:
        largest_range = stop - start + 1
        largest_start = start
        largest_stop = stop
        largest_range_name = range_key

print(f" largest range size: {largest_range} - {largest_range_name}")

# go through and remove all that are in the largest range
for range_key, (start, stop) in id_ranges.copy().items():
    if stop < largest_stop and start > largest_start:
        print(f" Removing contained range: {range_key}")
        del id_ranges[range_key]

print(f" id_ranges count after removal: {len(id_ranges)}")

#This gives memory error for large ranges
combined_set = set(itertools.chain.from_iterable(range(start, stop + 1) for start, stop in id_ranges.values()))

#for start, stop in id_ranges.values():
    #print(f"Range from {start} to {stop} has {stop - start + 1} items")

# combined_chain = itertools.chain.from_iterable(range(start, stop + 1) for start, stop in id_ranges.values())

# print(f"combined_chain: {list(combined_chain)}")


# combined_set = set(combined_chain)



print("All fresh ingredient IDs from ranges:")
print(combined_set)
print(f" count: {len(combined_set)}")