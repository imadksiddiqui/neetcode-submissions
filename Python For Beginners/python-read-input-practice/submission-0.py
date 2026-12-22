def add_two_numbers() -> int:
    array = input().split(",")
    res = 0
    for a in array:
        res += int(a)
    return res
    



# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
