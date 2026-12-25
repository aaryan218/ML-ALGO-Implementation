import numpy as np

def mean_median_mode(x: list) -> dict:
    x = np.asarray(x)

    values, counts = np.unique(x, return_counts=True)
    mode = values[counts == counts.max()][0]

    return {
        "mean": float(np.mean(x)),
        "median": float(np.median(x)),
        "mode": float(mode)
    }