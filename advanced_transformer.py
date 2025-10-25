"""
Advanced Transformer Model Training Script
Similar to ChatGPT/DeepSeek architecture with modern techniques
"""

import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.utils.data import Dataset, DataLoader
import math
import json
import os
import time
from typing import Optional, Tuple
import numpy as np
from tqdm import tqdm
import matplotlib.pyplot as plt

# Set random seeds for reproducibility
torch.manual_seed(42)
np.random.seed(42)

# Optimize CPU performance
torch.set_num_threads(4)
torch.set_num_interop_threads(2)

class PositionalEncoding(nn.Module):
    """Positional encoding for transformer."""
    
    def __init__(self, d_model: int, max_len: int = 5000):
        super().__init__()
        self.d_model = d_model
        
        # Create positional encoding matrix
        pe = torch.zeros(max_len, d_model)
        position = torch.arange(0, max_len, dtype=torch.float).unsqueeze(1)
        div_term = torch.exp(torch.arange(0, d_model, 2).float() * 
                           (-math.log(10000.0) / d_model))
        
        pe[:, 0::2] = torch.sin(position * div_term)
        pe[:, 1::2] = torch.cos(position * div_term)
        pe = pe.unsqueeze(0).transpose(0, 1)
        
        self.register_buffer('pe', pe)
    
    def forward(self, x):
        return x + self.pe[:x.size(0), :]

class MultiHeadAttention(nn.Module):
    """Multi-head attention mechanism."""
    
    def __init__(self, d_model: int, n_heads: int, dropout: float = 0.1):
        super().__init__()
        assert d_model % n_heads == 0
        
        self.d_model = d_model
        self.n_heads = n_heads
        self.d_k = d_model // n_heads
        
        self.w_q = nn.Linear(d_model, d_model)
        self.w_k = nn.Linear(d_model, d_model)
        self.w_v = nn.Linear(d_model, d_model)
        self.w_o = nn.Linear(d_model, d_model)
        
        self.dropout = nn.Dropout(dropout)
        self.scale = math.sqrt(self.d_k)
    
    def forward(self, query, key, value, mask=None):
        batch_size = query.size(0)
        
        # Linear transformations and split into heads
        Q = self.w_q(query).view(batch_size, -1, self.n_heads, self.d_k).transpose(1, 2)
        K = self.w_k(key).view(batch_size, -1, self.n_heads, self.d_k).transpose(1, 2)
        V = self.w_v(value).view(batch_size, -1, self.n_heads, self.d_k).transpose(1, 2)
        
        # Attention
        scores = torch.matmul(Q, K.transpose(-2, -1)) / self.scale
        
        if mask is not None:
            scores = scores.masked_fill(mask == 0, -1e9)
        
        attention_weights = F.softmax(scores, dim=-1)
        attention_weights = self.dropout(attention_weights)
        
        context = torch.matmul(attention_weights, V)
        
        # Concatenate heads
        context = context.transpose(1, 2).contiguous().view(
            batch_size, -1, self.d_model
        )
        
        return self.w_o(context)

class FeedForward(nn.Module):
    """Feed-forward network."""
    
    def __init__(self, d_model: int, d_ff: int, dropout: float = 0.1):
        super().__init__()
        self.linear1 = nn.Linear(d_model, d_ff)
        self.linear2 = nn.Linear(d_ff, d_model)
        self.dropout = nn.Dropout(dropout)
        self.activation = nn.GELU()  # Modern activation like GPT
    
    def forward(self, x):
        return self.linear2(self.dropout(self.activation(self.linear1(x))))

class TransformerBlock(nn.Module):
    """Transformer block with layer normalization."""
    
    def __init__(self, d_model: int, n_heads: int, d_ff: int, dropout: float = 0.1):
        super().__init__()
        self.attention = MultiHeadAttention(d_model, n_heads, dropout)
        self.feed_forward = FeedForward(d_model, d_ff, dropout)
        self.norm1 = nn.LayerNorm(d_model)
        self.norm2 = nn.LayerNorm(d_model)
        self.dropout = nn.Dropout(dropout)
    
    def forward(self, x, mask=None):
        # Self-attention with residual connection
        attn_output = self.attention(x, x, x, mask)
        x = self.norm1(x + self.dropout(attn_output))
        
        # Feed-forward with residual connection
        ff_output = self.feed_forward(x)
        x = self.norm2(x + self.dropout(ff_output))
        
        return x

