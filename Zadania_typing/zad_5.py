# Zadanie 5

def if_inlist(numbers: list, i: int) -> bool:
    return True if i in numbers else False


numbers_list = [1, 2, 3]
print(if_inlist(numbers_list, 3))
print(if_inlist(numbers_list, 4))
