import numpy as np

def transform_matrix(A: list[list[int|float]], T: list[list[int|float]], S: list[list[int|float]]) -> list[list[int|float]]:
    a, t , s = np.array(A), np.array(T), np.array(S)
    if np.linalg.det(t) == 0 or np.linalg.det(s) == 0: return -1
    result = np.linalg.inv(t) @ a @ s
    return result.tolist()