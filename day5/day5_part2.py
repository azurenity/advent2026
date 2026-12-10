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
        
# [1->9] [0->7] [bksp] [*6] [*9] [9] [2] [oct] [/3]
def permute():
    unique_nums = {0}
    pending = [0]
    while pending:
        curr_num = pending.pop()
        # no restrictions regarding number of operations
        for i in range(9):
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
            if next_sum < 10000 and next_sum not in unique_nums:
                unique_nums.add(next_sum)
                pending.append(next_sum)
    return sum(unique_nums)    
    
print(permute())
