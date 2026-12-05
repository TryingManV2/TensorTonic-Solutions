import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    arr = np.asarray(matrix, dtype=np.float64)
    rows, columns = arr.shape

    if axis == 0:
        for j in range(columns):
            col = arr[:, j]
            if norm_type == "l1":
                c = np.sum(np.abs(col))
            elif norm_type == "l2":
                c = np.linalg.norm(col, ord=2)
            else:
                c = np.max(np.abs(col))
            arr[:, j] = col / c if c > 0 else 0.0

    elif axis == 1:
        for i in range(rows):
            row = arr[i, :]
            if norm_type == "l1":
                c = np.sum(np.abs(row))
            elif norm_type == "l2":
                c = np.linalg.norm(row, ord=2)
            else:
                c = np.max(np.abs(row))
            arr[i, :] = row / c if c > 0 else 0.0

    else:
        if norm_type == "l1":
            c = np.sum(np.abs(arr))
        elif norm_type == "l2":
            c = np.linalg.norm(arr, ord="fro")
        else:
            c = np.max(np.abs(arr))
        arr = arr / c if c > 0 else np.zeros_like(arr)

    return arr