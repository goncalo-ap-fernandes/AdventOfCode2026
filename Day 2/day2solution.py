# A robot travels by receiving the next waypoint to reach.
# The waypoints repeat in this manner: roygbvroygbvroygbvroygbv...
# Robot starts at r (if it were to move to the next o, it would move 1 space)
# Part 1: Given a string of instructions, how many spaces would the robot move
# Part 2: Rearrange the input so that the robot always travels the furthest possible

with open("Day 2/exampleinput.txt") as f:
    lines = f.read().splitlines()

with open("Day 2/input.txt") as f:
    line = f.read().replace("\n", "")

def calculate_total_moved(instructions):
    order = "roygbv"
    current_pos = 0
    total_moved = 0

    for letter in instructions:
        new_pos = order.index(letter)
        if new_pos-current_pos==0:
            total_moved += 6
        else:
            total_moved += (new_pos - current_pos) % 6
        current_pos = new_pos
    return total_moved

def calculate_rearranged(instructions:str):
    max_distance_order = "rvbgyo"
    total_moved = 0
    new_instructions = ""

    next_letter_count = instructions.count(max_distance_order[0])
    total_moved += 6 * next_letter_count
    new_instructions += max_distance_order[0] * next_letter_count

    backwards_inc = 1
    for i in range(1, 6):
        next_letter_count = instructions.count(max_distance_order[i])
        if next_letter_count == 0:
            backwards_inc += 1
        else:
            total_moved += 6 - backwards_inc
            backwards_inc = 1
            total_moved += 6 * (next_letter_count-1)
            new_instructions += max_distance_order[i] * next_letter_count


    return new_instructions, total_moved
    
#for line in lines:
    #print(calculate_total_moved(line))
    #print(calculate_rearranged(line))

print(calculate_total_moved(line))
print(calculate_rearranged(line))