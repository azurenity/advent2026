# for day 1, you will just need to find the top 3 most popular items in a list of items.
# we can initialise a hashmap to store the frequency of each item, and then sort the hashmap by value to get the top 3 items.

inputList = []

with open("day1/day1_input.txt", "r", encoding="utf-8") as file:    
    # lines = file.readlines() this still has the nextline characters
    for line in file:
        inputList.append(int(line))
    
counter = {}

for i in range(len(inputList)):
    if inputList[i] not in counter:
        counter[inputList[i]] = 1
    else:
        counter[inputList[i]] += 1

smallest = 0
smaller = 0
small = 0
count_lst = [0,0,0]

for index, (key, value) in enumerate(counter.items()):
    if smallest == 0:
        smallest = key
        count_lst[0] = value
        continue
    if value < count_lst[0]:
        small = smaller
        smaller = smallest
        smallest = key
        count_lst[2] = count_lst[1]
        count_lst[1] = count_lst[0]
        count_lst[0] = value
    elif value < count_lst[1]:
        small = smaller
        smaller = key
        count_lst[2] = count_lst[1]
        count_lst[1] = value
    elif value < count_lst[2]:
        small = key
        count_lst[2] = value
        
print(small, smaller, smallest)
print(small * smaller * smallest)    