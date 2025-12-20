# Zadanie 6

def list_plus_list(a: list, b: list) -> list:
  plus = set(a + b)
  results = []
  for i in plus:
    results.append(i ** 3)
  return results

a = [1, 2, 3]
b = [1, 4, 5]

result = list_plus_list(a, b)
print(result)
print(type(result))