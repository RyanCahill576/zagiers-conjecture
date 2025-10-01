def beta(n, m, memo={}):
    """
    Compute β_{n,m} using recursion and summation.
    Uses memoization (dictionary) to avoid recalculating.
    """

    # Base cases
    if n == 0 and m == 1:
        return 1
    if n == 0:
        return 0
    if m == 0:
        return 0

    # Check if already computed
    if (n, m) in memo:
        return memo[(n, m)]

    # Recursive formula
    summation = 0
    for k in range(1, m):  # this is the sigma
        summation += beta(n - 1, k, memo) * beta(n - 1, m - k, memo)

    result = 2 * beta(n - 1, m, memo) + summation

    # Save result
    memo[(n, m)] = result
    return result


# Example: compute β_{2,3}
n = int(input("Enter n: "))
m = int(input("Enter m: "))
print(f"β_{{{n},{m}}} = {beta(n, m)}")
