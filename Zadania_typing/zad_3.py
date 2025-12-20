# Zadanie 3

def if_even(number) -> bool:
    return True if number % 2 == 0 else False


result_ifeven2 = if_even(2)
result_ifeven3 = if_even(3)

if result_ifeven2:
    print('Liczba parzysta')
else:
    print('Liczba nieparzysta')

if result_ifeven3:
    print('Liczba parzysta')
else:
    print('Liczba nieparzysta')
