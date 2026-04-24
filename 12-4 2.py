def sum_progress(a1, r, n):
    """
    Finding the sum of n terms of a progression.
    :param a1: first term
    :param r: difference
    :param n: n-th term
    :return: sum of n terms of a progression
    """
    if n == 1:
        return a1
    an = a1 + (n - 1) * r
    return an + sum_progress(a1, r, n - 1)


result = sum_progress(2, 2, 8)

print(result)

