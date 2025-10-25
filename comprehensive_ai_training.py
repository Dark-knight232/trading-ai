"""
Comprehensive AI Training Pipeline
From Basic Neural Networks to Advanced ChatGPT/DeepSeek-like Models
Complete training pipeline with multiple stages and comprehensive testing
"""

import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.utils.data import Dataset, DataLoader
import numpy as np
import json
import os
import time
import random
from typing import List, Dict, Tuple
import matplotlib.pyplot as plt
from tqdm import tqdm
import re

# Set random seeds for reproducibility
torch.manual_seed(42)
np.random.seed(42)
random.seed(42)

class ComprehensiveTokenizer:
    """Advanced tokenizer for text processing."""
    
    def __init__(self):
        self.word_to_idx = {}
        self.idx_to_word = {}
        self.vocab_size = 0
        self.special_tokens = {
            '<PAD>': 0,
            '<UNK>': 1,
            '<START>': 2,
            '<END>': 3,
            '<SEP>': 4
        }
    
    def build_vocab(self, texts: List[str], min_freq: int = 2):
        """Build vocabulary from texts."""
        word_freq = {}
        
        for text in texts:
            words = self._tokenize(text)
            for word in words:
                word_freq[word] = word_freq.get(word, 0) + 1
        
        # Add special tokens
        self.word_to_idx = self.special_tokens.copy()
        
        # Add words with frequency >= min_freq
        for word, freq in word_freq.items():
            if freq >= min_freq:
                self.word_to_idx[word] = len(self.word_to_idx)
        
        self.idx_to_word = {idx: word for word, idx in self.word_to_idx.items()}
        self.vocab_size = len(self.word_to_idx)
        
        print(f"Vocabulary size: {self.vocab_size}")
        print(f"Special tokens: {list(self.special_tokens.keys())}")
    
    def _tokenize(self, text: str) -> List[str]:
        """Tokenize text into words."""
        # Simple word tokenization with basic cleaning
        text = text.lower()
        text = re.sub(r'[^\w\s]', ' ', text)
        words = text.split()
        return words
    
    def encode(self, text: str, max_length: int = 512) -> List[int]:
        """Encode text to token indices."""
        words = self._tokenize(text)
        tokens = [self.word_to_idx.get(word, self.special_tokens['<UNK>']) for word in words]
        
        # Add start and end tokens
        tokens = [self.special_tokens['<START>']] + tokens + [self.special_tokens['<END>']]
        
        # Pad or truncate
        if len(tokens) > max_length:
            tokens = tokens[:max_length]
        else:
            tokens.extend([self.special_tokens['<PAD>']] * (max_length - len(tokens)))
        
        return tokens
    
    def decode(self, tokens: List[int]) -> str:
        """Decode token indices to text."""
        words = []
        for token in tokens:
            if token == self.special_tokens['<PAD>']:
                break
            if token == self.special_tokens['<END>']:
                break
            if token in self.special_tokens.values():
                continue
            words.append(self.idx_to_word.get(token, '<UNK>'))
        
        return ' '.join(words)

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
        self.positional_encoding = self._create_positional_encoding(max_len, d_model)
        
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
    
    def _create_positional_encoding(self, max_len: int, d_model: int):
        """Create positional encoding."""
        pe = torch.zeros(max_len, d_model)
        position = torch.arange(0, max_len, dtype=torch.float).unsqueeze(1)
        div_term = torch.exp(torch.arange(0, d_model, 2).float() * 
                           (-torch.log(torch.tensor(10000.0)) / d_model))
        
        pe[:, 0::2] = torch.sin(position * div_term)
        pe[:, 1::2] = torch.cos(position * div_term)
        pe = pe.unsqueeze(0).transpose(0, 1)
        
        return nn.Parameter(pe, requires_grad=False)
    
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
        x = self.token_embedding(x) * torch.sqrt(torch.tensor(self.d_model, dtype=torch.float32))
        
        # Add positional encoding
        x = x + self.positional_encoding[:x.size(1), :].transpose(0, 1)
        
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
                
                # Top-k sampling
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
                
                # Stop if we hit the end token
                if next_token.item() == 3:  # <END> token
                    break
            
            return generated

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
        self.scale = torch.sqrt(torch.tensor(self.d_k, dtype=torch.float32))
    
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
        self.activation = nn.GELU()
    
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

