def simmetr(s, i, j):
    """
    Checks if the substring is symmetric.
    :param s: the string
    :param i: start index
    :param j: end index
    :return: True if symmetric, False otherwise
    """
    if i >= j:
        return True
    if s[i] != s[j]:
        return False
    return simmetr(s, i + 1, j - 1)


result = simmetr("abccba", 0, 5)

print(result)

