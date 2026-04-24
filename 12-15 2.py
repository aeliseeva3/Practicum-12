def ten_to_bin(x):
    """
    Converts a natural number from decimal to binary.
    :param x: natural number in decimal
    :return: binary representation
    """
    if x == 0:
        return "0"
    if x == 1:
        return "1"
    return ten_to_bin(x // 2) + str(x % 2)


result = ten_to_bin(13)

print(result)

