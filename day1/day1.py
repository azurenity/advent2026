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

largest = 0
larger = 0
large = 0
count_lst = [0,0,0]

for index, (key, value) in enumerate(counter.items()):
    if largest == 0:
        largest = key
        count_lst[0] = value
        continue
    if value > count_lst[0]:
        large = larger
        larger = largest
        largest = key
        count_lst[2] = count_lst[1]
        count_lst[1] = count_lst[0]
        count_lst[0] = value
    elif value > count_lst[1]:
        large = larger
        larger = key
        count_lst[2] = count_lst[1]
        count_lst[1] = value
    elif value > count_lst[2]:
        large = key
        count_lst[2] = value
        
print(large, larger, largest)
print(large * larger * largest)    