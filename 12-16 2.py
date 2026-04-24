def ten_to_n(x, n):
    """
    Converts a natural number from decimal to base n.
    :param x: natural number in decimal
    :param n: target base (2-16)
    :return: number in base n
    """
    digits = "0123456789ABCDEF"
    if x < n:
        return digits[x]
    return ten_to_n(x // n, n) + digits[x % n]


result = ten_to_n(255, 16)

print(result)