class AdvancedTransformer(nn.Module):
    """Advanced Transformer model similar to ChatGPT/DeepSeek."""
    
    def __init__(
        self,
        vocab_size: int,
        d_model: int = 512,
        n_heads: int = 8,
        n_layers: int = 6,
        d_ff: int = 2048,
        max_len: int = 1024,
        dropout: float = 0.1
    ):
        super().__init__()
        self.d_model = d_model
        self.vocab_size = vocab_size
        
        # Embedding layers
        self.token_embedding = nn.Embedding(vocab_size, d_model)
        self.positional_encoding = PositionalEncoding(d_model, max_len)
        
        # Transformer blocks
        self.transformer_blocks = nn.ModuleList([
            TransformerBlock(d_model, n_heads, d_ff, dropout)
            for _ in range(n_layers)
        ])
        
        # Output layers
        self.layer_norm = nn.LayerNorm(d_model)
        self.output_projection = nn.Linear(d_model, vocab_size)
        
        # Initialize weights
        self.init_weights()
    
    def init_weights(self):
        """Initialize model weights."""
        for module in self.modules():
            if isinstance(module, nn.Linear):
                torch.nn.init.normal_(module.weight, mean=0.0, std=0.02)
                if module.bias is not None:
                    torch.nn.init.zeros_(module.bias)
            elif isinstance(module, nn.Embedding):
                torch.nn.init.normal_(module.weight, mean=0.0, std=0.02)
    
    def create_causal_mask(self, seq_len: int):
        """Create causal mask for autoregressive generation."""
        mask = torch.tril(torch.ones(seq_len, seq_len))
        return mask.unsqueeze(0).unsqueeze(0)
    
    def forward(self, x, mask=None):
        # Token embedding
        x = self.token_embedding(x) * math.sqrt(self.d_model)
        
        # Add positional encoding
        x = self.positional_encoding(x)
        
        # Apply transformer blocks
        for transformer_block in self.transformer_blocks:
            x = transformer_block(x, mask)
        
        # Final layer norm and projection
        x = self.layer_norm(x)
        logits = self.output_projection(x)
        
        return logits
    
    def generate(self, prompt, max_length=100, temperature=1.0, top_k=50):
        """Generate text using the model."""
        self.eval()
        with torch.no_grad():
            generated = prompt.clone()
            
            for _ in range(max_length):
                # Create causal mask
                seq_len = generated.size(1)
                mask = self.create_causal_mask(seq_len)
                
                # Forward pass
                logits = self.forward(generated, mask)
                next_token_logits = logits[:, -1, :] / max(temperature, 1e-6)
                
                # Top-k sampling (cap k to vocab size and handle small vocab)
                vocab_size = next_token_logits.size(-1)
                k = min(top_k, vocab_size) if top_k and top_k > 0 else 0
                if k > 0 and k < vocab_size:
                    top_k_logits, top_k_indices = torch.topk(next_token_logits, k)
                    masked = torch.full_like(next_token_logits, -float('inf'))
                    masked.scatter_(1, top_k_indices, top_k_logits)
                    next_token_logits = masked
                
                # Sample next token
                probs = F.softmax(next_token_logits, dim=-1)
                next_token = torch.multinomial(probs, 1)
                
                # Append to generated sequence
                generated = torch.cat([generated, next_token], dim=1)
                
                # Stop if we hit the end token (assuming 0 is end token)
                if next_token.item() == 0:
                    break
            
            return generated

class TextDataset(Dataset):
    """Dataset for text generation training."""
    
    def __init__(self, texts, tokenizer, max_length=512):
        self.texts = texts
        self.tokenizer = tokenizer
        self.max_length = max_length
    
    def __len__(self):
        return len(self.texts)
    
    def __getitem__(self, idx):
        text = self.texts[idx]
        tokens = self.tokenizer.encode(text)
        
        # Truncate or pad to max_length
        if len(tokens) > self.max_length:
            tokens = tokens[:self.max_length]
        else:
            tokens.extend([0] * (self.max_length - len(tokens)))
        
        # Input is all tokens except last, target is all tokens except first
        input_tokens = torch.tensor(tokens[:-1], dtype=torch.long)
        target_tokens = torch.tensor(tokens[1:], dtype=torch.long)
        
        return input_tokens, target_tokens

