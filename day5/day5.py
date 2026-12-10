# Considering just the buttons on the Elves' fancy microwave, 
# what is the sum of every number reachable in at most three button presses?

# lets code the functions first

'''
[A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.
[*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
[/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
[A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.
[oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
[bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.
'''

# with the functions, we perform backtracking to pass thru all the elements.

# 1. start with 0
# then with the functions, perform the actions with 0 
# [1->9] [0->7] [bksp] [*6] [*9] [9] [2] [oct] [/3]

# all int functions here
def multiply_num(multiplier): # 0, 1
    return lambda x: x * multiplier

def backspace(): # 2
    return lambda x: x // 10

def add_num(num_to_add): # 3, 4
    return lambda x: x * 10 + num_to_add

def floor(factor): # 5
    return lambda x: x // factor

# str instead
def change_num(original: str, final: str) -> int: # 6, 7
    def helper(num: int):
        str_num = str(num)
        for i in range(len(str_num)):
            if str_num[i] == original:
                str_num = str_num[:i] + final + str_num[i + 1 :]
        return int(str_num)
    return helper

def octal(num): # 8
    lst = []
    final = 0
    while num:
        lst.append(num % 8)
        num = num // 8
    for i in range(len(lst) - 1, -1, -1):
        final = final * 10 + lst[i]
    return final



with open("day5/day5_input.txt", "r", encoding="utf-8") as file:    
    # lines = file.readlines() this still has the nextline characters
    lst_of_operations = file.read().split(" ")
        
# [1->9] [0->7] [bksp] [*6] [*9] [9] [2] [oct] [/3]
def permute():
    unique_nums = set()
    def backtracking(curr_num, num_of_operations):
        if num_of_operations == 3:
            return
        for i in range(len(lst_of_operations)):
            if i == 0:
                next_sum = change_num("1", "9")(curr_num)
            elif i == 1:
                next_sum = change_num("0", "7")(curr_num)
            elif i == 2:
                next_sum = backspace()(curr_num)
            elif i == 3:
                next_sum = multiply_num(6)(curr_num)
            elif i == 4:
                next_sum = multiply_num(9)(curr_num)
            elif i == 5:
                next_sum = add_num(9)(curr_num)
            elif i == 6:
                next_sum = add_num(2)(curr_num)
            elif i == 7:
                next_sum = octal(curr_num)
            else:
                next_sum = floor(3)(curr_num)
            unique_nums.add(next_sum)
            backtracking(next_sum, num_of_operations + 1)

    backtracking(0, 0)
    return sum(unique_nums)    
    
print(permute())