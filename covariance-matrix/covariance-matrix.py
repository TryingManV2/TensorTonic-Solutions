import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    x = np.asarray(X, dtype=float)
    n_samples, n_features = x.shape
    centered = x - x.mean(axis=0)          
    return (centered.T @ centered) / (n_samples - 1)