def leaky_relu(z: float, alpha: float = 0.01) -> float|int:
    # Your code here
    return max(z, 0) + alpha * min(0, z)
