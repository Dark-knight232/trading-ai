"""
Simple Training Pause Controller
Basic pause/resume functionality for AI training processes
"""

import os
import sys
import time
import subprocess
import signal
import json
from typing import List, Dict

class SimpleTrainingController:
    """Simple controller for pausing AI training processes."""
    
    def __init__(self):
        self.status_file = "training_status.json"
        self.pause_file = "PAUSE_TRAINING"
        self.stop_file = "STOP_TRAINING"
    
    def pause_training(self):
        """Pause training by creating a pause signal file."""
        print("🛑 Pausing training processes...")
        
        # Create pause signal file
        with open(self.pause_file, 'w') as f:
            f.write(f"Training paused at {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
        
        # Find and pause Python training processes
        try:
            result = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq python.exe'], 
                                  capture_output=True, text=True, shell=True)
            
            if result.returncode == 0:
                lines = result.stdout.strip().split('\n')
                python_processes = []
                
                for line in lines[3:]:  # Skip header lines
                    if 'python.exe' in line:
                        parts = line.split()
                        if len(parts) >= 2:
                            pid = parts[1]
                            python_processes.append(pid)
                
                if python_processes:
                    print(f"   Found {len(python_processes)} Python processes")
                    for pid in python_processes:
                        try:
                            # Suspend the process
                            subprocess.run(['taskkill', '/PID', pid, '/T'], 
                                         capture_output=True, shell=True)
                            print(f"   Suspended process {pid}")
                        except Exception as e:
                            print(f"   Could not suspend process {pid}: {e}")
                else:
                    print("   No Python processes found")
            else:
                print("   Could not list processes")
                
        except Exception as e:
            print(f"   Error checking processes: {e}")
        
        self.save_status("paused")
        print("✅ Training pause signal sent!")
    
    def resume_training(self):
        """Resume training by removing pause signal file."""
        print("▶️ Resuming training processes...")
        
        # Remove pause signal file
        if os.path.exists(self.pause_file):
            os.remove(self.pause_file)
            print("   Removed pause signal file")
        
        if os.path.exists(self.stop_file):
            os.remove(self.stop_file)
            print("   Removed stop signal file")
        
        self.save_status("running")
        print("✅ Training resume signal sent!")
    
    def stop_training(self):
        """Stop training permanently."""
        print("🛑 Stopping training processes...")
        
        # Create stop signal file
        with open(self.stop_file, 'w') as f:
            f.write(f"Training stopped at {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
        
        # Kill Python training processes
        try:
            result = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq python.exe'], 
                                  capture_output=True, text=True, shell=True)
            
            if result.returncode == 0:
                lines = result.stdout.strip().split('\n')
                python_processes = []
                
                for line in lines[3:]:  # Skip header lines
                    if 'python.exe' in line:
                        parts = line.split()
                        if len(parts) >= 2:
                            pid = parts[1]
                            python_processes.append(pid)
                
                if python_processes:
                    print(f"   Found {len(python_processes)} Python processes")
                    for pid in python_processes:
                        try:
                            # Kill the process
                            subprocess.run(['taskkill', '/PID', pid, '/F'], 
                                         capture_output=True, shell=True)
                            print(f"   Killed process {pid}")
                        except Exception as e:
                            print(f"   Could not kill process {pid}: {e}")
                else:
                    print("   No Python processes found")
            else:
                print("   Could not list processes")
                
        except Exception as e:
            print(f"   Error checking processes: {e}")
        
        self.save_status("stopped")
        print("✅ Training stopped!")
    
    def check_training_status(self):
        """Check current training status."""
        print("📊 Checking training status...")
        
        # Check for signal files
        if os.path.exists(self.stop_file):
            print("   Status: STOPPED")
            with open(self.stop_file, 'r') as f:
                print(f"   Stop time: {f.read().strip()}")
        elif os.path.exists(self.pause_file):
            print("   Status: PAUSED")
            with open(self.pause_file, 'r') as f:
                print(f"   Pause time: {f.read().strip()}")
        else:
            print("   Status: RUNNING (or no training active)")
        
        # Check for Python processes
        try:
            result = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq python.exe'], 
                                  capture_output=True, text=True, shell=True)
            
            if result.returncode == 0:
                lines = result.stdout.strip().split('\n')
                python_processes = []
                
                for line in lines[3:]:  # Skip header lines
                    if 'python.exe' in line:
                        parts = line.split()
                        if len(parts) >= 2:
                            pid = parts[1]
                            python_processes.append(pid)
                
                if python_processes:
                    print(f"   Active Python processes: {len(python_processes)}")
                    for pid in python_processes:
                        print(f"   - PID {pid}")
                else:
                    print("   No active Python processes")
            else:
                print("   Could not check processes")
                
        except Exception as e:
            print(f"   Error checking processes: {e}")
        
        # Check for checkpoint files
        checkpoint_files = []
        if os.path.exists("checkpoints"):
            checkpoint_files = [f for f in os.listdir("checkpoints") if f.endswith('.pt')]
        
        if checkpoint_files:
            print(f"   Checkpoint files: {len(checkpoint_files)}")
        else:
            print("   No checkpoint files found")
    
    def save_status(self, status: str):
        """Save current training status."""
        status_data = {
            'status': status,
            'timestamp': time.time(),
            'time_str': time.strftime('%Y-%m-%d %H:%M:%S')
        }
        
        with open(self.status_file, 'w') as f:
            json.dump(status_data, f, indent=2)

def main():
    """Main function for simple training controller."""
    controller = SimpleTrainingController()
    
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
            print("Usage: python simple_training_controller.py [pause|resume|stop|status]")
    else:
        print("Simple Training Controller")
        print("Commands: pause, resume, stop, status")
        print("Usage: python simple_training_controller.py [command]")

if __name__ == "__main__":
    main()

