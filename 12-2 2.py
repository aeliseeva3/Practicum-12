def count(n):
    """
    Calculator of the number of digits of a natural number.
    :param n: natural number
    :return: number of digits
    """
    if n < 10:
        return 1
    return 1 + count(n // 10)


result = count(35)

print(result)