class ComprehensiveDataset(Dataset):
    """Dataset for comprehensive training."""
    
    def __init__(self, data: List[Dict], tokenizer: ComprehensiveTokenizer, max_length: int = 512):
        self.data = data
        self.tokenizer = tokenizer
        self.max_length = max_length
    
    def __len__(self):
        return len(self.data)
    
    def __getitem__(self, idx):
        item = self.data[idx]
        
        if 'instruction' in item and 'response' in item:
            # Instruction-response format
            text = f"{item['instruction']} {self.tokenizer.special_tokens['<SEP>']} {item['response']}"
        else:
            # Plain text format
            text = item.get('text', '')
        
        tokens = self.tokenizer.encode(text, self.max_length)
        
        # Input is all tokens except last, target is all tokens except first
        input_tokens = torch.tensor(tokens[:-1], dtype=torch.long)
        target_tokens = torch.tensor(tokens[1:], dtype=torch.long)
        
        return input_tokens, target_tokens

def create_comprehensive_training_data():
    """Create comprehensive training data similar to ChatGPT/DeepSeek."""
    print("Creating comprehensive training data...")
    
    # Basic knowledge and conversations
    basic_data = [
        {"instruction": "What is artificial intelligence?", "response": "Artificial intelligence (AI) is a branch of computer science that aims to create machines capable of intelligent behavior, including learning, reasoning, and problem-solving."},
        {"instruction": "Explain machine learning", "response": "Machine learning is a subset of AI that enables computers to learn and improve from experience without being explicitly programmed for every task."},
        {"instruction": "What is deep learning?", "response": "Deep learning is a subset of machine learning that uses neural networks with multiple layers to model and understand complex patterns in data."},
        {"instruction": "How do neural networks work?", "response": "Neural networks are computing systems inspired by biological neural networks. They consist of interconnected nodes (neurons) that process information and learn patterns."},
        {"instruction": "What is natural language processing?", "response": "Natural language processing (NLP) is a field of AI that focuses on enabling computers to understand, interpret, and generate human language."},
        {"instruction": "Explain computer vision", "response": "Computer vision is a field of AI that enables machines to interpret and understand visual information from the world, similar to how humans use their eyes."},
        {"instruction": "What is reinforcement learning?", "response": "Reinforcement learning is a type of machine learning where an agent learns to make decisions by taking actions in an environment to maximize cumulative reward."},
        {"instruction": "How does supervised learning work?", "response": "Supervised learning uses labeled training data to learn a mapping from inputs to outputs, allowing the model to make predictions on new, unseen data."},
        {"instruction": "What is unsupervised learning?", "response": "Unsupervised learning finds hidden patterns in data without labeled examples, using techniques like clustering and dimensionality reduction."},
        {"instruction": "Explain transfer learning", "response": "Transfer learning is a technique where a model trained on one task is adapted for use on a related task, often improving performance with less training data."},
    ]
    
    # Advanced AI concepts
    advanced_data = [
        {"instruction": "What is the transformer architecture?", "response": "The transformer architecture is a deep learning model that uses self-attention mechanisms to process sequential data, revolutionizing natural language processing and becoming the foundation for models like GPT and BERT."},
        {"instruction": "How does attention mechanism work?", "response": "Attention mechanisms allow models to focus on relevant parts of the input when making predictions, enabling better understanding of context and relationships in data."},
        {"instruction": "What is GPT and how does it work?", "response": "GPT (Generative Pre-trained Transformer) is a language model that uses transformer architecture and unsupervised pre-training to generate human-like text by predicting the next word in a sequence."},
        {"instruction": "Explain the difference between GPT and BERT", "response": "GPT is an autoregressive model that generates text left-to-right, while BERT is bidirectional and better at understanding context from both directions. GPT excels at generation, BERT at understanding."},
        {"instruction": "What is fine-tuning in AI?", "response": "Fine-tuning is the process of adapting a pre-trained model to a specific task by training it further on task-specific data, often achieving better performance than training from scratch."},
        {"instruction": "How do large language models work?", "response": "Large language models are trained on vast amounts of text data to learn patterns in language, enabling them to generate coherent text, answer questions, and perform various language tasks."},
        {"instruction": "What is prompt engineering?", "response": "Prompt engineering is the practice of designing effective input prompts to get desired outputs from language models, involving careful crafting of instructions and examples."},
        {"instruction": "Explain few-shot learning", "response": "Few-shot learning is the ability of a model to learn new tasks with only a few examples, often demonstrated by providing examples in the prompt to guide the model's behavior."},
        {"instruction": "What is RLHF?", "response": "RLHF (Reinforcement Learning from Human Feedback) is a training method that uses human preferences to fine-tune language models, making them more helpful, harmless, and honest."},
        {"instruction": "How do AI models handle context?", "response": "AI models handle context through attention mechanisms and positional encodings, allowing them to understand relationships between words and maintain coherence across longer sequences."},
    ]
    
    # Practical applications
    practical_data = [
        {"instruction": "How can AI help in healthcare?", "response": "AI can assist in medical diagnosis, drug discovery, personalized treatment plans, medical imaging analysis, and predicting patient outcomes, improving healthcare efficiency and accuracy."},
        {"instruction": "What are the applications of AI in education?", "response": "AI in education includes personalized learning, intelligent tutoring systems, automated grading, content generation, and adaptive learning platforms that adjust to individual student needs."},
        {"instruction": "How is AI used in autonomous vehicles?", "response": "AI in autonomous vehicles uses computer vision, sensor fusion, and decision-making algorithms to perceive the environment, plan routes, and safely navigate without human intervention."},
        {"instruction": "What role does AI play in finance?", "response": "AI in finance includes fraud detection, algorithmic trading, credit scoring, risk assessment, robo-advisors, and automated customer service, improving efficiency and reducing costs."},
        {"instruction": "How can AI improve customer service?", "response": "AI improves customer service through chatbots, virtual assistants, sentiment analysis, automated ticket routing, and personalized recommendations, providing 24/7 support and faster resolution."},
        {"instruction": "What are AI applications in manufacturing?", "response": "AI in manufacturing includes predictive maintenance, quality control, supply chain optimization, robotic automation, and demand forecasting, increasing efficiency and reducing costs."},
        {"instruction": "How does AI help in scientific research?", "response": "AI accelerates scientific research through data analysis, hypothesis generation, drug discovery, climate modeling, and pattern recognition in complex datasets, enabling new discoveries."},
        {"instruction": "What are the benefits of AI in agriculture?", "response": "AI in agriculture includes precision farming, crop monitoring, pest detection, yield prediction, and automated irrigation, helping farmers optimize resources and increase productivity."},
        {"instruction": "How can AI improve cybersecurity?", "response": "AI enhances cybersecurity through threat detection, anomaly identification, automated response systems, and behavioral analysis, helping protect against evolving cyber threats."},
        {"instruction": "What are AI applications in entertainment?", "response": "AI in entertainment includes content recommendation, game AI, virtual characters, music generation, and personalized content creation, enhancing user experiences."},
    ]
    
    # Code and technical questions
    code_data = [
        {"instruction": "Write a Python function to calculate factorial", "response": "def factorial(n):\n    if n <= 1:\n        return 1\n    return n * factorial(n - 1)\n\n# Example usage:\nprint(factorial(5))  # Output: 120"},
        {"instruction": "How do you implement a binary search in Python?", "response": "def binary_search(arr, target):\n    left, right = 0, len(arr) - 1\n    while left <= right:\n        mid = (left + right) // 2\n        if arr[mid] == target:\n            return mid\n        elif arr[mid] < target:\n            left = mid + 1\n        else:\n            right = mid - 1\n    return -1"},
        {"instruction": "Explain object-oriented programming", "response": "Object-oriented programming (OOP) is a programming paradigm based on objects that contain data (attributes) and code (methods). Key concepts include classes, objects, inheritance, encapsulation, and polymorphism."},
        {"instruction": "What is the difference between list and tuple in Python?", "response": "Lists are mutable (can be modified) and use square brackets [], while tuples are immutable (cannot be modified) and use parentheses (). Lists are generally used for collections that change, tuples for fixed data."},
        {"instruction": "How do you handle exceptions in Python?", "response": "Use try-except blocks to handle exceptions:\n\ntry:\n    # Code that might raise an exception\n    result = 10 / 0\nexcept ZeroDivisionError:\n    print('Cannot divide by zero')\nexcept Exception as e:\n    print(f'An error occurred: {e}')"},
    ]
    
    # Combine all data
    all_data = basic_data + advanced_data + practical_data + code_data
    
    # Add some plain text for pre-training
    plain_texts = [
        "The quick brown fox jumps over the lazy dog.",
        "Machine learning algorithms can identify patterns in data.",
        "Deep neural networks have revolutionized artificial intelligence.",
        "Natural language processing enables computers to understand human language.",
        "Computer vision allows machines to interpret visual information.",
        "Reinforcement learning agents learn through trial and error.",
        "Transformers have become the dominant architecture for language models.",
        "Attention mechanisms help models focus on relevant information.",
        "Large language models are trained on vast amounts of text data.",
        "Fine-tuning adapts pre-trained models to specific tasks.",
    ]
    
    # Convert plain texts to instruction-response format
    for text in plain_texts:
        all_data.append({"instruction": "Complete this sentence", "response": text})
    
    print(f"Created {len(all_data)} training examples")
    return all_data