class SimpleTokenizer:
    """Simple character-level tokenizer."""
    
    def __init__(self):
        self.char_to_idx = {}
        self.idx_to_char = {}
        self.vocab_size = 0
    
    def build_vocab(self, texts):
        """Build vocabulary from texts."""
        chars = set()
        for text in texts:
            chars.update(text)
        
        chars = sorted(list(chars))
        self.char_to_idx = {char: idx + 1 for idx, char in enumerate(chars)}  # 0 reserved for padding
        self.char_to_idx['<PAD>'] = 0
        self.idx_to_char = {idx: char for char, idx in self.char_to_idx.items()}
        self.vocab_size = len(self.char_to_idx)
        
        print(f"Vocabulary size: {self.vocab_size}")
        print(f"Characters: {chars[:20]}...")  # Show first 20 chars
    
    def encode(self, text):
        """Encode text to token indices."""
        return [self.char_to_idx.get(char, 0) for char in text]
    
    def decode(self, tokens):
        """Decode token indices to text."""
        return ''.join([self.idx_to_char.get(idx, '') for idx in tokens if idx != 0])

def create_training_data():
    """Create synthetic training data for text generation."""
    print("Creating training data...")
    
    # Sample texts for training (you can replace with real data)
    sample_texts = [
        "The quick brown fox jumps over the lazy dog.",
        "Machine learning is a subset of artificial intelligence.",
        "Deep learning models use neural networks with multiple layers.",
        "Transformers revolutionized natural language processing.",
        "Attention mechanisms allow models to focus on relevant parts.",
        "Language models can generate human-like text.",
        "GPT models use transformer architecture for text generation.",
        "Training large language models requires significant computational resources.",
        "Fine-tuning allows adapting pre-trained models to specific tasks.",
        "Natural language understanding is a challenging AI problem.",
        "Neural networks learn patterns from data through backpropagation.",
        "Reinforcement learning involves learning through trial and error.",
        "Computer vision enables machines to interpret visual information.",
        "Speech recognition converts spoken language to text.",
        "Text-to-speech synthesis generates human-like speech from text.",
        "Question answering systems can understand and respond to queries.",
        "Sentiment analysis determines the emotional tone of text.",
        "Named entity recognition identifies important entities in text.",
        "Machine translation enables communication across different languages.",
        "Summarization creates concise versions of longer texts."
    ]
    
    # Repeat and vary the texts
    training_texts = []
    for _ in range(100):  # Create more training examples
        for text in sample_texts:
            training_texts.append(text)
    
    return training_texts

def train_model(model, train_loader, val_loader, epochs=50, learning_rate=1e-4):
    """Train the advanced transformer model."""
    print(f"Training model for {epochs} epochs...")
    
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    model = model.to(device)
    
    criterion = nn.CrossEntropyLoss(ignore_index=0)  # Ignore padding tokens
    optimizer = torch.optim.AdamW(model.parameters(), lr=learning_rate, weight_decay=0.01)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=epochs)
    
    train_losses = []
    val_losses = []
    
    for epoch in range(epochs):
        # Training phase
        model.train()
        train_loss = 0.0
        train_batches = 0
        
        progress_bar = tqdm(train_loader, desc=f'Epoch {epoch+1}/{epochs}')
        for batch_input, batch_target in progress_bar:
            batch_input = batch_input.to(device)
            batch_target = batch_target.to(device)
            
            # Create causal mask
            seq_len = batch_input.size(1)
            mask = model.create_causal_mask(seq_len).to(device)
            
            optimizer.zero_grad()
            
            # Forward pass
            logits = model(batch_input, mask)
            loss = criterion(logits.view(-1, logits.size(-1)), batch_target.view(-1))
            
            # Backward pass
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
            optimizer.step()
            
            train_loss += loss.item()
            train_batches += 1
            
            progress_bar.set_postfix({'loss': f'{loss.item():.4f}'})
        
        # Validation phase
        model.eval()
        val_loss = 0.0
        val_batches = 0
        
        with torch.no_grad():
            for batch_input, batch_target in val_loader:
                batch_input = batch_input.to(device)
                batch_target = batch_target.to(device)
                
                seq_len = batch_input.size(1)
                mask = model.create_causal_mask(seq_len).to(device)
                
                logits = model(batch_input, mask)
                loss = criterion(logits.view(-1, logits.size(-1)), batch_target.view(-1))
                
                val_loss += loss.item()
                val_batches += 1
        
        # Calculate average losses
        avg_train_loss = train_loss / train_batches
        avg_val_loss = val_loss / val_batches
        
        train_losses.append(avg_train_loss)
        val_losses.append(avg_val_loss)
        
        # Update learning rate
        scheduler.step()
        
        # Print progress
        print(f'Epoch [{epoch+1}/{epochs}], '
              f'Train Loss: {avg_train_loss:.4f}, '
              f'Val Loss: {avg_val_loss:.4f}, '
              f'LR: {scheduler.get_last_lr()[0]:.6f}')
        
        # Generate sample text every 10 epochs
        if (epoch + 1) % 10 == 0:
            model.eval()
            with torch.no_grad():
                # Generate text from a simple prompt
                prompt = torch.tensor([[tokenizer.char_to_idx.get('T', 1)]], dtype=torch.long).to(device)
                generated = model.generate(prompt, max_length=50, temperature=0.8)
                generated_text = tokenizer.decode(generated[0].cpu().tolist())
                print(f"Generated text: {generated_text[:100]}...")
    
    return train_losses, val_losses

