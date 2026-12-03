import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    dot_prod = float(sum(x*y for x, y in zip(a, b)))
    norm_a = (sum(x**2 for x in a))**0.5
    norm_b = (sum(y**2 for y in b))**0.5
    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0
    return dot_prod/(norm_a*norm_b)