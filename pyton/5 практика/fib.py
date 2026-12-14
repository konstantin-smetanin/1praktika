def fib(n):
    if n < 0:
        raise ValueError("n должно быть неотрицательным")
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)
if __name__ == "__main__":
    test_values = [0, 1, 2, 5, 10]
    for n in test_values:
        print(f"fib({n}) = {fib(n)}")

