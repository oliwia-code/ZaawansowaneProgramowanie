# Zadanie 5

def if_inlist(l: list, i: int) -> bool:
  return True if i in l else False

l = [1, 2, 3]
print(if_inlist(l, 3))
print(if_inlist(l, 4))