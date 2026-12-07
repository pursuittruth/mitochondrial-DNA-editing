import numpy as np
import pytest
from src.analysis import mean_heteroplasmy, heteroplasmy_threshold_fraction, calibrate_measurement

def test_mean_heteroplasmy():
    vals = [0.2, 0.4, 0.6, 0.8]
    assert abs(mean_heteroplasmy(vals) - 0.5) < 1e-6

def test_threshold_fraction():
    vals = [0.1, 0.9, 0.8, 0.5]
    # threshold 0.7: two values (0.9, 0.8) exceed
    assert abs(heteroplasmy_threshold_fraction(vals, 0.7) - 0.5) < 1e-6

def test_calibrate_and_apply():
    # ground truth vs observed with a=2.0, b=0.1
    true = np.array([0.0, 0.5, 1.0])
    observed = 2.0*true + 0.1
    a, b = calibrate_measurement(observed, true)
    # a ~2.0, b ~0.1
    assert abs(a - 2.0) < 1e-6
    assert abs(b - 0.1) < 1e-6
    # apply calibration: should recover original true values
    recov = apply_calibration(observed, a, b)
    assert np.allclose(recov, true)
