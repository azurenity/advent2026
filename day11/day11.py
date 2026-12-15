input_list = []

with open("day11/day11_input.txt", "r", encoding="utf-8") as file:    
    # lines = file.readlines() this still has the nextline characters
    for line in file:
        input_list.append(line.replace("\n", ""))

def predicate(acc, comparator, number):
    return acc < number if comparator == "<" else acc > number

def evaluate(acc, sign, number2):
    return acc + number2 if sign == "+" else number2 - acc

acc = 2026
for input in input_list:
    temp = input.split(" ")[2:]
    sign = temp[1]
    if "if" in temp:
        # then check conditional and if so carry out
        if predicate(acc, temp[-2], int(temp[-1])):
            if sign == "+":
                acc = evaluate(acc, sign, int(temp[2]))
            else:
                acc = evaluate(acc, sign, int(temp[0]))
    else:
        if sign == "+":
            acc = evaluate(acc, sign, int(temp[2]))
        else:
            acc = evaluate(acc, sign, int(temp[0]))

print(acc)
