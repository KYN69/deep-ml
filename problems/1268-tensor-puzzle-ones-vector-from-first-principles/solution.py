import numpy as np

def ones(n: int) -> np.ndarray:
    """Return a length-n float vector of ones without calling np.ones."""
    # Your code here
    sequence = np.arange(n) * 0.0 + 1.0
    return sequence
    pass
