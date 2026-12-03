import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    if not (0 <= k <= n):
        return {"pmf": 0.0, "cdf": 0.0 if k < 0 else 1.0}

    binomial_coefficient = math.factorial(n) / (
        math.factorial(k) * math.factorial(n - k))
    pmf = binomial_coefficient * (p ** k) * ((1 - p) ** (n - k))

    cdf = 0.0
    for i in range(0, k + 1):
        coeff = math.factorial(n) / (math.factorial(i) * math.factorial(n - i))
        cdf += coeff * (p ** i) * ((1 - p) ** (n - i))

    return {"pmf": pmf, "cdf": cdf}