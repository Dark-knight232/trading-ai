"""
Pause-Aware Training Script
Modified version of train_model.py that can respond to pause signals
"""

import torch
import torch.nn as nn
import torch.optim as optim
import torch.nn.functional as F
from torch.utils.data import DataLoader, TensorDataset
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import os
import time
import signal
import sys

# Set random seeds for reproducibility
torch.manual_seed(42)
np.random.seed(42)

# Global pause flag
pause_flag = False
stop_flag = False

def signal_handler(signum, frame):
    """Handle pause/resume signals."""
    global pause_flag, stop_flag
    # Windows doesn't have SIGUSR1/SIGUSR2, use SIGINT instead
    if signum == signal.SIGINT:  # Ctrl+C
        pause_flag = True
        print("\n🛑 Training paused by signal")

def check_pause_files():
    """Check for pause/stop signal files."""
    global pause_flag, stop_flag
    
    if os.path.exists("STOP_TRAINING"):
        stop_flag = True
        print("\n🛑 Stop signal detected!")
        return True
    
    if os.path.exists("PAUSE_TRAINING"):
        pause_flag = True
        print("\n🛑 Pause signal detected!")
        return True
    
    return False

def wait_for_resume():
    """Wait until resume signal is received."""
    global pause_flag
    
    while pause_flag:
        print("⏸️ Training paused. Waiting for resume signal...")
        time.sleep(1)
        
        # Check if pause file still exists
        if not os.path.exists("PAUSE_TRAINING"):
            pause_flag = False
            print("▶️ Resume signal detected!")

# Optimize CPU performance
torch.set_num_threads(4)
torch.set_num_interop_threads(2)

class SimpleNeuralNetwork(nn.Module):
    """A simple neural network for binary classification."""
    
    def __init__(self, input_size=20, hidden_size=64, output_size=1):
        super(SimpleNeuralNetwork, self).__init__()
        self.fc1 = nn.Linear(input_size, hidden_size)
        self.fc2 = nn.Linear(hidden_size, hidden_size)
        self.fc3 = nn.Linear(hidden_size, output_size)
        self.dropout = nn.Dropout(0.2)
        
    def forward(self, x):
        x = F.relu(self.fc1(x))
        x = self.dropout(x)
        x = F.relu(self.fc2(x))
        x = self.dropout(x)
        x = torch.sigmoid(self.fc3(x))
        return x

def create_synthetic_data(n_samples=1000, n_features=20, n_classes=2):
    """Create synthetic classification dataset."""
    print("Creating synthetic dataset...")
    X, y = make_classification(
        n_samples=n_samples,
        n_features=n_features,
        n_redundant=0,
        n_informative=n_features,
        n_clusters_per_class=1,
        random_state=42
    )
    
    # Split the data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Normalize the features
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)
    
    return X_train, X_test, y_train, y_test, scaler

def train_model_with_pause(model, train_loader, val_loader, epochs=100, learning_rate=0.001):
    """Train the neural network model with pause/resume capability."""
    global pause_flag, stop_flag
    
    print(f"Training model for {epochs} epochs...")
    print("💡 Use 'python simple_training_controller.py pause' to pause training")
    print("💡 Use 'python simple_training_controller.py resume' to resume training")
    print("💡 Use 'python simple_training_controller.py stop' to stop training")
    
    criterion = nn.BCELoss()
    optimizer = optim.Adam(model.parameters(), lr=learning_rate)
    
    train_losses = []
    val_losses = []
    train_accuracies = []
    val_accuracies = []
    
    for epoch in range(epochs):
        # Check for pause/stop signals
        if check_pause_files():
            break
        
        if stop_flag:
            print("🛑 Training stopped!")
            break
        
        # Wait if paused
        if pause_flag:
            wait_for_resume()
        
        if stop_flag:
            print("🛑 Training stopped!")
            break
        
        # Training phase
        model.train()
        train_loss = 0.0
        train_correct = 0
        train_total = 0
        
        for batch_x, batch_y in train_loader:
            # Check for pause/stop signals during training
            if check_pause_files():
                break
            
            if stop_flag:
                print("🛑 Training stopped!")
                break
            
            if pause_flag:
                wait_for_resume()
            
            if stop_flag:
                print("🛑 Training stopped!")
                break
            
            optimizer.zero_grad()
            outputs = model(batch_x)
            loss = criterion(outputs.squeeze(), batch_y.float())
            loss.backward()
            optimizer.step()
            
            train_loss += loss.item()
            predicted = (outputs.squeeze() > 0.5).float()
            train_total += batch_y.size(0)
            train_correct += (predicted == batch_y.float()).sum().item()
        
        if stop_flag:
            break
        
        # Validation phase
        model.eval()
        val_loss = 0.0
        val_correct = 0
        val_total = 0
        
        with torch.no_grad():
            for batch_x, batch_y in val_loader:
                outputs = model(batch_x)
                loss = criterion(outputs.squeeze(), batch_y.float())
                val_loss += loss.item()
                
                predicted = (outputs.squeeze() > 0.5).float()
                val_total += batch_y.size(0)
                val_correct += (predicted == batch_y.float()).sum().item()
        
        # Calculate metrics
        avg_train_loss = train_loss / len(train_loader)
        avg_val_loss = val_loss / len(val_loader)
        train_acc = 100 * train_correct / train_total
        val_acc = 100 * val_correct / val_total
        
        train_losses.append(avg_train_loss)
        val_losses.append(avg_val_loss)
        train_accuracies.append(train_acc)
        val_accuracies.append(val_acc)
        
        # Print progress every 10 epochs
        if (epoch + 1) % 10 == 0:
            print(f'Epoch [{epoch+1}/{epochs}], '
                  f'Train Loss: {avg_train_loss:.4f}, Train Acc: {train_acc:.2f}%, '
                  f'Val Loss: {avg_val_loss:.4f}, Val Acc: {val_acc:.2f}%')
        
        # Save checkpoint every 20 epochs
        if (epoch + 1) % 20 == 0:
            checkpoint_path = f'checkpoints/model_epoch_{epoch+1}.pth'
            os.makedirs('checkpoints', exist_ok=True)
            torch.save({
                'epoch': epoch,
                'model_state_dict': model.state_dict(),
                'optimizer_state_dict': optimizer.state_dict(),
                'train_loss': avg_train_loss,
                'val_loss': avg_val_loss,
                'train_acc': train_acc,
                'val_acc': val_acc
            }, checkpoint_path)
            print(f"💾 Checkpoint saved: {checkpoint_path}")
    
    return train_losses, val_losses, train_accuracies, val_accuracies