def train_comprehensive_model(model, train_loader, val_loader, epochs=50, learning_rate=1e-4):
    """Train the comprehensive model."""
    print(f"Training comprehensive model for {epochs} epochs...")
    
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
                prompt_text = "What is artificial intelligence"
                prompt_tokens = tokenizer.encode(prompt_text, max_length=50)
                prompt_tensor = torch.tensor([prompt_tokens], dtype=torch.long).to(device)
                
                generated = model.generate(prompt_tensor, max_length=100, temperature=0.8)
                generated_text = tokenizer.decode(generated[0].cpu().tolist())
                print(f"Generated text: {generated_text[:200]}...")
        
        # Save checkpoint every 20 epochs
        if (epoch + 1) % 20 == 0:
            checkpoint_path = f'checkpoints/comprehensive_model_epoch_{epoch+1}.pth'
            os.makedirs('checkpoints', exist_ok=True)
            torch.save({
                'epoch': epoch,
                'model_state_dict': model.state_dict(),
                'optimizer_state_dict': optimizer.state_dict(),
                'scheduler_state_dict': scheduler.state_dict(),
                'train_loss': avg_train_loss,
                'val_loss': avg_val_loss,
                'tokenizer': tokenizer
            }, checkpoint_path)
            print(f"💾 Checkpoint saved: {checkpoint_path}")
    
    return train_losses, val_losses

