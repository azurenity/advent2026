# doesnt seem like this question have any tricks, just need to follow the instructions and output the password

# can just use a while loop for the password until u get sufficient length of the string
# then extract the password from the string

input_list = []
with open("day8/day8_input.txt", "r", encoding="utf-8") as file:    
    # lines = file.readlines() this still has the nextline characters
    for line in file:
        important_info = line.split(":")[1].replace("\n", "")
        input_list.append(important_info)

seed = input_list[0][1:]
pos = int(input_list[1][1:])
length = int(input_list[2][1:])
curr = 0
iteration = 1

while len(seed) < pos + length:
    seed = seed + seed[curr: curr + iteration][::-1]
    curr += 1
    iteration += 1

print(seed[pos - 1: length + pos - 1])
    