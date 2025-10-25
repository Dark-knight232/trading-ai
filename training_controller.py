"""
Training Controller with Pause/Resume Functionality
This script provides control over AI model training processes
"""

import os
import signal
import sys
import time
import threading
import json
from typing import Dict, Optional
import psutil
import torch

class TrainingController:
    """Controller for managing AI training processes with pause/resume capabilities."""
    
    def __init__(self):
        self.pause_flag = threading.Event()
        self.stop_flag = threading.Event()
        self.training_processes = {}
        self.checkpoint_dir = "checkpoints"
        self.status_file = "training_status.json"
        
        # Create checkpoint directory
        os.makedirs(self.checkpoint_dir, exist_ok=True)
        
        # Setup signal handlers for graceful shutdown
        signal.signal(signal.SIGINT, self._signal_handler)
        signal.signal(signal.SIGTERM, self._signal_handler)
    
    def _signal_handler(self, signum, frame):
        """Handle interrupt signals gracefully."""
        print(f"\nReceived signal {signum}. Initiating graceful shutdown...")
        self.pause_training()
        self.save_status()
        sys.exit(0)
    
    def pause_training(self):
        """Pause all training processes."""
        print("🛑 Pausing training processes...")
        self.pause_flag.set()
        
        # Find and pause Python training processes
        for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
            try:
                if proc.info['name'] == 'python.exe':
                    cmdline = ' '.join(proc.info['cmdline']) if proc.info['cmdline'] else ''
                    if any(script in cmdline for script in ['train_model.py', 'advanced_transformer.py', 'advanced_training_pipeline.py']):
                        print(f"   Pausing process {proc.info['pid']}: {cmdline}")
                        proc.suspend()
                        self.training_processes[proc.info['pid']] = proc
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        
        self.save_status()
        print("✅ Training paused successfully!")
    
    def resume_training(self):
        """Resume paused training processes."""
        print("▶️ Resuming training processes...")
        self.pause_flag.clear()
        
        # Resume paused processes
        for pid, proc in self.training_processes.items():
            try:
                proc.resume()
                print(f"   Resumed process {pid}")
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                print(f"   Could not resume process {pid}")
        
        self.training_processes.clear()
        self.save_status()
        print("✅ Training resumed successfully!")
    
    def stop_training(self):
        """Stop all training processes permanently."""
        print("🛑 Stopping training processes...")
        self.stop_flag.set()
        self.pause_flag.set()
        
        # Terminate Python training processes
        for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
            try:
                if proc.info['name'] == 'python.exe':
                    cmdline = ' '.join(proc.info['cmdline']) if proc.info['cmdline'] else ''
                    if any(script in cmdline for script in ['train_model.py', 'advanced_transformer.py', 'advanced_training_pipeline.py']):
                        print(f"   Stopping process {proc.info['pid']}: {cmdline}")
                        proc.terminate()
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        
        self.training_processes.clear()
        self.save_status()
        print("✅ Training stopped successfully!")
    
    def check_training_status(self):
        """Check current training status."""
        print("📊 Checking training status...")
        
        active_processes = []
        for proc in psutil.process_iter(['pid', 'name', 'cmdline', 'cpu_percent', 'memory_info']):
            try:
                if proc.info['name'] == 'python.exe':
                    cmdline = ' '.join(proc.info['cmdline']) if proc.info['cmdline'] else ''
                    if any(script in cmdline for script in ['train_model.py', 'advanced_transformer.py', 'advanced_training_pipeline.py']):
                        active_processes.append({
                            'pid': proc.info['pid'],
                            'cmdline': cmdline,
                            'cpu_percent': proc.info['cpu_percent'],
                            'memory_mb': proc.info['memory_info'].rss / 1024 / 1024
                        })
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        
        if active_processes:
            print(f"   Found {len(active_processes)} active training processes:")
            for proc in active_processes:
                print(f"   - PID {proc['pid']}: {proc['cmdline']}")
                print(f"     CPU: {proc['cpu_percent']:.1f}%, Memory: {proc['memory_mb']:.1f}MB")
        else:
            print("   No active training processes found")
        
        # Check for checkpoint files
        checkpoint_files = []
        if os.path.exists(self.checkpoint_dir):
            checkpoint_files = [f for f in os.listdir(self.checkpoint_dir) if f.endswith('.pt')]
        
        if checkpoint_files:
            print(f"   Found {len(checkpoint_files)} checkpoint files")
        else:
            print("   No checkpoint files found")
        
        return active_processes, checkpoint_files
    
    def save_status(self):
        """Save current training status to file."""
        status = {
            'timestamp': time.time(),
            'paused': self.pause_flag.is_set(),
            'stopped': self.stop_flag.is_set(),
            'active_processes': len(self.training_processes),
            'checkpoint_dir': self.checkpoint_dir
        }
        
        with open(self.status_file, 'w') as f:
            json.dump(status, f, indent=2)
    
    def load_status(self):
        """Load training status from file."""
        if os.path.exists(self.status_file):
            with open(self.status_file, 'r') as f:
                return json.load(f)
        return None
    
    def interactive_control(self):
        """Interactive control interface."""
        print("🎮 Training Controller - Interactive Mode")
        print("Commands: pause, resume, stop, status, quit")
        
        while True:
            try:
                command = input("\nEnter command: ").strip().lower()
                
                if command == 'pause':
                    self.pause_training()
                elif command == 'resume':
                    self.resume_training()
                elif command == 'stop':
                    self.stop_training()
                elif command == 'status':
                    self.check_training_status()
                elif command == 'quit':
                    print("Exiting training controller...")
                    break
                else:
                    print("Unknown command. Available: pause, resume, stop, status, quit")
                    
            except KeyboardInterrupt:
                print("\nExiting...")
                break

