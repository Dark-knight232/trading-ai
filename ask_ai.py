"""
Ask AI - Simple Launcher
Just run this to ask your AI any question about the real world!
"""

import sys
import os

def main():
    """Simple launcher for the Universal AI System."""
    print("🤖 Welcome to Universal AI!")
    print("Ask me ANYTHING about the real world and get instant, accurate answers!")
    print("\n" + "="*60)
    
    try:
        # Import and run the Universal AI System
        from universal_ai_system import main as run_ai
        run_ai()
    except ImportError:
        print("❌ Error: Could not import Universal AI System")
        print("Make sure universal_ai_system.py is in the same directory")
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Please try again or check the system files")

if __name__ == "__main__":
    main()
