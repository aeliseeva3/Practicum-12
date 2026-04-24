def maxlist(a):
    """
    Calculating the maximum element of a list.
    :param a: list
    :return: maximum element of a list
    """
    if len(a) == 1:
        return a[0]
    rest_max = maxlist(a[1:])
    return a[0] if a[0] > rest_max else rest_max


result = maxlist([5, 11, 2])

print(result)

