def ind_maxlist(a):
    """
    Calculating the index of the maximum element.
    :param a: list
    :return: index of the maximum element
    """
    if len(a) == 1:
        return 0
    idx_rest = ind_maxlist(a[1:])
    if a[0] >= a[1 + idx_rest]:
        return 0
    else:
        return 1 + idx_rest


result = ind_maxlist([2, 5, 9])

print(result)

