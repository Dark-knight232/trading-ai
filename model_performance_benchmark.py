"""Model Performance Benchmarking Script
Measures model performance metrics including inference speed/latency,
throughput, memory usage, model size, training time, and hardware utilization.
"""

import time
import psutil
import torch
import numpy as np
from torch.cuda import nvml
from pathlib import Path
from test_data_generator import get_test_loader
from advanced_transformer import AdvancedTransformer

def get_model_size(model):
    """Calculate model size in terms of parameters and memory usage."""
    num_params = sum(p.numel() for p in model.parameters())
    param_size = sum(p.numel() * p.element_size() for p in model.parameters())
    buffer_size = sum(b.numel() * b.element_size() for b in model.buffers())
    
    size_mb = (param_size + buffer_size) / 1024 / 1024
    return {
        'num_parameters': num_params,
        'model_size_mb': size_mb
    }

def measure_inference_performance(model, test_loader, device, num_warmup=10, num_samples=100):
    """Measure inference speed, latency and throughput."""
    model.eval()
    latencies = []
    batch_sizes = []
    
    # Warmup runs
    with torch.no_grad():
        for i, (inputs, _) in enumerate(test_loader):
            if i >= num_warmup:
                break
            inputs = inputs.to(device)
            _ = model(inputs)
    
    # Actual measurement
    with torch.no_grad():
        for i, (inputs, _) in enumerate(test_loader):
            if i >= num_samples:
                break
            
            inputs = inputs.to(device)
            batch_size = inputs.size(0)
            batch_sizes.append(batch_size)
            
            start_time = time.time()
            _ = model(inputs)
            if device == 'cuda':
                torch.cuda.synchronize()
            end_time = time.time()
            
            latencies.append(end_time - start_time)
    
    avg_latency = np.mean(latencies)
    p95_latency = np.percentile(latencies, 95)
    p99_latency = np.percentile(latencies, 99)
    
    total_samples = sum(batch_sizes)
    total_time = sum(latencies)
    throughput = total_samples / total_time  # samples per second
    
    return {
        'avg_latency': avg_latency,
        'p95_latency': p95_latency,
        'p99_latency': p99_latency,
        'throughput': throughput
    }

def measure_memory_usage(model, test_loader, device):
    """Measure peak memory usage during inference."""
    if device == 'cuda':
        torch.cuda.reset_peak_memory_stats()
        torch.cuda.empty_cache()
    
    process = psutil.Process()
    cpu_memory_start = process.memory_info().rss / 1024 / 1024  # MB
    
    # Run inference
    model.eval()
    with torch.no_grad():
        for inputs, _ in test_loader:
            inputs = inputs.to(device)
            _ = model(inputs)
    
    cpu_memory_end = process.memory_info().rss / 1024 / 1024
    memory_stats = {
        'cpu_memory_used_mb': cpu_memory_end - cpu_memory_start
    }
    
    if device == 'cuda':
        gpu_memory_peak = torch.cuda.max_memory_allocated() / 1024 / 1024  # MB
        memory_stats['gpu_memory_peak_mb'] = gpu_memory_peak
    
    return memory_stats

def measure_gpu_utilization():
    """Measure GPU utilization if available."""
    if not torch.cuda.is_available():
        return {}
    
    try:
        nvml.nvmlInit()
        handle = nvml.nvmlDeviceGetHandleByIndex(0)
        util_rate = nvml.nvmlDeviceGetUtilizationRates(handle)
        memory_info = nvml.nvmlDeviceGetMemoryInfo(handle)
        
        return {
            'gpu_utilization': util_rate.gpu,
            'gpu_memory_utilization': util_rate.memory,
            'gpu_memory_total_mb': memory_info.total / 1024 / 1024,
            'gpu_memory_used_mb': memory_info.used / 1024 / 1024,
            'gpu_memory_free_mb': memory_info.free / 1024 / 1024
        }
    except Exception as e:
        print(f"Warning: Could not measure GPU utilization: {e}")
        return {}
    finally:
        try:
            nvml.nvmlShutdown()
        except:
            pass

def main():
    print('Starting model performance benchmarking...')
    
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
    
    # Collect all performance metrics
    performance_metrics = {}
    
    print('\nMeasuring model size...')
    performance_metrics.update(get_model_size(model))
    
    print('Measuring inference performance...')
    performance_metrics.update(measure_inference_performance(model, test_loader, device))
    
    print('Measuring memory usage...')
    performance_metrics.update(measure_memory_usage(model, test_loader, device))
    
    if torch.cuda.is_available():
        print('Measuring GPU utilization...')
        performance_metrics.update(measure_gpu_utilization())
    
    # Print results
    print('\nModel Performance Metrics:')
    print('=' * 50)
    for metric, value in performance_metrics.items():
        if isinstance(value, float):
            print(f'{metric}: {value:.4f}')
        else:
            print(f'{metric}: {value}')
    
    # Save metrics to JSON
    output_file = Path('model_performance_metrics.json')
    with output_file.open('w') as f:
        import json
        json.dump(performance_metrics, f, indent=4)
    print(f'\nMetrics saved to {output_file}')

if __name__ == '__main__':
    main()