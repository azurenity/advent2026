# NOTE THAT IT TAKES LIKE 80GB OF MY RAM TO RUN THIS
# I ADVISE TO USE ANOTHER SOLUTION INSTEAD

input_list = []

with open("day11/day11_input.txt", "r", encoding="utf-8") as file:
    for line in file:
        input_list.append(line.replace("\n", ""))

input_list.reverse()


def predicate(acc, comparator, number):
    return acc < number if comparator == "<" else acc > number


def evaluate(acc, sign, number2):
    return acc - number2 if sign == "+" else number2 - acc


number_set = {2026}

for input in input_list:
    new_list = set()

    for number in number_set:
        new_set = set()
        temp = input.split(" ")[2:]
        sign = temp[1]

        if "if" in temp:
            if sign == "+":
                previous = evaluate(number, sign, int(temp[2]))
            else:
                previous = evaluate(number, sign, int(temp[0]))

            # Case 1: the instruction was executed
            # The predicate must be true for the previous value
            if predicate(previous, temp[-2], int(temp[-1])):
                new_set.add(previous)

            # Case 2: the instruction was skipped
            # The predicate must be false for the current value
            if not predicate(number, temp[-2], int(temp[-1])):
                new_set.add(number)

        else:
            if sign == "+":
                previous = evaluate(number, sign, int(temp[2]))
            else:
                previous = evaluate(number, sign, int(temp[0]))

            new_set.add(previous)

        new_list.update(new_set)

    number_set = new_list

print(len(number_set))