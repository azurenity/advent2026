# Figure out the fewest number of instructions required to reprint each barcode in the list. 
# What is the total number of required instructions?

# This is just a normal for loop, where each time u do it, you set a strict array size
# insert any elements that isnt ?
# if the element overlaps, check if they are the same, if not continue
# if it passes the whole thing, add it to the total sum (shd pass even if the array is empty, i.e all ?)

input_list = []

with open("day4/day4_input.txt", "r", encoding="utf-8") as file:    
    # lines = file.readlines() this still has the nextline characters
    for line in file:
        input_list.append(line.replace("\n", ""))

print(input_list)