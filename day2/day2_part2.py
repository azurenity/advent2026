# note that the answer will most likely be more than the 3268 that was previously obtained
# for this program, you want to make sure that the current element travels the most 
# so likely youll move like this with 'r', 'v', 'b', 'g', 'y', 'o'

# count, then move

counter = {
    "r": 0,
    "v": 0,
    "b": 0,
    'g': 0,
    "y": 0,
    "o": 0 
        }

with open("day2/day2_input.txt", 'r', encoding='utf-8') as file:
    line = file.read()

for i in range(len(line)):
    counter[line[i]] += 1

group = ['v','b','g','y','o','r']
# 5 4 3 2 1 0 

total_dist = 0
curr = "r"

for i in range(len(group)):
    if i == 0:
        total_dist += 6 * counter['r']
    else:
        if counter[group[i - 1]] == 0:
            continue
        total_dist += (6 - i + (group.index(curr) + 1) % 6) + 6 * (counter[group[i - 1]] - 1)
        curr = group[i - 1]
            
print(total_dist)
    