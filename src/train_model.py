"""
Simple ML Model Training Script
Used in GitHub Actions CI/CD pipeline
"""

import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os

def create_sample_data():
    """Create sample dataset for demonstration"""
    print("Creating sample dataset...")
    X, y = make_classification(
        n_samples=1000,
        n_features=20,
        n_informative=15,
        n_redundant=5,
        random_state=42
    )
    
    # Convert to DataFrame for better handling
    feature_names = [f'feature_{i}' for i in range(X.shape[1])]
    df = pd.DataFrame(X, columns=feature_names)
    df['target'] = y
    
    return df

def train_model():
    """Train a simple classification model"""
    print("Starting model training...")
    
    # Create sample data
    df = create_sample_data()
    
    # Split features and target
    X = df.drop('target', axis=1)
    y = df['target']
    
    # Split train/test
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Train model
    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )
    
    model.fit(X_train, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"Model trained successfully!")
    print(f"Test Accuracy: {accuracy:.4f}")
    
    # Save model
    os.makedirs('models', exist_ok=True)
    joblib.dump(model, 'models/model.pkl')
    
    print("Model saved to models/model.pkl")
    
    return accuracy

if __name__ == "__main__":
    accuracy = train_model()
    print(f"Training completed with accuracy: {accuracy:.4f}")
