# Given a grid with trees (#) and ground (.) find all squares
# A square exists when there are trees in all of the corners of said square

with open("Day 3/exampleinput.txt") as f:
    example_lines = f.read().splitlines()

with open("Day 3/input.txt") as f:
    lines = f.read().splitlines()

def find_squares(grid):
    squares = 0
    for x, line in enumerate(grid):
        for y, c in enumerate(line):
            # if not #, skip
            if c != "#":
                continue

            for y_2, c_2 in enumerate(line):
                if y_2 <= y or c_2 != "#":
                    continue

                # calculate side length
                side = y_2 - y
                if x + side >= len(grid):
                    continue

                third = x + side
                if grid[third][y] == "#" and grid[third][y_2] == "#":
                    squares += 1
    return squares

def find_tilted_squares(grid):
    squares = 0
    counted_coords = []
    for x, line in enumerate(grid):
        for y, c in enumerate(line):
            # if not #, skip
            if c != "#":
                continue
    
            for x_2, line_2 in enumerate(grid):
                if x_2 <= x:
                    continue
                for y_2, c_2 in enumerate(line_2):
                    if y_2 == y or c_2 != "#" or ((x_2, y_2)) in counted_coords:
                        continue
                    #counted_coords.append((x_2, y_2))
        
                    # calculate vector components
                    vector_x = x_2 - x
                    vector_y = y_2 - y
                    #print(f"vector_x = {vector_x} and vector_y = {vector_y}")
                    if y_2 < y:
                        temp = vector_x
                        vector_x = -vector_y
                        vector_y = temp
                    else:
                        temp = vector_x
                        vector_x = vector_y
                        vector_y = -temp
                    #print(f"new vector_x = {vector_x} and new vector_y = {vector_y}")
                    new_x_1 = x + vector_x
                    new_x_2 = x_2 + vector_x
                    new_y_1 = y + vector_y
                    new_y_2 = y_2 + vector_y
                    if new_x_1 >= len(grid) or new_y_1 >= len(line) or new_x_2 >= len(grid) or new_y_2 >= len(line):
                        continue
                    if new_x_1 < 0 or new_y_1 < 0 or new_x_2 < 0 or new_y_2 < 0:
                        continue
        
                    if grid[new_x_1][new_y_1] == "#" and grid[new_x_2][new_y_2] == "#":
                        squares += 1
    return squares//2

example_squares = find_squares(example_lines)
squares = find_squares(lines)
example_tilted_squares = find_tilted_squares(example_lines)
tilted_squares = find_tilted_squares(lines)
print(example_squares)
print(squares)
print(example_tilted_squares)
print(tilted_squares)



