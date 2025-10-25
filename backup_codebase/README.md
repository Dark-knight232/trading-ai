# Advanced Transformer Model

## Overview
This is an advanced transformer model implementation similar to ChatGPT/DeepSeek architecture, built with PyTorch.

## Features
- Multi-head attention mechanism
- Positional encoding
- Layer normalization
- GELU activation function
- Causal masking for autoregressive generation
- Top-k sampling for text generation
- Character-level tokenization

## Model Architecture
- **Model Type**: Transformer (GPT-style)
- **Parameters**: ~3.2M parameters
- **Hidden Size**: 256
- **Attention Heads**: 8
- **Layers**: 4
- **Feed-forward Size**: 1024
- **Max Sequence Length**: 128
- **Dropout**: 0.1

## Files
- `advanced_transformer.py`: Main training script
- `test_advanced_model.py`: Model testing script
- `train_model.py`: Simple neural network training
- `test_model.py`: Simple model testing

## Usage

### Training
```python
python advanced_transformer.py
```

### Testing
```python
python test_advanced_model.py
```

## Requirements
- PyTorch 2.8.0+
- NumPy
- Matplotlib
- tqdm
- scikit-learn

## Training Results
- Final Training Loss: ~0.041
- Final Validation Loss: ~0.017
- Training completed successfully on CPU
- Model can generate coherent text from prompts

## Notes
- Model is optimized for CPU training
- CUDA support available if NVIDIA GPU is present
- Character-level tokenization used for simplicity
- Model can be extended with more training data
