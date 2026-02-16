def multiply_n_iterations(n: int, m: int):
    """Multiply n * m by adding m exactly |n| times. Returns (product, iterations)."""
    iterations = abs(n)
    result = 0
    for _ in range(iterations):
        result += m
    
    if n < 0:
        result = -result
    return result, iterations


def multiply_one_iteration(n: int, m: int):
    """
    Multiply n * m using the binary (Russian peasant) method.
    This uses O(log |n|) loop iterations (one loop over n's bits).
    Returns (product, iterations).
    """
    a = abs(n)
    b = m
    result = 0
    iterations = 0
    while a:
        iterations += 1
        if a & 1:
            result += b
        b <<= 1  
        a >>= 1  
    if n < 0:
        result = -result
    return result, iterations


if __name__ == "__main__":
    DEFAULT_N = 7
    DEFAULT_M = 5

    n, m = DEFAULT_N, DEFAULT_M

    prod_n, iters_n = multiply_n_iterations(n, m)
    prod_1, iters_1 = multiply_one_iteration(n, m)
    print(f"N={n}, M={m}")
    print(f"multiply_n_iterations: product={prod_n}, iterations={iters_n}")
    print(f"multiply_one_iteration: product={prod_1}, iterations={iters_1}")