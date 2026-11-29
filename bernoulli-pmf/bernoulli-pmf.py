import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    def pmf(i):
        return p if i==1 else 1-p if i==0 else 0
    
    return {"pmf": [pmf(j) for j in x],
            "mean": p,
            "variance": p*(1-p)}