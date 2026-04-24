def odd_list(a, n):
    """
    Returns a list of even values.
    :param a: list
    :param n: elements of a list
    :return: list of even values
    """
    if n == 0:
        return []
    rest = odd_list(a, n - 1)
    if a[n - 1] % 2 == 0:
        return rest + [a[n - 1]]
    else:
        return rest


result = odd_list([2, 7, 8], 3)

print(result)

