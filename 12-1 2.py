def pownum(a, n):
    """
    Calculation of the power of a real number.
    :param a: real number
    :param n: natural number
    :return: power
    """
    if n == 0:
        return 1
    else:
        return a * pownum(a, n - 1)


result = pownum(5,3)

print(result)

