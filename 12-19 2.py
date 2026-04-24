def count(a, b):
    """
    Counts the number of squares cut from an a × b rectangle.
    :param a: rectangle length
    :param b: rectangle width
    :return: number of squares
    """
    if a == 0 or b == 0:
        return 0
    if a == b:
        return 1
    if a > b:
        return 1 + count(a - b, b)
    else:
        return 1 + count(a, b - a)


result = count(8, 3)

print(result)

