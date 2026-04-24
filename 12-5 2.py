def mod_number(a, b):
    """
    Finding the remainder of the division of natural numbers.
    :param a: natural number
    :param b: natural number
    :return: remainder of the division 
    """
    if a < b:
        return a
    return mod_number(a - b, b)


result = mod_number(10, 3)

print(result)

