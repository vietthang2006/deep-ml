import math
import numpy as np
def softmax(scores: list[float]) -> list[float]:
    # Your code here 
    scores_arr = np.array(scores, dtype=float)
    exp_scores = np.exp(scores_arr - np.max(scores_arr))
    return (exp_scores / np.sum(exp_scores)).tolist()