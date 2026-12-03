import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    x = np.asarray(X)
    n_samples, n_features = x.shape
    means = x.mean(axis=0) 
    cov = np.empty((n_features, n_features))
    c = x - means
    for i in range(n_features):
        for j in range(i, n_features):
            cov[i, j] = cov[j, i] = c[:, i] @ c[:, j] / (n_samples - 1)
    return cov