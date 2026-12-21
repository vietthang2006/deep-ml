import numpy as np

def compute_cross_entropy_loss(predicted_probs: np.ndarray, true_labels: np.ndarray, epsilon = 1e-15) -> float:
    # Your code here
    log_pred = np.log(predicted_probs + epsilon)
    return (-np.sum(true_labels * log_pred) / predicted_probs.shape[0]).astype(float)