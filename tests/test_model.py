"""
Simple test file for ML model
Used in GitHub Actions CI/CD pipeline
"""

import pytest
import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

def create_test_data():
    """Create test dataset"""
    X, y = make_classification(
        n_samples=100,
        n_features=10,
        n_informative=8,
        random_state=42
    )
    return X, y

def test_model_training():
    """Test that model can be trained"""
    X, y = create_test_data()
    
    model = RandomForestClassifier(n_estimators=10, random_state=42)
    model.fit(X, y)
    
    # Test predictions
    y_pred = model.predict(X)
    assert len(y_pred) == len(y)
    assert isinstance(y_pred, np.ndarray)

def test_model_accuracy():
    """Test that model achieves reasonable accuracy"""
    X, y = create_test_data()
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42
    )
    
    model = RandomForestClassifier(n_estimators=10, random_state=42)
    model.fit(X_train, y_train)
    
    accuracy = model.score(X_test, y_test)
    assert accuracy > 0.5  # Should be better than random

def test_model_saving():
    """Test that model can be saved and loaded"""
    X, y = create_test_data()
    
    model = RandomForestClassifier(n_estimators=10, random_state=42)
    model.fit(X, y)
    
    # Save model
    os.makedirs('models', exist_ok=True)
    joblib.dump(model, 'models/test_model.pkl')
    
    # Load model
    loaded_model = joblib.load('models/test_model.pkl')
    
    # Test that loaded model works
    y_pred = loaded_model.predict(X)
    assert len(y_pred) == len(y)
    
    # Cleanup
    if os.path.exists('models/test_model.pkl'):
        os.remove('models/test_model.pkl')

if __name__ == "__main__":
    # Run tests manually if needed
    test_model_training()
    test_model_accuracy()
    test_model_saving()
    print("All tests passed!")
