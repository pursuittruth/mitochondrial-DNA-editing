"""
Heteroplasmy distribution analysis functions.

Includes utilities to compute statistics of mitochondrial DNA (mtDNA) heteroplasmy
among cell populations, and calibrate bulk-versus-single-cell measurements.

Based on concepts from mitochondrial heteroplasmy thresholds.
"""

import numpy as np

def mean_heteroplasmy(values):
    """
    Compute the mean heteroplasmy fraction (0-1) across cells.
    """
    values = np.asarray(values, dtype=float)
    return float(np.mean(values))

def heteroplasmy_threshold_fraction(values, threshold=0.7):
    """
    Return the fraction of cells whose heteroplasmy exceeds a threshold.
    Example: fraction of cells above disease threshold.
    """
    values = np.asarray(values, dtype=float)
    return float(np.mean(values >= threshold))

def calibrate_measurement(observed, standard):
    """
    Fit a linear calibration: observed = a * true + b.
    Returns (a, b) by ordinary least squares.
    Expects arrays of same length: 'standard' (ground truth) and 'observed' measurements.
    """
    x = np.vstack([standard, np.ones_like(standard)]).T
    y = observed
    # Solve least squares for coefficients
    coeffs, _, _, _ = np.linalg.lstsq(x, y, rcond=None)
    a, b = coeffs
    return a, b

def apply_calibration(observed, a, b):
    """
    Apply linear calibration to observed data.
    Returns calibrated values approximating true values.
    """
    return (observed - b) / a
