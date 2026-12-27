import numpy as np

def cross_entropy_derivative(logits: list[float], target: int) -> list[float]:
    """
    Compute the derivative of cross-entropy loss with respect to logits.
    
    Args:
        logits: Raw model outputs (before softmax)
        target: Index of the true class (0-indexed)
        
    Returns:
        Gradient vector where gradient[i] = dL/d(logits[i])
    """
    # Your code here
    a = np.asarray(logits)
    f = np.max(a)
    F = np.sum(np.exp(a-f))
    soft = np.exp(a - f)/F
    soft[target]  -= 1.0
    return soft.tolist()
    