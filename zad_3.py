# Zadanie 3 (c)

def even_numbers(numbers):
  results = []
  for n in numbers:
    if n%2 == 0:
      results.append(n)
  return results

numbers_list = []
for i in range(1, 11):
  numbers_list.append(i)
results_list = even_numbers(numbers_list)
print(results_list)