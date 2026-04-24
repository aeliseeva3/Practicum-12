def numbers(x):
    """
    Prints the digits of a natural number in reverse order.
    :param x: natural number
    :return: number in reverse order
    """
    if x < 10:
        print(x)
        return
    print(x % 10)
    numbers(x // 10)


numbers(12345)

