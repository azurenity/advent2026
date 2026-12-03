# for today's question, we could iterate through
# the rows first, find the hashtags
# whenever we locate a hashtag, triangulate the distance btwn the current element and the element
# then afterwards check if [row, col + dist] and [row + dist, col + dist] contains a #
# if so, then that will be counted as one square 


inputList = []
total_count = 0

with open("day3/day3_input.txt", "r", encoding="utf-8") as file:    
    # lines = file.readlines() this still has the nextline characters
    for line in file:
        inputList.append(list(line.replace("\n", "")))

nrows = len(inputList)
ncols = len(inputList[0])
row = 0
for col in range(ncols):
    while row < nrows:
        if inputList[row][col] == "#":
            for i in range(row + 1, nrows):
                if inputList[i][col] == "#":
                    dist = i - row
                    if col + dist >= ncols:
                        continue
                    if inputList[i][col + dist] == "#" and inputList[row][col + dist] == "#":
                        total_count += 1
        row += 1
    row = 0

print(total_count)
            
            
            