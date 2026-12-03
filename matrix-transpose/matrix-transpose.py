import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    res = [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]
    return res