def progress(a1, r, n):
    """
    Finding the n-th term of the progression.
    :param a1: first term
    :param r: difference
    :param n: n-th term
    :return: n-th term of the progression
    """
    if n == 1:
        return a1
    return r + progress(a1, r, n - 1)


result = progress(2,2,8)

print(result)

