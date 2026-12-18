import numpy as np
def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    # Your code here
    X = np.array(vectors, dtype=float)
    n = X.shape[1]
    X_centered = X - X.mean(axis=1, keepdims=True)
    cov_mat = (X_centered @ X_centered.T) / (n - 1)
    return cov_mat