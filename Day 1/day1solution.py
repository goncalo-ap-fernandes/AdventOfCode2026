# Part 1: Given a list of IDs (integers), return the 3 MOST common IDs and multiply them together.
# Part 2: Given a list of IDs (integers), return the 3 LEAST common IDs and multiply them together.
import math

#with open("Day 1/exampleinput.txt") as f:
#    lines = f.read().splitlines()

with open("Day 1/input.txt") as f:
    lines = f.read().splitlines()

counter = {}
for id in lines:
    id = int(id)
    try:
        counter[id] += 1
    except Exception:
        counter[id] = 1
#print(counter)

def find_new_lowest(ids):
    lowest_id = 0
    lowest_n = math.inf
    for (id, n) in ids:
        if n < lowest_n:
            lowest_id = id
            lowest_n = n
    return lowest_id, lowest_n

def find_new_highest(ids):
    highest_id = 0
    highest_n = 0
    for (id, n) in ids:
        if n > highest_n:
            highest_id = id
            highest_n = n
    return highest_id, highest_n

most_common = []
lowest_counter_in_list = 0
id_with_lowest_counter = 0

least_common = []
highest_counter_in_list = 0
id_with_highest_counter = 0
for id, n in counter.items():
    if not (len(most_common) >= 3 and n < lowest_counter_in_list):
        most_common.append((id, n))
        id_with_lowest_counter, lowest_counter_in_list = find_new_lowest(most_common)
    if n >= lowest_counter_in_list and len(most_common) > 3:
        most_common.remove((id_with_lowest_counter, lowest_counter_in_list))

    if not (len(least_common) >= 3 and n > highest_counter_in_list):
        least_common.append((id, n))
        id_with_highest_counter, highest_counter_in_list = find_new_highest(least_common)
    if n <= highest_counter_in_list and len(least_common) > 3:
        least_common.remove((id_with_highest_counter, highest_counter_in_list))

print(most_common)
print(least_common)
total_most_common = 1
total_least_common = 1
for (id, n) in most_common:
    total_most_common *= id
for (id, n) in least_common:
    total_least_common *= id
print(total_most_common)
print(total_least_common)


        


