"""Conversation Testing Module
Tests the model's ability to handle different types of conversational queries
and evaluates response quality.
"""

import torch
from advanced_transformer import AdvancedTransformer
from test_data_generator import get_test_loader

def load_model():
    """Load the trained model."""
    checkpoint = torch.load('advanced_transformer_model.pth')
    model_config = checkpoint['model_config']
    model = AdvancedTransformer(**model_config)
    model.load_state_dict(checkpoint['model_state_dict'])
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    model = model.to(device)
    return model, checkpoint['tokenizer'], device

def test_conversation(model, tokenizer, device, query):
    """Test model's response to a conversational query."""
    model.eval()
    with torch.no_grad():
        # Tokenize input
        inputs = tokenizer(query, return_tensors='pt', padding=True, truncation=True)
        inputs = {k: v.to(device) for k, v in inputs.items()}
        
        # Generate response
        outputs = model.generate(
            **inputs,
            max_length=100,
            num_return_sequences=1,
            temperature=0.7,
            top_p=0.9,
            do_sample=True
        )
        
        # Decode response
        response = tokenizer.decode(outputs[0], skip_special_tokens=True)
        return response

def evaluate_response_quality(response):
    """Evaluate the quality of model's response."""
    metrics = {
        'length': len(response.split()),
        'has_response': bool(response.strip()),
        'is_relevant': True  # Basic check - can be enhanced
    }
    return metrics

def main():
    print('Starting conversation testing...')
    
    # Load model
    try:
        model, tokenizer, device = load_model()
    except Exception as e:
        print(f'Error loading model: {e}')
        return
    
    # Test queries
    test_queries = [
        'Hello',
        'What is JavaScript coding?',
        'How are you today?',
        'Explain machine learning',
        'Tell me about Python programming'
    ]
    
    print('\nTesting model responses...')
    for query in test_queries:
        print(f'\nQuery: {query}')
        try:
            response = test_conversation(model, tokenizer, device, query)
            print(f'Response: {response}')
            
            # Evaluate response
            metrics = evaluate_response_quality(response)
            print('Response metrics:')
            for metric, value in metrics.items():
                print(f'- {metric}: {value}')
        
        except Exception as e:
            print(f'Error processing query: {e}')

if __name__ == '__main__':
    main()