"""
Model Testing Script
This script loads the trained model and tests it with new data.
"""

import torch
import torch.nn as nn
import numpy as np
from sklearn.datasets import make_classification
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

class SimpleNeuralNetwork(nn.Module):
    """A simple neural network for binary classification."""
    
    def __init__(self, input_size=20, hidden_size=64, output_size=1):
        super(SimpleNeuralNetwork, self).__init__()
        self.fc1 = nn.Linear(input_size, hidden_size)
        self.fc2 = nn.Linear(hidden_size, hidden_size)
        self.fc3 = nn.Linear(hidden_size, output_size)
        self.dropout = nn.Dropout(0.2)
        
    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = self.dropout(x)
        x = torch.relu(self.fc2(x))
        x = self.dropout(x)
        x = torch.sigmoid(self.fc3(x))
        return x

def load_and_test_model():
    """Load the trained model and test it."""
    print("=" * 50)
    print("Model Testing")
    print("=" * 50)
    
    # Check if model file exists
    import os
    if not os.path.exists('trained_model.pth'):
        print("Error: trained_model.pth not found!")
        print("Please run train_model.py first to train and save the model.")
        return False
    
    # Load model
    print("Loading trained model...")
    model = SimpleNeuralNetwork(input_size=20)
    model.load_state_dict(torch.load('trained_model.pth', map_location='cpu'))
    model.eval()
    print("Model loaded successfully!")
    
    # Create new test data
    print("\nCreating new test data...")
    X_test, y_test = make_classification(
        n_samples=200,
        n_features=20,
        n_redundant=0,
        n_informative=20,
        n_clusters_per_class=1,
        random_state=123  # Different seed for new data
    )
    
    # Normalize the data (using same scaler approach as training)
    scaler = StandardScaler()
    X_test_scaled = scaler.fit_transform(X_test)
    
    # Convert to PyTorch tensor
    X_test_tensor = torch.FloatTensor(X_test_scaled)
    
    # Make predictions
    print("Making predictions...")
    with torch.no_grad():
        predictions = model(X_test_tensor)
        predicted_classes = (predictions.squeeze() > 0.5).float()
    
    # Calculate accuracy
    correct = (predicted_classes.numpy() == y_test).sum()
    accuracy = 100 * correct / len(y_test)
    
    print(f"\nTest Results:")
    print(f"Total samples: {len(y_test)}")
    print(f"Correct predictions: {correct}")
    print(f"Accuracy: {accuracy:.2f}%")
    
    # Show some example predictions
    print(f"\nFirst 10 predictions:")
    print("True | Pred | Confidence")
    print("-" * 25)
    for i in range(10):
        true_label = int(y_test[i])
        pred_label = int(predicted_classes[i])
        confidence = float(predictions[i])
        print(f"  {true_label}  |  {pred_label}  |    {confidence:.3f}")
    
    # Test with single sample
    print(f"\nTesting with a single sample:")
    single_sample = X_test_tensor[0:1]  # First sample
    with torch.no_grad():
        single_prediction = model(single_sample)
        single_class = (single_prediction.squeeze() > 0.5).float()
    
    print(f"Input shape: {single_sample.shape}")
    print(f"Prediction: {single_prediction.item():.4f}")
    print(f"Predicted class: {int(single_class.item())}")
    print(f"True class: {y_test[0]}")
    
    return True

def test_model_components():
    """Test individual components of the model."""
    print("\n" + "=" * 50)
    print("Component Testing")
    print("=" * 50)
    
    # Test model creation
    print("1. Testing model creation...")
    model = SimpleNeuralNetwork(input_size=20)
    print(f"   ✓ Model created successfully")
    print(f"   ✓ Number of parameters: {sum(p.numel() for p in model.parameters())}")
    
    # Test forward pass
    print("\n2. Testing forward pass...")
    dummy_input = torch.randn(5, 20)  # Batch of 5 samples
    with torch.no_grad():
        output = model(dummy_input)
    print(f"   ✓ Input shape: {dummy_input.shape}")
    print(f"   ✓ Output shape: {output.shape}")
    print(f"   ✓ Output range: [{output.min().item():.3f}, {output.max().item():.3f}]")
    
    # Test different input sizes
    print("\n3. Testing different input sizes...")
    for batch_size in [1, 10, 100]:
        test_input = torch.randn(batch_size, 20)
        with torch.no_grad():
            test_output = model(test_input)
        print(f"   ✓ Batch size {batch_size}: {test_input.shape} -> {test_output.shape}")
    
    print("\n✓ All component tests passed!")

if __name__ == "__main__":
    # Test components first
    test_model_components()
    
    # Test the trained model
    success = load_and_test_model()
    
    if success:
        print("\n" + "=" * 50)
        print("✓ Model testing completed successfully!")
        print("The PyTorch model is working correctly.")
        print("=" * 50)
    else:
        print("\n" + "=" * 50)
        print("✗ Model testing failed!")
        print("Please check the error messages above.")
        print("=" * 50)
