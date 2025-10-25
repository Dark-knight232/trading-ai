"""
Advanced Training Pipeline for Transformer Model
Implements multi-stage training including pre-training, fine-tuning, and RLHF
"""

import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.utils.data import Dataset, DataLoader
from torch.optim import AdamW
from transformers import get_linear_schedule_with_warmup
import numpy as np
from tqdm import tqdm
from typing import List, Dict, Optional
import json
import os

from advanced_transformer import AdvancedTransformer

class PreTrainingDataset(Dataset):
    """Dataset for pre-training phase with masked language modeling."""
    def __init__(self, texts: List[str], tokenizer, max_length: int = 512, mlm_probability: float = 0.15):
        self.texts = texts
        self.tokenizer = tokenizer
        self.max_length = max_length
        self.mlm_probability = mlm_probability

    def __len__(self):
        return len(self.texts)

    def __getitem__(self, idx):
        text = self.texts[idx]
        inputs = self.tokenizer(text, max_length=self.max_length, padding='max_length', truncation=True)
        input_ids = torch.tensor(inputs['input_ids'])
        
        # Create masked input for MLM
        masked_input_ids = input_ids.clone()
        labels = input_ids.clone()
        
        # Randomly mask tokens
        probability_matrix = torch.full(labels.shape, self.mlm_probability)
        masked_indices = torch.bernoulli(probability_matrix).bool()
        masked_input_ids[masked_indices] = self.tokenizer.mask_token_id
        
        return masked_input_ids, labels

class InstructionDataset(Dataset):
    """Dataset for instruction fine-tuning phase."""
    def __init__(self, instruction_data: List[Dict], tokenizer, max_length: int = 512):
        self.instruction_data = instruction_data
        self.tokenizer = tokenizer
        self.max_length = max_length

    def __len__(self):
        return len(self.instruction_data)

    def __getitem__(self, idx):
        item = self.instruction_data[idx]
        instruction = item['instruction']
        response = item['response']
        
        # Format: <instruction> [SEP] <response>
        combined = f"{instruction} [SEP] {response}"
        inputs = self.tokenizer(combined, max_length=self.max_length, padding='max_length', truncation=True)
        
        return torch.tensor(inputs['input_ids'])

class RewardModel(nn.Module):
    """Reward model for RLHF training phase."""
    def __init__(self, base_model: AdvancedTransformer):
        super().__init__()
        self.base_model = base_model
        self.value_head = nn.Linear(base_model.d_model, 1)
    
    def forward(self, x):
        features = self.base_model(x)
        value = self.value_head(features[:, -1, :])  # Use last token features
        return value

def pretrain_model(
    model: AdvancedTransformer,
    train_dataset: PreTrainingDataset,
    val_dataset: PreTrainingDataset,
    epochs: int = 10,
    batch_size: int = 32,
    learning_rate: float = 1e-4,
    warmup_steps: int = 1000,
    device: str = 'cuda',
    checkpoint_dir: str = 'checkpoints',
    save_steps: int = 1000
):
    """Pre-training phase with masked language modeling."""
    print("Starting pre-training phase...")
    
    # Create checkpoint directory
    os.makedirs(checkpoint_dir, exist_ok=True)
    
    train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
    val_loader = DataLoader(val_dataset, batch_size=batch_size)
    
    # Initialize best validation loss for model checkpointing
    best_val_loss = float('inf')
    global_step = 0
    
    optimizer = AdamW(model.parameters(), lr=learning_rate)
    scheduler = get_linear_schedule_with_warmup(
        optimizer,
        num_warmup_steps=warmup_steps,
        num_training_steps=len(train_loader) * epochs
    )
    
    model = model.to(device)
    criterion = nn.CrossEntropyLoss()
    
    for epoch in range(epochs):
        model.train()
        total_loss = 0
        
        with tqdm(train_loader, desc=f'Epoch {epoch+1}/{epochs}') as pbar:
            for masked_inputs, labels in pbar:
                masked_inputs = masked_inputs.to(device)
                labels = labels.to(device)
                
                outputs = model(masked_inputs)
                loss = criterion(outputs.view(-1, model.vocab_size), labels.view(-1))
                
                optimizer.zero_grad()
                loss.backward()
                optimizer.step()
                scheduler.step()
                
                total_loss += loss.item()
                pbar.set_postfix({'loss': loss.item()})
        
        avg_loss = total_loss / len(train_loader)
        print(f'Epoch {epoch+1} average loss: {avg_loss:.4f}')
        
        # Validation step
        model.eval()
        val_loss = 0
        with torch.no_grad():
            for val_inputs, val_labels in val_loader:
                val_inputs = val_inputs.to(device)
                val_labels = val_labels.to(device)
                
                val_outputs = model(val_inputs)
                val_loss += criterion(val_outputs.view(-1, model.vocab_size), val_labels.view(-1)).item()
        
        val_loss /= len(val_loader)
        print(f'Validation loss: {val_loss:.4f}')
        
        # Save checkpoint if validation loss improved
        if val_loss < best_val_loss:
            best_val_loss = val_loss
            checkpoint_path = os.path.join(checkpoint_dir, f'model_epoch_{epoch+1}_valloss_{val_loss:.4f}.pt')
            torch.save({
                'epoch': epoch,
                'model_state_dict': model.state_dict(),
                'optimizer_state_dict': optimizer.state_dict(),
                'scheduler_state_dict': scheduler.state_dict(),
                'train_loss': avg_loss,
                'val_loss': val_loss,
                'global_step': global_step
            }, checkpoint_path)
            print(f'Saved checkpoint to {checkpoint_path}')
        
        # Regular checkpointing based on steps
        if global_step % save_steps == 0:
            checkpoint_path = os.path.join(checkpoint_dir, f'model_step_{global_step}.pt')
            torch.save({
                'epoch': epoch,
                'model_state_dict': model.state_dict(),
                'optimizer_state_dict': optimizer.state_dict(),
                'scheduler_state_dict': scheduler.state_dict(),
                'train_loss': avg_loss,
                'val_loss': val_loss,
                'global_step': global_step
            }, checkpoint_path)

