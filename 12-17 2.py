def is_prime_helper(x, divisor):
    """
    Recursively checks if x is divisible by any number.
    :param x: the number to check
    :param divisor: current divisor to test
    :return: 1 if prime, 0 otherwise
    """
    if divisor == 1:
        return 1
    if x % divisor == 0:
        return 0
    return is_prime_helper(x, divisor - 1)


def function1(x):
    """
    Determines whether a natural number x is prime.
    :param x: natural number
    :return: 1 if prime, 0 otherwise
    """
    if x == 1:
        return 0
    return is_prime_helper(x, x // 2)


result = function1(17)

print(result)

