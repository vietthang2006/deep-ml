import numpy as np
def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    eig_value, eig_vec = np.linalg.eig(np.array(matrix))
    return eig_value.tolist()