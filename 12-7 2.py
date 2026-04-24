def nod(a, b):
    """
    Greatest common divisor of two natural numbers.
    :param a: natural number
    :param b: natural number
    :return: greatest common divisor
    """
    if b == 0:
        return a
    return nod(b, a % b)


result = nod(48, 18)

print(result)

