import numpy as np
import pytest
from src.modeling import EditingPredictor, simulate_features

def test_simulate_features():
    X, y = simulate_features(n=10, random_state=42)
    assert X.shape == (10, 2)
    assert y.shape == (10,)

def test_predictor_fit_predict():
    X, y = simulate_features(n=50, random_state=1)
    pred = EditingPredictor()
    pred.fit(X, y)
    y_pred = pred.predict(X)
    # Model should at least produce output within [0,1]
    assert np.all((y_pred >= 0) & (y_pred <= 1))
    # Basic sanity: correlation between y_pred and y should be reasonably high for synthetic data
    corr = np.corrcoef(y_pred, y)[0,1]
    assert corr > 0.8
