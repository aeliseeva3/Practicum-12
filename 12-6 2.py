def degree5(n):
    """
    Calculating the power of 5.
    :param n: natural number
    :return: power
    """
    if n == 1:
        return 0
    if n % 5 != 0:
        return -1
    prev = degree5(n // 5)
    if prev == -1:
        return -1
    return 1 + prev


result = degree5(25)

print(result)

