import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    x = np.asarray(X)
    n_samples, n_features = x.shape
    means = x.mean(axis=0) 
    cov = np.empty((n_features, n_features))
    for i in range(n_features):
        for j in range(n_features):
            cov[i, j] = 1/(n_samples-1) * sum(
                (x[k, i]-means[i]) * (x[k, j]-means[j]) 
                for k in range(n_samples))
    return cov