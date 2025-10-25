"""Comprehensive Model Evaluation Script
Evaluates model performance with multiple metrics including accuracy, precision, recall,
F1 score, confusion matrix, AUC-ROC curve, and cross-entropy loss.
"""

import torch
import torch.nn as nn
import torch.nn.functional as F
import numpy as np
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, roc_curve, auc, log_loss
)
import matplotlib.pyplot as plt
import seaborn as sns
import json
from test_data_generator import get_test_loader
from advanced_transformer import AdvancedTransformer

def evaluate_model(model, test_loader, device):
    """Comprehensive model evaluation with all metrics."""
    model.eval()
    all_preds = []
    all_labels = []
    all_probs = []
    test_loss = 0
    criterion = nn.CrossEntropyLoss()
    
    with torch.no_grad():
        for inputs, labels in test_loader:
            inputs = inputs.to(device)
            labels = labels.to(device)
            
            # Forward pass
            outputs = model(inputs)
            loss = criterion(outputs.view(-1, outputs.size(-1)), labels.view(-1))
            test_loss += loss.item()
            
            # Get predictions and probabilities
            probs = F.softmax(outputs, dim=-1)
            preds = torch.argmax(outputs, dim=-1)
            
            # Store predictions, probabilities and labels
            all_preds.extend(preds.cpu().numpy().flatten())
            all_labels.extend(labels.cpu().numpy().flatten())
            all_probs.extend(probs.cpu().numpy())
    
    # Convert to numpy arrays
    all_preds = np.array(all_preds)
    all_labels = np.array(all_labels)
    all_probs = np.array(all_probs)
    
    # Calculate metrics
    metrics = {
        'accuracy': accuracy_score(all_labels, all_preds),
        'precision': precision_score(all_labels, all_preds, average='weighted'),
        'recall': recall_score(all_labels, all_preds, average='weighted'),
        'f1': f1_score(all_labels, all_preds, average='weighted'),
        'cross_entropy_loss': test_loss / len(test_loader)
    }
    
    # Calculate confusion matrix
    cm = confusion_matrix(all_labels, all_preds)
    
    # Plot confusion matrix
    plt.figure(figsize=(10, 8))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
    plt.title('Confusion Matrix')
    plt.ylabel('True Label')
    plt.xlabel('Predicted Label')
    plt.savefig('confusion_matrix.png')
    plt.close()
    
    # Calculate and plot ROC curve
    if len(np.unique(all_labels)) == 2:  # Binary classification
        fpr, tpr, _ = roc_curve(all_labels, all_probs[:, 1])
        roc_auc = auc(fpr, tpr)
        metrics['auc_roc'] = roc_auc
        
        plt.figure(figsize=(10, 8))
        plt.plot(fpr, tpr, color='darkorange', lw=2, label=f'ROC curve (AUC = {roc_auc:.2f})')
        plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--')
        plt.xlim([0.0, 1.0])
        plt.ylim([0.0, 1.05])
        plt.xlabel('False Positive Rate')
        plt.ylabel('True Positive Rate')
        plt.title('Receiver Operating Characteristic (ROC) Curve')
        plt.legend(loc='lower right')
        plt.savefig('roc_curve.png')
        plt.close()
    
    # Save metrics to JSON
    with open('model_metrics.json', 'w') as f:
        json.dump(metrics, f, indent=4)
    
    return metrics

def main():
    print('Starting comprehensive model evaluation...')
    
    # Load the trained model
    checkpoint = torch.load('advanced_transformer_model.pth')
    model_config = checkpoint['model_config']
    
    # Create model instance
    model = AdvancedTransformer(**model_config)
    model.load_state_dict(checkpoint['model_state_dict'])
    
    # Set device
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f'Using device: {device}')
    model = model.to(device)
    
    # Get test data loader
    test_loader = get_test_loader(checkpoint['tokenizer'])
    
    # Evaluate model
    print('\nCalculating evaluation metrics...')
    metrics = evaluate_model(model, test_loader, device)
    
    # Print results
    print('\nModel Evaluation Results:')
    print('=' * 50)
    for metric, value in metrics.items():
        print(f'{metric}: {value:.4f}')
    print('\nVisualization files generated:')
    print('- confusion_matrix.png')
    if 'auc_roc' in metrics:
        print('- roc_curve.png')
    print('- model_metrics.json')

if __name__ == '__main__':
    main()