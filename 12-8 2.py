def fib(k):
    """
    Calculations of the k-th term of the Fibonacci sequence.
    :param k: term of the Fibonacci
    :return: k-th term of the Fibonacci
    """
    if k == 1 or k == 2:
        return 1
    return fib(k - 1) + fib(k - 2)


result = fib(5)

print(result)

