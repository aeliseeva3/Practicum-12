def combin(n, k):
    """
    Calculates a combinatorial combination.
    :param n: number
    :param k: number
    :return: combinatorial combination
    """
    if k == 0 or k == n:
        return 1
    if k > n:
        return 0
    return combin(n - 1, k - 1) + combin(n - 1, k)


result = combin(4, 2)

print(result)

