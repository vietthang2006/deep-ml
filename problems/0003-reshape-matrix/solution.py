import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    #Write your code here and return a python list after reshaping by using numpy's tolist() method
    flat_array = np.array(a).reshape(-1)
    return flat_array.reshape(new_shape).tolist() if new_shape[0] * new_shape[1] == flat_array.size else []