def search(a, x):
    """
    Is among the values ​​of the list, number.
    :param a: list
    :param x: number
    :return: 1 if values of the list, else 0
    """
    if len(a) == 0:
        return 0
    if a[0] == x:
        return 1
    return search(a[1:], x)


result = search([2, 3, 7, 9], 7)

print(result)

