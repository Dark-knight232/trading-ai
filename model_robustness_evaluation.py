"""Model Robustness Evaluation Script
Implements comprehensive evaluation metrics including:
- K-fold cross validation
- Overfitting detection
- Adversarial robustness
- Out-of-distribution detection
- Bias and fairness assessment
"""

import numpy as np
import torch
import torch.nn as nn
from sklearn.model_selection import KFold
from sklearn.metrics import accuracy_score, precision_recall_fscore_support
from torch.utils.data import DataLoader, Subset
from test_data_generator import get_test_loader
from advanced_transformer import AdvancedTransformer
from pathlib import Path
import json

def perform_cross_validation(model_class, model_config, train_data, n_splits=5):
    """Perform k-fold cross-validation."""
    kfold = KFold(n_splits=n_splits, shuffle=True)
    cv_scores = []
    
    for fold, (train_idx, val_idx) in enumerate(kfold.split(train_data)):
        print(f'\nFold {fold + 1}/{n_splits}')
        
        # Create train and validation datasets for this fold
        train_subset = Subset(train_data, train_idx)
        val_subset = Subset(train_data, val_idx)
        
        # Initialize a new model for each fold
        model = model_class(**model_config)
        model.to(device)
        
        # Train the model on this fold
        train_loader = DataLoader(train_subset, batch_size=32, shuffle=True)
        val_loader = DataLoader(val_subset, batch_size=32)
        
        optimizer = torch.optim.Adam(model.parameters())
        criterion = nn.CrossEntropyLoss()
        
        for epoch in range(5):  # Quick training for CV
            model.train()
            for inputs, labels in train_loader:
                inputs, labels = inputs.to(device), labels.to(device)
                optimizer.zero_grad()
                outputs = model(inputs)
                loss = criterion(outputs, labels)
                loss.backward()
                optimizer.step()
        
        # Evaluate on validation set
        model.eval()
        val_preds = []
        val_labels = []
        with torch.no_grad():
            for inputs, labels in val_loader:
                inputs = inputs.to(device)
                outputs = model(inputs)
                preds = torch.argmax(outputs, dim=1).cpu()
                val_preds.extend(preds.numpy())
                val_labels.extend(labels.numpy())
        
        fold_score = accuracy_score(val_labels, val_preds)
        cv_scores.append(fold_score)
        print(f'Fold {fold + 1} Accuracy: {fold_score:.4f}')
    
    return {
        'cv_scores': cv_scores,
        'mean_cv_score': np.mean(cv_scores),
        'std_cv_score': np.std(cv_scores)
    }

def check_overfitting(model, train_loader, test_loader):
    """Check for overfitting by comparing train and test performance."""
    criterion = nn.CrossEntropyLoss()
    model.eval()
    
    def evaluate_split(loader):
        total_loss = 0
        correct = 0
        total = 0
        with torch.no_grad():
            for inputs, labels in loader:
                inputs, labels = inputs.to(device), labels.to(device)
                outputs = model(inputs)
                loss = criterion(outputs, labels)
                total_loss += loss.item()
                
                _, predicted = outputs.max(1)
                correct += predicted.eq(labels).sum().item()
                total += labels.size(0)
        
        return total_loss / len(loader), correct / total
    
    train_loss, train_acc = evaluate_split(train_loader)
    test_loss, test_acc = evaluate_split(test_loader)
    
    return {
        'train_loss': train_loss,
        'train_accuracy': train_acc,
        'test_loss': test_loss,
        'test_accuracy': test_acc,
        'overfitting_ratio': train_acc / test_acc if test_acc > 0 else float('inf')
    }

def test_adversarial_robustness(model, test_loader, epsilon=0.1):
    """Test model robustness against FGSM adversarial attacks."""
    model.eval()
    criterion = nn.CrossEntropyLoss()
    
    clean_correct = 0
    adv_correct = 0
    total = 0
    
    for inputs, labels in test_loader:
        inputs, labels = inputs.to(device), labels.to(device)
        inputs.requires_grad = True
        
        # Clean prediction
        outputs = model(inputs)
        _, predicted = outputs.max(1)
        clean_correct += predicted.eq(labels).sum().item()
        
        # Generate adversarial examples
        loss = criterion(outputs, labels)
        loss.backward()
        
        # FGSM attack
        data_grad = inputs.grad.data
        perturbed_inputs = inputs + epsilon * data_grad.sign()
        perturbed_inputs = torch.clamp(perturbed_inputs, 0, 1)
        
        # Adversarial prediction
        with torch.no_grad():
            adv_outputs = model(perturbed_inputs)
            _, adv_predicted = adv_outputs.max(1)
            adv_correct += adv_predicted.eq(labels).sum().item()
        
        total += labels.size(0)
    
    return {
        'clean_accuracy': clean_correct / total,
        'adversarial_accuracy': adv_correct / total,
        'robustness_ratio': adv_correct / clean_correct if clean_correct > 0 else 0
    }

