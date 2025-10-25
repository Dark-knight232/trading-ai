"""Test Data Generator Script
Creates test data for model evaluation
"""

import torch
from torch.utils.data import Dataset, DataLoader
import numpy as np

class TestDataset(Dataset):
    """Dataset for model evaluation."""
    
    def __init__(self, texts, tokenizer, max_length=128):
        self.texts = texts
        self.tokenizer = tokenizer
        self.max_length = max_length
        
        # Create labels (for demonstration, using binary classification)
        self.labels = np.random.randint(0, 2, len(texts))
    
    def __len__(self):
        return len(self.texts)
    
    def __getitem__(self, idx):
        text = self.texts[idx]
        label = self.labels[idx]
        
        # Tokenize text
        tokens = self.tokenizer.encode(text)
        
        # Truncate or pad sequence
        if len(tokens) > self.max_length:
            tokens = tokens[:self.max_length]
        else:
            tokens.extend([0] * (self.max_length - len(tokens)))
        
        return torch.tensor(tokens), torch.tensor(label)

def create_test_data():
    """Create synthetic test data."""
    test_texts = [
        "The model performs well on various tasks.",
        "Neural networks can learn complex patterns.",
        "Transformers have revolutionized NLP.",
        "Deep learning requires significant computing power.",
        "The training process was successful.",
        "Model evaluation shows promising results.",
        "The architecture is well-designed.",
        "Attention mechanisms improve performance.",
        "The implementation is efficient.",
        "Results exceed our expectations."
    ]
    
    # Create more test examples
    expanded_texts = []
    for _ in range(10):  # Create 100 test examples
        expanded_texts.extend(test_texts)
    
    return expanded_texts

def get_test_loader(tokenizer, batch_size=8):
    """Create test data loader."""
    test_texts = create_test_data()
    test_dataset = TestDataset(test_texts, tokenizer)
    test_loader = DataLoader(test_dataset, batch_size=batch_size, shuffle=False)
    
    return test_loader