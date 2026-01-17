import string


# 1. Palindrome
def is_palindrome(text: str) -> bool:
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


# 2. Fibonacci
def fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError("n must be >= 0")
    if n == 0:
        return 0
    if n == 1:
        return 1

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


# 3. Count vowels
def count_vowels(text: str) -> int:
    vowels = "aąeęioóuy"
    return sum(1 for char in text.lower() if char in vowels)


# 4. Calculate discount
def calculate_discount(price: float, discount: float) -> float:
    if discount < 0 or discount > 1:
        raise ValueError("Discount must be between 0 and 1")
    return price * (1 - discount)


# 5. Flatten list
def flatten_list(nested_list: list) -> list:
    result = []

    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result


# 6. Word frequencies
def word_frequencies(text: str) -> dict:
    text = text.lower()

    for char in string.punctuation:
        text = text.replace(char, "")
    words = text.split()
    frequencies = {}
    for word in words:
        frequencies[word] = frequencies.get(word, 0) + 1
    return frequencies


# 7. Is prime
def is_prime(n: int) -> bool:
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