def test_model_with_questions(model, tokenizer, device):
    """Test the trained model with various questions."""
    print("\n" + "="*80)
    print("🧪 TESTING THE TRAINED AI MODEL")
    print("="*80)
    
    model.eval()
    
    # Test questions
    test_questions = [
        "What is artificial intelligence?",
        "How do neural networks work?",
        "Explain machine learning",
        "What is deep learning?",
        "How does attention mechanism work?",
        "What is GPT?",
        "Write a Python function to calculate factorial",
        "What are the applications of AI in healthcare?",
        "How can AI improve customer service?",
        "What is the transformer architecture?"
    ]
    
    print("Testing the model with various questions...\n")
    
    for i, question in enumerate(test_questions, 1):
        print(f"Question {i}: {question}")
        
        # Encode question
        question_tokens = tokenizer.encode(question, max_length=100)
        question_tensor = torch.tensor([question_tokens], dtype=torch.long).to(device)
        
        # Generate answer
        with torch.no_grad():
            generated = model.generate(
                question_tensor, 
                max_length=200, 
                temperature=0.7, 
                top_k=30
            )
        
        # Decode and display
        generated_text = tokenizer.decode(generated[0].cpu().tolist())
        
        # Clean up the response
        response = generated_text.replace(question.lower(), '').strip()
        if response.startswith(tokenizer.special_tokens['<SEP>']):
            response = response[1:].strip()
        
        print(f"Answer: {response}")
        print("-" * 80)
    
    # Interactive testing
    print("\n🎮 INTERACTIVE TESTING MODE")
    print("Ask questions to test the model (type 'quit' to exit):")
    
    while True:
        try:
            user_question = input("\nYour question: ").strip()
            if user_question.lower() in ['quit', 'exit', 'q']:
                break
            
            if not user_question:
                continue
            
            # Encode question
            question_tokens = tokenizer.encode(user_question, max_length=100)
            question_tensor = torch.tensor([question_tokens], dtype=torch.long).to(device)
            
            # Generate answer
            with torch.no_grad():
                generated = model.generate(
                    question_tensor, 
                    max_length=200, 
                    temperature=0.7, 
                    top_k=30
                )
            
            # Decode and display
            generated_text = tokenizer.decode(generated[0].cpu().tolist())
            
            # Clean up the response
            response = generated_text.replace(user_question.lower(), '').strip()
            if response.startswith(tokenizer.special_tokens['<SEP>']):
                response = response[1:].strip()
            
            print(f"AI Response: {response}")
            
        except KeyboardInterrupt:
            print("\nExiting interactive mode...")
            break
        except Exception as e:
            print(f"Error: {e}")