def finetune_model(
    model: AdvancedTransformer,
    train_dataset: InstructionDataset,
    val_dataset: InstructionDataset,
    epochs: int = 5,
    batch_size: int = 16,
    learning_rate: float = 5e-5,
    device: str = 'cuda'
):
    """Fine-tuning phase with instruction data."""
    print("Starting instruction fine-tuning phase...")
    
    train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
    val_loader = DataLoader(val_dataset, batch_size=batch_size)
    
    optimizer = AdamW(model.parameters(), lr=learning_rate)
    model = model.to(device)
    criterion = nn.CrossEntropyLoss()
    
    for epoch in range(epochs):
        model.train()
        total_loss = 0
        
        with tqdm(train_loader, desc=f'Epoch {epoch+1}/{epochs}') as pbar:
            for inputs in pbar:
                inputs = inputs.to(device)
                
                # Shift for causal language modeling
                targets = inputs[:, 1:].contiguous()
                outputs = model(inputs[:, :-1])
                
                loss = criterion(outputs.view(-1, model.vocab_size), targets.view(-1))
                
                optimizer.zero_grad()
                loss.backward()
                optimizer.step()
                
                total_loss += loss.item()
                pbar.set_postfix({'loss': loss.item()})
        
        avg_loss = total_loss / len(train_loader)
        print(f'Epoch {epoch+1} average loss: {avg_loss:.4f}')
        
        # Validation step
        model.eval()
        val_loss = 0
        with torch.no_grad():
            for val_inputs, val_labels in val_loader:
                val_inputs = val_inputs.to(device)
                val_labels = val_labels.to(device)
                
                val_outputs = model(val_inputs)
                val_loss += criterion(val_outputs.view(-1, model.vocab_size), val_labels.view(-1)).item()
        
        val_loss /= len(val_loader)
        print(f'Validation loss: {val_loss:.4f}')
        
        # Save checkpoint if validation loss improved
        if val_loss < best_val_loss:
            best_val_loss = val_loss
            checkpoint_path = os.path.join(checkpoint_dir, f'model_epoch_{epoch+1}_valloss_{val_loss:.4f}.pt')
            torch.save({
                'epoch': epoch,
                'model_state_dict': model.state_dict(),
                'optimizer_state_dict': optimizer.state_dict(),
                'scheduler_state_dict': scheduler.state_dict(),
                'train_loss': avg_loss,
                'val_loss': val_loss,
                'global_step': global_step
            }, checkpoint_path)
            print(f'Saved checkpoint to {checkpoint_path}')
        
        # Regular checkpointing based on steps
        if global_step % save_steps == 0:
            checkpoint_path = os.path.join(checkpoint_dir, f'model_step_{global_step}.pt')
            torch.save({
                'epoch': epoch,
                'model_state_dict': model.state_dict(),
                'optimizer_state_dict': optimizer.state_dict(),
                'scheduler_state_dict': scheduler.state_dict(),
                'train_loss': avg_loss,
                'val_loss': val_loss,
                'global_step': global_step
            }, checkpoint_path)