def plot_training_history(train_losses, val_losses, train_accuracies, val_accuracies):
    """Plot training history."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))
    
    # Plot losses
    ax1.plot(train_losses, label='Training Loss')
    ax1.plot(val_losses, label='Validation Loss')
    ax1.set_title('Model Loss')
    ax1.set_xlabel('Epoch')
    ax1.set_ylabel('Loss')
    ax1.legend()
    ax1.grid(True)
    
    # Plot accuracies
    ax2.plot(train_accuracies, label='Training Accuracy')
    ax2.plot(val_accuracies, label='Validation Accuracy')
    ax2.set_title('Model Accuracy')
    ax2.set_xlabel('Epoch')
    ax2.set_ylabel('Accuracy (%)')
    ax2.legend()
    ax2.grid(True)
    
    plt.tight_layout()
    plt.savefig('training_history.png')
    plt.show()
    print("Training history plot saved as 'training_history.png'")

def test_model(model, test_loader):
    """Test the trained model."""
    print("\nTesting the model...")
    model.eval()
    test_correct = 0
    test_total = 0
    all_predictions = []
    all_targets = []
    
    with torch.no_grad():
        for batch_x, batch_y in test_loader:
            outputs = model(batch_x)
            predicted = (outputs.squeeze() > 0.5).float()
            test_total += batch_y.size(0)
            test_correct += (predicted == batch_y.float()).sum().item()
            
            all_predictions.extend(predicted.cpu().numpy())
            all_targets.extend(batch_y.cpu().numpy())
    
    test_accuracy = 100 * test_correct / test_total
    print(f'Test Accuracy: {test_accuracy:.2f}%')
    
    return test_accuracy, all_predictions, all_targets

def main():
    """Main function to run the complete training pipeline."""
    print("=" * 50)
    print("Pause-Aware PyTorch Model Training Pipeline")
    print("=" * 50)
    
    # Setup signal handlers (Windows compatible)
    signal.signal(signal.SIGINT, signal_handler)  # Ctrl+C for pause
    
    # Check PyTorch installation
    print(f"PyTorch version: {torch.__version__}")
    print(f"CUDA available: {torch.cuda.is_available()}")
    print(f"Device: {'cuda' if torch.cuda.is_available() else 'cpu'}")
    print()
    
    # Create dataset
    X_train, X_test, y_train, y_test, scaler = create_synthetic_data()
    
    # Convert to PyTorch tensors
    X_train_tensor = torch.FloatTensor(X_train)
    y_train_tensor = torch.LongTensor(y_train)
    X_test_tensor = torch.FloatTensor(X_test)
    y_test_tensor = torch.LongTensor(y_test)
    
    # Create data loaders
    train_dataset = TensorDataset(X_train_tensor, y_train_tensor)
    test_dataset = TensorDataset(X_test_tensor, y_test_tensor)
    
    train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True)
    test_loader = DataLoader(test_dataset, batch_size=32, shuffle=False)
    
    # Create model
    input_size = X_train.shape[1]
    model = SimpleNeuralNetwork(input_size=input_size)
    print(f"Model created with {sum(p.numel() for p in model.parameters())} parameters")
    print()
    
    # Train model with pause capability
    train_losses, val_losses, train_accuracies, val_accuracies = train_model_with_pause(
        model, train_loader, test_loader, epochs=50
    )
    
    # Plot training history
    plot_training_history(train_losses, val_losses, train_accuracies, val_accuracies)
    
    # Test model
    test_accuracy, predictions, targets = test_model(model, test_loader)
    
    # Save model
    torch.save(model.state_dict(), 'trained_model.pth')
    print(f"\nModel saved as 'trained_model.pth'")
    
    # Summary
    print("\n" + "=" * 50)
    print("Training Summary:")
    print(f"Final Training Accuracy: {train_accuracies[-1]:.2f}%")
    print(f"Final Validation Accuracy: {val_accuracies[-1]:.2f}%")
    print(f"Test Accuracy: {test_accuracy:.2f}%")
    print("=" * 50)
    
    return model, test_accuracy

if __name__ == "__main__":
    model, accuracy = main()
