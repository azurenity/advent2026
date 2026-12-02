# given a programme, find the last element that the robot is at 
# we are always given this: roygbv
# and with the programme, we would like to traverse to the next element stated in the program
# Approach: store all the keys with values of the distance from the start
# this means that r: 0, o: 1, etc
# then afterwards, as we are iterating thru the program, first take the current element
# find the distance btwn that current element and the program's element
# then add it to the total

total_distance = 0
colour_dict = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
curr_colour = "r"

with open("day2/day2_input.txt","r", encoding="utf-8") as file:
    line = file.read()
    
for i in range(len(line)):
    next_direction = line[i]
    if curr_colour == next_direction:
        total_distance += 6
    else:
        if colour_dict[curr_colour] > colour_dict[next_direction]:
            total_distance += 6 - colour_dict[curr_colour] + colour_dict[next_direction]
        else:
            total_distance += colour_dict[next_direction] - colour_dict[curr_colour] # same "group"
    curr_colour = next_direction

print(total_distance)