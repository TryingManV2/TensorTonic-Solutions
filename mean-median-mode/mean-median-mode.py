from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    x = sorted(x)
    n = len(x)
    mean = (float(sum(a for a in x)))/n
    if n % 2 == 1:
        median = x[n // 2]                       
    else:
        median = (x[n // 2 - 1] + x[n // 2]) / 2 
    mode = Counter(x).most_common(1)[0][0]
    return {"mean": mean, "median": median, "mode": mode}