def plot_training_history(train_losses, val_losses):
    """Plot training history."""
    plt.figure(figsize=(10, 6))
    plt.plot(train_losses, label='Training Loss')
    plt.plot(val_losses, label='Validation Loss')
    plt.title('Advanced Transformer Training History')
    plt.xlabel('Epoch')
    plt.ylabel('Loss')
    plt.legend()
    plt.grid(True)
    plt.savefig('advanced_training_history.png')
    plt.show()
    print("Training history plot saved as 'advanced_training_history.png'")

def test_model_generation(model, tokenizer, device):
    """Test the trained model's text generation capabilities."""
    print("\n" + "="*60)
    print("Testing Model Generation")
    print("="*60)
    
    model.eval()
    
    # Test different prompts
    test_prompts = ["The", "Machine", "Deep", "AI", "Neural"]
    
    for prompt in test_prompts:
        print(f"\nPrompt: '{prompt}'")
        
        # Encode prompt
        prompt_tokens = tokenizer.encode(prompt)
        prompt_tensor = torch.tensor([prompt_tokens], dtype=torch.long).to(device)
        
        # Generate text
        with torch.no_grad():
            generated = model.generate(
                prompt_tensor, 
                max_length=100, 
                temperature=0.8, 
                top_k=20
            )
        
        # Decode and display
        generated_text = tokenizer.decode(generated[0].cpu().tolist())
        print(f"Generated: {generated_text}")

def main():
    """Main function to run the complete training pipeline."""
    print("="*60)
    print("Advanced Transformer Model Training Pipeline")
    print("Similar to ChatGPT/DeepSeek Architecture")
    print("="*60)
    
    # Check device
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"Using device: {device}")
    print(f"PyTorch version: {torch.__version__}")
    print()
    
    # Create training data
    training_texts = create_training_data()
    
    # Build tokenizer
    global tokenizer
    tokenizer = SimpleTokenizer()
    tokenizer.build_vocab(training_texts)
    
    # Create dataset and dataloader
    dataset = TextDataset(training_texts, tokenizer, max_length=128)
    
    # Split into train/validation
    train_size = int(0.8 * len(dataset))
    val_size = len(dataset) - train_size
    train_dataset, val_dataset = torch.utils.data.random_split(dataset, [train_size, val_size])
    
    train_loader = DataLoader(train_dataset, batch_size=8, shuffle=True)
    val_loader = DataLoader(val_dataset, batch_size=8, shuffle=False)
    
    print(f"Training samples: {len(train_dataset)}")
    print(f"Validation samples: {len(val_dataset)}")
    print()
    
    # Create model
    model = AdvancedTransformer(
        vocab_size=tokenizer.vocab_size,
        d_model=256,  # Smaller for CPU training
        n_heads=8,
        n_layers=4,    # Fewer layers for CPU
        d_ff=1024,
        max_len=128,
        dropout=0.1
    )
    
    total_params = sum(p.numel() for p in model.parameters())
    print(f"Model created with {total_params:,} parameters")
    print()
    
    # Train model
    train_losses, val_losses = train_model(
        model, train_loader, val_loader, 
        epochs=30, learning_rate=1e-4
    )
    
    # Plot training history
    plot_training_history(train_losses, val_losses)
    
    # Test model generation
    test_model_generation(model, tokenizer, device)
    
    # Save model
    torch.save({
        'model_state_dict': model.state_dict(),
        'tokenizer': tokenizer,
        'model_config': {
            'vocab_size': tokenizer.vocab_size,
            'd_model': 256,
            'n_heads': 8,
            'n_layers': 4,
            'd_ff': 1024,
            'max_len': 128,
            'dropout': 0.1
        }
    }, 'advanced_transformer_model.pth')
    
    print(f"\nModel saved as 'advanced_transformer_model.pth'")
    
    # Summary
    print("\n" + "="*60)
    print("Training Summary:")
    print(f"Final Training Loss: {train_losses[-1]:.4f}")
    print(f"Final Validation Loss: {val_losses[-1]:.4f}")
    print(f"Model Parameters: {total_params:,}")
    print("="*60)
    
    return model, tokenizer

if __name__ == "__main__":
    model, tokenizer = main()
