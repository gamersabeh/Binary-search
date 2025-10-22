my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
target = 7
lower_value = 0
higher_value = len(my_list) - 1
while lower_value <= higher_value:
    middle_value = (lower_value + higher_value) // 2
    if my_list[middle_value] == target:
        print("The value is at index: ",my_list[middle_value])
        break
    elif my_list[middle_value] < target:
        lower_value = middle_value + 1
    else:
        higher_value = middle_value - 1