def create_pause_checkpoint(model, optimizer, scheduler, epoch, loss, checkpoint_path):
    """Create a checkpoint that can be used to resume training."""
    checkpoint = {
        'epoch': epoch,
        'model_state_dict': model.state_dict(),
        'optimizer_state_dict': optimizer.state_dict(),
        'scheduler_state_dict': scheduler.state_dict() if scheduler else None,
        'loss': loss,
        'timestamp': time.time()
    }
    
    os.makedirs(os.path.dirname(checkpoint_path), exist_ok=True)
    torch.save(checkpoint, checkpoint_path)
    print(f"Checkpoint saved: {checkpoint_path}")

def load_pause_checkpoint(checkpoint_path, model, optimizer=None, scheduler=None):
    """Load a checkpoint to resume training."""
    if not os.path.exists(checkpoint_path):
        print(f"Checkpoint not found: {checkpoint_path}")
        return None
    
    checkpoint = torch.load(checkpoint_path, map_location='cpu')
    
    model.load_state_dict(checkpoint['model_state_dict'])
    if optimizer and 'optimizer_state_dict' in checkpoint:
        optimizer.load_state_dict(checkpoint['optimizer_state_dict'])
    if scheduler and 'scheduler_state_dict' in checkpoint and checkpoint['scheduler_state_dict']:
        scheduler.load_state_dict(checkpoint['scheduler_state_dict'])
    
    print(f"Checkpoint loaded: {checkpoint_path}")
    print(f"Resuming from epoch {checkpoint['epoch']}, loss: {checkpoint['loss']:.4f}")
    
    return checkpoint

def main():
    """Main function for training controller."""
    controller = TrainingController()
    
    # Check if running as script
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == 'pause':
            controller.pause_training()
        elif command == 'resume':
            controller.resume_training()
        elif command == 'stop':
            controller.stop_training()
        elif command == 'status':
            controller.check_training_status()
        else:
            print("Usage: python training_controller.py [pause|resume|stop|status]")
    else:
        # Interactive mode
        controller.interactive_control()

if __name__ == "__main__":
    main()