def detect_ood(model, in_dist_loader, ood_loader):
    """Detect out-of-distribution samples using softmax confidence."""
    model.eval()
    
    def get_confidence_stats(loader):
        confidences = []
        with torch.no_grad():
            for inputs, _ in loader:
                inputs = inputs.to(device)
                outputs = torch.softmax(model(inputs), dim=1)
                confidence, _ = outputs.max(1)
                confidences.extend(confidence.cpu().numpy())
        return np.array(confidences)
    
    in_dist_conf = get_confidence_stats(in_dist_loader)
    ood_conf = get_confidence_stats(ood_loader)
    
    return {
        'in_dist_mean_confidence': float(np.mean(in_dist_conf)),
        'in_dist_std_confidence': float(np.std(in_dist_conf)),
        'ood_mean_confidence': float(np.mean(ood_conf)),
        'ood_std_confidence': float(np.std(ood_conf)),
        'confidence_gap': float(np.mean(in_dist_conf) - np.mean(ood_conf))
    }

def assess_fairness(model, test_loader, sensitive_groups):
    """Assess model fairness across different demographic groups."""
    model.eval()
    group_metrics = {}
    
    for group_name, group_loader in sensitive_groups.items():
        predictions = []
        labels = []
        
        with torch.no_grad():
            for inputs, true_labels in group_loader:
                inputs = inputs.to(device)
                outputs = model(inputs)
                _, preds = outputs.max(1)
                predictions.extend(preds.cpu().numpy())
                labels.extend(true_labels.numpy())
        
        precision, recall, f1, _ = precision_recall_fscore_support(
            labels, predictions, average='weighted'
        )
        
        group_metrics[group_name] = {
            'precision': float(precision),
            'recall': float(recall),
            'f1_score': float(f1)
        }
    
    # Calculate fairness metrics
    scores = [metrics['f1_score'] for metrics in group_metrics.values()]
    fairness_metrics = {
        'group_metrics': group_metrics,
        'max_disparity': float(max(scores) - min(scores)),
        'std_deviation': float(np.std(scores))
    }
    
    return fairness_metrics

def main():
    print('Starting comprehensive model robustness evaluation...')
    
    # Load the trained model
    checkpoint = torch.load('advanced_transformer_model.pth')
    model_config = checkpoint['model_config']
    
    # Create model instance
    model = AdvancedTransformer(**model_config)
    model.load_state_dict(checkpoint['model_state_dict'])
    
    # Set device
    global device
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f'Using device: {device}')
    model = model.to(device)
    
    # Get data loaders
    train_loader = get_test_loader(checkpoint['tokenizer'], split='train')
    test_loader = get_test_loader(checkpoint['tokenizer'], split='test')
    ood_loader = get_test_loader(checkpoint['tokenizer'], split='ood')
    
    # Initialize results dictionary
    evaluation_results = {}
    
    # 1. Cross-validation
    print('\nPerforming cross-validation...')
    cv_results = perform_cross_validation(
        AdvancedTransformer, model_config, train_loader.dataset
    )
    evaluation_results['cross_validation'] = cv_results
    
    # 2. Overfitting check
    print('\nChecking for overfitting...')
    overfitting_results = check_overfitting(model, train_loader, test_loader)
    evaluation_results['overfitting'] = overfitting_results
    
    # 3. Adversarial robustness
    print('\nTesting adversarial robustness...')
    adv_results = test_adversarial_robustness(model, test_loader)
    evaluation_results['adversarial_robustness'] = adv_results
    
    # 4. Out-of-distribution detection
    print('\nPerforming OOD detection...')
    ood_results = detect_ood(model, test_loader, ood_loader)
    evaluation_results['ood_detection'] = ood_results
    
    # 5. Fairness assessment (if demographic data available)
    if hasattr(test_loader.dataset, 'get_sensitive_groups'):
        print('\nAssessing model fairness...')
        sensitive_groups = test_loader.dataset.get_sensitive_groups()
        fairness_results = assess_fairness(model, test_loader, sensitive_groups)
        evaluation_results['fairness'] = fairness_results
    
    # Save results
    output_file = Path('model_robustness_metrics.json')
    with output_file.open('w') as f:
        json.dump(evaluation_results, f, indent=4)
    
    print(f'\nEvaluation results saved to {output_file}')
    
    # Print summary
    print('\nSummary of Key Metrics:')
    print('=' * 50)
    print(f"Cross-validation mean score: {cv_results['mean_cv_score']:.4f}")
    print(f"Overfitting ratio: {overfitting_results['overfitting_ratio']:.4f}")
    print(f"Adversarial accuracy: {adv_results['adversarial_accuracy']:.4f}")
    print(f"OOD confidence gap: {ood_results['confidence_gap']:.4f}")

if __name__ == '__main__':
    main()