def main():
    """Main function for comprehensive training pipeline."""
    print("="*80)
    print("🚀 COMPREHENSIVE AI TRAINING PIPELINE")
    print("From Basic Neural Networks to Advanced ChatGPT/DeepSeek-like Models")
    print("="*80)
    
    # Check device
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    print(f"Using device: {device}")
    print(f"PyTorch version: {torch.__version__}")
    print()
    
    # Create comprehensive training data
    training_data = create_comprehensive_training_data()
    
    # Build tokenizer
    global tokenizer
    tokenizer = ComprehensiveTokenizer()
    tokenizer.build_vocab([item.get('instruction', '') + ' ' + item.get('response', '') for item in training_data])
    
    # Create dataset and dataloader
    dataset = ComprehensiveDataset(training_data, tokenizer, max_length=256)
    
    # Split into train/validation
    train_size = int(0.8 * len(dataset))
    val_size = len(dataset) - train_size
    train_dataset, val_dataset = torch.utils.data.random_split(dataset, [train_size, val_size])
    
    train_loader = DataLoader(train_dataset, batch_size=4, shuffle=True)
    val_loader = DataLoader(val_dataset, batch_size=4, shuffle=False)
    
    print(f"Training samples: {len(train_dataset)}")
    print(f"Validation samples: {len(val_dataset)}")
    print()
    
    # Create comprehensive model
    model = AdvancedTransformer(
        vocab_size=tokenizer.vocab_size,
        d_model=256,  # Smaller for CPU training
        n_heads=8,
        n_layers=4,    # Fewer layers for CPU
        d_ff=1024,
        max_len=256,
        dropout=0.1
    )
    
    total_params = sum(p.numel() for p in model.parameters())
    print(f"Model created with {total_params:,} parameters")
    print()
    
    # Train comprehensive model
    print("🔥 Starting comprehensive training...")
    train_losses, val_losses = train_comprehensive_model(
        model, train_loader, val_loader, 
        epochs=30, learning_rate=1e-4
    )
    
    # Plot training history
    plt.figure(figsize=(12, 4))
    plt.subplot(1, 2, 1)
    plt.plot(train_losses, label='Training Loss')
    plt.plot(val_losses, label='Validation Loss')
    plt.title('Comprehensive Model Training History')
    plt.xlabel('Epoch')
    plt.ylabel('Loss')
    plt.legend()
    plt.grid(True)
    
    plt.subplot(1, 2, 2)
    plt.plot(train_losses[-10:], label='Training Loss (Last 10)')
    plt.plot(val_losses[-10:], label='Validation Loss (Last 10)')
    plt.title('Recent Training Progress')
    plt.xlabel('Epoch')
    plt.ylabel('Loss')
    plt.legend()
    plt.grid(True)
    
    plt.tight_layout()
    plt.savefig('comprehensive_training_history.png')
    plt.show()
    print("Training history plot saved as 'comprehensive_training_history.png'")
    
    # Test model with questions
    test_model_with_questions(model, tokenizer, device)
    
    # Save final model
    torch.save({
        'model_state_dict': model.state_dict(),
        'tokenizer': tokenizer,
        'model_config': {
            'vocab_size': tokenizer.vocab_size,
            'd_model': 256,
            'n_heads': 8,
            'n_layers': 4,
            'd_ff': 1024,
            'max_len': 256,
            'dropout': 0.1
        },
        'training_losses': train_losses,
        'validation_losses': val_losses
    }, 'comprehensive_ai_model.pth')
    
    print(f"\n💾 Final model saved as 'comprehensive_ai_model.pth'")
    
    # Summary
    print("\n" + "="*80)
    print("🎉 TRAINING SUMMARY")
    print("="*80)
    print(f"Final Training Loss: {train_losses[-1]:.4f}")
    print(f"Final Validation Loss: {val_losses[-1]:.4f}")
    print(f"Model Parameters: {total_params:,}")
    print(f"Training Examples: {len(training_data)}")
    print(f"Vocabulary Size: {tokenizer.vocab_size}")
    print("="*80)
    
    return model, tokenizer

if __name__ == "__main__":
    model, tokenizer = main()