def train_reward_model(
    reward_model: RewardModel,
    preferred_responses: List[Dict],
    epochs: int = 3,
    batch_size: int = 8,
    learning_rate: float = 1e-5,
    device: str = 'cuda',
    checkpoint_dir: str = 'checkpoints',
    save_steps: int = 1000
):
    """Train reward model for RLHF.""\"
    print("Training reward model...")
    
    # Create checkpoint directory
    os.makedirs(checkpoint_dir, exist_ok=True)
    
    reward_model = reward_model.to(device)
    optimizer = AdamW(reward_model.parameters(), lr=learning_rate)
    criterion = nn.MarginRankingLoss(margin=1.0)
    
    # Initialize tracking variables
    best_loss = float('inf')
    global_step = 0
    
    for epoch in range(epochs):
        total_loss = 0
        n_batches = 0
        
        for i in range(0, len(preferred_responses), batch_size):
            batch = preferred_responses[i:i + batch_size]
            
            better_responses = torch.tensor([item['better'] for item in batch]).to(device)
            worse_responses = torch.tensor([item['worse'] for item in batch]).to(device)
            
            better_scores = reward_model(better_responses)
            worse_scores = reward_model(worse_responses)
            
            # Better responses should have higher scores
            loss = criterion(better_scores, worse_scores, torch.ones_like(better_scores))
            
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            
            total_loss += loss.item()
            n_batches += 1
            global_step += 1
            
            # Regular checkpointing based on steps
            if global_step % save_steps == 0:
                checkpoint_path = os.path.join(checkpoint_dir, f'reward_model_step_{global_step}.pt')
                torch.save({
                    'epoch': epoch,
                    'model_state_dict': reward_model.state_dict(),
                    'optimizer_state_dict': optimizer.state_dict(),
                    'loss': loss.item(),
                    'global_step': global_step
                }, checkpoint_path)
        
        avg_loss = total_loss / n_batches
        print(f'Epoch {epoch+1} average loss: {avg_loss:.4f}')
        
        # Save checkpoint if loss improved
        if avg_loss < best_loss:
            best_loss = avg_loss
            checkpoint_path = os.path.join(checkpoint_dir, f'reward_model_epoch_{epoch+1}_loss_{avg_loss:.4f}.pt')
            torch.save({
                'epoch': epoch,
                'model_state_dict': reward_model.state_dict(),
                'optimizer_state_dict': optimizer.state_dict(),
                'loss': avg_loss,
                'global_step': global_step
            }, checkpoint_path)
            print(f'Saved checkpoint to {checkpoint_path}')

def main():
    print("Starting advanced training pipeline...")
    
    # Load or create tokenizer
    tokenizer = None  # Initialize your tokenizer here
    
    # Create model
    model = AdvancedTransformer(
        vocab_size=32000,  # Adjust based on tokenizer
        d_model=768,
        n_heads=12,
        n_layers=12,
        d_ff=3072,
        max_len=512,
        dropout=0.1
    )
    
    # 1. Pre-training phase
    pretrain_texts = []  # Load your pre-training corpus
    pretrain_dataset = PreTrainingDataset(pretrain_texts, tokenizer)
    val_dataset = PreTrainingDataset(pretrain_texts[:1000], tokenizer)  # Small validation set
    
    pretrain_model(model, pretrain_dataset, val_dataset)
    
    # Save pre-trained model
    torch.save({
        'model_state_dict': model.state_dict(),
        'model_config': {
            'vocab_size': model.vocab_size,
            'd_model': model.d_model,
            'n_heads': model.transformer_blocks[0].attention.n_heads,
            'n_layers': len(model.transformer_blocks),
            'd_ff': model.transformer_blocks[0].feed_forward.linear1.out_features,
            'max_len': 512,
            'dropout': 0.1
        }
    }, 'pretrained_model.pth')
    
    # 2. Instruction fine-tuning phase
    instruction_data = []  # Load your instruction dataset
    instruction_dataset = InstructionDataset(instruction_data, tokenizer)
    val_instruction_dataset = InstructionDataset(instruction_data[:100], tokenizer)
    
    finetune_model(model, instruction_dataset, val_instruction_dataset)
    
    # Save fine-tuned model
    torch.save({
        'model_state_dict': model.state_dict(),
        'model_config': {
            'vocab_size': model.vocab_size,
            'd_model': model.d_model,
            'n_heads': model.transformer_blocks[0].attention.n_heads,
            'n_layers': len(model.transformer_blocks),
            'd_ff': model.transformer_blocks[0].feed_forward.linear1.out_features,
            'max_len': 512,
            'dropout': 0.1
        }
    }, 'finetuned_model.pth')
    
    # 3. RLHF phase
    reward_model = RewardModel(model)
    preferred_responses = []  # Load your preferred/non-preferred response pairs
    
    train_reward_model(reward_model, preferred_responses)
    
    # Save reward model
    torch.save({
        'model_state_dict': reward_model.state_dict(),
    }, 'reward_model.pth')
    
    print("Advanced training pipeline completed!")

if __name__ == '__main__':
    main()